"""Tools module for the matching agent."""

from .registry import registry, ToolRegistry
from .file_system import read_resume, list_resumes, save_report
from .rag_search import semantic_search, retrieve_context
from .extraction import extract_requirements, compare_candidates, generate_interview_questions, generate_report_insights

# Register all tools automatically
@registry.register("read_resume")
def _read_resume(*args, **kwargs): return read_resume(*args, **kwargs)

@registry.register("list_resumes")
def _list_resumes(*args, **kwargs): return list_resumes(*args, **kwargs)

@registry.register("save_report")
def _save_report(*args, **kwargs): return save_report(*args, **kwargs)

@registry.register("semantic_search")
def _semantic_search(*args, **kwargs): return semantic_search(*args, **kwargs)

@registry.register("retrieve_context")
def _retrieve_context(*args, **kwargs): return retrieve_context(*args, **kwargs)

@registry.register("extract_requirements")
def _extract_requirements(*args, **kwargs): return extract_requirements(*args, **kwargs)

@registry.register("compare_candidates")
def _compare_candidates(*args, **kwargs): return compare_candidates(*args, **kwargs)

@registry.register("generate_interview_questions")
def _generate_interview_questions(*args, **kwargs): return generate_interview_questions(*args, **kwargs)

@registry.register("generate_report_insights")
def _generate_report_insights(*args, **kwargs): return generate_report_insights(*args, **kwargs)

__all__ = [
    "registry",
    "ToolRegistry",
    "read_resume",
    "list_resumes",
    "save_report",
    "semantic_search",
    "retrieve_context",
    "extract_requirements",
    "compare_candidates",
    "generate_interview_questions",
    "generate_report_insights"
]
