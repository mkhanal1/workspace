---
name: gmail-send-reply
description: Send new emails, create drafts, and reply to messages in Gmail.
---

# Gmail Sending & Replying

This skill enables you to send emails, create drafts for review, and reply to existing conversation threads.

## Capabilities

- **Send Email**: Send a new email immediately.
- **Create Draft**: Create a draft email (useful for user review before sending).
- **Send Draft**: Send a previously created draft.
- **Reply**: Reply to an email (requires threading knowledge, handled by `gmail_create_draft` with `thread_id` or `gmail_send_email`).

## Instructions

1.  **Sending**: Use `gmail_send_email` for immediate sending.
2.  **Drafting**: Use `gmail_create_draft` to create a message that the user can review in Gmail.
3.  **Replying**: When replying, it's often best to create a draft first or ensure you have the correct `thread_id` (if supported by the tool, otherwise standard subject lines like "Re: ..." group messages).

## Safety Note

- Creating a draft (`gmail_create_draft`) is safer than sending immediately (`gmail_send_email`) if the content is complex or needs user approval.

## Examples

### Send a quick email
```python
gmail_send_email(to="bob@example.com", subject="Meeting", body="See you at 10am.")
```

### Create a draft reply
```python
gmail_create_draft(to="alice@example.com", subject="Re: Project", body="Here is the update...", thread_id="thread-123")
```
