from app.ingestion.loader import load_text_documents
from app.ingestion.chunker import create_chunks

# Load employee documents
docs = load_text_documents("../company_knowledge_base/employee")

# Create chunks with metadata
chunks = create_chunks(docs, user_type="employee")

print(f"Total chunks created: {len(chunks)}")
print("First chunk:")
print(chunks[0])
