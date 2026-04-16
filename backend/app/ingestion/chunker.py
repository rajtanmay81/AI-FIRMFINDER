def chunk_documents(documents, chunk_size=500, overlap=100):
    """Split documents into chunks"""
    chunks = []
    
    for doc in documents:
        content = doc["content"]
        user_type = doc.get("user_type", "client")
        file_name = doc.get("file_name", "unknown")
        
        # Split into chunks
        for i in range(0, len(content), chunk_size - overlap):
            chunk_text = content[i : i + chunk_size]
            chunks.append({
                "content": chunk_text,
                "file_name": file_name,
                "user_type": user_type,
                "start_pos": i,
                "end_pos": i + len(chunk_text)
            })
    
    return chunks