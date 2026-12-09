# Operating model: AI portfolio governance in a federated group

How the AI Portfolio Cockpit would be introduced and run at a group like Fictiva: six autonomous divisions,
25 brands, 40,000 employees, no central authority that divisions automatically follow.

The cockpit is a tool. Without the roles, routines and incentives below, it becomes one more dashboard nobody opens.

---

## 1. Principles

1. **Transparency before control.** You cannot steer a portfolio you cannot see. The first goal is a complete register, not fewer projects.
2. **Guardrails, not gates.** The centre defines what is never allowed and what is always available. Everything in between is the divisions' call.
3. **Incentives beat bans.** Shared components, pre-approved reviews and seed funding make the right way the easy way.
4. **Measured value or no budget.** Every initiative states a value hypothesis and a metric before it gets money, and reports against it.
5. **Kill criteria from day one.** Pilots have an end date and explicit stop conditions, agreed before they start.

## 2. Structure: hub and spoke

| | Hub: central AI team | Spokes: divisions and brands |
|---|---|---|
| **People** | 6–8: lead, 2 AI/ML engineers, platform engineer, AI governance and legal liaison, portfolio analyst, enablement | One AI champion per division (part time), product owners per use case |
| **Decides** | Red lines (EU AI Act, privacy, security), technical standards, which components are shared | Which use cases to pursue, priority, budget within their P&L |
| **Provides** | LLM gateway, shared components, templates, framework vendor contracts, evaluation tooling | Domain knowledge, data access, users, content and tone of voice |
| **Owns** | The register and the quarterly portfolio review | Measured value of their use cases |

Reporting line for the hub: CIO or CDO, with a steering seat for each division head. The hub is a service team,
not an approval authority, except for red lines.

## 3. The paved road

What a division gets when it builds on the group platform:

| Benefit | Instead of |
|---|---|
| Pre-approved security and privacy assessment for the gateway and shared components | 6–10 weeks of own reviews |
| Ready framework contracts with 2 LLM vendors | Own procurement and DPA negotiation |
| Seed funding for the first 3 months of a pilot | Own budget from day one |
| Evaluation set templates and launch checklist | Building quality gates from scratch |
| Usage and cost dashboards per use case | No visibility into token spend |

Divisions may still go their own way. They then run every review themselves and still have to register.

## 4. Processes

### Intake (new ideas)

1. Idea is entered in the register via the Idea check (5 minutes).
2. Automatic first assessment: needs AI or not, technique, EU AI Act class, existing similar initiatives.
3. If a shared component exists: conversation with its lead team before anything else.
4. If high-risk or prohibited: routed to the governance process, not built in the division.
5. Otherwise: the division decides. Pilot gets value hypothesis, metric and kill criteria.

### Kill criteria for every pilot

- At least 20 % of target users active after 8 weeks
- At least 50 % of the estimated monthly value measured after 3 months
- For LLM features: at least 90 % pass rate on the evaluation set before launch
- Missing one means stop or redesign. No extension by default.

### Measuring value: why it shows up late

