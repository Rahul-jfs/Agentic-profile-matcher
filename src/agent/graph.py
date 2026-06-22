from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from src.agent.state import AgentState
from src.agent.nodes import (
    parse_jd_node,
    extract_requirements_node,
    search_resumes_node,
    rank_candidates_node,
    generate_report_node,
    human_feedback_node,
    multi_round_screening_node
)

def determine_next_action(state: AgentState):
    """Determine next action based on human feedback."""
    action = state.get("reasoning", {}).get("feedback_action", "end")
    if action == "rerank":
        return "rank_candidates"
    elif action == "proceed":
        return "multi_round_screening"
    return END

def create_agent_graph():
    """Create and compile the agent graph."""
    # Initialize the graph
    workflow = StateGraph(AgentState)
    
    # Add nodes
    workflow.add_node("parse_jd", parse_jd_node)
    workflow.add_node("extract_requirements", extract_requirements_node)
    workflow.add_node("search_resumes", search_resumes_node)
    workflow.add_node("rank_candidates", rank_candidates_node)
    workflow.add_node("generate_report", generate_report_node)
    workflow.add_node("human_feedback", human_feedback_node)
    workflow.add_node("multi_round_screening", multi_round_screening_node)
    
    # Add regular edges
    workflow.add_edge(START, "parse_jd")
    workflow.add_edge("parse_jd", "extract_requirements")
    workflow.add_edge("extract_requirements", "search_resumes")
    workflow.add_edge("search_resumes", "rank_candidates")
    workflow.add_edge("rank_candidates", "generate_report")
    workflow.add_edge("generate_report", "human_feedback")
    
    # Add conditional routing after human feedback
    workflow.add_conditional_edges(
        "human_feedback",
        determine_next_action,
        {
            "rank_candidates": "rank_candidates",
            "multi_round_screening": "multi_round_screening",
            END: END
        }
    )
    
    # Loop multi-round back to report generation
    workflow.add_edge("multi_round_screening", "generate_report")
    
    # Set up memory for state persistence
    memory = MemorySaver()
    
    # Compile the graph
    # We allow the graph to be interrupted before human_feedback 
    # to allow the user to inject feedback into the state.
    try:
        app = workflow.compile(
            checkpointer=memory,
            interrupt_before=["human_feedback"]
        )
        return app
    except Exception as e:
        print(f"Error compiling graph: {e}")
        raise

# The compiled graph app
agent_app = create_agent_graph()
