---
name: drive-file-management
description: Search, create, and manage files and folders in Google Drive.
---

# Google Drive Management

This skill gives you access to your Google Drive files and folders.

## Capabilities

- **Search**: Find files using natural language queries or Drive query syntax.
- **Find Folder**: Locate a specific folder by name.
- **Create Folder**: Create a new directory for organization.
- **Download**: Download file content to the local machine.

## Instructions

1.  **Search**: Use `drive_search` with a `query`. Supports "name contains 'foo'" or simply "budget report".
2.  **Organization**: Use `drive_create_folder` to make new folders.
3.  **Access**: Use `drive_download_file` to retrieve content (Note: Workspace files like Docs need to be exported or read via Docs tools).

## Examples

### Search for a presentation
```python
drive_search(query="Project Roadmap slides")
```

### Create a new project folder
```python
drive_create_folder(name="Q3 Planning")
```
