from typing import List
from src.agent.state import AgentState
from src.tools.registry import registry
from src.models.candidate import Candidate
from src.models.report import MatchReport
import uuid

def parse_jd_node(state: AgentState) -> AgentState:
    """Validate and parse job description."""
    if not state.get("job_description"):
        state["conversation_history"].append({"role": "system", "content": "Job description is empty."})
    return state

def extract_requirements_node(state: AgentState) -> AgentState:
    """Extract requirements from the job description."""
    jd = state.get("job_description", "")
    if jd:
        reqs = registry.execute("extract_requirements", jd)
        state["requirements"] = reqs
        state["conversation_history"].append({"role": "system", "content": f"Extracted requirements: {reqs}"})
    return state

def search_resumes_node(state: AgentState) -> AgentState:
    """Search resumes using semantic search based on extracted requirements."""
    reqs = state.get("requirements", {})
    must_haves = reqs.get("must_have_skills", [])
    
    if must_haves:
        query = " ".join(must_haves)
    else:
        query = state.get("job_description", "developer")
        
    # Get top 10 candidates
    candidates = registry.execute("semantic_search", query, top_k=10)
    state["candidate_pool"] = candidates
    state["conversation_history"].append({"role": "system", "content": f"Found {len(candidates)} candidates."})
    return state

def rank_candidates_node(state: AgentState) -> AgentState:
    """Rank candidates and select top 5 for shortlist."""
    candidates = state.get("candidate_pool", [])
    
    # Sort candidates by overall_score descending
    candidates.sort(key=lambda x: x.overall_score, reverse=True)
    
    # Take top 5 for shortlist
    shortlist = candidates[:5]
    
    # Refine scores and generate reasoning (mocked comparison for now)
    if len(shortlist) > 1:
        cand_data = {c.id: c.resume_text for c in shortlist}
        comp = registry.execute("compare_candidates", [c.id for c in shortlist], cand_data)
        if "reasoning" not in state:
            state["reasoning"] = {}
        state["reasoning"]["comparison"] = comp.get("comparison_narrative", "")
        diff_scores = comp.get("differential_scores", {})
        
        # Adjust overall scores based on differential
        for c in shortlist:
            if c.id in diff_scores:
                c.overall_score = (c.overall_score + diff_scores[c.id]) / 2.0
                
        # Re-sort after adjustment
        shortlist.sort(key=lambda x: x.overall_score, reverse=True)
        
    state["shortlist"] = shortlist
    return state

def generate_report_node(state: AgentState) -> AgentState:
    """Generate match reports and interview questions for the shortlist."""
    shortlist = state.get("shortlist", [])
    reqs = state.get("requirements", {})
    
    reports = {}
    for cand in shortlist:
        insights = registry.execute(
            "generate_report_insights", 
            cand.id, 
            cand.resume_text, 
            reqs
        )
        
        report = MatchReport(
            id=str(uuid.uuid4()),
            candidate_id=cand.id,
            job_id="job_current",
            overall_match_score=cand.overall_score,
            match_percentage=cand.overall_score,
            recommendation="Hire" if cand.overall_score > 70 else "Further Review",
            reasoning=f"Based on ranking and similarity score of {cand.overall_score:.1f}.",
            interview_questions=insights.get("questions", []),
            skill_gaps=insights.get("skill_gaps", []),
            improvement_suggestions=insights.get("improvement_suggestions", []),
            key_strengths=insights.get("key_strengths", [])
        )
        reports[cand.id] = report
        
    state["screening_results"] = reports
    return state

def human_feedback_node(state: AgentState) -> AgentState:
    """Process human feedback."""
    feedback = state.get("feedback", "").lower()
    
    if "reasoning" not in state:
        state["reasoning"] = {}
        
    if feedback:
        state["conversation_history"].append({"role": "user", "content": feedback})
        # Basic parsing of feedback to affect next rounds
        if "re-rank" in feedback or "rerank" in feedback:
            state["reasoning"]["feedback_action"] = "rerank"
        elif "next round" in feedback:
            state["reasoning"]["feedback_action"] = "proceed"
        else:
            state["reasoning"]["feedback_action"] = "end"
    else:
        state["reasoning"]["feedback_action"] = "end"
        
    return state

def multi_round_screening_node(state: AgentState) -> AgentState:
    """Handle multi-round screening logic."""
    state["current_round"] += 1
    # Example logic: further filter shortlist
    shortlist = state.get("shortlist", [])
    if len(shortlist) > 2:
        state["shortlist"] = shortlist[:len(shortlist)//2]
    return state
