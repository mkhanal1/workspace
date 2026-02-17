---
name: slides-access
description: Read content from Google Slides presentations.
---

# Google Slides Access

This skill allows you to read text content from slides.

## Capabilities

- **Get Text**: Extract all text strings from the presentation slides.

## Instructions

1.  **Read**: Use `slides_get_text` with `presentation_id`.

## Examples

### Extract text from a deck
```python
slides_get_text(presentation_id="1a2b3c...")
```
