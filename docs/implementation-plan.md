# Implementation Plan: Candidate Matching Agent System

## Executive Summary

This document outlines a phased implementation plan for building an intelligent candidate matching system using LangGraph. The system will be developed in 5 phases over approximately 12-16 weeks, with each phase building upon the previous one.

---

## Phase Overview

| Phase | Name                        | Duration  | Focus Area                          | Deliverable                                    |
| ----- | --------------------------- | --------- | ----------------------------------- | ---------------------------------------------- |
| 1     | Foundation & Infrastructure | 2-3 weeks | Setup & Core Data Structures        | LangGraph Agent skeleton with state management |
| 2     | Tool Development            | 2-3 weeks | Build all agent tools               | Functional tools layer                         |
| 3     | Agent Workflow              | 2-3 weeks | Implement graph logic               | Complete agent workflow                        |
| 4     | Conversational Interface    | 2-3 weeks | Natural language support            | Interactive CLI/API                            |
| 5     | Advanced Features & Polish  | 2-3 weeks | Multi-round screening, optimization | Production-ready system                        |

---

## Phase 1: Foundation & Infrastructure (Weeks 1-3)

### Objectives

- Set up project structure and dependencies
- Design and implement core data structures
- Create LangGraph agent skeleton
- Implement agent state management

### Tasks

#### 1.1 Project Setup

- [ ] Initialize Python project with version control
- [ ] Set up virtual environment with required dependencies:
  - `langgraph`
  - `langchain`
  - `python-dotenv`
  - `pytest` (testing)
  - `pydantic` (data validation)
  - `faiss-cpu` (vector database)
  - `groq` (LLM API client)
  - `sentence-transformers` (for BGE embedding models)
  - `torch` (dependency for sentence-transformers)
- [ ] Create project directory structure:
  ```
  project/
  ├── src/
  │   ├── agent/
  │   │   ├── __init__.py
  │   │   ├── state.py
  │   │   ├── graph.py
  │   │   └── nodes.py
  │   ├── tools/
  │   │   ├── __init__.py
  │   │   ├── file_system.py
  │   │   ├── rag_search.py
  │   │   └── extraction.py
  │   ├── models/
  │   │   ├── __init__.py
  │   │   ├── candidate.py
  │   │   ├── job_requirements.py
  │   │   └── report.py
  │   └── utils/
  │       ├── __init__.py
  │       └── helpers.py
  ├── tests/
  ├── data/
  │   ├── resumes/
  │   └── job_descriptions/
  ├── config.py
  ├── requirements.txt
  └── README.md
  ```
- [ ] Configure environment variables (.env template)

#### 1.2 Data Model Implementation

- [ ] Implement `Candidate` class with attributes:
  - Basic info: id, name, email, resume_text
  - Parsed data: parsed_skills, years_experience, current_role, education, location, availability
  - Agent-generated: overall_score, skill_scores, ranking_position, matched_requirements, gap_analysis, reasoning
- [ ] Implement `JobRequirements` class:
  - title, description, must_have_skills, nice_to_have_skills
  - required_experience_years, preferred_education, location
  - salary_range, remote_friendly
- [ ] Implement `MatchReport` class:
  - candidate_id, job_id, overall_match_score
  - skill_analysis, experience_analysis, recommendation
  - reasoning, interview_questions, improvement_suggestions
  - generated_timestamp
- [ ] Add validation using Pydantic

#### 1.3 Agent State Design

- [ ] Create `AgentState` class with:
  - conversation_history: List[Dict]
  - job_description: str
  - requirements: Dict
  - candidate_pool: List[Candidate]
  - shortlist: List[Candidate]
  - reasoning: Dict
  - feedback: str
  - current_round: int
  - screening_results: Dict
- [ ] Implement state initialization and reset logic

#### 1.4 LangGraph Agent Skeleton

- [ ] Create basic graph structure with START and END nodes
- [ ] Define placeholder node functions (to be implemented in Phase 3)
- [ ] Set up state persistence mechanism
- [ ] Implement basic error handling

#### 1.5 Testing

- [ ] Unit tests for data models (validation, serialization)
- [ ] Tests for state initialization
- [ ] Tests for state updates

### Deliverables

- ✅ Project structure initialized
- ✅ requirements.txt with all dependencies
- ✅ Data models (Candidate, JobRequirements, MatchReport, AgentState)
- ✅ LangGraph agent skeleton
- ✅ Unit test suite (initial)
- ✅ Configuration template

