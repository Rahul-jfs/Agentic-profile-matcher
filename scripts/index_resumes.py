import os
import sys
from pathlib import Path

# Add project root to path so we can import src
sys.path.append(str(Path(__file__).parent.parent))

from src.tools.rag_search import rag_search_system
from src.tools.file_system import read_resume

def index_resumes():
    """Reads all resumes from data/resumes and indexes them in FAISS."""
    print("Starting indexing process...")
    resumes_dir = Path("data/resumes")
    
    if not resumes_dir.exists():
        print(f"Directory {resumes_dir} does not exist. Please add resumes first.")
        return
        
    count = 0
    for filepath in resumes_dir.glob("*.pdf"):
        candidate_id = filepath.stem
        try:
            text = read_resume(candidate_id)
            
            print(f"Indexing {candidate_id}...")
            rag_search_system.add_resume(candidate_id, text)
            count += 1
        except Exception as e:
            print(f"Error indexing {candidate_id}: {e}")
            
    if count > 0:
        rag_search_system.save_index()
        print(f"Successfully indexed {count} resumes and saved to FAISS.")
    else:
        print("No resumes found to index.")

if __name__ == "__main__":
    index_resumes()
