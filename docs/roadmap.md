# Product roadmap: what the freed budget builds

The cockpit frees €48–74k of AI spend per month. Cutting is half the job. This page is the other half: which shared
components the group builds with that money, in which order, and how each one proves its value.

Numbers come from the register ([`data/initiatives.csv`](../data/initiatives.csv)) and are computed in
[`cockpit.py`](../cockpit.py) (`roadmap`). Value estimates are the teams' own, unverified, see
[how estimates are treated](operating-model.md#estimated-value-is-a-ranking-not-a-number).

---

## The order and why

| Wave | Shared component | Teams today | Divisions | Spend today / month | Estimated value / month | Value measured | Data readiness (1–5) |
|---|---|---|---|---|---|---|---|
| Now, months 0–6 | Document AI | 6 | 4 | €15,400 | €179,000 | 5 of 6 | 3.8 |
| Now, months 0–6 | Triage cascade | 3 | 3 | €3,300 | €27,000 | 3 of 3 | 4.0 |
| Next, months 6–12 | Knowledge search | 6 | 5 | €8,900 | €62,000 | 0 of 6 | 2.3 |
| Next, months 6–12 | Content generation | 7 | 3 | €10,900 | €73,500 | 2 of 7 | 3.9 |
| Later, months 12–18 | Customer chatbot | 7 | 5 | €26,200 | €52,500 | 2 of 7 | 2.7 |

Three rules decided the order:

1. **Proven value and ready data go first.** Document AI has the highest value, and five of six teams already measure
   it. It earns trust for the platform in the first six months.
2. **Dependencies before spend.** The chatbot has the highest spend, so it looks like the obvious first target. But a
   chatbot is only as good as the knowledge behind it, and that data scores 2.3 of 5. Building it first would repeat
   the mistake seven times over.
3. **Small and proven is a quick win.** The triage cascade costs little and is already working. It is the pattern
   from my [LLM cascade triage](https://github.com/ducnguyen2211-a11y/llm-cascade-triage) project: rules first, a small model
   second, a large model only when needed.

## Each component as a product

| Component | Users | Problem | MVP | North star metric | Kill criterion |
|---|---|---|---|---|---|
| Document AI | Finance and logistics clerks | Invoices and delivery notes typed in by hand | Extraction for two divisions, human check below 90 % confidence | Documents processed without manual touch | Under 60 % touchless after 3 months |
| Triage cascade | Support teams | Tickets land in the wrong queue | Shared triage for support inboxes, routing rules per division | Tickets routed correctly on first try | No gain over rules alone |
| Knowledge search | All employees | Answers buried in policies and product sheets | Search over cleaned documents, sources always shown | Questions answered without a ticket | Under 20 % adoption after 8 weeks |
| Content generation | Marketing in three brands | Same product texts written three times | One pipeline, brand voice as configuration, legal check built in | Texts published without rework | Rework rate not lower than today |
| Customer chatbot | Customers of one brand | Simple questions block agents | Chatbot on knowledge search plus a CRM connector | Conversations resolved without an agent | Customer satisfaction drops |

Every component has an owner in the hub for the platform and one in a division for the workflow around it. Without
the second one, the tool runs and nothing changes.

## What a division gets, and what it gives up

| A division gets | A division gives up |
|---|---|
| A working component, security and privacy review included | Its own vendor contract for that capability |
| Its brand voice, rules and data as configuration | Building the same thing again |
| Seed funding for the migration | Part of today's budget for that capability |
| Training for the people who will use it | |

This is the paved road from the [operating model](operating-model.md#3-the-paved-road): reuse is cheaper than going
alone, so nobody has to be forced.

## What could go wrong

- **The platform team becomes a bottleneck.** Divisions configure and extend, the hub does not build every variant.
- **The first component disappoints.** That is why Document AI goes first: highest chance of measurable success.
- **Migration stalls.** Old tools are switched off at contract renewal, not on a fixed date, and only once the shared
  component meets the division's own metric.
