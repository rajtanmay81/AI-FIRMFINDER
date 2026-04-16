from pathlib import Path

def load_text_documents(folder_path: str, user_type: str = "client"):
    """Load all text files from a folder"""
    documents = []
    folder = Path(folder_path)
    
    if not folder.exists():
        print(f"Warning: Folder {folder_path} does not exist")
        return documents
    
    for file_path in folder.glob("*.txt"):
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
                documents.append({
                    "content": content,
                    "file_name": file_path.name,
                    "user_type": user_type
                })
        except Exception as e:                                                                                                                                                                                           
            print(f"Error reading {file_path}: {str(e)}")
    
    return documents