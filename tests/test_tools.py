import os
import pytest
from pathlib import Path
from src.tools.file_system import read_resume, list_resumes, save_report
from src.tools.rag_search import semantic_search, retrieve_context
from src.tools.extraction import extract_requirements, compare_candidates, generate_interview_questions
from src.tools.registry import registry

def test_file_system_tools():
    # Make sure we have the cand_001 from mock data
    resumes = list_resumes()
    assert len(resumes) >= 0 # at least tests that the func doesn't fail
    if "cand_001" in resumes:
        text = read_resume("cand_001")
        assert len(text) > 0
        assert "John Doe" in text

    # Test save report
    res = save_report("Test report content", "test_report.txt")
    assert res is True
    assert Path("data/reports/test_report.txt").exists()

def test_rag_search_tools():
    # Only test if FAISS index exists
    if Path("data/faiss_index.bin").exists():
        results = semantic_search("Python Developer", top_k=2)
        assert len(results) <= 2
        
        if len(results) > 0:
            context = retrieve_context(results[0].id)
            assert isinstance(context, str)

def test_extraction_tools():
    # Testing extraction tools (mock LLM mode)
    # The default behavior without API key should return mock data
    reqs = extract_requirements("We need a Python developer.")
    assert "must_have_skills" in reqs
    
    comp = compare_candidates(["cand_001", "cand_002"], {
        "cand_001": "Resume 1", "cand_002": "Resume 2"
    })
    assert "differential_scores" in comp
    
    questions = generate_interview_questions("cand_001", "Resume 1", reqs)
    assert isinstance(questions, list)
    assert len(questions) > 0

def test_registry():
    tools = registry.list_tools()
    assert "read_resume" in tools
    assert "semantic_search" in tools
    assert "extract_requirements" in tools
    
    # Execute a tool via registry
    # Assuming list_resumes doesn't take args
    res = registry.execute("list_resumes")
    assert isinstance(res, list)
