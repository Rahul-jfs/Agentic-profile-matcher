import os
from typing import List, Dict, Any
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field

# Load environment variables
load_dotenv()

# Ensure we have the API key
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL_NAME = os.getenv("GROQ_MODEL_NAME", "mixtral-8x7b-32768")

# Define Pydantic models for expected JSON outputs
class ExtractedRequirements(BaseModel):
    must_have_skills: List[str] = Field(description="List of non-negotiable skills")
    nice_to_have_skills: List[str] = Field(description="List of desired but not required skills")
    experience_level: str = Field(description="Required experience level or years")

class CandidateComparison(BaseModel):
    differential_scores: Dict[str, float] = Field(description="Scores showing difference between candidates")
    comparison_narrative: str = Field(description="Narrative comparing the candidates")
    head_to_head_matrix: Dict[str, Dict[str, str]] = Field(description="Skill-by-skill comparison matrix per candidate")
    unique_strengths: Dict[str, List[str]] = Field(description="Unique strengths for each candidate")

class ReportInsights(BaseModel):
    questions: List[str] = Field(description="List of 5-10 tailored interview questions")
    skill_gaps: List[str] = Field(description="Missing skills based on requirements")
    improvement_suggestions: List[str] = Field(description="Suggestions for candidate improvement")
    key_strengths: List[str] = Field(description="Key strengths matching the job requirements")

class InterviewQuestions(BaseModel):
    questions: List[str] = Field(description="List of 5-10 tailored interview questions")

def get_llm():
    """Initializes the Groq LLM."""
    if not GROQ_API_KEY or GROQ_API_KEY == "your_groq_api_key_here":
        print("WARNING: GROQ_API_KEY not set or is default. Using mock LLM response.")
        return None
    return ChatGroq(temperature=0, model_name=GROQ_MODEL_NAME, groq_api_key=GROQ_API_KEY)

def extract_requirements(jd: str) -> Dict[str, Any]:
    """
    Use Groq LLM to parse job description.
    Extract must-have skills, nice-to-have skills, experience level.
    Return structured output.
    """
    llm = get_llm()
    if not llm:
        # Mock behavior for testing when no API key
        return {
            "must_have_skills": ["Python", "Machine Learning"],
            "nice_to_have_skills": ["Docker", "AWS"],
            "experience_level": "3+ years"
        }
        
    parser = JsonOutputParser(pydantic_object=ExtractedRequirements)
    prompt = PromptTemplate(
        template="Extract the key requirements from the following job description.\n{format_instructions}\n\nJob Description:\n{jd}\n",
        input_variables=["jd"],
        partial_variables={"format_instructions": parser.get_format_instructions()},
    )
    
    chain = prompt | llm | parser
    return chain.invoke({"jd": jd})

def compare_candidates(candidate_ids: List[str], candidate_data: Dict[str, str]) -> Dict[str, Any]:
    """
    Perform side-by-side comparison of candidates.
    Calculates differential scores and generates comparison narrative.
    """
    llm = get_llm()
    if not llm:
        return {
            "differential_scores": {c: 80.0 for c in candidate_ids},
            "comparison_narrative": "Mock narrative: Both candidates have strong potential."
        }
        
    parser = JsonOutputParser(pydantic_object=CandidateComparison)
    
    data_str = ""
    for cid, data in candidate_data.items():
        data_str += f"\n--- Candidate {cid} ---\n{data}\n"
        
    prompt = PromptTemplate(
        template="Compare the following candidates based on their resumes. Provide differential scores (0-100) and a narrative.\n{format_instructions}\n\nCandidates Data:\n{data_str}\n",
        input_variables=["data_str"],
        partial_variables={"format_instructions": parser.get_format_instructions()},
    )
    
    chain = prompt | llm | parser
    return chain.invoke({"data_str": data_str})

def generate_interview_questions(candidate_id: str, candidate_resume: str, requirements: Dict[str, Any]) -> List[str]:
    """Fallback legacy function mapping to generate_report_insights for backwards compatibility."""
    res = generate_report_insights(candidate_id, candidate_resume, requirements)
    return res.get("questions", [])

def generate_report_insights(candidate_id: str, candidate_resume: str, requirements: Dict[str, Any]) -> Dict[str, Any]:
    """
    Use Groq LLM to generate deep insights for MatchReport.
    Focus on gaps, strengths, improvements, and interview questions.
    """
    llm = get_llm()
    if not llm:
        return {
            "questions": ["Could you elaborate on your experience with Python?"],
            "skill_gaps": ["Lacking specific cloud certification"],
            "improvement_suggestions": ["Gain more AWS experience"],
            "key_strengths": ["Strong Python programming"]
        }
        
    parser = JsonOutputParser(pydantic_object=ReportInsights)
    reqs_str = str(requirements)
    
    prompt = PromptTemplate(
        template="Based on the job requirements and candidate resume, generate insights including tailored interview questions, skill gaps, improvement suggestions, and key strengths.\n{format_instructions}\n\nRequirements:\n{reqs_str}\n\nResume:\n{resume}\n",
        input_variables=["reqs_str", "resume"],
        partial_variables={"format_instructions": parser.get_format_instructions()},
    )
    
    chain = prompt | llm | parser
    result = chain.invoke({"reqs_str": reqs_str, "resume": candidate_resume})
    return result
