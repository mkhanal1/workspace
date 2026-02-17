from googleapiclient.discovery import build
from ..auth import get_creds
import json

class PeopleService:
    def __init__(self):
        self.creds = get_creds()
        self.service = build('people', 'v1', credentials=self.creds)

    def get_me(self):
        person = self.service.people().get(
            resourceName='people/me',
            personFields='names,emailAddresses,photos'
        ).execute()
        return json.dumps(person, indent=2)
