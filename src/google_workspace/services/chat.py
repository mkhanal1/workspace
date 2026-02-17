from googleapiclient.discovery import build
from ..auth import get_creds
import json

class ChatService:
    def __init__(self):
        self.creds = get_creds()
        self.service = build('chat', 'v1', credentials=self.creds)

    def list_spaces(self):
        results = self.service.spaces().list().execute()
        return json.dumps(results.get('spaces', []), indent=2)

    def send_message(self, space_name, text):
        result = self.service.spaces().messages().create(
            parent=space_name,
            body={'text': text}
        ).execute()
        return json.dumps(result, indent=2)
