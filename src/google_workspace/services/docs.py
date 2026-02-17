from googleapiclient.discovery import build
from ..auth import get_creds
import json
import markdown
from bs4 import BeautifulSoup

class DocsService:
    def __init__(self):
        self.creds = get_creds()
        self.service = build('docs', 'v1', credentials=self.creds)
        self.drive_service = build('drive', 'v3', credentials=self.creds)

    def create(self, title, folder_name=None, markdown_content=None):
        if markdown_content:
            # Convert markdown to HTML for import
            html_content = markdown.markdown(markdown_content)
            # Use Drive API to create file from HTML
            file_metadata = {
                'name': title,
                'mimeType': 'application/vnd.google-apps.document'
            }
            from googleapiclient.http import MediaIoBaseUpload
            import io

            media = MediaIoBaseUpload(
                io.BytesIO(html_content.encode('utf-8')),
                mimetype='text/html',
                resumable=True
            )

            file = self.drive_service.files().create(
                body=file_metadata,
                media_body=media,
                fields='id, name'
            ).execute()
            doc_id = file.get('id')
            doc_title = file.get('name')
        else:
            doc = self.service.documents().create(body={'title': title}).execute()
            doc_id = doc.get('documentId')
            doc_title = doc.get('title')

        if folder_name:
            # Find folder and move
            q = f"mimeType='application/vnd.google-apps.folder' and name = '{folder_name}'"
            folders = self.drive_service.files().list(q=q, fields="files(id)").execute().get('files', [])
            if folders:
                folder_id = folders[0].get('id')
                # Retrieve current parents
                file = self.drive_service.files().get(fileId=doc_id, fields='parents').execute()
                previous_parents = ",".join(file.get('parents', []))
                self.drive_service.files().update(
                    fileId=doc_id,
                    addParents=folder_id,
                    removeParents=previous_parents,
                    fields='id, parents'
                ).execute()

        return json.dumps({'documentId': doc_id, 'title': doc_title}, indent=2)

    def get_text(self, document_id):
        doc = self.service.documents().get(documentId=document_id).execute()
        content = doc.get('body', {}).get('content', [])
        text = self._read_structural_elements(content)
        return text

    def _read_structural_elements(self, elements):
        text = ''
        for value in elements:
            if 'paragraph' in value:
                for elem in value['paragraph']['elements']:
                    if 'textRun' in elem:
                        text += elem['textRun']['content']
            elif 'table' in value:
                for row in value['table']['tableRows']:
                    for cell in row['tableCells']:
                        text += self._read_structural_elements(cell['content'])
        return text

    def insert_text(self, document_id, text, index=1):
        requests = [
            {
                'insertText': {
                    'location': {
                        'index': index,
                    },
                    'text': text
                }
            }
        ]
        result = self.service.documents().batchUpdate(
            documentId=document_id, body={'requests': requests}).execute()
        return json.dumps(result, indent=2)
