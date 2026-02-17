from googleapiclient.discovery import build
from ..auth import get_creds
import json

class SheetsService:
    def __init__(self):
        self.creds = get_creds()
        self.service = build('sheets', 'v4', credentials=self.creds)

    def get_text(self, spreadsheet_id):
        # Dump all values from all sheets
        spreadsheet = self.service.spreadsheets().get(spreadsheetId=spreadsheet_id).execute()
        sheets = spreadsheet.get('sheets', [])
        result = {}
        for sheet in sheets:
            title = sheet['properties']['title']
            result[title] = self.get_range(spreadsheet_id, title)
        return json.dumps(result, indent=2)

    def get_range(self, spreadsheet_id, range_name):
        result = self.service.spreadsheets().values().get(
            spreadsheetId=spreadsheet_id, range=range_name).execute()
        return result.get('values', [])
