# CSM case: renewing embedded AI at a customer that now governs AI

The [AI Portfolio Cockpit](../README.md) looks at AI from the buyer's side. This case looks at the same account from
the vendor's side: what a Customer Success Manager does when the customer starts governing the AI inside their tools.

Fictiva Group and all numbers are fictional. Account numbers come from [`data/embedded_ai.csv`](../data/embedded_ai.csv)
and are computed in [`cockpit.py`](../cockpit.py) (`csm_account`, `health_score`).

---

## The prompt

> You are the Customer Success Manager for Fictiva Group at a CRM vendor. Fictiva is a strategic account. The contract
> renews in six months (June 2027). Fictiva's new central AI team has just reviewed every AI feature in the group, and
> procurement has announced that AI features will be negotiated separately from the rest of the contract at renewal.
> How do you secure the renewal, and where can you grow the account?

## The situation

| AI feature | Cost | Adoption | Fictiva's cockpit says |
|---|---|---|---|
| Sales email assistant | €7,200 / month | 610 of 900 users (68 %) | Activate |
| Autonomous service agent | €5,000 / month | Pilot, not live | Replace with the group AI platform |
| Revenue forecast | Free until renewal | 0 of 900 users | Pilot |

- **Annual AI revenue:** €146,400
- **At risk:** €60,000 (41 %), the service agent
- **Expansion opportunity:** the revenue forecast becomes a paid feature at renewal. Nobody uses it yet.
- **Account health today: 34 of 100, at risk**

## The core insight: the buyer has changed

A CSM used to work with the division that uses the tool. Now there is a central AI team with a register, rules and a
cockpit. **Arguing against those rules loses. Fitting them gets you into the register as "Activate".**

The customer's governance is not an obstacle to manage around. It is the new buying process.

## Stakeholders

| Stakeholder | Position | What they need |
|---|---|---|
| Head of Sales Operations | Champion, team uses the email assistant | Evidence for the board |
| Head of the central AI team | New decision power, sceptical | One default per capability, data across tools |
| Procurement | Wants lower cost | Transparent pricing, no hidden bundles |
| Head of Customer Service | Owns the agent pilot | A customer chatbot that knows all systems |
| Works council | Not involved yet | No performance monitoring of individual employees |

Coverage today: 2 of 5. The CSM has never met the AI team, procurement or the works council.

## The trap

The revenue forecast can run per sales team or per individual sales rep. Per rep, it becomes performance evaluation
of employees, which is high-risk under the EU AI Act (Annex III). Fictiva would then be a deployer of a high-risk system,
with duties for human oversight and for informing workers before use (Article 26), and the works council gets a say.

**A weak CSM sells "forecast per rep" as a feature. A strong CSM proposes team level only, unprompted, and wins the
AI team's trust with it.**

## The answer: four moves

### 1. Secure the core with measured value

The email assistant is the anchor. Deliver measured value, not time saved: reply rate and pipeline per rep, before and
after rollout, agreed with Sales Ops and finance. Enter the metric in Fictiva's register. A feature with measured value
is hard to cut at renewal.

### 2. Shape the replacement instead of fighting it

Fictiva is right: a customer chatbot must work across systems, and their cockpit says so. Instead of defending the agent,
offer a connector that gives Fictiva's group platform access to CRM data, priced on usage. Part of the agent budget moves
there.

**Give up €60,000 in a controlled way to keep €146,400 and the AI team's trust.**

### 3. Turn the free forecast into a pilot with a metric

Three sales teams, 90 days, team level only. Metric: forecast accuracy against today's planning process. Payment starts
only if the metric is met. This is exactly the pilot rule in Fictiva's own cockpit, so the AI team can approve it
without exceptions.

### 4. Get ahead of procurement

Offer unbundled, transparent AI pricing before procurement demands it. Gartner advises buyers to unbundle embedded AI
at renewal. A vendor who does it first shapes the terms.

| Days before renewal | Step |
|---|---|
| 180 | Health check, all five stakeholders mapped and met, forecast pilot started |
| 90 | Value review with the AI team: email assistant metric, first pilot results |
| 30 | Offer with unbundled prices and an outcome-based option for the forecast |

## Account health

| Signal | Weight | Today | After the four moves |
|---|---|---|---|
| Adoption (active of licensed users) | 30 % | 34 % | 65 % |
| Measured value | 25 % | 0 % | 60 % |
| Stakeholder coverage | 20 % | 2 of 5 | 5 of 5 |
| Fit with the customer's AI governance | 15 % | 2 of 3 features | 3 of 3 |
| Support and sentiment | 10 % | 60 % | 80 % |
| **Health score** | | **34, at risk** | **78, healthy** |

Below 50 is at risk, 70 and above healthy. Today's values are computed from the data where possible. The target column
is the plan, not a result.

## Commercial outcome

| | Do nothing | Four moves |
|---|---|---|
| Email assistant | €86,400 | €86,400 |
| Service agent / connector | €0 (replaced) | €24,000 (connector, assumed 40 % of agent budget) |
| Revenue forecast | €0 (never adopted) | €64,800 (assumed €6 per user and month, 900 users, if the pilot metric is met) |
| **Gross revenue retention** | **59 %** | **75 %** |
| **Net revenue retention** | **59 %** | **120 %** |

Connector and forecast prices are assumptions for the case.

## What the case tests

- **Structure:** situation, stakeholders, risks, plan, numbers
- **Customer empathy:** understanding why the customer replaces a feature, and helping instead of fighting
- **Commercial judgement:** giving up revenue to protect the account, outcome-based pricing for expansion
- **AI literacy:** measured value over time saved, EU AI Act risk in a "harmless" feature
- **Timing:** working backwards from the renewal date
