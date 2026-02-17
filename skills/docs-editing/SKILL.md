---
name: docs-editing
description: Create and edit Google Docs.
---

# Google Docs Editing

This skill allows you to create new Google Docs and modify their content.

## Capabilities

- **Create**: Create a blank doc or one initialized with Markdown.
- **Get Text**: Read the full text content of a document.
- **Insert Text**: Add text at a specific location (index).
- **Append/Replace**: Common editing operations.

## Instructions

1.  **New Doc**: Use `docs_create`. Can optionally specify `folder_name` to place it immediately.
2.  **Read**: Use `docs_get_text` with `document_id`.
3.  **Edit**: Use `docs_insert_text` to modify content.

## Examples

### Create meeting notes
```python
docs_create(title="Meeting Notes 2024-01-01", markdown="# Meeting Notes\n\nAttendees: ...")
```

### Read a document
```python
docs_get_text(document_id="1a2b3c...")
```
