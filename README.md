# AI Portfolio Cockpit

**Every division is building something with AI. Which of it should exist?**

A case study on AI portfolio governance in a large, decentralized group, with a clickable demo.

**[Open the live demo →](https://fictiva-ai-portfolio.streamlit.app)** · [Operating model](docs/operating-model.md) · [Roadmap](docs/roadmap.md) · [CSM case](docs/csm-case.md)

![AI Portfolio Cockpit, review queue for incoming AI requests](docs/img/portfolio.png)

> **Fictiva Group is fictional.** All initiatives, brands, vendors and numbers are invented. The patterns reflect
> what typically happens in large enterprises. EU AI Act classification is simplified and not legal advice.
>
> **The cockpit is deliberately simplified.** It does not claim to calculate the value of AI exactly. It shows one
> thing: everyone wants AI, but it only pays off in the right places, and a group needs a simple way to find them.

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

## How I approached it

Four steps, from "nobody has the full picture" to one decision per project.

| Step | What happens | When |
|---|---|---|
| **1. Find every AI** | Invoices, logins, AI gateway logs, a 5-minute form per project and one interview per division. Rule: nothing gets stopped just for being reported, so people report honestly. | Days 0–90 |
| **2. Collect six facts per project** | Risk under the EU AI Act. Whether the task needs AI at all. How many of the intended users really use it. Value in € per month, estimated or measured. Data quality from 1 to 5. Whether another team builds the same. | For each of the 63 |
| **3. Ask the nine questions** | The same nine questions in the same order ([details below](#how-the-recommendation-works)). The first yes decides. Every project gets one decision and one sentence why, so a manager can check and challenge it. | One decision each |
| **4. Act and check again** | Stop, merge, pilot. Usage is checked after 8 weeks, value after 3–12 months. The list is reviewed every quarter. | Every quarter |

Step 1 is the hard part in a real company. How the census works is in the
[operating model](docs/operating-model.md#ai-census-where-the-numbers-come-from).

### Three projects, three decisions

Same six facts, same nine questions. All three are in the demo.

| Project | Costs / month | Used by | Value / month | Data | Decision |
|---|---|---|---|---|---|
| AI Trend Radar (Consumer Goods) | €8,000 | 8 % of 150 people | €2,000, only estimated | 3 of 5 | **Stop**: hardly anyone uses it and no value is measured |
| Nordlane Shop Assistant (Fashion Retail) | €6,500 | 65 % of 8,000 people | €14,000, measured | 3 of 5 | **Merge**: another division already runs the same chatbot |
| Size Recommendation (Fashion Retail) | €7,000 | 55 % of 20,000 people | €52,000, measured | 4 of 5 | **Build**: clear value, good data, low risk |

## What the cockpit does

The demo has two roles. Divisions send requests, the central AI team reviews them. Seven views:

| View | Question it answers |
|---|---|
| **Review queue** | For the central AI team: incoming requests with a pre-assessment (the rule outcome, EU AI Act risk, similar projects, missing facts). The reviewer can correct the facts the rules used. The rules suggest, a person decides. Overruling the rules needs a reason, and those reasons show where the rules need work |
| **New request** | For the divisions. First: does it already exist? Ask the register in plain language (the retrieval step of a RAG design). Then the request itself: five plain fields about the problem (what it is, which division, who has it, how big it is today, how you will know it worked). No AI vocabulary. The facts the rules need, such as the kind of work, the EU AI Act risk and data quality, are taken from the most similar projects in the register, and the reviewer corrects them if needed. The division sees its status and the reply, not the rule outcome, so nobody tunes the answers until the form says "Build" |
| **Portfolio** | What exists, what does it cost, and what should happen with each project? |
| **Duplicates** | Which capabilities are built more than once, and which project should become the shared one? |
| **AI in SAP, Microsoft & co.** | Which AI features came with licensed tools, what do they cost, and which should stay on? |
| **Value vs data** | Where is value high and data ready, and where is money going into experiments with little return? |
| **Operating model** | How do you run this in a group that cannot be centrally controlled? |

## Results for Fictiva Group

| | Today | Target |
|---|---|---|
| AI initiatives | 63 | 19 worth building; the rest are merged, bought, fixed or stopped |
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

**What the freed budget builds.** Cutting is half the job. The [roadmap](docs/roadmap.md) puts the five shared
components in order: document AI and the triage cascade first (proven value, ready data), knowledge search and content
generation next, the customer chatbot last, because it depends on knowledge search and its data is not ready. Each
component has users, an MVP, a north star metric and a kill criterion.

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
4. **Stop**: under 20 % of intended users after 8 weeks, and no measured value
5. **Drop**: the benefit barely covers the cost
6. **Merge**: a shared component for this capability exists
7. **Fix data first**: data readiness of 2 or lower on a 1–5 scale
8. **Pilot**: big chance, unproven. Short pilot with agreed stop criteria
9. **Build**: clear value, ready data, acceptable risk. **Build as shared** if other teams need it too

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
| At least 30 % of GenAI projects abandoned after proof of concept by end of 2025, due to poor data quality, inadequate risk controls, escalating costs or unclear business value | Gartner, 2024 | Fix data first · Red line · Drop · Stop |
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
  ([METR, 2025](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)). This was 16 experts
  on code they knew well, with early-2025 tools; METR's [2026 update](https://metr.org/blog/2026-02-24-uplift-update/)
  says developers are likely faster with today's tools. The gap between feeling and measurement is what lasts.
- UK civil servants with an AI assistant reported saving 26 minutes a day
  ([GDS, 2025](https://www.gov.uk/government/publications/microsoft-365-copilot-experiment-cross-government-findings-report)).
  A separate departmental pilot found the time savings but no evidence of higher productivity
  ([DBT, 2025](https://www.gov.uk/government/publications/microsoft-365-copilot-pilot-dbt-evaluation-report)).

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

## Evidence: people make the value

AI does not create value on its own. People who work differently with it do. The tool is the easy part.

- **Training decides usage.** Only 36 % of over 10,000 surveyed employees felt adequately trained. Those with at least
  five hours of training and in-person coaching used AI regularly far more often
  ([BCG AI at Work, 2025](https://www.bcg.com/publications/2025/ai-at-work-momentum-builds-but-gaps-remain)).
- **Saved time needs a plan.** 66 % of regular frontline AI users got little or no guidance on what to do with the time
  saved, and more than half did not move it into more valuable work
  ([BCG AI at Work, 2026](https://www.bcg.com/press/3june2026-ai-reshaping-jobs-faster-than-companies-reshaping-work)).
  This is the missing link between "3 % time saved" and "no effect on earnings".
- **People must know where AI fails.** Outside what the model handles well, consultants with AI were 19 percentage points
  less likely to be correct (Dell'Acqua et al.). Knowledge workers who trust AI more report thinking less critically
  about its output (Microsoft Research and Carnegie Mellon, 2025; self-reported, 319 workers,
  [summary](https://www.theregister.com/2025/02/11/microsoft_study_ai_critical_thinking/)).
- **The least experienced gain most.** New support agents improved most, because the assistant passed on what the best
  agents do (Brynjolfsson, Li & Raymond). AI can spread know-how, if people are taught to use it.
- **It is a legal duty.** Article 4 of the EU AI Act asks companies using AI to take measures for their staff's AI
  literacy. It applies since February 2025; later amendments soften the wording
  ([EU AI Act Service Desk](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-4)).

### What industrialisation teaches

Analogies are not proof. But every general purpose technology so far followed the same pattern, and it is usually the
people side that decides the pace.

| Then | Now | What the cockpit does |
|---|---|---|
| Factories swapped steam engines for electric motors and gained little. Productivity rose only once the shop floor was redesigned around electricity, decades later ([David, 1990](https://ideas.repec.org/p/cla/levarc/115.html)). | An LLM on top of an old process. | Every use case needs a process owner who changes the workflow, not only someone who runs the tool. |
| Factories first ran their own power plants, then bought electricity from utilities over a grid ([Carr, 2008](https://www.technologyreview.com/2008/02/19/221670/the-digital-utility/)). | Every division runs its own models, vendors and contracts. | Models and gateway become a group utility. What is built on top stays in the divisions. |
| Power loom weavers gained from new machines only once they had learned new skills on the job. It took decades before a market for those skills paid off ([Bessen, 2015](https://yalebooks.yale.edu/9780300195668/learning-by-doing)). | Licences are bought, training is not. | Five-hour baseline training before access, role-based training per shared component, a training KPI. |
| In Britain, output per worker grew from about 1790 to 1840 while real wages stood still: "Engels' pause" ([Allen, 2009](https://www.nuffield.ox.ac.uk/Users/Allen/engelspause.pdf); Crafts, 2020, finds the gap smaller). | Employees wonder who gets the saved time. | Say early what happens with saved time, agreed with the works council. Measure use, not individual performance. |
| Who gains from a technology is a choice, not a law of nature ([Acemoglu & Johnson, 2023](https://shapingwork.mit.edu/power-and-progress)). Automating people away is less valuable than making them more capable ([Brynjolfsson, 2022](https://www.amacad.org/publication/daedalus/turing-trap-promise-peril-human-artificial-intelligence)). | Use cases framed as headcount cuts. | Intake prefers use cases that augment people. They keep the know-how in the company and meet less resistance. |

One difference matters: AI is software. It needs no new factories, so the lag can be shorter than with electricity.
It is not zero, because the slow parts were always skills and processes, and those have not become faster.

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
companion project [llm-cascade-triage](https://github.com/ducnguyen2211-a11y/llm-cascade-triage).

## Assumptions

The savings figures depend on assumptions, which are written down in [`cockpit.py`](cockpit.py):

| Decision | Share of current run cost that is freed |
|---|---|
| Stop, Drop, Red line | 100 % |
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

- **Federated hub and spoke.** A small central AI team owns red lines, the LLM gateway, shared components and
  vendor contracts. Divisions own their use cases, priorities and measured value.
- **The paved road.** Teams that use the gateway and shared components get pre-approved security and privacy reviews,
  ready contracts and seed funding. Teams that go their own way may, but run every review themselves.
- **Rollout in three steps.** AI census in the first 90 days (no judging, no banning), quick wins in months 3–6,
  reuse and a quarterly portfolio review in months 6–12.

- **Intake, not surveys.** Divisions that want central support or funding send a request. The central AI team
  reviews it with the cockpit's pre-assessment and decides: approve a pilot, redirect to an existing solution or the
  group licence, ask for missing facts, or reject. Every request is logged, so the register stays current without a
  yearly census. A request without a baseline gets "needs info", because nobody could prove the benefit later.
- **Ask before you build.** Most duplicates happen because nobody knew the solution existed. The first step of a
  *New request* lets anyone ask the register in plain language. It is designed as **RAG** (retrieval-augmented
  generation): retrieve the matching register entries, then let an LLM answer only from them, with a link to each
  entry. The demo implements the retrieval step with keyword matching and shows the entries directly, so it runs
  without an API key. Production would retrieve by embeddings, which also handles other languages and loose wording.
  The AI only finds entries. It never decides funding, and it never shows a project the person asking may not see.
- **Keep the numbers honest.** A register is only as good as its upkeep. Every entry has an owner, and entries not
  confirmed for a quarter are flagged. Cost comes from the bill: all model calls run through the LLM gateway, tagged
  by project, so token use, cost per month and cost per active user are measured, not asked for. Active users come
  from logs. Value is measured against the baseline agreed before the pilot, or against a team that does not use the
  tool yet, and re-estimated in every quarterly review. An estimate that was never measured expires.
  The demo register shows both: entries not confirmed for 90 days are greyed out, and every entry shows its cost
  per active user, which often tells more than the monthly bill.

### Where this sits next to other disciplines

| Discipline | Its question | Relation to the cockpit |
|---|---|---|
| **Demand management / intake** | Which requests get money and people? | *New request* and the *Review queue* are the intake for AI requests |
| **AI governance** | Which AI do we run, with what risk, and who is accountable? | The register and the red lines (EU AI Act) |
| **Application portfolio management** | Which applications do we have, and what replaces what? | Duplicates and shared components, for AI only |
| **FinOps** | Do we spend efficiently? Who uses how much, at what unit cost? | Supplies cost and usage. It does not decide whether a project should exist |

In a real company the cockpit would read cost and usage from FinOps and SaaS management data, and write its decisions
back into the application portfolio and AI governance tools that are already in place.

Roles, processes, register fields, KPIs and risks are in **[docs/operating-model.md](docs/operating-model.md)**.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
python cockpit.py   # self-check of the decision rules
```

## Project structure

```
app.py                  Streamlit demo (seven views)
cockpit.py              Assessment logic: rule ladders for initiatives and embedded AI, EU AI Act class, duplicate leads
data/initiatives.csv    63 fictional initiatives across 6 divisions
data/embedded_ai.csv    20 fictional AI features inside licensed tools
data/requests.csv       6 fictional requests from divisions, for the review queue
docs/operating-model.md How to run this in a real company, including people and enablement
docs/roadmap.md         What the freed budget builds, in which order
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
- BCG (2025): [AI at Work: Momentum Builds, but Gaps Remain](https://www.bcg.com/publications/2025/ai-at-work-momentum-builds-but-gaps-remain) · BCG (2026): [AI is reshaping jobs faster than companies are reshaping work](https://www.bcg.com/press/3june2026-ai-reshaping-jobs-faster-than-companies-reshaping-work)
- Lee et al., Microsoft Research and Carnegie Mellon (2025): The Impact of Generative AI on Critical Thinking ([summary](https://www.theregister.com/2025/02/11/microsoft_study_ai_critical_thinking/))
- EU AI Act: [Article 4, AI literacy](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-4) · European Commission: [AI literacy Q&A](https://digital-strategy.ec.europa.eu/en/faqs/ai-literacy-questions-answers)
- Brynjolfsson (2022): [The Turing Trap](https://www.amacad.org/publication/daedalus/turing-trap-promise-peril-human-artificial-intelligence), Dædalus
- Acemoglu & Johnson (2023): [Power and Progress](https://shapingwork.mit.edu/power-and-progress)
- Bessen (2015): [Learning by Doing](https://yalebooks.yale.edu/9780300195668/learning-by-doing)
- Allen (2009): [Engels' pause](https://www.nuffield.ox.ac.uk/Users/Allen/engelspause.pdf), Explorations in Economic History · Crafts (2020): [Slow Real Wage Growth during the Industrial Revolution](https://repec.cepr.org/repec/cpr/ceprdp/DP14762.pdf)
- Carr (2008): The Big Switch ([MIT Technology Review on the book](https://www.technologyreview.com/2008/02/19/221670/the-digital-utility/))
- David (1990): [The Dynamo and the Computer](https://ideas.repec.org/p/cla/levarc/115.html)
- Brynjolfsson, Rock & Syverson (2021): [The Productivity J-Curve](https://www.nber.org/papers/w25148)

## What I learned

- **The rules were the easy part.** Writing a rule ladder took an afternoon. Deciding who owns the register, who may
  stop a project and what a division gets in return is where the real work is.
- **Cutting is not a strategy.** My first version only freed budget. A portfolio needs an answer to "and then what?",
  which became the [roadmap](docs/roadmap.md).
- **People were missing at first.** I wrote "people and process are 70 % of the problem" and then answered it with
  rules. The [people section](docs/operating-model.md#5-people-the-value-is-in-how-people-work) fixes that.
- **The shakiest assumption is value.** Every decision that uses estimated value would change with better data. That is
  why estimates only rank and measured value replaces them after three months.

## Limitations

- EU AI Act classes are simplified to four buckets and assigned by risk domain. A real assessment needs legal review per use case.
- The rule thresholds (20 % adoption, data readiness ≤ 2, value bands) are defaults to discuss, not universal truths.
- Value and cost per initiative are invented. In a real census they are the hardest data to get, and the most important
  ([how the census works](docs/operating-model.md#ai-census-where-the-numbers-come-from)).
- Two rules use estimated value, which the README itself calls unreliable. Estimates only rank pilots and expire after
  three months ([why](docs/operating-model.md#estimated-value-is-a-ranking-not-a-number)).
