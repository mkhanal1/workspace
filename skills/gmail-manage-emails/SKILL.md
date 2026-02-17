---
name: gmail-manage-emails
description: Manage Gmail messages including reading, archiving, labeling, trash, and snoozing.
---

# Gmail Management

This skill allows you to manage your Gmail inbox. You can search for emails, read them, apply or remove labels, archive messages, and trash them.

## Capabilities

- **Search**: Find emails using Gmail search queries.
- **Read**: Get the full content of an email.
- **Label**: Apply or remove labels (System labels: INBOX, SPAM, TRASH, UNREAD, STARRED, IMPORTANT).
- **Archive**: Remove the 'INBOX' label.
- **Trash**: Move emails to trash.

## Instructions

1.  **Searching**: Use `gmail_search` with a query string (e.g., "is:unread from:boss").
2.  **Reading**: Use `gmail_get_message` with the `message_id` obtained from search results.
3.  **Modifying**: Use `gmail_modify` to add or remove labels.
    - To **Archive**: Remove 'INBOX' label.
    - To **Trash**: Add 'TRASH' label.
    - To **Star**: Add 'STARRED' label.
    - To **Mark as Read**: Remove 'UNREAD' label.

## Examples

### Search for unread emails from a specific sender
```python
gmail_search(query="is:unread from:alice@example.com")
```

### Archive an email
```python
gmail_modify(message_id="12345", remove_label_ids=["INBOX"])
```

### Mark an email as read
```python
gmail_modify(message_id="12345", remove_label_ids=["UNREAD"])
```
