from rich.table import Table
from rich.live import Live
from rich.console import Console
import time

console = Console()

def create_table(data, top_stocks):
    """Create a table for all stocks and top performers."""
    table = Table(title="📈 Real-Time Stock Data Analyzer", expand=False)

    table.add_column("Symbol", justify="center", style="cyan", no_wrap=True)
    table.add_column("Price ($)", justify="center", style="green")
    table.add_column("Change (%)", justify="center", style="magenta")

    for s, price, change in data:
        color = "green" if change > 0 else "red"
        table.add_row(s, str(price), f"[{color}]{change}%[/{color}]")

    table.add_section()
    table.add_row("[bold yellow]Top Performers:[/bold yellow]", "", "")

    for s, change in top_stocks:
        table.add_row(s, "", f"[bold green]{change}%[/bold green]")

    return table


def live_display(update_func, interval=2):
    """Smoothly update table without blinking."""
    with Live(console=console, refresh_per_second=2, screen=False) as live:
        try:
            while True:
                table = update_func()
                live.update(table)
                time.sleep(interval)
        except KeyboardInterrupt:
            console.print("\n🛑 Live Stock Analyzer stopped.", style="bold red")
