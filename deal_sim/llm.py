"""Anthropic Claude API wrapper for multi-turn conversations."""

from __future__ import annotations

import os
import sys

try:
    import anthropic
except ImportError:
    anthropic = None  # type: ignore


MODEL = "claude-sonnet-5-5"


def _client() -> "anthropic.Anthropic":
    if anthropic is None:
        sys.exit("[deal-sim] anthropic SDK not installed.")
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        sys.exit("[deal-sim] ANTHROPIC_API_KEY not set.")
    return anthropic.Anthropic(api_key=key)


def turn(system: str, history: list[dict], user_message: str, *, max_tokens: int = 800) -> str:
    """Send a single turn, return the assistant's reply."""
    client = _client()
    messages = history + [{"role": "user", "content": user_message}]
    resp = client.messages.create(
        model=MODEL,
        max_tokens=max_tokens,
        # No up-front thinking, so a short reply can use the whole token limit.
        thinking={"type": "between_tools"},
        system=system,
        messages=messages,
    )
    parts = [b.text for b in resp.content if getattr(b, "type", None) == "text"]
    return "".join(parts).strip()
