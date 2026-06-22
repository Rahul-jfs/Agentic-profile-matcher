import pytest
from src.agent.state import init_agent_state, reset_agent_state
from src.models.candidate import Candidate

def test_init_agent_state():
    state = init_agent_state("Need a python dev")
    assert state["job_description"] == "Need a python dev"
    assert state["candidate_pool"] == []
    assert state["current_round"] == 1
    assert state["conversation_history"] == []

def test_reset_agent_state():
    state = init_agent_state("Need a python dev")
    state["candidate_pool"].append(Candidate(id="1", name="Test", email="test@test.com", resume_text="test"))
    state["current_round"] = 2
    
    state = reset_agent_state(state)
    assert state["job_description"] == "Need a python dev" # unchanged
    assert state["candidate_pool"] == [] # reset
    assert state["current_round"] == 1 # reset
