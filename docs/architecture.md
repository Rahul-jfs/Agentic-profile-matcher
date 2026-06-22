# System Architecture: Candidate Matching Agent

## Overview

This document describes the architecture of an intelligent candidate matching system built using LangGraph. The system automates resume screening, candidate ranking, and interview question generation through a multi-agent workflow.

---

## 1. System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    User Interface Layer                      │
│          (Conversational Interface with NLP Support)         │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                  Agent Orchestration Layer                   │
│                    (LangGraph-based)                         │
│  ┌─────────────────────────────────────────────────────┐    │
│  │           Candidate Matching Agent State            │    │
│  │  - Conversation History                             │    │
│  │  - Job Requirements Understanding                   │    │
│  │  - Candidate Shortlist & Reasoning                  │    │
│  └─────────────────────────────────────────────────────┘    │
└────────────────────────┬────────────────────────────────────┘
                         │
          ┌──────────────┼──────────────┐
          ▼              ▼              ▼
    ┌─────────┐    ┌──────────┐   ┌──────────┐
    │ Parsing │    │ Ranking  │   │ Report   │
    │ Engine  │    │ Engine   │   │ Generator│
    └────┬────┘    └────┬─────┘   └────┬─────┘
         │              │              │
         └──────────────┼──────────────┘
                        │
         ┌──────────────┼──────────────┐
         ▼              ▼              ▼
    ┌─────────────┐ ┌─────────────┐ ┌──────────────┐
    │ Tool Layer  │ │ Tool Layer  │ │  Tool Layer  │
    │  (File I/O) │ │ (RAG Search)│ │ (Extraction) │
    └─────────────┘ └─────────────┘ └──────────────┘
         │              │              │
         └──────────────┼──────────────┘
                        │
         ┌──────────────┼──────────────┐
         ▼              ▼              ▼
    ┌──────────┐  ┌─────────┐  ┌──────────────┐
    │  Resume  │  │   Job   │  │  Screening   │
    │Database  │  │Description│ │ Questions DB │
    └──────────┘  └─────────┘  └──────────────┘
```

---

## 2. Core Components

### 2.1 Agent State Management

**Purpose**: Maintain context across agent interactions

**State Variables**:

- `conversation_history: List[Dict]` - Chat history with user
- `job_description: str` - Current job description being analyzed
- `requirements: Dict` - Parsed must-have vs nice-to-have skills
- `candidate_pool: List[Candidate]` - All candidates under consideration
- `shortlist: List[Candidate]` - Top candidates selected
- `reasoning: Dict` - Rationale for each decision
- `feedback: str` - User feedback for iterative refinement

### 2.2 Workflow Graph Structure

**Node-based Processing Pipeline**:

```
START
  ↓
[Parse JD] → Extract job title, description, requirements
  ↓
[Extract Requirements] → Separate must-have vs nice-to-have skills
  ↓
[Search Resumes] → RAG-based semantic search against resume database
  ↓
[Rank Candidates] → Multi-criteria ranking with scoring
  ↓
[Generate Report] → Create comprehensive matching report
  ↓
[Human Feedback Loop] → User interaction and iterative refinement
  ↓
[Re-rank (if needed)] → Update rankings based on feedback
  ↓
[Multi-Round Screening] → Progressive elimination process
  ↓
