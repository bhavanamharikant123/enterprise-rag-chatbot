
# Text Cleaning and Normalization

## Objective

Normalize PDF-extracted text before splitting it into chunks.

## Implementation

File: `app/ingestion/text_cleaner.py`

### clean_page_text()

Cleans the text extracted from an individual PDF page.

Operations:
- Unicode NFC normalization
- Null character removal
- Non-breaking space replacement
- Line-ending normalization
- Multiple-space and tab normalization
- Excessive newline removal
- Leading and trailing whitespace removal

### clean_pages()

Processes a list of extracted PDF pages.

Responsibilities:
- Validate input structure
- Clean page text
- Skip empty pages
- Preserve filename, page number, and additional metadata

## Testing

File: `tests/test_text_cleaner.py`

Tests cover:
- Extra spaces
- Multiple newlines
- Tabs
- Null characters
- Empty text
- Invalid input types
- Metadata preservation
- Empty page handling
- Missing required fields

## Design Decision

The cleaner preserves meaningful paragraph boundaries and does not aggressively rewrite extracted text.

This reduces the risk of changing the original meaning of enterprise documents.
