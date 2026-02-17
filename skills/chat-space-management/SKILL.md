---
name: chat-space-management
description: Find and manage Google Chat spaces.
---

# Google Chat Spaces

This skill helps you navigate and organize your Google Chat spaces.

## Capabilities

- **List Spaces**: See all spaces you are a member of.
- **Find Space**: Search for a space by name.
- **Setup Space**: Create a new space and add members.

## Instructions

1.  **Listing**: Use `chat_list_spaces` to see where you can post.
2.  **Finding**: Use `chat_find_space_by_name` to look up a space ID by its display name.
3.  **Creating**: Use `chat_set_up_space` to initialize a new collaboration area.

## Examples

### Find a project space
```python
chat_find_space_by_name(display_name="Project Alpha")
```

### List all spaces
```python
chat_list_spaces()
```
