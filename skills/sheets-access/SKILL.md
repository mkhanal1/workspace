---
name: sheets-access
description: Read data from Google Sheets.
---

# Google Sheets Access

This skill enables reading data from Google Sheets spreadsheets.

## Capabilities

- **Get Text**: Dump all text content from the spreadsheet.
- **Get Range**: Retrieve values from a specific A1 notation range.

## Instructions

1.  **Overview**: Use `sheets_get_text` to get a JSON representation of all sheet data.
2.  **Specific Data**: Use `sheets_get_range` (e.g., "Sheet1!A1:B10") for targeted access.

## Examples

### Read specific cells
```python
sheets_get_range(spreadsheet_id="1a2b3c...", range="Sales!A1:D20")
```
