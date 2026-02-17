import json
import logging
from mcp.server.fastmcp import FastMCP

from .services.drive import DriveService
from .services.docs import DocsService
from .services.sheets import SheetsService
from .services.slides import SlidesService
from .services.calendar import CalendarService
from .services.gmail import GmailService
from .services.chat import ChatService
from .services.people import PeopleService
from .services import time_utils

# Initialize FastMCP
mcp = FastMCP("google-workspace-mcp")

# Initialize services
# Note: In a real app, you might want to lazily initialize these or handle auth errors gracefully at startup
try:
    drive_service = DriveService()
    docs_service = DocsService()
    sheets_service = SheetsService()
    slides_service = SlidesService()
    calendar_service = CalendarService()
    gmail_service = GmailService()
    chat_service = ChatService()
    people_service = PeopleService()
except Exception as e:
    logging.error(f"Failed to initialize services: {e}")
    # We continue, but tools might fail if called

@mcp.tool()
def drive_search(query: str = None, page_size: int = 10, page_token: str = None, corpus: str = None, unread_only: bool = False, shared_with_me: bool = False) -> str:
    """Searches for files and folders in Google Drive."""
    return drive_service.search(query, page_size, page_token, corpus, unread_only, shared_with_me)

@mcp.tool()
def drive_find_folder(folder_name: str) -> str:
    """Finds a folder by name in Google Drive."""
    return drive_service.find_folder(folder_name)

@mcp.tool()
def drive_create_folder(name: str, parent_id: str = None) -> str:
    """Creates a new folder in Google Drive."""
    return drive_service.create_folder(name, parent_id)

@mcp.tool()
def drive_download_file(file_id: str, local_path: str) -> str:
    """Downloads the content of a file from Google Drive to a local path."""
    return drive_service.download_file(file_id, local_path)

@mcp.tool()
def docs_create(title: str, folder_name: str = None, markdown: str = None) -> str:
    """Creates a new Google Doc."""
    return docs_service.create(title, folder_name, markdown)

@mcp.tool()
def docs_get_text(document_id: str) -> str:
    """Retrieves the text content of a Google Doc."""
    return docs_service.get_text(document_id)

@mcp.tool()
def docs_insert_text(document_id: str, text: str, index: int = 1) -> str:
    """Inserts text at the beginning of a Google Doc."""
    return docs_service.insert_text(document_id, text, index)

@mcp.tool()
def sheets_get_text(spreadsheet_id: str) -> str:
    """Retrieves the content of a Google Sheets spreadsheet."""
    return sheets_service.get_text(spreadsheet_id)

@mcp.tool()
def sheets_get_range(spreadsheet_id: str, range: str) -> str:
    """Gets values from a specific range in a Google Sheets spreadsheet."""
    return json.dumps(sheets_service.get_range(spreadsheet_id, range), indent=2)

@mcp.tool()
def slides_get_text(presentation_id: str) -> str:
    """Retrieves the text content of a Google Slides presentation."""
    return slides_service.get_text(presentation_id)

@mcp.tool()
def calendar_list() -> str:
    """Lists all of the user's calendars."""
    return calendar_service.list_calendars()

@mcp.tool()
def calendar_list_events(calendar_id: str = 'primary', time_min: str = None, time_max: str = None, max_results: int = 10) -> str:
    """Lists events from a calendar."""
    return calendar_service.list_events(calendar_id, time_min, time_max, max_results)

@mcp.tool()
def calendar_create_event(calendar_id: str, summary: str, start_time: str, end_time: str, description: str = None, attendees: list[str] = None) -> str:
    """Creates a new event in a calendar."""
    return calendar_service.create_event(calendar_id, summary, start_time, end_time, description, attendees)

@mcp.tool()
def gmail_search(query: str = None, max_results: int = 10, label_ids: list[str] = None) -> str:
    """Search for emails in Gmail."""
    return gmail_service.search(query, max_results, label_ids)

@mcp.tool()
def gmail_get_message(message_id: str) -> str:
    """Get the full content of a specific email message."""
    return gmail_service.get_message(message_id)

@mcp.tool()
def gmail_send_email(to: str, subject: str, body: str) -> str:
    """Send an email message."""
    return gmail_service.send_email(to, subject, body)

@mcp.tool()
def chat_list_spaces() -> str:
    """Lists the spaces the user is a member of."""
    return chat_service.list_spaces()

@mcp.tool()
def chat_send_message(space_name: str, text: str) -> str:
    """Sends a message to a Google Chat space."""
    return chat_service.send_message(space_name, text)

@mcp.tool()
def people_get_me() -> str:
    """Gets the profile information of the authenticated user."""
    return people_service.get_me()

@mcp.tool()
def time_get_current_date() -> str:
    """Gets the current date."""
    return time_utils.get_current_date()

@mcp.tool()
def time_get_current_time() -> str:
    """Gets the current time."""
    return time_utils.get_current_time()

@mcp.tool()
def time_get_timezone() -> str:
    """Gets the local timezone."""
    return time_utils.get_timezone()

def main():
    mcp.run()
