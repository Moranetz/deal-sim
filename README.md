# deal-sim

> Interactive sales-call practice. Claude plays a startup-founder buyer. You get a transcript scored against the [Closing Evidence Atlas](https://github.com/Moranetz/closing-evidence-atlas).

Third in the AE-tooling trilogy:

- [`outreach-lab`](https://github.com/Moranetz/outreach-lab) — generate technique-tagged cold outreach
- [`atlas-companion`](https://github.com/Moranetz/atlas-companion) — score any sales text against the Atlas
- **`deal-sim`** — practice live sales calls and get scored on the transcript

## What it does

```bash
deal-sim call series-a-cto
```

You're now on a simulated 30-minute discovery call with Sam Patel, CTO of a Series A AI startup. You type your lines, Claude responds in character. After 15 turns (or when the call ends), `deal-sim`:

1. Saves the full transcript
2. Tags every AE move against the Atlas
3. Computes your discovery-to-pitch ratio
4. Flags any empirical-desert techniques you leaned on
5. Suggests rewrites of your worst moments
6. Gives you a numeric score (most first attempts score 40-60 — that's the point)

## Why

Reading about cold calls isn't practice. Practicing on real prospects burns warm leads. `deal-sim` gives you 50-100 reps before you ever pick up a real phone.

## Install

```bash
git clone https://github.com/Moranetz/deal-sim.git
cd deal-sim
python -m venv .venv && source .venv/bin/activate
pip install -e .
export ANTHROPIC_API_KEY=sk-ant-...
```

## Use

```bash
# list available personas
deal-sim personas

# start a call
deal-sim call series-a-cto       # technical buyer, AI startup
deal-sim call seed-founder       # fast-moving founder, pre-PMF
deal-sim call series-b-cfo       # CFO buyer, procurement-led
```

During the call:
- Type your line, hit Enter
- `/end` wraps up and triggers the review
- `/quit` discards the call

## Personas

Three buyers shipped at v0.1:

| ID | Role | Company shape | Difficulty |
|---|---|---|---|
| `series-a-cto` | CTO & Co-founder | Series A AI-product startup | Medium |
| `seed-founder` | CEO & Founder | Seed-stage AI startup, ex-FAANG | Medium |
| `series-b-cfo` | CFO | Series B AI-platform, 80 people | Hard (procurement-led) |

Each persona has:
- A documented company pain
- A personality model (engineer-brained / fast / methodical / etc.)
- Win and lose states with explicit conditions
- A **hidden objection** that only surfaces if you ask the right discovery question

Add your own: drop a YAML into `personas/<id>.yaml`. See existing ones for the schema.

## Sample review output

```markdown
# Post-Call Review

## What happened

The call ended LOST after 8 turns. The AE pitched in turn 2 before asking
any discovery questions; Sam disengaged and said "send me more info."

## Technique log

| Turn | Span | Technique | Worked? |
|------|------|-----------|---------|
| 1 | "Hi Sam, calling because we help teams like yours..." | no technique | n/a |
| 2 | "Most teams in your situation are spending..." | loss-framing | no — premature |

## Discovery quality

- Discovery-to-pitch ratio: 15% / 85% (target: 70% / 30%)
- Best discovery question: never asked one
- Worst pitchy moment: "we're the leader in serverless GPU compute"

## 3 things to do better next time

1. Open with a question, not a claim. Even a vague "what's been eating your weekends" beats a strong pitch.
2. Don't use loss-framing in turn 2. Atlas posterior (d=0.327) is for buyers who already signal dissatisfaction.
3. When Sam said "we're using Replicate," that was an invitation to discovery — not a competitive pitch opportunity.

## Score: 42/100
```

## What this repo is NOT

- Not a CRM. Transcripts save to `transcripts/` (gitignored).
- Not a closer of real deals. Practice in a sim, sell in real life.
- Not a personality replacement. The personas are buyer ARCHETYPES, not actual humans you'll meet.

## See also

- [closing-evidence-atlas](https://github.com/Moranetz/closing-evidence-atlas) — the meta-analysis
- [outreach-lab](https://github.com/Moranetz/outreach-lab) — generation
- [atlas-companion](https://github.com/Moranetz/atlas-companion) — scoring

## License

MIT.
