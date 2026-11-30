
from app.services.document_service import process_document


chunks = process_document(
    pdf_path="data/raw/Sample Employee data.pdf",
    document_id="manual_test_001"
)

print("\nTotal chunks:", len(chunks))

print("\nFirst chunk:")

print(chunks[0])
