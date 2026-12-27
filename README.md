# deal-sim

Some objections stay hidden because nobody asked the question that would have let them out.

Sam runs engineering at a 25-person startup and has half an hour. The computing bill has gone from $4,000 to $18,000 a month in six months, and Sam will discuss that freely. What Sam won't volunteer is the fear of being locked in to one supplier. Ask about switching and it comes out. Skip it and you'll be told to send an email.

You type, an AI answers as the buyer, and the call ends after 15 of your turns. Then you get your best question, your worst moment with a rewrite, and three things to change. There are three buyers, and you can write your own by copying a file. Writing one means deciding what that person would never tell you, which is good practice before a real call.

The secrets are in the script, so there's always something to find. Real calls don't promise that. The score is one AI's opinion of one conversation.

```bash
git clone https://github.com/Moranetz/deal-sim.git
cd deal-sim
python -m venv .venv && source .venv/bin/activate
pip install -e .
export ANTHROPIC_API_KEY=your-key

deal-sim personas
deal-sim call series-a-cto
```

Type `/end` to finish and get the review, or `/quit` to throw the call away.

## The buyers

| ID | Who | Company |
|---|---|---|
| `seed-founder` | Riley Chen, founder and CEO | Seed-stage AI startup, 4 people |
| `series-a-cto` | Sam Patel, CTO | Series A AI startup, about 25 people |
| `series-b-cfo` | Avery Lin, CFO | Series B AI company, 80 people |

They are made up. Each one has a problem, a reason to say yes, a reason to walk away, and a hidden objection that only comes out if you ask about it.

To add a buyer, copy a file in `personas/` and change it.

## The review

It also logs the techniques you used and gives you a score out of 100.

Earlier versions graded you against effect sizes from my [closing-evidence-atlas](https://github.com/Moranetz/closing-evidence-atlas). I withdrew those numbers in December 2026, so the review now uses that project only for the names of techniques.

Calls are saved in `transcripts/`, which git ignores.

## Related

[outreach-lab](https://github.com/Moranetz/outreach-lab) drafts cold emails and [atlas-companion](https://github.com/Moranetz/atlas-companion) labels the techniques in a piece of sales text.

## License

MIT.
