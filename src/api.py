import os
from typing import Optional, Dict, Any
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from contextlib import asynccontextmanager

from src.agent.graph import agent_app
from src.agent.state import init_agent_state
from src.agent.intent import parse_user_query, IntentType
from src.tools.registry import registry
from src.tools.rag_search import rag_search_system
from pathlib import Path

app = FastAPI(title="TalentCore AI API")

# Allow Next.js frontend to make requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory store for session states (prototype)
# Maps session_id -> current graph state dict
sessions: Dict[str, Any] = {}

class ChatRequest(BaseModel):
    message: str
    session_id: str = "default_session"

class ChatResponse(BaseModel):
    response_type: str
    text: str
    payload: Optional[Dict[str, Any]] = None

class CandidateUploadRequest(BaseModel):
    candidate_id: str
    resume_text: str

@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    user_input = request.message.strip()
    session_id = request.session_id
    
    if not user_input:
        raise HTTPException(status_code=400, detail="Empty message")
        
    thread_config = {"configurable": {"thread_id": session_id}}
    current_state = sessions.get(session_id)
    
    # Parse Intent
    parsing = parse_user_query(user_input)
    intent = parsing.intent
    
    if intent == IntentType.SEARCH:
        current_state = init_agent_state(user_input)
        for event in agent_app.stream(current_state, thread_config, stream_mode="values"):
            current_state = event
        
        sessions[session_id] = current_state
        shortlist = current_state.get("shortlist", [])
        
        # Serialize shortlist for frontend
        payload = {
            "candidates": [
                {
                    "id": c.id, 
                    "score": round(c.overall_score, 1),
                    "snippet": c.resume_text[:100]
                } for c in shortlist
            ]
        }
        
        return ChatResponse(
            response_type="search",
            text=f"I've found {len(shortlist)} candidates based on your criteria.",
            payload=payload
        )
        
    elif intent == IntentType.COMPARE:
        if not current_state or "reasoning" not in current_state:
            return ChatResponse(response_type="error", text="Please perform a search first.")
            
        comp = current_state["reasoning"].get("comparison", "No comparison available.")
        
        return ChatResponse(
            response_type="compare",
            text=comp,
            payload=None
        )
        
    elif intent == IntentType.EXPLAIN:
        if not current_state:
            return ChatResponse(response_type="error", text="Please perform a search first.")
            
        explanation = "\n".join([f"- {c.id}: {c.overall_score:.1f}" for c in current_state.get("shortlist", [])])
        return ChatResponse(
            response_type="explain",
            text=f"Ranking Explanation:\n{explanation}",
            payload=None
        )
        
    elif intent == IntentType.DETAILS:
        import re
        from src.tools.file_system import read_resume
        from src.models.report import MatchReport
        import uuid

        target_name = None
        match = re.search(r"details for candidate\s+(.+)$", user_input, re.IGNORECASE)
        if match:
            target_name = match.group(1).strip()
            
        names = parsing.entities.candidate_names if (parsing and parsing.entities) else []
        if not names and target_name:
            names = [target_name]
            
        target_ids = []
        reports = []

        # Try to find target ids from current session state
        if current_state and "screening_results" in current_state:
            if names:
                for name in names:
                    for cid, rep in current_state["screening_results"].items():
                        if name.lower() in cid.lower():
                            target_ids.append(cid)
            else:
                if current_state.get("shortlist"):
                    target_ids.append(current_state["shortlist"][0].id)

            for cid in set(target_ids):
                rep = current_state["screening_results"].get(cid)
                if rep:
                    reports.append(rep.model_dump())

        # If not found or no state, try to load/generate dynamically for each requested name
        if not reports and names:
            for name in names:
                # Find matching candidate_id from metadata or check if file exists
                candidate_id = None
                metadata_path = os.path.join("data", "faiss_metadata.json")
                if os.path.exists(metadata_path):
                    import json
                    try:
                        with open(metadata_path, "r", encoding="utf-8") as f:
                            metadata_list = json.load(f)
                            for item in metadata_list:
                                cid = item.get("candidate_id", "")
                                if name.lower() in cid.lower():
                                    candidate_id = cid
                                    break
                    except Exception:
                        pass
                
                if not candidate_id:
                    candidate_id = name

                try:
                    resume_text = read_resume(candidate_id)
                except Exception:
                    continue

                # Load default job description to extract requirements
                reqs = {}
                if current_state and current_state.get("requirements"):
                    reqs = current_state["requirements"]
                else:
                    jd_path = os.path.join("data", "job_descriptions", "job_001.txt")
                    jd_text = "We are looking for a software developer."
                    if os.path.exists(jd_path):
                        try:
                            with open(jd_path, "r", encoding="utf-8") as f:
                                jd_text = f.read()
                        except Exception:
                            pass
                    try:
                        reqs = registry.execute("extract_requirements", jd_text)
                    except Exception:
                        reqs = {
                            "must_have_skills": ["Python", "Software Engineering"],
                            "nice_to_have_skills": [],
                            "experience_level": "3+ years"
                        }

                try:
                    insights = registry.execute(
                        "generate_report_insights", 
                        candidate_id, 
                        resume_text, 
                        reqs
                    )
                except Exception:
                    insights = {
                        "questions": ["Could you describe your technical background?"],
                        "skill_gaps": [],
                        "improvement_suggestions": [],
                        "key_strengths": ["Relevant professional experience"]
                    }

                # Estimate match score or query index
                score = 75.0
                try:
                    from src.tools.rag_search import rag_search_system
                    cands = rag_search_system.semantic_search(candidate_id, top_k=1)
                    if cands and cands[0].id == candidate_id:
                        score = cands[0].overall_score
                except Exception:
                    pass

                rep = MatchReport(
                    id=str(uuid.uuid4()),
                    candidate_id=candidate_id,
                    job_id="job_current",
                    overall_match_score=score,
                    match_percentage=score,
                    recommendation="Hire" if score > 70 else "Further Review",
                    reasoning=f"Dynamically generated screening report.",
                    interview_questions=insights.get("questions", []),
                    skill_gaps=insights.get("skill_gaps", []),
                    improvement_suggestions=insights.get("improvement_suggestions", []),
                    key_strengths=insights.get("key_strengths", [])
                )
                reports.append(rep.model_dump())

        if not reports:
            return ChatResponse(response_type="error", text="Could not find detailed reports for those candidates.")
            
        return ChatResponse(
            response_type="details",
            text="Here are the detailed reports you requested.",
            payload={"reports": reports}
        )
        
    elif intent == IntentType.REFINE:
        if not current_state:
            return ChatResponse(response_type="error", text="Please perform a search first.")
            
        agent_app.update_state(thread_config, {"feedback": user_input})
        for event in agent_app.stream(None, thread_config, stream_mode="values"):
            current_state = event
            
        sessions[session_id] = current_state
        shortlist = current_state.get("shortlist", [])
        
        payload = {
            "candidates": [
                {
                    "id": c.id, 
                    "score": round(c.overall_score, 1)
                } for c in shortlist
            ]
        }
        
        return ChatResponse(
            response_type="refine",
            text="I've refined the search based on your feedback.",
            payload=payload
        )
        
    else:
        return ChatResponse(
            response_type="unknown",
            text="I didn't quite understand that. Try 'search for a python dev' or 'compare the top candidates'."
        )

@app.get("/api/candidates")
async def get_all_candidates():
    metadata_path = os.path.join("data", "faiss_metadata.json")
    if os.path.exists(metadata_path):
        import json
        with open(metadata_path, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

@app.post("/api/candidates")
async def add_candidate(request: CandidateUploadRequest):
    try:
        # Save resume file
        resumes_dir = Path("data/resumes")
        resumes_dir.mkdir(parents=True, exist_ok=True)
        filepath = resumes_dir / f"{request.candidate_id}.txt"
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(request.resume_text)
            
        # Update FAISS index
        rag_search_system.add_resume(request.candidate_id, request.resume_text)
        rag_search_system.save_index()
        
        return {"status": "success", "message": f"Candidate {request.candidate_id} added successfully."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.api:app", host="0.0.0.0", port=8000, reload=True)
