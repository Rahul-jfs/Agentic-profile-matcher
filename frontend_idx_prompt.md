# Frontend Generation Prompt for Google IDX

Copy and paste the following prompt into Google Project IDX (or any other generative AI coding tool like v0.dev, Cursor, or Claude) to bootstrap a complete, modern frontend for your Candidate Matching Agent.

***

**System Role & Goal**
You are an expert frontend developer and UI/UX designer. I want you to build a modern, highly interactive, and visually stunning frontend web application for an AI-powered Candidate Matching System. 

**Application Context**
The backend is a Python-based LangGraph agent providing a FastAPI interface. The agent screens candidates, ranks them using semantic search (FAISS + BGE embeddings), and uses an LLM (Groq) to compare candidates, extract insights, and generate interview questions. 

**Tech Stack Requirements**
- **Framework**: React (Next.js or Vite)
- **Styling**: Tailwind CSS with a highly premium, modern aesthetic (vibrant colors, sleek dark mode, glassmorphism, modern typography like Inter or Outfit)
- **Icons**: Lucide React
- **Animations**: Framer Motion (for subtle micro-animations and smooth page transitions)
- **State Management**: React Hooks (Context API or Zustand if needed)

**Design Aesthetics**
- Prioritize visual excellence. The UI must feel enterprise-grade but exceptionally sleek and dynamic.
- Use a refined color palette (e.g., slate/zinc backgrounds with indigo/violet or emerald primary accents).
- Implement responsive, fluid layouts with hover effects on interactive elements.

**Key Pages & Components Needed**

1. **Main Layout & Navigation**
   - A sidebar or top navigation bar linking to: Dashboard, Candidates, Jobs, and Agent Chat.
   - A global "New Search" quick action.

2. **Dashboard / Home View**
   - High-level metrics: Total candidates analyzed, active job searches, top matches found today.
   - A quick-start search bar that acts as an entry point to the AI Agent (e.g., "Find me senior Python developers willing to relocate").

3. **Conversational Agent Interface (The Core)**
   - A chat-like UI where the user interacts with the LangGraph agent. 
   - The user inputs natural language queries (e.g., "Compare John and Jane", "Only show remote candidates").
   - The UI should render rich responses inside the chat: displaying inline candidate cards, tables, or comparison matrices instead of just text.

4. **Candidate Roster / Results View**
   - A grid or list of candidate cards returned from the search.
   - Each card should show: Name, Match Score (e.g., 92%), Top Skills, Current Role, and a brief AI-generated summary.
   - Include filtering/sorting controls (Score, Experience, Location).

5. **Candidate Detail View (Slide-out Panel or Dedicated Page)**
   - **Profile Overview**: Basic info and a "Match Report" summary.
   - **Skill Breakdown**: Visual representation of "Must-Have" vs "Nice-to-Have" skills and how the candidate stacks up.
   - **Gap Analysis**: AI-identified missing skills or concerns.
   - **Interview Prep**: A section displaying AI-generated tailored interview questions for this specific candidate.

6. **Candidate Comparison View**
   - A side-by-side layout comparing 2 to 4 candidates.
   - Head-to-head skill matrix, differential scores, and a unique strengths/weaknesses breakdown.

**Mock API Integration (for layout purposes)**
Please structure the services/API layer to easily connect to these eventual backend endpoints:
- `POST /query` - Submit a natural language command to the agent
- `GET /candidates` - Retrieve candidate list
- `GET /candidates/{id}` - Retrieve full candidate details and match report
- `POST /compare` - Submit candidate IDs for comparison
- `POST /feedback` - Send user feedback (thumbs up/down or text) back to the agent

Please generate the complete scaffold, components, and basic mocked state to make the application fully interactive and visually complete.
