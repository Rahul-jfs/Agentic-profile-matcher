import os
import glob
from typing import List
from pathlib import Path
from functools import lru_cache

# Constants for paths
DATA_DIR = Path("data")
RESUMES_DIR = DATA_DIR / "resumes"
REPORTS_DIR = DATA_DIR / "reports"

@lru_cache(maxsize=100)
def read_resume(candidate_id: str) -> str:
    """
    Reads a resume from the filesystem.
    Handles file not found errors and caches results.
    Assumes candidates might have .txt extensions for now.
    """
    if not RESUMES_DIR.exists():
        RESUMES_DIR.mkdir(parents=True, exist_ok=True)
        
    # Search for files matching the candidate_id with various extensions
    valid_extensions = [".txt", ".pdf", ".docx"]
    for ext in valid_extensions:
        filepath = RESUMES_DIR / f"{candidate_id}{ext}"
        if filepath.exists():
            try:
                # We only implement basic .txt reading for now
                if ext == ".txt":
                    with open(filepath, "r", encoding="utf-8") as f:
                        return f.read()
                elif ext == ".pdf":
                    try:
                        from pypdf import PdfReader
                        reader = PdfReader(filepath)
                        text = ""
                        for page in reader.pages:
                            text += page.extract_text() + "\n"
                        return text
                    except ImportError:
                        return f"pypdf is not installed. Cannot read {ext}."
                else:
                    return f"Reading {ext} is not yet implemented natively in mock. Assuming placeholder text."
            except Exception as e:
                return f"Error reading resume for {candidate_id}: {str(e)}"
                
    raise FileNotFoundError(f"Resume for candidate {candidate_id} not found in {RESUMES_DIR}")

def list_resumes() -> List[str]:
    """
    Returns all candidate IDs from the resumes directory.
    Filters by file extension (.txt, .pdf, .docx).
    """
    if not RESUMES_DIR.exists():
        RESUMES_DIR.mkdir(parents=True, exist_ok=True)
        return []
        
    candidate_ids = set()
    for filepath in RESUMES_DIR.iterdir():
        if filepath.is_file() and filepath.suffix.lower() in [".txt", ".pdf", ".docx"]:
            candidate_ids.add(filepath.stem)
            
    return list(candidate_ids)

def save_report(report: str, filename: str) -> bool:
    """
    Saves a report to the designated directory.
    Manages directory structure and returns success status.
    """
    try:
        if not REPORTS_DIR.exists():
            REPORTS_DIR.mkdir(parents=True, exist_ok=True)
            
        filepath = REPORTS_DIR / filename
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(report)
        return True
    except Exception as e:
        print(f"Error saving report {filename}: {e}")
        return False
