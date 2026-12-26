# deal-sim

Practise a sales call by typing. An AI plays a startup buyer who answers in character, and when the call ends you get a review of what you said.

```bash
git clone https://github.com/Moranetz/deal-sim.git
cd deal-sim
python -m venv .venv && source .venv/bin/activate
pip install -e .
export ANTHROPIC_API_KEY=your-key

deal-sim personas
deal-sim call series-a-cto
```

Type `/end` to finish and get the review, or `/quit` to throw the call away. A call stops after 15 of your turns.

## The buyers

| ID | Who | Company |
|---|---|---|
| `seed-founder` | Riley Chen, founder and CEO | Seed-stage AI startup, 4 people |
| `series-a-cto` | Sam Patel, CTO | Series A AI startup, about 25 people |
| `series-b-cfo` | Avery Lin, CFO | Series B AI company, 80 people |

They are made up. Each one has a problem, a reason to say yes, a reason to walk away, and a hidden objection that only comes out if you ask about it. Sam worries about being locked in to one vendor and won't say so unless you bring up switching.

To add a buyer, copy a file in `personas/` and change it.

## The review

You get a log of the techniques you used, your best question, your worst moment with a rewrite, three things to change, and a score out of 100. The score is one AI's opinion of one conversation.

Earlier versions graded you against effect sizes from my [closing-evidence-atlas](https://github.com/Moranetz/closing-evidence-atlas). I withdrew those numbers in December 2026, so the review now uses that project only for the names of techniques.

Calls are saved in `transcripts/`, which git ignores.

## Related

[outreach-lab](https://github.com/Moranetz/outreach-lab) drafts cold emails and [atlas-companion](https://github.com/Moranetz/atlas-companion) labels the techniques in a piece of sales text.

## License

MIT.
