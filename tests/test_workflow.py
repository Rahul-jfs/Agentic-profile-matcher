import pytest
from src.agent.graph import agent_app
from src.agent.state import init_agent_state

def test_single_round_workflow():
    # Initialize state
    state = init_agent_state("We are looking for a Senior Python Developer with Django experience.")
    
    config = {"configurable": {"thread_id": "test_thread_1"}}
    
    # Run the graph until the human_feedback_node interrupt
    for event in agent_app.stream(state, config, stream_mode="values"):
        current_state = event
        
    # The graph should be interrupted before human_feedback
    assert "candidate_pool" in current_state
    assert "shortlist" in current_state
    assert "screening_results" in current_state
    
    # Check that shortlist was populated
    assert len(current_state["shortlist"]) > 0
    
    # Now provide human feedback to end the process
    agent_app.update_state(config, {"feedback": "done"})
    
    # Continue graph execution
    final_state = None
    for event in agent_app.stream(None, config, stream_mode="values"):
        final_state = event
        
    assert final_state is not None
    assert final_state["reasoning"]["feedback_action"] == "end"

def test_multi_round_routing():
    state = init_agent_state("Python and ML required.")
    config = {"configurable": {"thread_id": "test_thread_2"}}
    
    # Run until interrupt
    for event in agent_app.stream(state, config, stream_mode="values"):
        pass
        
    # Update state to trigger multi-round
    agent_app.update_state(config, {"feedback": "let's go to next round"})
    
    # Resume and run until it interrupts again at human_feedback (after round 2)
    events = []
    for event in agent_app.stream(None, config, stream_mode="values"):
        events.append(event)
        
    final_state = events[-1]
    # It should have incremented the round
    assert final_state["current_round"] == 2
    
    # End it
    agent_app.update_state(config, {"feedback": "end process"})
    for event in agent_app.stream(None, config, stream_mode="values"):
        pass
