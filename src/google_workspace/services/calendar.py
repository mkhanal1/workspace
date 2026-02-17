from googleapiclient.discovery import build
from ..auth import get_creds
import json

class CalendarService:
    def __init__(self):
        self.creds = get_creds()
        self.service = build('calendar', 'v3', credentials=self.creds)

    def list_calendars(self):
        page_token = None
        calendar_list = []
        while True:
            events = self.service.calendarList().list(pageToken=page_token).execute()
            calendar_list.extend(events.get('items', []))
            page_token = events.get('nextPageToken')
            if not page_token:
                break
        return json.dumps(calendar_list, indent=2)

    def list_events(self, calendar_id='primary', time_min=None, time_max=None, max_results=10):
        if not time_min:
            import datetime
            time_min = datetime.datetime.utcnow().isoformat() + 'Z'

        events_result = self.service.events().list(
            calendarId=calendar_id, timeMin=time_min, timeMax=time_max,
            maxResults=max_results, singleEvents=True,
            orderBy='startTime').execute()
        events = events_result.get('items', [])
        return json.dumps(events, indent=2)

    def create_event(self, calendar_id, summary, start_time, end_time, description=None, attendees=None):
        event = {
            'summary': summary,
            'description': description,
            'start': {
                'dateTime': start_time,
            },
            'end': {
                'dateTime': end_time,
            },
        }
        if attendees:
            event['attendees'] = [{'email': email} for email in attendees]

        event = self.service.events().insert(calendarId=calendar_id, body=event).execute()
        return json.dumps(event, indent=2)
