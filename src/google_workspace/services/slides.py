from googleapiclient.discovery import build
from ..auth import get_creds
import json

class SlidesService:
    def __init__(self):
        self.creds = get_creds()
        self.service = build('slides', 'v1', credentials=self.creds)

    def get_text(self, presentation_id):
        presentation = self.service.presentations().get(
            presentationId=presentation_id).execute()
        slides = presentation.get('slides', [])
        text_content = []

        for slide in slides:
            slide_text = []
            for element in slide.get('pageElements', []):
                if 'shape' in element and 'text' in element['shape']:
                    for text_element in element['shape']['text']['textElements']:
                        if 'textRun' in text_element:
                            slide_text.append(text_element['textRun']['content'])
            text_content.append("".join(slide_text))

        return json.dumps(text_content, indent=2)
