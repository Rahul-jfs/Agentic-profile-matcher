import pytest
from src.agent.intent import parse_user_query, IntentType, _mock_parse

def test_mock_intent_parsing():
    assert _mock_parse("Find candidates with Python").intent == IntentType.SEARCH
    assert _mock_parse("Compare candidate A and B").intent == IntentType.COMPARE
    assert _mock_parse("Why did Jane rank higher?").intent == IntentType.EXPLAIN
    assert _mock_parse("Show me only remote candidates").intent == IntentType.REFINE
    assert _mock_parse("Tell me more about John").intent == IntentType.DETAILS
    assert _mock_parse("Export the reports").intent == IntentType.EXPORT
    
def test_real_intent_parsing():
    # If API key is available, test the real LLM parsing
    res = parse_user_query("Find me a senior Python developer")
    assert res.intent == IntentType.SEARCH
    assert "Python" in res.entities.skills or "python" in [s.lower() for s in res.entities.skills]
    
    res = parse_user_query("Compare cand_001 and cand_002")
    assert res.intent == IntentType.COMPARE
    
    res = parse_user_query("Why is John top ranked?")
    assert res.intent == IntentType.EXPLAIN
