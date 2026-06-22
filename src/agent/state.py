from typing import TypedDict, List, Dict, Any, Annotated
import operator
from src.models import Candidate

class AgentState(TypedDict):
    """
    State for the LangGraph agent.
    """
    # Conversation history (e.g., messages between human and agent)
    conversation_history: Annotated[List[Dict[str, Any]], operator.add]
    
    # Inputs
    job_description: str
    
    # Processed job data
    requirements: Dict[str, Any]
    
    # Candidate data
    candidate_pool: List[Candidate]
    shortlist: List[Candidate]
    
    # Agent's analysis
    reasoning: Dict[str, Any]
    screening_results: Dict[str, Any]
    
    # Feedback loop
    feedback: str
    current_round: int

def init_agent_state(job_description: str = "") -> AgentState:
    """
    Initialize a fresh state for a new screening workflow.
    """
    return {
        "conversation_history": [],
        "job_description": job_description,
        "requirements": {},
        "candidate_pool": [],
        "shortlist": [],
        "reasoning": {},
        "screening_results": {},
        "feedback": "",
        "current_round": 1
    }

def reset_agent_state(state: AgentState) -> AgentState:
    """
    Reset parts of the state for a new round of screening while keeping the job description.
    """
    state["conversation_history"] = []
    state["requirements"] = {}
    state["candidate_pool"] = []
    state["shortlist"] = []
    state["reasoning"] = {}
    state["screening_results"] = {}
    state["feedback"] = ""
    state["current_round"] = 1
    return state
