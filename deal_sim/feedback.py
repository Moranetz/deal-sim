"""Post-call feedback: name the techniques used and suggest rewrites."""

from __future__ import annotations

import json
from pathlib import Path

from . import llm, quotes


_DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def _technique_names() -> str:
    with (_DATA_DIR / "techniques.json").open() as f:
        raw = json.load(f)
    lines = ["## Technique names to use in the log:"]
    for key in ("techniques", "techniques_without_posteriors", "fragile_techniques",
                "found_in_second_search", "empirical_deserts"):
        for t in raw.get(key, []):
            line = f"- {t['name']} (id={t['id']})"
            if t.get("definition"):
                line += f": {t['definition']}"
            lines.append(line)
    return "\n".join(lines)


SYSTEM = """You are reviewing a sales-call transcript for someone who is practicing.

Your job: give honest, specific, useful feedback. Not generic encouragement.

# Output format — strict markdown

# Post-Call Review

## What happened

<2-3 sentences: did the call end in WON / LOST / TIME-OUT, and why>

## Technique log (AE's moves only)

| Turn | Span | Technique attempted | Worked? |
|------|------|--------------------|---------|

Include every meaningful AE turn. For technique, use the exact id from the list if present, or "no recognizable technique" if there wasn't one. Worked = yes/no based on what the buyer did next.

## Discovery quality

- Discovery-to-pitch ratio: <X% discovery, Y% pitch>
- Best discovery question: "<verbatim>"
- Worst pitchy moment: "<verbatim>"

## Fit

Did each technique fit what the buyer had already said? Judge only from this conversation. Do not cite studies, effect sizes or evidence rankings.

## 3 things to do better next time

1. <specific, actionable>
2. <specific, actionable>
3. <specific, actionable>

## Rewrite the worst moment

> Original: "<verbatim AE line that died>"
> Rewrite: "<your version>"

## Score: <X/100>

Be honest. The score is one opinion. The rewrites matter more.
"""


def review(transcript: str) -> str:
    user = f"""# Technique names (reference)

{_technique_names()}

# Transcript

{transcript}

# Task

Review the transcript using the system-prompt format.
"""
    return quotes.flag(llm.turn(SYSTEM, [], user, max_tokens=4096), transcript)