END
```

---

## 3. Tool Layer Architecture

### 3.1 Available Tools

#### A. File System Tools (Milestone 1)

- `read_resume(candidate_id: str) → str` - Retrieve resume content
- `list_resumes() → List[str]` - Get all candidate IDs
- `save_report(report: str, filename: str) → bool` - Save matching report

#### B. RAG Search Tool (Milestone 2 - Using BGE Embeddings)

- `semantic_search(query: str, top_k: int) → List[Candidate]` - Search resumes by skills/experience using BGE embeddings
- `retrieve_context(candidate_id: str) → str` - Get relevant resume sections

#### C. Extraction & Analysis Tools (New)

- `extract_requirements(jd: str) → Dict` - Parse JD into structured requirements
  - Returns: `{"must_have": [...], "nice_to_have": [...]}`
- `compare_candidates(candidate_ids: List[str]) → Dict` - Head-to-head comparison
  - Returns: `{"candidate_1": {...}, "candidate_2": {...}, "comparison": {...}}`
- `generate_interview_questions(candidate_id: str) → List[str]` - Create screening questions
  - Tailored to candidate strengths/gaps

---

## 4. Processing Pipelines

### 4.1 Single-Round Screening Flow

```
Input: Job Description
  │
  ├─→ Extract Requirements (must-have & nice-to-have)
  │
  ├─→ Semantic Search (initial pool from 100 resumes)
  │
  ├─→ Rank Candidates (scoring algorithm)
  │   - Skill match score
  │   - Experience level match
  │   - Timeline fit
  │   - Location compatibility
  │
  ├─→ Generate Detailed Report
  │   - Top 10 candidates with reasoning
  │   - Gap analysis for each
  │   - Improvement suggestions
  │
  └─→ Output: Ranked candidate list with match reports
```

### 4.2 Multi-Round Screening Flow

**Round 1: Initial Screening**

- Filter top 10 candidates from 100 resumes
- Quick assessment based on must-haves
- Output: 10 semifinalists

**Round 2: Deep Analysis**

- Detailed evaluation of 10 semifinalists
- Skill gap analysis
- Experience verification
- Output: 5 finalists with comprehensive reports

**Round 3: Final Recommendation**

- Generate hire/no-hire recommendations
- Interview question sets
- Onboarding fit assessment
- Output: Top candidate with detailed recommendation

---

## 5. Conversational Interface Design

### 5.1 Natural Language Understanding

The system accepts queries like:

```
"Find me candidates with React and 3+ years experience"
"Compare the top 3 matches side by side"
"Why did John rank higher than Jane?"
"Show me candidates who can relocate"
```

### 5.2 Query Processing

```
User Query
  │
  ├─→ Intent Classification
  │   - Search intent
  │   - Comparison intent
  │   - Explanation intent
  │   - Refinement intent
  │
  ├─→ Entity Extraction
  │   - Skills
  │   - Experience level
  │   - Candidate names
  │
  ├─→ Route to Appropriate Agent Tool
  │
  └─→ Generate Natural Language Response
```

### 5.3 Iterative Refinement

```
User: "Find React developers with 3+ years"
  ↓
Agent ranks candidates
  ↓
User: "Too senior, show me 1-2 year developers"
  ↓
Agent updates requirements and re-ranks
  ↓
User: "Why did Jane score higher than John?"
  ↓
Agent explains comparison with detailed reasoning
```

---

## 6. Ranking Algorithm

### 6.1 Scoring Components

Each candidate receives scores across dimensions:

| Dimension         | Weight | Calculation                             |
| ----------------- | ------ | --------------------------------------- |
| Skill Match       | 40%    | Must-have coverage + nice-to-have count |
| Experience        | 30%    | Years of experience vs. required        |
| Recency           | 15%    | How recent the experience is            |
| Context Relevance | 15%    | Domain/industry match                   |

**Overall Score**: `final_score = Σ(dimension_score × weight)`

### 6.2 Ranking Logic

```python
def rank_candidates(candidates, requirements, weights):
    scores = []
    for candidate in candidates:
        skill_score = calculate_skill_match(candidate, requirements)
        exp_score = calculate_experience_match(candidate, requirements)
        recency_score = calculate_recency(candidate)
        relevance_score = calculate_relevance(candidate)

        final_score = (
            skill_score * 0.4 +
            exp_score * 0.3 +
            recency_score * 0.15 +
            relevance_score * 0.15
        )

        scores.append((candidate, final_score))

    return sorted(scores, key=lambda x: x[1], reverse=True)
