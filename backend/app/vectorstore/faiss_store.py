from sentence_transformers import SentenceTransformer
from pathlib import Path
import faiss
import numpy as np
import json
import os

class FaissVectorStore:
    def __init__(self, model_name="sentence-transformers/all-MiniLM-L6-v2", index_path="faiss_index"):
        self.model = SentenceTransformer(model_name)
        self.index_path = index_path
        self.index = None
        self.metadata = []
        self.load_or_create_index()
    
    def load_or_create_index(self):
        """Load existing index or create new one"""
        if os.path.exists(f"{self.index_path}.faiss"):
            try:
                self.index = faiss.read_index(f"{self.index_path}.faiss")
                with open(f"{self.index_path}_metadata.json", "r") as f:
                    self.metadata = json.load(f)
                print("✅ Loaded existing FAISS index")
            except Exception as e:
                print(f"Error loading index: {str(e)}")
                self.index = faiss.IndexFlatL2(384)
        else:
            self.index = faiss.IndexFlatL2(384)
    
    def add_chunks(self, chunks):
        """Add chunks to vector store"""
        for chunk in chunks:
            embedding = self.model.encode(chunk["content"])
            embedding = np.array([embedding], dtype=np.float32)
            self.index.add(embedding)
            self.metadata.append(chunk)
        
        self.save_index()
    
    def search(self, query: str, top_k=3, user_type="client"):
        """Search for similar chunks"""
        query_embedding = self.model.encode(query)
        query_embedding = np.array([query_embedding], dtype=np.float32)
        
        distances, indices = self.index.search(query_embedding, min(top_k * 2, len(self.metadata)))
        
        results = []
        for idx in indices[0]:
            if idx < len(self.metadata):
                chunk = self.metadata[idx]
                # Filter by user_type
                if chunk.get("user_type") == user_type or user_type == "client":
                    results.append(chunk)
                    if len(results) >= top_k:
                        break
        
        return results
    
    def save_index(self):
        """Save index to disk"""
        faiss.write_index(self.index, f"{self.index_path}.faiss")
        with open(f"{self.index_path}_metadata.json", "w") as f:
            json.dump(self.metadata, f)

# Global vector store instance - lazy loaded
_vector_store = None

def get_vector_store():
    global _vector_store
    if _vector_store is None:
        _vector_store = FaissVectorStore()
    return _vector_store

# For backward compatibility
vector_store = None