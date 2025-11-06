"""Command-line interface for API Scout."""

import typer
import uvicorn
from api_scout.core.server import app

cli = typer.Typer()

@cli.command()
def start(
    host: str = typer.Option("127.0.0.1", help="Host to bind the server to"),
    port: int = typer.Option(8000, help="Port to bind the server to"),
):
    """Start the API Scout server."""
    uvicorn.run(app, host=host, port=port)

def main():
    """Main entry point for the CLI."""
    cli()