### Success Criteria

- All data models pass validation tests
- Agent state can be initialized and updated
- Graph skeleton loads without errors

---

## Phase 2: Tool Development (Weeks 4-6)

### Objectives

- Implement all three tool categories
- Create tool interfaces for easy integration
- Set up mock data for testing
- Test each tool independently

### Tasks

#### 2.1 File System Tools

- [ ] Implement `read_resume(candidate_id: str) → str`
  - Reads resume from filesystem
  - Handles file not found errors
  - Caches results for performance
- [ ] Implement `list_resumes() → List[str]`
  - Returns all candidate IDs from directory
  - Filters by file extension (.txt, .pdf, .docx)
- [ ] Implement `save_report(report: str, filename: str) → bool`
  - Saves reports to designated directory
  - Manages directory structure
  - Returns success/failure status

#### 2.2 RAG Search Tools (FAISS Vector Database Integration with BGE Embeddings)

- [ ] Set up FAISS vector database
- [ ] Implement resume embedding pipeline using BGE model:
  - Parse resume text
  - Generate embeddings using BGE model (e.g., `bge-base-en-v1.5` or `bge-small-en-v1.5`)
  - Store in FAISS vector database
- [ ] Implement `semantic_search(query: str, top_k: int) → List[Candidate]`
  - Convert query to BGE embedding
  - Search vector database
  - Return top-k candidates with scores
- [ ] Implement `retrieve_context(candidate_id: str) → str`
  - Get relevant resume sections
  - Highlight matched keywords
- [ ] Create indexing script for batch resume processing with BGE

#### 2.3 Extraction & Analysis Tools

- [ ] Implement `extract_requirements(jd: str) → Dict`
  - Use Groq LLM to parse job description
  - Extract must-have skills, nice-to-have skills, experience level
  - Return structured output
  - Include confidence scores
- [ ] Implement `compare_candidates(candidate_ids: List[str]) → Dict`
  - Fetch candidate data
  - Perform side-by-side comparison
  - Calculate differential scores
  - Generate comparison narrative
- [ ] Implement `generate_interview_questions(candidate_id: str) → List[str]`
  - Fetch candidate resume and requirements
  - Use Groq LLM to generate tailored questions
  - Focus on gap areas and strength verification
  - Return 5-10 questions per candidate

#### 2.4 Tool Abstraction Layer

- [ ] Create `ToolRegistry` class
- [ ] Implement tool calling mechanism
- [ ] Add error handling and retries
- [ ] Add logging for all tool calls

#### 2.5 Mock Data & Testing Database

- [ ] Create 20-30 sample resumes (synthetic data)
- [ ] Create 5 sample job descriptions
- [ ] Generate expected outputs for testing
- [ ] Load into test environment

#### 2.6 Tool Testing

- [ ] Unit tests for each tool function
- [ ] Integration tests with mock data
- [ ] Performance benchmarks (query latency)
- [ ] Error handling tests (missing files, malformed data)

### Deliverables

- ✅ All three tool categories implemented
- ✅ Tool registry and abstraction layer
- ✅ Vector database configured with sample embeddings
- ✅ Mock data (resumes, job descriptions)
- ✅ Comprehensive tool tests

### Success Criteria

- All tools execute without errors
- Semantic search returns relevant results
- Extracted requirements match expected format
- Tool latency < 2 seconds per call

---

## Phase 3: Agent Workflow Implementation (Weeks 7-9)

### Objectives

- Implement all graph nodes
- Connect nodes in proper sequence
- Implement human feedback loop
- Test complete workflow end-to-end

### Tasks

#### 3.1 Node Implementation

- [ ] Implement `parse_jd_node(state: AgentState) → AgentState`
  - Extract job metadata
  - Validate job description format
  - Store in state
- [ ] Implement `extract_requirements_node(state: AgentState) → AgentState`
  - Call extract_requirements tool
  - Parse and validate output
  - Store in state.requirements
- [ ] Implement `search_resumes_node(state: AgentState) → AgentState`
  - Generate search queries from requirements
  - Call semantic_search tool
  - Filter for must-have skills
  - Store top candidates in state.candidate_pool
- [ ] Implement `rank_candidates_node(state: AgentState) → AgentState`
  - Score all candidates in pool
  - Apply ranking algorithm (from architecture)
  - Sort by overall_score
  - Identify top 10 for initial screening
