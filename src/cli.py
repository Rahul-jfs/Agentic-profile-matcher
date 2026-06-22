import sys
import json
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

from src.agent.graph import agent_app
from src.agent.state import init_agent_state
from src.agent.intent import parse_user_query, IntentType
from src.tools.registry import registry

console = Console()

def print_welcome():
    console.print(Panel.fit("[bold blue]Candidate Matching Agent[/bold blue]\nType 'exit' or 'quit' to leave.\nTry commands like:\n- 'Find candidates with Python and React'\n- 'Compare Jane and John'\n- 'Show me details for candidate X'"))

def display_shortlist(state):
    shortlist = state.get("shortlist", [])
    if not shortlist:
        console.print("[yellow]No candidates found in shortlist.[/yellow]")
        return
        
    table = Table(title="Top Candidates")
    table.add_column("Rank", justify="right", style="cyan")
    table.add_column("ID", style="magenta")
    table.add_column("Score", justify="right", style="green")
    table.add_column("Snippet")
    
    for i, c in enumerate(shortlist, 1):
        table.add_row(str(i), c.id, f"{c.overall_score:.1f}", c.resume_text[:50] + "...")
        
    console.print(table)

def main():
    print_welcome()
    
    # Initialize a global state tracker for the CLI session
    thread_config = {"configurable": {"thread_id": "cli_session_1"}}
    current_state = None
    
    while True:
        try:
            user_input = console.input("\n[bold green]You:[/bold green] ").strip()
        except (KeyboardInterrupt, EOFError):
            break
            
        if user_input.lower() in ['exit', 'quit']:
            console.print("[bold blue]Goodbye![/bold blue]")
            break
            
        if not user_input:
            continue
            
        # Parse intent
        parsing = parse_user_query(user_input)
        intent = parsing.intent
        
        console.print(f"[dim]Detected Intent: {intent.value} (Confidence: {parsing.confidence:.2f})[/dim]")
        
        if intent == IntentType.SEARCH:
            # We initialize a new search by running the graph from scratch
            console.print("[yellow]Searching and ranking candidates...[/yellow]")
            current_state = init_agent_state(user_input)
            
            # Run graph until interrupt at human_feedback
            for event in agent_app.stream(current_state, thread_config, stream_mode="values"):
                current_state = event
                
            display_shortlist(current_state)
            
        elif intent == IntentType.COMPARE:
            if not current_state or "reasoning" not in current_state:
                console.print("[red]Please perform a search first.[/red]")
                continue
            comp = current_state["reasoning"].get("comparison", "No comparison available.")
            console.print(Panel(comp, title="Candidate Comparison"))
            
        elif intent == IntentType.EXPLAIN:
            if not current_state:
                console.print("[red]Please perform a search first.[/red]")
                continue
            console.print("[cyan]Ranking Explanation:[/cyan]")
            for c in current_state.get("shortlist", []):
                console.print(f"- [bold]{c.id}[/bold]: Similarity Score {c.overall_score:.1f}")
                
        elif intent == IntentType.DETAILS:
            if not current_state or "screening_results" not in current_state:
                console.print("[red]Please perform a search first.[/red]")
                continue
                
            names = parsing.entities.candidate_names
            target_ids = []
            if names:
                # Naive matching based on extracted names
                for name in names:
                    for cid, rep in current_state["screening_results"].items():
                        if name.lower() in rep.candidate_id.lower() or name.lower() in current_state["shortlist"][0].resume_text.lower():
                            target_ids.append(cid)
            else:
                # Just show the top candidate
                if current_state["shortlist"]:
                    target_ids.append(current_state["shortlist"][0].id)
                    
            for cid in set(target_ids):
                rep = current_state["screening_results"].get(cid)
                if rep:
                    console.print(f"\n[bold underline]Report for {cid}[/bold underline]")
                    console.print(f"Recommendation: {rep.recommendation}")
                    console.print("Interview Questions:")
                    for q in rep.interview_questions:
                        console.print(f" - {q}")
                        
        elif intent == IntentType.REFINE:
            if not current_state:
                console.print("[red]Please perform a search first.[/red]")
                continue
                
            console.print("[yellow]Refining search criteria...[/yellow]")
            # Provide feedback to the graph and continue
            agent_app.update_state(thread_config, {"feedback": user_input})
            
            for event in agent_app.stream(None, thread_config, stream_mode="values"):
                current_state = event
                
            display_shortlist(current_state)
            
        elif intent == IntentType.EXPORT:
            if not current_state or "screening_results" not in current_state:
                console.print("[red]No reports to export.[/red]")
                continue
            
            reports = current_state["screening_results"]
            for cid, rep in reports.items():
                content = rep.model_dump_json(indent=2)
                registry.execute("save_report", cid, content)
            console.print(f"[green]Successfully exported {len(reports)} reports to data/reports/.[/green]")
            
        else:
            console.print("[yellow]I didn't quite understand that. Try 'search for a python dev' or 'compare the top candidates'.[/yellow]")

if __name__ == "__main__":
    main()
