import os
import sys
from prompt_toolkit import PromptSession
from prompt_toolkit.styles import Style
from rich.console import Console
from rich.markdown import Markdown
from agent import Agent
from llm_client import LLMClient
from tools.system import SYSTEM_TOOLS

console = Console()

# Define some basic styles for the prompt
style = Style.from_dict({
    'prompt': 'ansicyan bold',
})

def main():
    console.print("[bold green]Welcome to your Custom AI Agent![/bold green]")
    
    try:
        client = LLMClient()
        agent = Agent(llm_client=client, tools=SYSTEM_TOOLS)
        
        provider_info = client.get_provider_info()
        console.print(f"[bold cyan]{provider_info}[/bold cyan]")
        if client.provider == "ollama":
            console.print("Running locally. Type 'exit' or 'quit' to end.\n")
        else:
            console.print("Running via Cloud API. Type 'exit' or 'quit' to end.\n")
            
    except Exception as e:
        console.print(f"[bold red]Failed to initialize agent:[/bold red] {e}")
        return

    session = PromptSession()

    while True:
        try:
            user_input = session.prompt("You > ", style=style)
            user_input = user_input.strip()

            if not user_input:
                continue

            if user_input.lower() in ['exit', 'quit']:
                console.print("Goodbye!")
                break

            with console.status("[bold yellow]Thinking...", spinner="dots"):
                response = agent.chat_loop(user_input)
            
            # Print the final text response rendered as Markdown
            console.print("\n[bold magenta]Agent:[/bold magenta]")
            console.print(Markdown(response))
            console.print()

        except KeyboardInterrupt:
            # User pressed Ctrl+C
            continue
        except EOFError:
            # User pressed Ctrl+D
            break
        except Exception as e:
            console.print(f"[bold red]An error occurred:[/bold red] {e}")

if __name__ == "__main__":
    main()