- [ ] Implement `generate_report_node(state: AgentState) → AgentState`
  - Create MatchReport for each shortlisted candidate
  - Generate summaries and recommendations
  - Create interview questions
  - Store reports in state

- [ ] Implement `human_feedback_node(state: AgentState) → AgentState`
  - Present results to user
  - Capture feedback/refinement requests
  - Update state.feedback
  - Determine next action (end, re-rank, or proceed)

#### 3.2 Conditional Routing

- [ ] Implement routing logic:
  - After `generate_report_node` → `human_feedback_node`
  - After `human_feedback_node`:
    - If feedback indicates re-ranking needed → `rank_candidates_node`
    - If proceeding to next round → `multi_round_screening_node`
    - If no more action → END
- [ ] Add state validation between nodes

#### 3.3 Single-Round Screening Workflow

- [ ] Implement complete flow: Parse JD → Extract Requirements → Search → Rank → Report → Feedback
- [ ] Test with sample job description
- [ ] Verify output quality

#### 3.4 Multi-Round Screening (Initial Implementation)

- [ ] Implement `multi_round_screening_node(state: AgentState) → AgentState`
  - Round 1: Filter top 10 from candidate_pool
  - Round 2: Deep analysis of top 10
  - Round 3: Generate hire/no-hire recommendations
  - Track progress through state.current_round
- [ ] Implement round-specific analysis logic

#### 3.5 Edge Cases & Error Handling

- [ ] Handle no candidates found scenario
- [ ] Handle tied rankings
- [ ] Handle malformed input
- [ ] Implement retry logic for tool failures
- [ ] Add detailed logging

#### 3.6 End-to-End Testing

- [ ] Test with 3 different job descriptions
- [ ] Test with 2-3 user feedback scenarios
- [ ] Test multi-round screening with full flow
- [ ] Performance testing (agent execution time)
- [ ] Output quality review

### Deliverables

- ✅ All graph nodes implemented
- ✅ Complete workflow graph
- ✅ State management working end-to-end
- ✅ Integration tests passing
- ✅ Sample workflow outputs

### Success Criteria

- Complete workflow executes without errors
- Output matches expected format
- Reasoning is clear and explainable
- Agent handles feedback and re-ranking
- Multi-round screening works correctly

---

## Phase 4: Conversational Interface (Weeks 10-12)

### Objectives

- Build natural language understanding
- Implement conversational interface
- Add iterative refinement capability
- Create user-friendly interaction patterns

### Tasks

#### 4.1 Intent Classification

- [ ] Design intent taxonomy:
  - Search intent: "Find candidates with X skills"
  - Comparison intent: "Compare candidates A and B"
  - Explanation intent: "Why did X rank higher?"
  - Refinement intent: "Show me only remote candidates"
  - Details intent: "Tell me more about candidate X"
- [ ] Implement intent classifier using:
  - Rule-based patterns (for simple cases)
  - LLM-based classification (for complex queries)
  - Confidence scoring

#### 4.2 Entity Extraction

- [ ] Extract from user queries:
  - Skills (e.g., "React", "Python")
  - Experience level (e.g., "3+ years", "junior")
  - Candidate names
  - Qualifiers (e.g., "remote", "relocate")
- [ ] Implement using regex patterns + NER model

#### 4.3 Query Processing Pipeline

- [ ] Build pipeline:
  - User query input
  - Intent classification
  - Entity extraction
  - Route to appropriate tool/node
  - Generate response

#### 4.4 Response Generation

- [ ] Implement response templates for:
  - Search results: "Found X candidates matching your criteria..."
  - Comparisons: "Candidate A has X, Candidate B has Y..."
  - Explanations: "X ranked higher because..."
  - Suggestions: "You might want to consider..."

#### 4.5 CLI Interface

- [ ] Build interactive command-line interface:
  - Welcome message with instructions
  - Multi-turn conversation support
  - Input validation and error messages
  - Output formatting (tables, lists, summaries)
  - Exit handling
- [ ] Commands:
  - `search` - Find candidates
  - `compare` - Compare candidates
  - `explain` - Explain ranking
  - `refine` - Adjust criteria
  - `details` - View candidate details
  - `export` - Export reports
  - `exit` - Quit

#### 4.6 API Interface (Optional)

