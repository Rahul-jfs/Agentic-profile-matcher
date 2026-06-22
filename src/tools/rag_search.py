import os
import json
import numpy as np
import faiss
from typing import List, Dict, Any, Tuple
from pathlib import Path
from sentence_transformers import SentenceTransformer
from src.models.candidate import Candidate
from src.tools.file_system import read_resume

# Use constants from env or defaults
FAISS_INDEX_PATH = os.getenv("FAISS_INDEX_PATH", "data/faiss_index.bin")
FAISS_METADATA_PATH = os.getenv("FAISS_METADATA_PATH", "data/faiss_metadata.json")
EMBEDDING_MODEL_NAME = os.getenv("EMBEDDING_MODEL_NAME", "BAAI/bge-base-en-v1.5")
EMBEDDING_DEVICE = os.getenv("EMBEDDING_DEVICE", "cpu")

class RAGSearch:
    def __init__(self):
        self.model = SentenceTransformer(EMBEDDING_MODEL_NAME, device=EMBEDDING_DEVICE)
        self.index = None
        self.metadata = []
        self._load_index()

    def _load_index(self):
        """Loads the FAISS index and metadata if they exist."""
        if os.path.exists(FAISS_INDEX_PATH) and os.path.exists(FAISS_METADATA_PATH):
            self.index = faiss.read_index(FAISS_INDEX_PATH)
            with open(FAISS_METADATA_PATH, "r", encoding="utf-8") as f:
                self.metadata = json.load(f)
        else:
            # Initialize empty index
            # BGE base has 768 dimensions
            dim = self.model.get_sentence_embedding_dimension()
            self.index = faiss.IndexFlatIP(dim) # Inner product since BGE works well with cosine/IP if normalized

    def save_index(self):
        """Saves the FAISS index and metadata."""
        os.makedirs(os.path.dirname(FAISS_INDEX_PATH), exist_ok=True)
        faiss.write_index(self.index, FAISS_INDEX_PATH)
        with open(FAISS_METADATA_PATH, "w", encoding="utf-8") as f:
            json.dump(self.metadata, f, indent=2)

    def add_resume(self, candidate_id: str, resume_text: str):
        """Generates embedding for a resume and adds it to the index."""
        # Instruction for bge models typically require prepending 'Represent this sentence for searching relevant passages: ' for queries
        # For passages, just encode the text.
        embedding = self.model.encode([resume_text], normalize_embeddings=True)
        self.index.add(embedding)
        self.metadata.append({"candidate_id": candidate_id, "text_snippet": resume_text[:500]})

    def semantic_search(self, query: str, top_k: int = 5) -> List[Candidate]:
        """
        Searches the FAISS index for the top_k most similar resumes to the query.
        Returns a list of Candidate objects (partially filled).
        """
        if not self.index or self.index.ntotal == 0:
            return []

        # For BGE models, queries often need an instruction prefix
        instruction = "Represent this sentence for searching relevant passages: "
        query_embedding = self.model.encode([instruction + query], normalize_embeddings=True)
        
        scores, indices = self.index.search(query_embedding, top_k)
        
        candidates = []
        for score, idx in zip(scores[0], indices[0]):
            if idx == -1:
                continue
            meta = self.metadata[idx]
            cand_id = meta["candidate_id"]
            
            try:
                resume_text = read_resume(cand_id)
            except FileNotFoundError:
                resume_text = meta.get("text_snippet", "")

            # Create a minimal candidate object based on search result
            cand = Candidate(
                id=cand_id,
                name=f"Candidate {cand_id}", # Placeholder
                email=f"{cand_id}@example.com", # Placeholder
                resume_text=resume_text,
                overall_score=float(score) * 100 # Rough conversion
            )
            candidates.append(cand)
            
        return candidates

    def retrieve_context(self, candidate_id: str) -> str:
        """
        Retrieves context (resume text) for a given candidate ID from metadata or filesystem.
        """
        try:
            return read_resume(candidate_id)
        except FileNotFoundError:
            for m in self.metadata:
                if m["candidate_id"] == candidate_id:
                    return m["text_snippet"]
            return ""

# Singleton instance
rag_search_system = RAGSearch()

def semantic_search(query: str, top_k: int = 5) -> List[Candidate]:
    return rag_search_system.semantic_search(query, top_k)

def retrieve_context(candidate_id: str) -> str:
    return rag_search_system.retrieve_context(candidate_id)
