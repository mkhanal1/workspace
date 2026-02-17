from googleapiclient.discovery import build
from ..auth import get_creds
import json
import base64
from email.mime.text import MIMEText

class GmailService:
    def __init__(self):
        self.creds = get_creds()
        self.service = build('gmail', 'v1', credentials=self.creds)

    def search(self, query=None, max_results=10, label_ids=None):
        results = self.service.users().messages().list(
            userId='me', q=query, maxResults=max_results, labelIds=label_ids).execute()
        messages = results.get('messages', [])
        return json.dumps(messages, indent=2)

    def get_message(self, message_id):
        message = self.service.users().messages().get(userId='me', id=message_id).execute()
        return json.dumps(message, indent=2)

    def send_email(self, to, subject, body):
        message = MIMEText(body)
        message['to'] = to
        message['subject'] = subject
        raw = base64.urlsafe_b64encode(message.as_bytes()).decode()
        body = {'raw': raw}
        message = self.service.users().messages().send(userId='me', body=body).execute()
        return json.dumps(message, indent=2)