- [ ] Create REST API using FastAPI:
  - POST /query - Submit natural language query
  - GET /candidates - List candidates
  - GET /candidates/{id} - Get candidate details
  - POST /compare - Compare candidates
  - GET /reports - List generated reports
  - POST /feedback - Submit user feedback

#### 4.7 Testing

- [ ] Test conversation flows:
  - Single-turn search
  - Multi-turn conversation with refinement
  - Error recovery
  - Edge cases (empty results, ambiguous queries)
- [ ] User acceptance testing with sample users

### Deliverables

- ✅ Intent classifier working
- ✅ Entity extraction working
- ✅ Query processing pipeline
- ✅ CLI interface functional
- ✅ API endpoints (if implemented)
- ✅ Response templates and generation

### Success Criteria

- 90%+ intent classification accuracy
- Natural conversation flows
- Clear and helpful responses
- No crashes on unexpected input
- User can complete full screening task via CLI

---

## Phase 5: Advanced Features & Polish (Weeks 13-16)

### Objectives

- Implement advanced screening features
- Optimize performance
- Add monitoring and logging
- Prepare for production deployment

### Tasks

#### 5.1 Advanced Ranking Algorithm

- [ ] Refine scoring components:
  - Implement skill importance weighting
  - Add recency decay for experience
  - Factor in education level
  - Consider location/relocation preference
- [ ] Implement secondary ranking criteria:
  - Career progression trajectory
  - Skill diversity
  - Industry experience

#### 5.2 Explainability Enhancement

- [ ] Detailed match reports showing:
  - Skill-by-skill breakdown
  - Experience timeline visualization
  - Gap analysis with specific recommendations
  - Improvement suggestions (e.g., "needs 1 more year of React")
- [ ] Comparison insights:
  - Head-to-head skill matrix
  - Experience timeline comparison
  - Unique strengths per candidate
  - Risk factors

#### 5.3 Performance Optimization

- [ ] Implement caching:
  - Cache resume embeddings from BGE model
  - Cache FAISS similarity scores
  - Cache generated reports
- [ ] Optimize agent execution:
  - Parallel tool execution where possible
  - Lazy evaluation of non-critical candidates
  - Progressive ranking (quick pass first)
- [ ] FAISS optimization:
  - Index FAISS vector database
  - Optimize semantic search queries with BGE
  - Tune similarity threshold

#### 5.4 Monitoring & Logging

- [ ] Implement logging:
  - Agent execution logs
  - Tool call logs (inputs, outputs, latency)
  - Error logs with stack traces
  - User interaction logs (anonymized)
- [ ] Add metrics collection:
  - Query processing time
  - Tool execution time
  - User satisfaction scores
  - Error rates
- [ ] Create monitoring dashboard (optional)

#### 5.5 Quality Assurance

- [ ] Create comprehensive test suite:
  - Unit tests (tools, nodes, state)
  - Integration tests (complete workflows)
  - End-to-end tests (CLI/API)
  - Performance tests (latency, throughput)
- [ ] Load testing:
  - Simulate concurrent users
  - Test with large resume databases (1000+ resumes)
- [ ] Edge case testing:
  - Empty candidate pools
  - Malformed data
  - API timeouts
  - Network failures

#### 5.6 Documentation

- [ ] Create user guide:
  - Installation instructions
  - CLI usage examples
  - API documentation
  - Configuration guide
- [ ] Create developer guide:
  - Architecture overview
  - How to add new tools
  - How to customize ranking algorithm
  - Testing procedures
- [ ] Create deployment guide:
  - System requirements
  - Environment setup
  - Database configuration
  - Security considerations

#### 5.7 Deployment Preparation

- [ ] Create Dockerfile for containerization
- [ ] Set up CI/CD pipeline:
  - Automated testing on commits
  - Automated builds
  - Staging environment
  - Production deployment
- [ ] Security review:
  - API authentication
  - Data privacy (PII handling)
  - Input validation
  - SQL injection prevention (if using SQL)

#### 5.8 Additional Features (If Time Permits)

- [ ] Candidate feedback mechanism
- [ ] Training recommendations for borderline candidates
- [ ] Salary prediction based on skills/experience
- [ ] Team fit analysis
- [ ] Diversity metrics tracking

### Deliverables

- ✅ Advanced ranking algorithm
- ✅ Comprehensive documentation
- ✅ Complete test suite
- ✅ Production-ready code
- ✅ Docker setup
- ✅ Monitoring/logging system

