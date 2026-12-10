from gemini_rest import get_ai_response
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

console = Console()

# Main heading
console.print(
    Panel(
        "[bold cyan]PYTHON AI CHATBOT[/bold cyan]",
        border_style="cyan",
        expand=True
    )
)

# Get user name
name = console.input("\n[bold yellow]Enter your name: [/bold yellow]")

console.print(
    f"\n[bold green]Welcome {name}![/bold green]"
)

console.print(
    "[bold white]Ask me anything. Type 'exit' to quit.[/bold white]\n"
)

# Continuous conversation
while True:

    question = console.input(
        f"[bold green]{name}:[/bold green] "
    )

    if question.lower().strip() == "exit":
        break

    if not question.strip():
        console.print("[bold red]Please enter a question.[/bold red]")
        continue

    console.print("\n[bold cyan]AI:[/bold cyan]")

    answer = get_ai_response(question)

    console.print(
        Panel(
            answer,
            title="[bold cyan]AI RESPONSE[/bold cyan]",
            border_style="cyan",
            padding=(1, 2)
        )
    )

console.print(
    Panel(
        "[bold green]Thank you for using the chatbot![/bold green]",
        border_style="green"
    )
)