# Candidate Matching Agent System

An intelligent, multi-round candidate screening agent powered by LangGraph, FAISS, and Groq LLM.

## Architecture Overview

This project uses an agentic workflow to evaluate candidate resumes against job descriptions. 
The system parses requirements, semantically retrieves candidates using vector embeddings (BAAI/bge-base-en-v1.5 via FAISS), 
and utilizes the `Groq` LLM to compare candidates, generate insights, and surface interview questions.

- **`src/agent/graph.py`**: StateGraph defining the agent flow and conditional routing.
- **`src/agent/nodes.py`**: Execution nodes (Search, Rank, Generate Report, Human Feedback).
- **`src/agent/intent.py`**: Natural language understanding using LLM structured outputs to categorize intents.
- **`src/tools/`**: Tool registry and handlers for File System, RAG Search, and LLM Extraction.
- **`src/cli.py`**: Interactive terminal application to interact with the agent.

## Setup & Installation

### Prerequisites
- Python 3.10+
- A valid Groq API Key (`GROQ_API_KEY`)

### Installation

1. Clone the repository and install requirements:
```bash
pip install -r requirements.txt
```

2. Generate the mock data and build the FAISS vector database:
```bash
python scripts/generate_mock_data.py
python scripts/index_resumes.py
```

3. Update your `.env` file with your `GROQ_API_KEY` and ensure `GROQ_MODEL_NAME=llama-3.3-70b-versatile` is set.

## Running the Agent

You can start the interactive Conversational CLI interface by running:
```bash
python src/cli.py
```

### CLI Commands
The CLI understands natural language. You can trigger different actions by typing:
- **Search**: "Find candidates with Python and React"
- **Compare**: "Compare John and Jane"
- **Details**: "Tell me more about John Doe"
- **Refine**: "Only show remote candidates"
- **Export**: "Export the reports"

## Deployment (Docker)

To deploy the agent locally inside a container:

```bash
docker build -t candidate-agent .
docker run -it -e GROQ_API_KEY=your_api_key_here candidate-agent
```
