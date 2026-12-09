# AI Portfolio Cockpit

**Every division is building something with AI. Which of it should exist?**

A case study on AI portfolio governance in a large, decentralized group, with a clickable demo.

**[Open the live demo →](https://YOUR-APP.streamlit.app)** · [Operating model](docs/operating-model.md) · [CSM case](docs/csm-case.md)

![AI Portfolio Cockpit, portfolio view](docs/img/portfolio.png)

> **Fictiva Group is fictional.** All initiatives, brands, vendors and numbers are invented. The patterns reflect
> what typically happens in large enterprises. EU AI Act classification is simplified and not legal advice.

---

## The problem

Fictiva Group has six divisions, 25 brands and 40,000 employees. Since generative AI became mainstream, every division
has started its own AI projects: chatbots, dashboards with an "AI summary", document upload and sorting, text
generators. Nobody has the full picture.

What that looks like from the inside:

- **The same thing gets built many times.** Seven customer chatbots, seven text generators, six document readers,
  each with a different vendor and contract.
- **AI is used where it adds nothing.** An LLM that "summarizes" a sales dashboard does what a good BI report already does.
- **Value is claimed, not measured.** Only 38 % of initiatives can show a measured business result.
- **Pilots never die.** Tools with single-digit adoption keep running and keep billing.
- **Regulatory risk is invisible.** CV screening, credit decisions and emotion analytics sit next to harmless use cases,
  without anyone having checked them against the EU AI Act.

Banning projects from the centre does not work in a group like this: divisions are autonomous and simply go around it.
The question is how to get transparency and focus **without** becoming the department of no.

## What the cockpit does

The demo has six views:

| View | Question it answers |
|---|---|
| **Portfolio** | What exists, what does it cost, and what should happen with each initiative? |
| **Duplicates** | Which capabilities are built more than once, and which initiative should become the shared component? |
| **Embedded AI** | Which AI features came with licensed tools, what do they cost, and which should stay on? |
| **Value matrix** | Where is value high and data ready, and where is money going into experiments with little return? |
| **Idea check** | For a new idea: does it need AI at all, which technique fits, which EU AI Act class applies? |
| **Operating model** | How do you run this in a group that cannot be centrally controlled? |

## Results for Fictiva Group

| | Today | Target |
|---|---|---|
| AI initiatives | 63 | 21 (plus one group license for commodity tools) |
| AI spend per month | €149,400 | €86,870 (−42 %; −32 % to −49 % depending on assumptions) |
| Initiatives with measured value | 38 % | 100 % (required to get budget) |
| LLM vendors | 7 | 2, via one gateway |

What the assessment found:

- **29 initiatives** are duplicates across 5 capabilities (chatbots, document extraction, content generation,
  knowledge search, email triage). 21 of them should merge into a shared component.
- **6 initiatives do not need AI.** They comment on numbers that already sit in tables. A BI report is cheaper and correct.
- **6 initiatives should be bought, not built**: meeting notes, transcription, coding help. One group license covers them.
- **4 zombie projects** have under 20 % adoption and no measured value.
- **4 red lines** under the EU AI Act: emotion analytics in meetings (prohibited, Art. 5), CV screening,
  credit decisions and driver performance scoring (high-risk, Annex III). These are not "stopped forever" but taken
  out of division-level development and into a governed process.

## Embedded AI: the AI nobody applied for

Own initiatives are only half the picture. SAP, ServiceNow, Salesforce, Adobe, Notion and Microsoft all ship AI inside
their products now. It arrives with an update, is often switched on by default, and its cost sits in the license
contract: a per-user add-on, usage credits, a more expensive tier, or "free for now".

Fictiva has 20 such features across 9 tools, costing €77,000 per month on top of the €149,400 for its own initiatives.
Three were switched on by an update without anyone reviewing them. €28,300 per month (37 %) goes to features that
are barely used or that duplicate another tool.

Each feature gets one of four decisions:

| Decision | When |
|---|---|
| **Disable** | High-risk under the EU AI Act (the company is the deployer, even if the vendor built it), switched on without a data review, or paid and used by under 20 % of licensed users |
| **Replace** | Another tool, or the group AI platform, is the default for this capability |
| **Pilot** | No proven use yet. Agree a metric before the renewal date. |
| **Activate** | Data and workflow live in this tool |

**Rule of thumb: embedded AI wins where data and workflow live in one tool. A central platform wins where the task
spans tools.** Ticket summaries belong in the service platform. Knowledge search across wiki, drives and CRM belongs on
the group platform, not in six assistants that each search their own silo.

The main lever is the **renewal date**. The cockpit sorts all features by contract renewal, with adoption and cost per
active user next to them, so the decision is ready before the negotiation starts.

In the demo, tools appear as categories (CRM Suite, Service Platform, ERP Suite) rather than product names, so that
invented costs and usage numbers are not attributed to real vendors.

### Evidence: embedded AI is the rule, not the exception

| Finding | Source |
|---|---|
| An average company runs 305 SaaS apps. App counts stay flat, but spend rose nearly 8 % in 2025, driven by new pricing mechanics and AI features | Zylo, SaaS Management Index 2026 |
| More than 80 % of software vendors expected to embed GenAI in their enterprise apps by 2026, up from under 1–5 % in 2023 (another Gartner publication says more than 70 %). Mostly user experience: summarizing documents and meetings, answering questions | Gartner, via Accounting Today and Gartner Digital Markets |
| 40 % of enterprise apps expected to feature task-specific AI agents by end of 2026, up from under 5 % in 2025 | Gartner, August 2025 |
| Agentic automation expected to enhance more than 40 % of enterprise applications by 2027 | IDC FutureScape 2026 |
| Vendors cite new GenAI features as a main reason for price increases. CIOs set aside about 9 % of IT budgets for price increases on existing software | Gartner, 2024–2025 |
| Vendors bundle AI and charge premiums for features that often go unused. Procurement should unbundle embedded AI instead of treating it as a routine renewal | Gartner, Runaway AI Costs, 2026 |
| SaaS inflation of 8.7 % in 2025, partly through re-bundling and usage-based pricing | Vertice, SaaS Inflation Index |
| Deployers of high-risk AI must assign human oversight, monitor operation, keep logs and inform workers before use at the workplace, regardless of who built the system | EU AI Act, Article 26 |
| Policies for AI risks from third-party software and data, with contingency processes for high-risk third-party AI | NIST AI RMF, GOVERN 6 · ISO/IEC 42001, B.10.3 Suppliers |

Most figures above are forecasts or vendor-run surveys. They show the direction, not a precise count.

### The other side of the table

What does this look like for the vendor? The [CSM case](docs/csm-case.md) takes Fictiva's CRM suite account: €146,400
annual AI revenue, €60,000 of it marked "Replace" by Fictiva's cockpit, renewal in six months. It shows how a Customer
Success Manager secures the renewal by fitting the customer's AI governance instead of fighting it, including an account
health score computed from the same data.

## How the recommendation works

Each initiative runs through an ordered rule ladder. The first rule that matches decides.

1. **Red line**: prohibited or high-risk under the EU AI Act
2. **No AI needed**: structured data that a report already covers
3. **Buy**: commodity capability, one group license
4. **Stop (zombie)**: under 20 % adoption and no measured value
5. **Deprioritize**: value barely covers cost
6. **Merge**: a shared component for this capability exists
7. **Fix data first**: data readiness of 2 or lower on a 1–5 scale
8. **Strategic bet**: high-value idea, pilot with agreed kill criteria
9. **Scale / Go**: clear value, ready data, acceptable risk

For each duplicate cluster, one **lead** is picked to become the shared component: measured value first, then data
readiness, then estimated value.

**Why rules and not an LLM?** Portfolio decisions must be explainable to a division head and repeatable next quarter.
A transparent rule ladder can be argued with and changed. A model verdict cannot. AI belongs in the use cases, not in
the governance decision itself.

## Evidence: why the rules look like this

The rule ladder is not invented from scratch. It turns the most common failure causes from published research into
questions that are asked before money is spent.

| Finding | Source | Where it shows up in the cockpit |
|---|---|---|
| At least 30 % of GenAI projects abandoned after proof of concept by end of 2025, due to poor data quality, inadequate risk controls, escalating costs or unclear business value | Gartner, 2024 | Fix data first · Red line · Deprioritize · Stop |
| Most common root cause: the problem AI should solve is misunderstood. Also: chasing new technology instead of the user's problem, and not enough data | RAND, Ryseff et al., 2024 | No AI needed · Fix data first |
| 74 % of companies have yet to show tangible value from AI. About 70 % of the obstacles are people and process, about 10 % algorithms | BCG, 2024 | Operating model instead of better models |
| 39 % report any EBIT impact from AI at enterprise level, most of them under 5 %. Redesigning workflows is among the strongest drivers of impact | McKinsey, State of AI 2025 | Value must be measured · shared components |
| Roughly half of employees use AI tools their employer has not approved | Several 2025 surveys, e.g. ManageEngine, Cybernews | Group license and gateway against shadow AI |
| Organizations should have mechanisms to inventory their AI systems (GOVERN 1.6) | NIST AI RMF 1.0, 2023 | The register as the starting point |

## Evidence: working faster is not selling more

AI makes individual tasks faster. That does not automatically show up in revenue or profit, and research is
consistent on this.

**At task level, the gains are real but uneven.**
- Customer support agents with an AI assistant resolved about 15 % more issues per hour, with the biggest gains for
  less experienced agents ([Brynjolfsson, Li & Raymond, QJE 2025](https://www.nber.org/papers/w31161)).
- BCG consultants with GPT-4 finished 12.2 % more tasks, 25.1 % faster, at higher quality. On a task outside what the
  model handles well, they were 19 percentage points less likely to be correct
  ([Dell'Acqua et al., 2023](https://mitsloan.mit.edu/sites/default/files/2023-10/SSRN-id4573321.pdf)).
- Experienced open-source developers were 19 % slower with AI tools, while believing they were 20 % faster
  ([METR, 2025](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)).

**At company and economy level, the effect is small so far.**
- In Denmark, AI chatbot users reported saving about 3 % of their working time, with no measurable effect on earnings
  or hours ([Humlum & Vestergaard, 2025](https://bfi.uchicago.edu/working-paper/large-language-models-small-labor-market-effects/)).
- An upper estimate of 0.66 % more total factor productivity over ten years from AI
  ([Acemoglu, 2024](https://www.nber.org/papers/w32487)).

**History says the value comes later, and only with redesign.**
- In 1987 Robert Solow wrote that the computer age shows up "everywhere but in the productivity statistics".
- Electric motors replaced steam engines in factories for decades before productivity rose. The gains came once
  factories were redesigned around electricity, not when the motor was swapped
  ([David, 1990](https://ideas.repec.org/p/cla/levarc/115.html)).
- New general purpose technologies first require invisible investments in processes, skills and data. Measured
  productivity dips before it rises: the productivity J-curve
  ([Brynjolfsson, Rock & Syverson, 2021](https://www.nber.org/papers/w25148)).

**What follows for the cockpit:**
1. **Value means money.** Extra revenue, avoided cost, or saved hours that go into work that pays. Saved hours alone are not value.
2. **Leading before lagging.** Adoption is checked after 8 weeks, measured value after 3 to 12 months. Killing a pilot for missing value in month one is as wrong as never checking.
3. **Redesign, not swap.** Putting an LLM on top of an old process is the steam-engine swap. Shared components only pay off when the process around them changes.
4. **Measure, don't ask.** Self-reported speedups are unreliable (METR). The register asks for a metric, not a feeling.

## Which AI technique fits which problem

The cockpit maps every capability to the technique that fits it, instead of "put an LLM on it":

| Problem | Technique |
|---|---|
| Customer chatbot | RAG over help articles, evaluation set as launch gate |
| Internal knowledge search | Semantic search + RAG, respecting document permissions |
| Invoices, delivery notes, forms | OCR + LLM extraction in a cascade, human review below a confidence threshold |
| Product and marketing texts | Generation with a brand style guide + LLM-as-a-judge quality check |
| Email and ticket routing | Rules + small-LLM classification cascade |
| Forecasting, churn, scoring | Classic machine learning, not an LLM |
| Comments on KPI dashboards | No AI: a BI report |
| Meeting notes, coding help | Off-the-shelf tool with enterprise data protection |

The cascade pattern (rules first, small model next, large model and human last) is worked out in detail in my
companion project [llm-cascade-triage](https://github.com/YOUR-USER/llm-cascade-triage).

## Assumptions

The savings figures depend on assumptions, which are written down in [`cockpit.py`](cockpit.py):

| Decision | Share of current run cost that is freed |
|---|---|
| Stop, Deprioritize, Red line | 100 % |
| No AI needed | 90 % (a BI report still costs something) |
| Merge into shared component | 60 % (content and tone stay with the division) |
| Buy instead of build | 50 % (license cost replaces build and run cost) |

The demo shows the base case and a range from a conservative set (Merge 35 %, Buy 25 %, No AI 70 %) to an optimistic
one (Merge 80 %, Buy 70 %, No AI 100 %): €47,775 to €73,770 per month, or 32 % to 49 % of spend. In the Operating
model tab the shares can be changed with sliders.

Value estimates in a real portfolio are self-reported and optimistic. That is why the operating model makes
**measured** value a condition for budget, not an afterthought.

## Running it in a real company

The demo is the visible part. The work is organizational. The short version:

- **Federated hub and spoke.** A central AI team of 6–8 people owns red lines, the LLM gateway, shared components and
  vendor contracts. Divisions own their use cases, priorities and measured value.
- **The paved road.** Teams that use the gateway and shared components get pre-approved security and privacy reviews,
  ready contracts and seed funding. Teams that go their own way may, but run every review themselves.
- **Rollout in three steps.** AI census in the first 90 days (no judging, no banning), quick wins in months 3–6,
  reuse and a quarterly portfolio review in months 6–12.

Roles, processes, register fields, KPIs and risks are in **[docs/operating-model.md](docs/operating-model.md)**.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
python cockpit.py   # self-check of the decision rules
```

## Project structure

```
app.py                  Streamlit demo (six views)
cockpit.py              Assessment logic: rule ladders for initiatives and embedded AI, EU AI Act class, duplicate leads
data/initiatives.csv    63 fictional initiatives across 6 divisions
data/embedded_ai.csv    20 fictional AI features inside licensed tools
docs/operating-model.md How to run this in a real company
docs/csm-case.md        The same account from the vendor's side
.streamlit/config.toml  Theme
```

## Sources

- Gartner (2024): [30 % of GenAI projects abandoned after proof of concept by end of 2025](https://www.gartner.com/en/newsroom/press-releases/2024-07-29-gartner-predicts-30-percent-of-generative-ai-projects-will-be-abandoned-after-proof-of-concept-by-end-of-2025)
- Ryseff, De Bruhl & Newberry, RAND (2024): [The Root Causes of Failure for Artificial Intelligence Projects](https://www.rand.org/pubs/research_reports/RRA2680-1.html)
- BCG (2024): [Where's the Value in AI?](https://media-publications.bcg.com/BCG-Wheres-the-Value-in-AI.pdf)
- McKinsey (2025): [The state of AI in 2025](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai-2025)
- ManageEngine (2025): [The Shadow AI Surge](https://www.manageengine.com/survey/shadow-ai-surge-enterprises/)
- NIST (2023): [AI Risk Management Framework 1.0](https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf)
- Brynjolfsson, Li & Raymond (2025): [Generative AI at Work](https://www.nber.org/papers/w31161), Quarterly Journal of Economics
- Dell'Acqua et al. (2023): [Navigating the Jagged Technological Frontier](https://mitsloan.mit.edu/sites/default/files/2023-10/SSRN-id4573321.pdf)
- METR (2025): [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)
- Humlum & Vestergaard (2025): [Large Language Models, Small Labor Market Effects](https://bfi.uchicago.edu/working-paper/large-language-models-small-labor-market-effects/)
- Acemoglu (2024): [The Simple Macroeconomics of AI](https://www.nber.org/papers/w32487)
- Zylo (2026): [SaaS Management Index 2026](https://zylo.com/news/2026-saas-management-index)
- Gartner via Accounting Today (2024): [80 % of software vendors to offer GenAI by 2026](https://accountingtoday.com/news/80-of-software-vendors-to-offer-gen-ai-by-2026-up-from-1-last-year-says-gartner-poll) · [Gartner Digital Markets: 4 AI Software Trends](https://gcom.pdo.aws.gartner.com/en/digital-markets/insights/ai-software-trends)
- Gartner (2025): [40 % of enterprise apps will feature task-specific AI agents by 2026](https://www.gartner.com/en/newsroom/press-releases/2025-08-26-gartner-predicts-40-percent-of-enterprise-apps-will-feature-task-specific-ai-agents-by-2026-up-from-less-than-5-percent-in-2025)
- IDC (2025): [FutureScape 2026: moving into the agentic future](https://www.idc.com/resource-center/blog/futurescape-2026-moving-into-the-agentic-future/)
- Gartner (2024): [SaaS price increases and GenAI](https://www.gartner.com/en/documents/5431963) · CIO Dive: [CIOs reserve 9 % of budgets for price increases](https://www.ciodive.com/news/tech-budget-growth-price-hikes-gartner-spending-forecast/737895/)
- Gartner (2026): [Runaway AI Costs](https://www.gartner.com/en/documents/8034533)
- Vertice: [SaaS inflation rate](https://www.vertice.one/insights/saas-inflation-rate)
- EU AI Act: [Article 26, obligations of deployers of high-risk AI systems](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-26)
- NIST: [AI RMF Core, GOVERN 6](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/) · [NIST AI RMF to ISO/IEC 42001 crosswalk](https://airc.nist.gov/docs/NIST_AI_RMF_to_ISO_IEC_42001_Crosswalk.pdf)
- David (1990): [The Dynamo and the Computer](https://ideas.repec.org/p/cla/levarc/115.html)
- Brynjolfsson, Rock & Syverson (2021): [The Productivity J-Curve](https://www.nber.org/papers/w25148)

## Limitations

- EU AI Act classes are simplified to four buckets and assigned by risk domain. A real assessment needs legal review per use case.
- The rule thresholds (20 % adoption, data readiness ≤ 2, value bands) are defaults to discuss, not universal truths.
- Value and cost per initiative are invented. In a real census they are the hardest data to get, and the most important.
