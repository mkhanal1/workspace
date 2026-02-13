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

## Installation

### From Source

1. Clone the repository.
2. Install dependencies:
   ```bash
   npm install
   ```
3. Build the server:
   ```bash
   npm run build
   ```

## Usage

### Running Standalone

You can run the server directly:

```bash
node dist/index.js
```

### Configuration for MCP Clients

Add the following to your MCP client configuration (e.g., `claude_desktop_config.json` or `cline_mcp_settings.json`):

```json
{
  "mcpServers": {
    "google-workspace": {
      "command": "node",
      "args": ["/path/to/google-workspace-mcp/dist/index.js"]
    }
  }
}
```

Note: Replace `/path/to/google-workspace-mcp/dist/index.js` with the absolute path to the built `index.js` file.

## Tools

This server exposes the following tools:

- **Drive**: `drive.search`, `drive.findFolder`, `drive.createFolder`, `drive.downloadFile`
- **Docs**: `docs.create`, `docs.getText`, `docs.insertText`, `docs.find`, `docs.move`, `docs.appendText`, `docs.replaceText`, `docs.extractIdFromUrl`
- **Sheets**: `sheets.getText`, `sheets.getRange`, `sheets.find`, `sheets.getMetadata`
- **Slides**: `slides.getText`, `slides.find`, `slides.getMetadata`, `slides.getImages`, `slides.getSlideThumbnail`
- **Calendar**: `calendar.list`, `calendar.listEvents`, `calendar.createEvent`, `calendar.getEvent`, `calendar.updateEvent`, `calendar.deleteEvent`, `calendar.findFreeTime`, `calendar.respondToEvent`
- **Gmail**: `gmail.search`, `gmail.get`, `gmail.send`, `gmail.createDraft`, `gmail.sendDraft`, `gmail.modify`, `gmail.listLabels`, `gmail.createLabel`, `gmail.downloadAttachment`
- **Chat**: `chat.listSpaces`, `chat.findSpaceByName`, `chat.sendMessage`, `chat.getMessages`, `chat.sendDm`, `chat.findDmByEmail`, `chat.listThreads`, `chat.setUpSpace`
- **People**: `people.getMe`, `people.getUserProfile`, `people.getUserRelations`
- **Time**: `time.getCurrentDate`, `time.getCurrentTime`, `time.getTimeZone`

## License

Apache-2.0