Faster work does not automatically mean more revenue. Field studies show task-level gains of 15–25 %, but company-level
effects are small so far: Danish AI users saved about 3 % of their time with no measurable effect on earnings or hours.
Historically, electricity raised factory productivity only after factories were redesigned around it, decades after
the first motors (see the sources in the [README](../README.md#evidence-working-faster-is-not-selling-more)).

What that means for the review:

| Time after launch | What is measured | Why |
|---|---|---|
| 8 weeks | Adoption: active users / target users | Leading indicator. Nobody using it means no value later either. |
| 3 months | First measured value against the metric agreed at intake | Early signal, at least half the estimate |
| 6–12 months | Full value: revenue, avoided cost, or redeployed hours | Lagging indicator, needs process change to appear |

Rules for counting value:
- **Saved hours count only if the time is redeployed** to work that pays, or if a cost actually goes away (fewer external hires, less overtime).
- **Self-reported speedups do not count.** In one randomized study, developers believed they were 20 % faster and were in fact 19 % slower.
- **Value needs a process owner.** Each live use case names who changes the workflow around it, not only who runs the tool.

### Quarterly portfolio review (90 minutes)

- Participants: hub lead, AI champions, one finance partner
- Input: the cockpit, updated adoption and value numbers
- Output: decisions per initiative (continue, merge, stop, scale), with owners and dates
- Stops are communicated openly as learning, not failure

### Embedded AI in licensed tools

Vendor AI arrives through updates, not through intake. Three routines catch it:

| Routine | Owner | Frequency |
|---|---|---|
| Check release notes of the main vendors for new AI features | Application owner, reported to the hub | Quarterly |
| New feature on by default: stays off until data terms (training on company data, EU processing) and EU AI Act class are checked | Hub governance role | Per release |
| Renewal review: adoption, cost per active user, overlap with other tools and the group platform | Application owner and procurement | 3 months before each renewal |

For high-risk features, buying instead of building does not move the responsibility. Under Article 26 of the EU AI Act
the company as deployer assigns human oversight, monitors operation, keeps logs and informs workers before use at the
workplace. An applicant ranking inside the HR suite is the company's high-risk system, not the vendor's.

One default per capability, set by the hub: cross-tool tasks (knowledge search, customer agents) on the group platform,
tool-specific tasks (ticket summaries, invoice matching) in the tool where the data lives.

## 5. The register: minimum fields

| Field | Why |
|---|---|
| Name, division, brand, owner | Accountability |
| Origin: own build, bought, embedded in a licensed tool | Embedded AI is the part nobody applied for |
| Pricing model and renewal date (embedded and bought) | The renewal is the moment to decide |
| Capability (from a fixed list) | Finds duplicates |
| Task profile | Answers "does it need AI?" |
| Risk domain | Drives EU AI Act classification |
| Status: idea, pilot, live, retired | Lifecycle |
| Vendor and model | Vendor consolidation, gateway migration |
| Run cost per month | Portfolio economics |
| Value hypothesis, metric, measured value | Budget condition |
| Target users, active users | Adoption, zombie detection |
| Data readiness (1–5) | Feasibility |

Start in a spreadsheet or a simple form. A tool is worth buying only once the register is in use.

## 6. KPIs for the AI programme

| KPI | Fictiva today | Target after 12 months |
|---|---|---|
| Share of initiatives in the register | unknown | 100 % |
| Share with measured value | 38 % | 100 % of live initiatives |
| Duplicate initiatives per capability | up to 7 | 1 shared component + division variants |
| LLM vendors | 7 | 2 |
| Monthly AI run cost | €149,400 | about €87,000, with more value delivered |
| Time from idea to pilot on the paved road | 3–4 months | 4–6 weeks |
| High-risk use cases without governance review | 4 | 0 |

## 7. Rollout

| Phase | Time | What happens | Done when |
|---|---|---|---|
| **AI census** | Days 0–90 | Every initiative into the register. Interviews with each division. No judging, no banning. | Register complete, first portfolio picture shared with division heads |
| **Quick wins** | Months 3–6 | LLM gateway live. Group AI assistant against shadow AI. Red-line cases moved into governance. First zombies stopped visibly. | Gateway carries first traffic, 2 vendors under contract |
| **Reuse** | Months 6–12 | Shared components for chatbots and document extraction. AI champions active. Quarterly portfolio review running. | First duplicates migrated, review held twice |

## 8. What it takes

- **People:** the hub team (6–8 FTE), one AI champion per division (20–30 % of a role), a sponsor on the executive board
- **Technology:** LLM gateway (routing, logging, cost tracking, data protection), a register, evaluation tooling, shared components on the group cloud
- **Budget:** hub team plus platform in year one is roughly covered by the freed run cost in the Fictiva case (about €62,500 per month)
- **Mandate:** red lines must be binding group policy, signed by the board. Everything else works through incentives.

## 9. Risks and how to handle them

| Risk | Mitigation |
|---|---|
| Divisions see the hub as a control function and stop registering | Register first, judge later. Show the benefits of the paved road before the first stop decision. |
| Shared components are slower or worse than division tools | Pick the strongest existing initiative as lead, not a new central build. Division keeps content and tone. |
| Value numbers are inflated | Finance partner validates the metric definition. Measured value, not estimated, counts for budget. |
| The register goes stale | Gateway usage and vendor invoices reveal unregistered initiatives. Budget release depends on an up-to-date entry. |
| Red lines block legitimate innovation | Red line means governed process, not ban. High-risk use cases can proceed with conformity assessment and human oversight. |
