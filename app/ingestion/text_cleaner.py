
import re
import unicodedata


def clean_page_text(text: str) -> str:
    """
    Clean and normalize the extracted text of one PDF page.
    """

    if not isinstance(text, str):
        raise TypeError("Page text must be a string.")

    # Normalize Unicode characters.
    text = unicodedata.normalize("NFC", text)

    # Remove null characters.
    text = text.replace("\x00", "")

    # Replace non-breaking spaces with regular spaces.
    text = text.replace("\u00a0", " ")

    # Normalize line endings.
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    # Replace multiple spaces and tabs with one space.
    text = re.sub(r"[ \t]+", " ", text)

    # Remove unnecessary spaces around line breaks.
    text = re.sub(r" *\n *", "\n", text)

    # Replace three or more consecutive newlines with two.
    text = re.sub(r"\n{3,}", "\n\n", text)

    # Remove whitespace from the beginning and end.
    return text.strip()


def clean_pages(pages: list[dict]) -> list[dict]:
    """
    Clean extracted PDF pages while preserving their metadata.
    """

    cleaned_pages = []

    for page in pages:

        if not isinstance(page, dict):
            raise TypeError("Each page must be a dictionary.")

        required_fields = {"filename", "page", "text"}

        if not required_fields.issubset(page):
            raise ValueError(
                "Each page must contain filename, page, and text."
            )

        cleaned_text = clean_page_text(page["text"])

        # Ignore pages that contain no useful text.
        if not cleaned_text:
            continue

        cleaned_page = {
            **page,
            "text": cleaned_text
        }

        cleaned_pages.append(cleaned_page)

    return cleaned_pages
