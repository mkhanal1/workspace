# Google Workspace MCP Server

A Model Context Protocol (MCP) server that provides access to Google Workspace apps:
- Google Drive
- Google Docs
- Google Sheets
- Google Slides
- Google Calendar
- Gmail
- Google Chat
- Google People (Contacts)

## Authentication

This server uses Google's Application Default Credentials (ADC). You need to authenticate using the `gcloud` CLI or by setting the `GOOGLE_APPLICATION_CREDENTIALS` environment variable.

### Option 1: User Authentication (Recommended for local use)

1. Install the [Google Cloud CLI](https://cloud.google.com/sdk/docs/install).
2. Run the following command to login and grant the necessary scopes:

```bash
gcloud auth application-default login --scopes \
https://www.googleapis.com/auth/documents,\
https://www.googleapis.com/auth/drive,\
https://www.googleapis.com/auth/calendar,\
https://www.googleapis.com/auth/chat.spaces,\
https://www.googleapis.com/auth/chat.messages,\
https://www.googleapis.com/auth/chat.memberships,\
https://www.googleapis.com/auth/userinfo.profile,\
https://www.googleapis.com/auth/gmail.modify,\
https://www.googleapis.com/auth/directory.readonly,\
https://www.googleapis.com/auth/presentations.readonly,\
https://www.googleapis.com/auth/spreadsheets.readonly
```

### Option 2: Service Account

1. Create a Service Account in Google Cloud Console.
2. Enable the relevant APIs (Drive, Docs, Calendar, Gmail, Chat, People, Sheets, Slides).
3. Download the JSON key file.
4. Set the environment variable:
   ```bash
   export GOOGLE_APPLICATION_CREDENTIALS=/path/to/key.json
   ```

## Installation & Usage

This project uses `uv` for dependency management.

### Running Standalone

```bash
# Install uv if you haven't already
pip install uv

# Run the server
uv run google-workspace-mcp
```

### Configuration for MCP Clients

Add the following to your MCP client configuration (e.g., `claude_desktop_config.json` or `cline_mcp_settings.json`):

```json
{
  "mcpServers": {
    "google-workspace": {
      "command": "uv",
      "args": [
        "--directory",
        "/path/to/google-workspace-mcp",
        "run",
        "google-workspace-mcp"
      ]
    }
  }
}
```

## Tools

This server exposes the following tools:

- **Drive**: `drive_search`, `drive_find_folder`, `drive_create_folder`, `drive_download_file`
- **Docs**: `docs_create`, `docs_get_text`, `docs_insert_text`
- **Sheets**: `sheets_get_text`, `sheets_get_range`
- **Slides**: `slides_get_text`
- **Calendar**: `calendar_list`, `calendar_list_events`, `calendar_create_event`
- **Gmail**: `gmail_search`, `gmail_get_message`, `gmail_send_email`
- **Chat**: `chat_list_spaces`, `chat_send_message`
- **People**: `people_get_me`
- **Time**: `time_get_current_date`, `time_get_current_time`, `time_get_timezone`

## License

Apache-2.0
