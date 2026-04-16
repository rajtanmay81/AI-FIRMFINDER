from app.ingestion.loader import load_text_documents
from app.ingestion.chunker import create_chunks
from app.vectorstore.faiss_store import FaissVectorStore

# Load documents
docs = load_text_documents("../company_knowledge_base/employee")

# Create chunks
chunks = create_chunks(docs, user_type="employee")

# Initialize vector store
store = FaissVectorStore()
store.add_chunks(chunks)

# Test search
results = store.search("What are working hours?", top_k=2)

print("Search Results:")
for r in results:
    print("-")
    print(r.content)
