"""Configuration settings for the Candidate Matching Agent."""
import os
from pathlib import Path
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Project paths
    PROJECT_ROOT: Path = Path(__file__).parent
    DATA_DIR: Path = PROJECT_ROOT / "data"
    RESUMES_DIR: Path = DATA_DIR / "resumes"
    JOB_DESCRIPTIONS_DIR: Path = DATA_DIR / "job_descriptions"
    REPORTS_DIR: Path = DATA_DIR / "reports"
    
    # LLM Configuration
    GROQ_API_KEY: str = ""
    GROQ_MODEL_NAME: str = "mixtral-8x7b-32768"
    
    # Embedding Configuration
    EMBEDDING_MODEL_NAME: str = "BAAI/bge-base-en-v1.5"
    EMBEDDING_DEVICE: str = "cpu"  # "cuda" for GPU
    
    # FAISS Configuration
    FAISS_INDEX_PATH: Path = DATA_DIR / "faiss_index.bin"
    FAISS_METADATA_PATH: Path = DATA_DIR / "faiss_metadata.json"
    
    # Agent Configuration
    MAX_CANDIDATES_POOL: int = 100
    TOP_CANDIDATES_INITIAL: int = 10
    TOP_CANDIDATES_ROUND_2: int = 5
    SIMILARITY_THRESHOLD: float = 0.5
    
    # Interview Question Generation
    NUM_INTERVIEW_QUESTIONS: int = 10
    
    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FILE: Path = PROJECT_ROOT / "logs" / "agent.log"
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


# Create singleton instance
settings = Settings()

# Ensure required directories exist
settings.PROJECT_ROOT.mkdir(exist_ok=True)
settings.DATA_DIR.mkdir(exist_ok=True)
settings.RESUMES_DIR.mkdir(exist_ok=True)
settings.JOB_DESCRIPTIONS_DIR.mkdir(exist_ok=True)
settings.REPORTS_DIR.mkdir(exist_ok=True)
settings.LOG_FILE.parent.mkdir(exist_ok=True)
