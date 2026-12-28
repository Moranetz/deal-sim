"""CLI entrypoint — interactive sales-call practice."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

import click
from rich.console import Console
from rich.markup import escape
from rich.panel import Panel
from rich.text import Text

from . import feedback, llm, personas


console = Console()
TRANSCRIPTS_DIR = Path(__file__).resolve().parent.parent / "transcripts"


@click.group()
@click.version_option()
def cli() -> None:
    """Practise a sales call by typing."""


@cli.command("personas")
def cmd_personas() -> None:
    """List available buyer personas."""
    for pid in personas.list_personas():
        p = personas.load(pid)
        click.echo(f"  {pid:<20}  {p['name']:<15}  {p['role']}  ({p['company_archetype']})")


@cli.command("call")
@click.argument("persona_id")
@click.option("--max-turns", default=15, help="Max AE turns before time-out")
def cmd_call(persona_id: str, max_turns: int) -> None:
    """Start an interactive practice call against the given persona."""
    persona = personas.load(persona_id)
    system = personas.render_system_prompt(persona)
    history: list[dict] = []

    console.print(Panel.fit(
        f"[bold]You're on a call with [cyan]{persona['name']}[/cyan] — {persona['role']} at a {persona['company_archetype']}.[/bold]\n\n"
        f"Type your line and hit Enter. Type [yellow]/end[/yellow] to wrap up, [yellow]/quit[/yellow] to discard.",
        title="deal-sim",
        border_style="blue",
    ))

    transcript_lines: list[str] = [
        f"# deal-sim practice call",
        f"\n**Persona:** {persona['name']} ({persona['role']}, {persona['company_archetype']})",
        f"**Date:** {datetime.now().isoformat()}\n",
        "---\n",
    ]

    for turn_num in range(1, max_turns + 1):
        try:
            ae_line = click.prompt(f"\n[Turn {turn_num}] You", prompt_suffix="\n> ", show_default=False)
        except (click.Abort, KeyboardInterrupt, EOFError):
            console.print("\n[dim]Call discarded.[/dim]")
            return

        if ae_line.strip() == "/quit":
            console.print("[dim]Call discarded.[/dim]")
            return
        if ae_line.strip() == "/end":
            transcript_lines.append("\n**[AE ENDED THE CALL]**")
            break

        transcript_lines.append(f"**AE:** {ae_line}")
        try:
            buyer_reply = llm.turn(system, history, ae_line, max_tokens=600)
        except SystemExit:
            raise
        except Exception as e:
            console.print(f"[red]LLM error:[/red] {escape(str(e))}")
            if not history:
                return
            console.print("Ending the call here. What was said so far is kept.")
            transcript_lines.append("\n**[THE CALL WAS CUT OFF]**")
            break

        transcript_lines.append(f"\n**{persona['name']}:** {buyer_reply}\n")
        console.print(f"\n[cyan]{escape(persona['name'])}:[/cyan] {escape(buyer_reply)}")

        history.append({"role": "user", "content": ae_line})
        history.append({"role": "assistant", "content": buyer_reply})

        if "[CALL ENDED]" in buyer_reply:
            break

    transcript = "\n".join(transcript_lines)
    TRANSCRIPTS_DIR.mkdir(exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    out = TRANSCRIPTS_DIR / f"{stamp}-{persona_id}.md"
    out.write_text(transcript)
    console.print(f"\n[green]Transcript saved:[/green] {out}")
    console.print("\nGenerating post-call review...")
    try:
        review = feedback.review(transcript)
    except Exception as e:
        console.print(f"[red]The review failed:[/red] {escape(str(e))}\nYour transcript is safe at {out}")
        return
    review_path = out.with_suffix(".review.md")
    review_path.write_text(review)
    console.print(f"[green]Review saved:[/green] {review_path}\n")
    console.print(Panel(Text(review), title="Post-Call Review", border_style="magenta"))


if __name__ == "__main__":
    cli()
