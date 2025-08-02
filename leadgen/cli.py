"""Simple CLI for reviewing leads (placeholder)."""

import click
from rich.table import Table
from rich.console import Console
from leadgen import db

console = Console()


@click.group()
def cli():
    """LeadGen Bot command-line interface."""


@cli.command()
def initdb():
    """Initialize the database."""
    db.init_db()
    console.print("[green]Database initialized.")


@cli.command()
def list_leads():
    """List stored leads."""
    conn = db.connect()
    rows = conn.execute("SELECT * FROM leads ORDER BY created_at DESC LIMIT 20").fetchall()
    table = Table(title="Leads (latest 20)")
    for col in rows[0].keys() if rows else []:
        table.add_column(col)
    for row in rows:
        table.add_row(*[str(row[col]) for col in row.keys()])
    console.print(table)


if __name__ == "__main__":
    cli()
