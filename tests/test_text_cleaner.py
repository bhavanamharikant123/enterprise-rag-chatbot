
import pytest

from app.ingestion.text_cleaner import (
    clean_page_text,
    clean_pages
)


def test_clean_extra_spaces():
    text = "Employee       Working     Hours"

    result = clean_page_text(text)

    assert result == "Employee Working Hours"


def test_clean_multiple_newlines():
    text = "Employee Policy\n\n\n\nWorking Hours"

    result = clean_page_text(text)

    assert result == "Employee Policy\n\nWorking Hours"


def test_clean_tabs():
    text = "Employee\t\tPolicy"

    result = clean_page_text(text)

    assert result == "Employee Policy"


def test_clean_null_characters():
    text = "Employee\x00 Policy"

    result = clean_page_text(text)

    assert result == "Employee Policy"


def test_clean_empty_text():
    text = "   \n\n   "

    result = clean_page_text(text)

    assert result == ""


def test_invalid_text_type():
    with pytest.raises(TypeError):
        clean_page_text(123)


def test_clean_pages_preserves_metadata():

    pages = [
        {
            "filename": "employee_policy.pdf",
            "page": 1,
            "document_id": "doc_123",
            "text": "  Employee   Policy  "
        }
    ]

    result = clean_pages(pages)

    assert len(result) == 1
    assert result[0]["filename"] == "employee_policy.pdf"
    assert result[0]["page"] == 1
    assert result[0]["document_id"] == "doc_123"
    assert result[0]["text"] == "Employee Policy"


def test_clean_pages_skips_empty_pages():

    pages = [
        {
            "filename": "employee_policy.pdf",
            "page": 1,
            "text": "   "
        }
    ]

    result = clean_pages(pages)

    assert result == []


def test_clean_pages_rejects_missing_fields():

    pages = [
        {
            "filename": "employee_policy.pdf",
            "text": "Employee Policy"
        }
    ]

    with pytest.raises(ValueError):
        clean_pages(pages)
