from googleapiclient.discovery import build
from ..auth import get_creds
import json
import re

class DriveService:
    def __init__(self):
        self.creds = get_creds()
        self.service = build('drive', 'v3', credentials=self.creds)

    def search(self, query=None, page_size=10, page_token=None, corpus=None, unread_only=False, shared_with_me=False):
        q_parts = []
        if query:
            # Basic heuristic for ID vs search query
            if re.match(r'^[a-zA-Z0-9-_]{25,}$', query) and ' ' not in query:
                 q_parts.append(f"'{query}' in parents")
            else:
                 # Very basic query sanitization/handling
                 q_parts.append(f"name contains '{query}'")

        if shared_with_me:
            q_parts.append("sharedWithMe")

        # 'unreadOnly' logic isn't directly supported by Drive API 'q' parameter effectively for files
        # in the same way as Gmail, but we can filter results if needed.
        # For now we'll ignore it or filter post-fetch if requested,
        # but the Node implementation just filtered by viewedByMeTime.

        q = " and ".join(q_parts) if q_parts else None

        results = self.service.files().list(
            q=q,
            pageSize=page_size,
            pageToken=page_token,
            corpora=corpus if corpus else None,
            fields="nextPageToken, files(id, name, mimeType, modifiedTime, viewedByMeTime, parents)"
        ).execute()

        files = results.get('files', [])
        if unread_only:
            files = [f for f in files if not f.get('viewedByMeTime')]

        return json.dumps({
            "files": files,
            "nextPageToken": results.get('nextPageToken')
        }, indent=2)

    def find_folder(self, folder_name):
        q = f"mimeType='application/vnd.google-apps.folder' and name = '{folder_name}'"
        results = self.service.files().list(
            q=q,
            fields="files(id, name)"
        ).execute()
        return json.dumps(results.get('files', []), indent=2)

    def create_folder(self, name, parent_id=None):
        file_metadata = {
            'name': name,
            'mimeType': 'application/vnd.google-apps.folder'
        }
        if parent_id:
            file_metadata['parents'] = [parent_id]

        file = self.service.files().create(
            body=file_metadata,
            fields='id, name'
        ).execute()

        return json.dumps(file, indent=2)

    def download_file(self, file_id, local_path):
        import io
        from googleapiclient.http import MediaIoBaseDownload
        import os

        # Check file type first
        file = self.service.files().get(fileId=file_id).execute()
        mime_type = file.get('mimeType', '')

        if mime_type.startswith('application/vnd.google-apps.'):
             return f"Cannot download Google Workspace file type ({mime_type}) directly. Use export or specific tools."

        request = self.service.files().get_media(fileId=file_id)

        # Ensure directory exists
        os.makedirs(os.path.dirname(os.path.abspath(local_path)), exist_ok=True)

        fh = io.FileIO(local_path, 'wb')
        downloader = MediaIoBaseDownload(fh, request)
        done = False
        while done is False:
            status, done = downloader.next_chunk()

        return f"Downloaded {file.get('name')} to {local_path}"