```

---

## 7. Explainability & Transparency

### 7.1 Match Reports

Each candidate report includes:

- **Summary Score** - Overall fit percentage
- **Skill Alignment** - Strengths and gaps
- **Experience Analysis** - Relevant background details
- **Gap Coverage** - Improvement areas
- **Recommendation** - Hire/Further Review/Pass with reasoning

### 7.2 Comparative Analysis

When comparing candidates:

- Side-by-side skill comparison
- Experience timeline overlap
- Unique strengths identification
- Risk factors per candidate
- Recommendation rationale

### 7.3 Explainability Features

- **Why ranked higher?** - Explain score differences
- **What gaps exist?** - Detail missing skills/experience
- **What would improve ranking?** - Suggest additional qualifications
- **Interview focus areas** - Highlight verification points

---

## 8. Data Structures

### 8.1 Candidate Object

```python
class Candidate:
    id: str
    name: str
    email: str
    resume_text: str
    parsed_skills: List[str]
    years_experience: int
    current_role: str
    education: List[str]
    location: str
    availability: str

    # Agent-generated
    overall_score: float
    skill_scores: Dict[str, float]
    ranking_position: int
    matched_requirements: List[str]
    gap_analysis: Dict
    reasoning: str
```

### 8.2 Job Requirements Object

```python
class JobRequirements:
    title: str
    description: str
    must_have_skills: List[str]
    nice_to_have_skills: List[str]
    required_experience_years: int
    preferred_education: List[str]
    location: str
    salary_range: Dict
    remote_friendly: bool
```

### 8.3 Report Object

```python
class MatchReport:
    candidate_id: str
    job_id: str
    overall_match_score: float
    skill_analysis: Dict
    experience_analysis: Dict
    recommendation: str  # "Hire", "Further Review", "Pass"
    reasoning: str
    interview_questions: List[str]
    improvement_suggestions: List[str]
    generated_timestamp: datetime
```

---

## 9. Integration Points

### 9.1 External Systems

- **Resume Database**: Central repository of candidate resumes
- **Job Description Source**: Input from HR systems
- **Vector Database (FAISS)**: For RAG-based semantic search and resume embeddings
- **LLM (Groq)**: For natural language processing, requirement extraction, and question generation
- **Scheduling System**: Calendar integration for interviews

### 9.2 Data Flow

```
HR System → Job Description → Agent
Candidate DB → Vector Index → Agent's Search Tool
Agent → Match Report → HR System
Agent → Interview Questions → Interview Scheduling System
```

---

## 10. Error Handling & Edge Cases

### 10.1 Handling Ambiguity

- **Unclear requirements**: Request clarification from user
- **No matching candidates**: Suggest requirement relaxation
- **Tied scores**: Use secondary criteria (recency, education)

### 10.2 Quality Assurance

- Validate extracted requirements against original JD
- Verify skill matches with context snippets
- Human review for final recommendations
- Audit trail of decisions made

---

## 11. Performance Considerations

### 11.1 Optimization Strategies

- **Semantic Search Caching**: Store embeddings for resumes
- **Progressive Ranking**: Quick pass first, then detailed analysis
- **Batch Processing**: Handle multiple candidates efficiently
- **Incremental Updates**: Re-rank only affected candidates on feedback

### 11.2 Scalability

- **Initial Pool Size**: 100 resumes (manageable with semantic search)
- **Screening Rounds**: Progressive elimination reduces analysis load
- **Tool Parallelization**: Run independent extractions in parallel

---

## 12. Future Enhancements

- **Skill Gap Training**: Recommend courses for borderline candidates
- **Salary Negotiation**: Predict acceptable ranges per candidate
- **Team Fit Analysis**: Consider existing team composition
- **Diversity Metrics**: Ensure fair and diverse candidate selection
- **Predictive Analytics**: Success prediction based on historical hires
