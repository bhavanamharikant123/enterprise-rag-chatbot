# PDF Loading and Text Extraction

## 1. Overview

The PDF loader is the first component of the document ingestion pipeline.

It reads PDF files and extracts their text page by page using PyMuPDF.

## 2. Technology

PyMuPDF is used for PDF opening, page traversal, and text extraction.

## 3. Implementation

Module: `app/ingestion/pdf_loader.py`

Main function: `load_pdf(file_path)`

## 4. Processing Steps

1. Read application configuration.
2. Validate that the PDF exists.
3. Validate the file extension.
4. Check the maximum file size.
5. Open the PDF using PyMuPDF.
6. Iterate through each page.
7. Extract page text.
8. Skip pages without extractable text.
9. Preserve filename and one-based page number.
10. Return the extracted page records.

## 5. Output Structure

Each extracted page is represented as a dictionary containing:

- filename
- page
- text

## 6. Error Handling

The loader handles:
- Missing files
- Invalid file extensions
- Oversized PDFs
- Empty PDFs
- Corrupted PDF files
- PDFs without extractable text

## 7. Current Limitations

The initial implementation supports text-based PDFs.

Scanned PDFs require OCR, which will be considered as a future enhancement.

## 8. Testing

Pytest verifies successful extraction, missing files, and invalid file extensions.

