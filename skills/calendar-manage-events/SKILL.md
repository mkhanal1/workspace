---
name: calendar-manage-events
description: Create, update, and delete Google Calendar events.
---

# Calendar Event Management

This skill provides tools to manage your calendar schedule by creating, updating, and removing events.

## Capabilities

- **Create Event**: Schedule a new meeting or event.
- **Update Event**: Change details of an existing event (time, attendees, etc.).
- **Delete Event**: Remove an event from the calendar.
- **Respond**: Accept, decline, or mark as tentative (`calendar_respond_to_event`).

## Instructions

1.  **Creation**: Use `calendar_create_event`. Requires `start_time` and `end_time` in ISO format.
2.  **Updating**: Use `calendar_update_event` with the `event_id`.
3.  **Deletion**: Use `calendar_delete_event` with the `event_id`. **Warning**: This is destructive.

## Examples

### Create a team meeting
```python
calendar_create_event(
    calendar_id="primary",
    summary="Team Sync",
    start_time="2024-01-01T10:00:00Z",
    end_time="2024-01-01T10:30:00Z",
    attendees=["alice@example.com", "bob@example.com"]
)
```

### Delete an event
```python
calendar_delete_event(calendar_id="primary", event_id="event-123")
```
