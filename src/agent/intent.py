import os
from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv

load_dotenv()

class IntentType(str, Enum):
    SEARCH = "search"
    COMPARE = "compare"
    EXPLAIN = "explain"
    REFINE = "refine"
    DETAILS = "details"
    EXPORT = "export"
    UNKNOWN = "unknown"

class ExtractedEntities(BaseModel):
    skills: List[str] = Field(default_factory=list, description="Specific skills mentioned, e.g. Python, React")
    experience_level: Optional[str] = Field(None, description="Seniority or years of experience, e.g. Senior, 5+ years")
    candidate_names: List[str] = Field(default_factory=list, description="Specific candidate names mentioned")
    qualifiers: List[str] = Field(default_factory=list, description="Other qualifiers like remote, relocate, local")

class IntentParsingResult(BaseModel):
    intent: IntentType = Field(description="The classified intent of the user's query")
    entities: ExtractedEntities = Field(description="Extracted entities from the query")
    confidence: float = Field(description="Confidence score from 0.0 to 1.0")

def parse_user_query(query: str) -> IntentParsingResult:
    """Parse a natural language query into intent and entities using LLM."""
    api_key = os.getenv("GROQ_API_KEY", "")
    model_name = os.getenv("GROQ_MODEL_NAME", "llama-3.3-70b-versatile")
    
    if not api_key:
        # Fallback for testing without API Key
        return _mock_parse(query)
        
    llm = ChatGroq(
        groq_api_key=api_key,
        model_name=model_name,
        temperature=0
    )
    
    parser = JsonOutputParser(pydantic_object=IntentParsingResult)
    
    prompt = PromptTemplate(
        template="""Analyze the following user query for a Candidate Screening Agent.
        Determine the user's primary intent from these options:
        - search: Find candidates with specific skills or criteria.
        - compare: Compare candidates A and B.
        - explain: Why did X rank higher?
        - refine: Adjust search criteria (e.g. show only remote).
        - details: View specific details for candidate X.
        - export: Export or save reports.
        - unknown: If none of the above match.
        
        Extract relevant entities: skills, experience level, candidate names, and other qualifiers.
        
        {format_instructions}
        
        Query: "{query}"
        """,
        input_variables=["query"],
        partial_variables={"format_instructions": parser.get_format_instructions()}
    )
    
    chain = prompt | llm | parser
    
    try:
        result = chain.invoke({"query": query})
        return IntentParsingResult(**result)
    except Exception as e:
        print(f"Error parsing query: {e}")
        return _mock_parse(query)

def _mock_parse(query: str) -> IntentParsingResult:
    """Basic rule-based fallback if LLM is unavailable."""
    query = query.lower()
    intent = IntentType.UNKNOWN
    
    if "compare" in query:
        intent = IntentType.COMPARE
    elif "explain" in query or "why" in query:
        intent = IntentType.EXPLAIN
    elif "export" in query:
        intent = IntentType.EXPORT
    elif "detail" in query or "more about" in query:
        intent = IntentType.DETAILS
    elif "refine" in query or "only" in query:
        intent = IntentType.REFINE
    elif "find" in query or "search" in query or "looking for" in query:
        intent = IntentType.SEARCH
        
    return IntentParsingResult(
        intent=intent,
        entities=ExtractedEntities(),
        confidence=0.5
    )
