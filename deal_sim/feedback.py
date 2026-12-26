"""Post-call feedback — score the transcript against the Closing Evidence Atlas."""

from __future__ import annotations

import json
from pathlib import Path

from . import llm


_DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def _atlas_summary() -> str:
    with (_DATA_DIR / "techniques.json").open() as f:
        raw = json.load(f)
    lines = ["## Techniques with current posteriors:"]
    for t in raw["techniques"]:
        p = t["atlas_posterior"]
        lines.append(
            f"- {t['name']} (id={t['id']}): d={p['d_mu']} [CrI {p['ci_lower']}-{p['ci_upper']}], k={p['k_studies']}"
        )
    lines.append("\n## Empirical deserts (zero peer-reviewed studies):")
    for t in raw.get("empirical_deserts", []):
        lines.append(f"- {t['name']} (id={t['id']})")
    return "\n".join(lines)


SYSTEM = """You are reviewing a sales-call transcript for a green AE who's practicing.

Your job: give honest, specific, useful feedback. Not generic encouragement.

# Output format — strict markdown

# Post-Call Review

## What happened

<2-3 sentences: did the call end in WON / LOST / TIME-OUT, and why>

## Technique log (AE's moves only)

| Turn | Span | Technique attempted | Worked? |
|------|------|--------------------|---------|

Include every meaningful AE turn. For technique, use exact id from the Atlas library if present, or "no recognizable technique" if there wasn't one. Worked = yes/no based on what the buyer did next.

## Discovery quality

- Discovery-to-pitch ratio: <X% discovery, Y% pitch>
- Best discovery question: "<verbatim>"
- Worst pitchy moment: "<verbatim>"

## Atlas calibration

Were the techniques chosen aligned with their posterior strength? Did the AE rely on any empirical-desert techniques (summary close, Ben Franklin close, etc.)? Cite specifics.

## 3 things to do better next time

1. <specific, actionable>
2. <specific, actionable>
3. <specific, actionable>

## Rewrite the worst moment

> Original: "<verbatim AE line that died>"
> Rewrite: "<your version>"

## Score: <X/100>

Be honest. Most first-attempt practice calls score 40-60. That's normal. The score isn't the point — the rewrites are.
"""


def review(transcript: str) -> str:
    user = f"""# Atlas technique library (reference)

{_atlas_summary()}

# Transcript

{transcript}

# Task

Review the transcript using the system-prompt format.
"""
    return llm.turn(SYSTEM, [], user, max_tokens=4096)