### Success Criteria

- Test coverage > 80%
- All user workflows documented
- Performance meets requirements (< 5s per query)
- Zero critical bugs
- System passes security review
- Deployable to production

---

## Cross-Phase Tasks

### Continuous Integration

- [ ] Set up GitHub/GitLab repository
- [ ] Configure automated testing on commits
- [ ] Use pre-commit hooks for code quality
- [ ] Maintain changelog

### Code Quality

- [ ] Follow PEP 8 standards
- [ ] Use type hints throughout
- [ ] Run linters (pylint, black)
- [ ] Code review process
- [ ] Documentation of public APIs

### Team Collaboration

- [ ] Daily standups
- [ ] Weekly progress reviews
- [ ] Sprint planning sessions
- [ ] Document decisions and rationale

---

## Risk Mitigation

| Risk                             | Impact | Mitigation                           |
| -------------------------------- | ------ | ------------------------------------ |
| Vector DB integration complexity | High   | Early POC, vendor support            |
| LLM API costs/limitations        | Medium | Rate limiting, caching, fallbacks    |
| Resume parsing accuracy          | Medium | Test with diverse resume formats     |
| User expectations mismatch       | Medium | Regular user testing, feedback loops |
| Performance degradation at scale | Medium | Early load testing, optimization     |

---

## Dependencies & Prerequisites

### External Services

- [ ] Groq LLM API (for extraction and question generation)
- [ ] BGE Embedding Model (for semantic search - `bge-base-en-v1.5` or similar)
- [ ] FAISS vector database (for semantic search)
- [ ] (Optional) Resume parsing service

### Skills Required

- Python development
- LLM/AI understanding
- Database design
- API development
- Testing practices

---

## Success Metrics

### Functional Metrics

- ✅ All requirements from problem statement implemented
- ✅ Agent completes full screening workflow
- ✅ User satisfaction score > 4/5
- ✅ Test coverage > 80%

### Performance Metrics

- ✅ Query processing < 5 seconds
- ✅ Tool execution < 2 seconds each
- ✅ System handles 100+ resumes efficiently
- ✅ Zero data loss

### Quality Metrics

- ✅ Zero critical bugs in production
- ✅ Code review approval > 90%
- ✅ Documentation completeness > 95%
- ✅ User error rate < 5%

---

## Timeline Summary

```
Week 1-3:   Phase 1 - Foundation & Infrastructure
Week 4-6:   Phase 2 - Tool Development
Week 7-9:   Phase 3 - Agent Workflow
Week 10-12: Phase 4 - Conversational Interface
Week 13-16: Phase 5 - Advanced Features & Polish
Week 17+:   Maintenance, monitoring, enhancements
```

**Total Estimated Duration**: 12-16 weeks with full team

---

## Approval & Sign-off

- **Project Manager**: **\*\***\_\_\_**\*\*** Date: **\_\_\_**
- **Technical Lead**: **\*\***\_\_\_**\*\*** Date: **\_\_\_**
- **Stakeholder**: **\*\***\_\_\_**\*\*** Date: **\_\_\_**

---

## Appendix: Detailed Feature Checklist

### Phase 1 Checklist

- [ ] Python environment set up
- [ ] Project structure created
- [ ] All data models defined
- [ ] Agent state design finalized
- [ ] LangGraph skeleton created
- [ ] Unit tests for models passing

### Phase 2 Checklist

- [ ] File system tools operational
- [ ] Vector database configured
- [ ] RAG search working
- [ ] Extraction tools working
- [ ] Tool registry functional
- [ ] Mock data created
- [ ] All tool tests passing

### Phase 3 Checklist

- [ ] All graph nodes implemented
- [ ] Workflow graph complete
- [ ] Single-round screening working
- [ ] Multi-round screening working
- [ ] Human feedback loop functional
- [ ] Error handling implemented
- [ ] Integration tests passing

### Phase 4 Checklist

- [ ] Intent classification working
- [ ] Entity extraction working
- [ ] CLI interface functional
- [ ] Query processing pipeline complete
- [ ] Response generation working
- [ ] API endpoints functional (if implemented)
- [ ] User testing completed

### Phase 5 Checklist

- [ ] Advanced ranking implemented
- [ ] Explainability features complete
- [ ] Performance optimized
- [ ] Monitoring/logging implemented
- [ ] Documentation complete
- [ ] All tests passing
- [ ] Deployment ready
