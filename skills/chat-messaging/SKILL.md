---
name: chat-messaging
description: Send and read messages in Google Chat spaces and DMs.
---

# Google Chat Messaging

This skill enables interaction with Google Chat for sending messages and reading history.

## Capabilities

- **Send Message**: Post a message to a space.
- **Send DM**: Send a direct message to a user (requires finding the DM space first or using `chat_send_dm` helper).
- **Read Messages**: Get message history from a space.

## Instructions

1.  **Sending**: Use `chat_send_message` with a `space_name`.
2.  **DM**: Use `chat_send_dm` with an email address.
3.  **Reading**: Use `chat_get_messages` with a `space_name`.

## Examples

### Send a message to a space
```python
chat_send_message(space_name="spaces/AAAA...", text="Hello team!")
```

### Send a DM
```python
chat_send_dm(email="colleague@example.com", message="Can we chat?")
```
