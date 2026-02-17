---
name: calendar-view-schedule
description: View calendar events, find free slots, and get event details.
---

# Calendar Viewing

This skill allows you to check your schedule, find free time for meetings, and inspect event details.

## Capabilities

- **List Calendars**: See all available calendars.
- **List Events**: Get a list of events for a specific time range.
- **Get Event**: Get detailed information about a specific event.
- **Find Free Time**: Search for available slots common to multiple attendees.

## Instructions

1.  **Check Schedule**: Use `calendar_list_events`. Defaults to upcoming events. Can specify `time_min` and `time_max`.
2.  **Find Slot**: Use `calendar_find_free_time` to find a time that works for a group.
3.  **Inspect**: Use `calendar_get_event` for full details (description, conference data, etc.).

## Examples

### Get today's schedule
```python
calendar_list_events(calendar_id="primary", time_min="2024-01-01T00:00:00Z", time_max="2024-01-01T23:59:59Z")
```

### Find meeting time
```python
calendar_find_free_time(
    attendees=["alice@example.com", "bob@example.com"],
    time_min="2024-01-02T09:00:00Z",
    time_max="2024-01-02T17:00:00Z",
    duration=30
)
```
