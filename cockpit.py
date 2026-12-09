"""Assessment logic for the AI Portfolio Cockpit.

One function, `assess`, decides what should happen to an AI initiative. The same rules
run over the whole register (`assess_portfolio`) and over a single new idea in the demo.
Rules are applied in order, the first one that fires wins: a ladder from "must not
exist" down to "go".
"""
from __future__ import annotations

import csv
from datetime import date
from pathlib import Path

DATA = Path(__file__).parent / "data" / "initiatives.csv"

# --- Step 1: Does this even need AI? -----------------------------------------
NEEDS_AI = {
    "reporting": "No. The numbers are already in a table. A report does the job.",
    "rules_mostly": "Partly. Simple rules handle most cases, AI only the rest.",
    "language": "Yes. Reading or writing free text needs a language model.",
    "prediction": "Yes, but classic machine learning, not a chatbot.",
    "commodity": "Yes, but don't build it. Good products already exist.",
}
AI_FUNCTION = {  # which AI technique fits, by capability (fallback: by task profile)
    "customer_chatbot": "RAG (answers grounded in help articles) + evaluation set as launch gate",
    "knowledge_search": "Semantic search + RAG, respecting document permissions",
    "helpdesk_bot": "Rules for standard requests + RAG for the rest",
    "content_generation": "Text generation with brand style guide + LLM-as-a-judge quality check",
    "document_extraction": "OCR + LLM data extraction in a cascade, human review below confidence threshold",
    "email_triage": "Rules + small-LLM classification cascade",
    "content_moderation": "Rules + LLM classification, human review for borderline cases",
    "feedback_analysis": "LLM classification of free-text feedback",
    "regulatory_check": "LLM extraction + comparison against rule catalogue, expert decides",
    "contract_review": "LLM extraction + comparison against legal playbook, lawyer decides",
    "call_summary": "Speech-to-text + LLM summarization",
    "reporting": "BI dashboard / standard report",
    "prediction": "Classic machine learning (classification / regression)",
    "commodity": "Off-the-shelf SaaS with enterprise data protection",
    "language": "LLM",
    "rules_mostly": "Rules + LLM fallback cascade",
}

# --- Step 2: Risk under the EU AI Act (simplified, not legal advice) ----------
AI_ACT = {
    "emotion_workplace": ("Prohibited", "Reading employees' emotions at work is banned (Art. 5)"),
    "hr_employment": ("High", "AI that helps decide about applicants or staff is high-risk (Annex III)"),
    "credit": ("High", "AI that helps decide about loans is high-risk (Annex III)"),
    "customer_facing": ("Limited", "Customers must be told they are talking to AI"),
    "internal_low": ("Minimal", "No special duties. Staff need basic AI training"),
}

# Capabilities where several divisions should share one component instead of building their own.
SHARED_COMPONENT = {
    "customer_chatbot": "Shared Chatbot Component",
    "document_extraction": "Shared Document AI Component",
    "content_generation": "Shared Content Generation Pipeline",
    "knowledge_search": "Shared Knowledge Search",
    "email_triage": "Shared Triage Cascade",
}

# Share of today's monthly cost freed by each decision. Assumptions, see README.
COST_FREED = {"Red line": 1.0, "No AI needed": 0.9, "Stop (zombie)": 1.0, "Deprioritize": 1.0,
              "Merge": 0.6, "Buy": 0.5}
# Uncertain shares only; stopped work frees 100 % in every scenario.
SCENARIOS = {"Conservative": {"No AI needed": 0.7, "Merge": 0.35, "Buy": 0.25},
             "Base": {},
             "Optimistic": {"No AI needed": 1.0, "Merge": 0.8, "Buy": 0.7}}

DECISIONS = ["Scale (shared component)", "Go", "Strategic bet", "Fix data first", "Merge", "Buy",
             "No AI needed", "Stop (zombie)", "Deprioritize", "Red line"]

ADOPTION_FLOOR = 0.20  # below this share of target users, a live tool without measured value is a zombie


def value_score(value_eur_month: float) -> int:
    """Estimated monthly value in EUR -> 1..5."""
    return 1 + sum(value_eur_month >= t for t in (2_000, 5_000, 15_000, 40_000))


def adoption(i: dict) -> float | None:
    if i["status"] == "Idea" or not i["target_users"]:
        return None
    return i["active_users"] / i["target_users"]


def ai_function(i: dict) -> str:
    """Profile decides for no-AI / buy / classic ML; otherwise the capability picks the LLM technique."""
    tp = i["task_profile"]
    return AI_FUNCTION[tp] if tp in ("reporting", "commodity", "prediction") else AI_FUNCTION.get(i["capability"], AI_FUNCTION[tp])


def assess(i: dict, lead: str | None = None) -> dict:
    """Decide one initiative. `lead` = id of the initiative that leads its shared component."""
    risk, risk_reason = AI_ACT[i["risk_domain"]]
    vs, data = value_score(i["value_eur_month"]), i["data_readiness"]
    adopt = adoption(i)

    if risk in ("Prohibited", "High"):
        decision, why = "Red line", (f"{risk_reason}. Only allowed with strict checks and a human who decides. "
                                     "Change it so AI only assists, or stop.")
    elif i["task_profile"] == "reporting":
        decision, why = "No AI needed", "The numbers are already in a table. Improve the existing report instead."
    elif i["task_profile"] == "commodity":
        decision, why = "Buy", "Standard tools already do this. Use the group licence instead of building."
    elif adopt is not None and adopt < ADOPTION_FLOOR and i["value_measured"] != "yes":
        decision, why = "Stop (zombie)", (f"Only {adopt:.0%} of the intended users use it, and nobody can show a benefit. "
                                          "Stop and free the budget.")
    elif vs <= 2 and i["value_eur_month"] < 2 * i["monthly_cost_eur"]:
        decision, why = "Deprioritize", "It would cost about as much as it brings. Not worth it."
    elif lead and lead != i["id"]:
        decision, why = "Merge", (f"Another team already builds the {SHARED_COMPONENT[i['capability']]}. "
                                  "Use it and keep only your own content and tone.")
    elif data <= 2:
        decision, why = "Fix data first", "The data is not ready. AI on bad data gives wrong answers that sound right."
    elif i["status"] == "Idea" and vs >= 4:
        decision, why = "Strategic bet", "Could be big, but unproven. Run a short pilot with a fixed stop date."
    elif vs <= 2:
        decision, why = "Deprioritize", "The benefit is too small for what it costs."
    elif lead == i["id"]:
        decision, why = "Scale (shared component)", (f"The best of its kind. Turn it into the {SHARED_COMPONENT[i['capability']]} "
                                                     "for every division.")
    else:
        decision, why = "Go", "Clear benefit, good data, low risk. Build it."

    return {
        "decision": decision,
        "reason": why,
        "needs_ai": NEEDS_AI[i["task_profile"]],
        "ai_function": ai_function(i),
        "ai_act": risk,
        "ai_act_reason": risk_reason,
        "value_score": vs,
        "adoption": adopt,
        "cost_freed": i["monthly_cost_eur"] * COST_FREED.get(decision, 0.0),
    }


def find_leads(items: list[dict]) -> dict[str, str]:
    """For each shareable capability used by 2+ initiatives, pick the strongest one as lead."""
    leads = {}
    for cap in SHARED_COMPONENT:
        group = [i for i in items if i["capability"] == cap
                 and assess(i)["decision"] not in ("Red line", "Stop (zombie)")]
        if len(group) >= 2:
            best = max(group, key=lambda i: (i["value_measured"] == "yes", i["data_readiness"], i["value_eur_month"]))
            leads[cap] = best["id"]
    return leads


def freed(assessed: list[dict], overrides: dict | None = None) -> float:
    """Monthly cost freed across an assessed portfolio, with optional share overrides."""
    shares = {**COST_FREED, **(overrides or {})}
    return sum(i["monthly_cost_eur"] * shares.get(i["decision"], 0.0) for i in assessed)


def load() -> list[dict]:
    with DATA.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for k in ("monthly_cost_eur", "value_eur_month", "target_users", "active_users", "data_readiness"):
            r[k] = int(r[k] or 0)
    return rows


AS_OF = "2026-12-10"   # date of the fictional data; entries not confirmed for a quarter count as stale


def is_stale(i: dict) -> bool:
    return (date.fromisoformat(AS_OF) - date.fromisoformat(i["last_confirmed"])).days > 90


def cost_per_user(i: dict) -> float | None:
    return i["monthly_cost_eur"] / i["active_users"] if i["active_users"] else None


def assess_portfolio(items: list[dict] | None = None) -> list[dict]:
    items = items if items is not None else load()
    leads = find_leads(items)
    return [{**i, **assess(i, leads.get(i["capability"]))} for i in items]


# --- Embedded AI: features that arrive inside licensed tools -------------------
EMBEDDED = Path(__file__).parent / "data" / "embedded_ai.csv"
GROUP_PLATFORM = "Group AI platform"
# One default per capability. Cross-tool tasks belong on the group platform; the rest to the tool
# where data and workflow live. Capabilities not listed have no competing tool.
DEFAULT_TOOL = {
    "writing_assist": "Office Suite", "meeting_summary": "Office Suite", "image_generation": "Creative Suite",
    "knowledge_search": GROUP_PLATFORM, "customer_chatbot": GROUP_PLATFORM,
}
EMBEDDED_DECISIONS = ["Activate", "Pilot", "Replace", "Disable"]


def assess_embedded(e: dict) -> dict:
    """Decide one embedded AI feature: Activate, Pilot, Replace or Disable."""
    risk, risk_reason = AI_ACT[e["risk_domain"]]
    adopt = e["active_users"] / e["licensed_users"] if e["licensed_users"] else None
    default = DEFAULT_TOOL.get(e["capability"])

    if risk in ("Prohibited", "High"):
        decision, why = "Disable", (f"{risk_reason}. We are responsible, even though the vendor built it. "
                                    "Keep it off until it has been checked.")
    elif e["reviewed"] != "yes" and (e["trains_on_data"] != "no" or e["eu_data"] != "yes"):
        gaps = [g for g, bad in (("training on our data", e["trains_on_data"] != "no"),
                                 ("data staying in the EU", e["eu_data"] != "yes")) if bad]
        decision, why = "Disable", f"Switched on without a check. Keep it off until {' and '.join(gaps)} are clear."
    elif default and default != e["tool"]:
        decision, why = "Replace", (f"This task spans several tools. The {GROUP_PLATFORM} covers all of them."
                                    if default == GROUP_PLATFORM else
                                    f"The group already uses {default} for this. Don't pay twice.")
    elif e["monthly_cost_eur"] and e["status"] != "Pilot" and adopt is not None and adopt < ADOPTION_FLOOR:
        decision, why = "Disable", (f"Only {adopt:.0%} of the people who have it use it, at €{e['monthly_cost_eur']:,} a month. "
                                    f"Cancel when the contract renews ({e['renewal']}).")
    elif e["status"] == "Pilot" or not e["active_users"]:
        decision, why = "Pilot", f"Nobody has shown a benefit yet. Agree how to measure it and decide before renewal ({e['renewal']})."
    elif e["data_in_tool"] == "yes":
        decision, why = "Activate", "The work and its data are in this tool, so its own AI knows the most."
    else:
        decision, why = "Pilot", "Useful, but the data is elsewhere. Compare it with the group platform first."

    return {"decision": decision, "reason": why, "ai_act": risk, "adoption": adopt,
            "cost_per_active_user": e["monthly_cost_eur"] / e["active_users"] if e["active_users"] else None,
            "cost_freed": e["monthly_cost_eur"] if decision in ("Replace", "Disable") else 0}


def load_embedded() -> list[dict]:
    with EMBEDDED.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for k in ("licensed_users", "active_users", "monthly_cost_eur"):
            r[k] = int(r[k] or 0)
    return [{**r, **assess_embedded(r)} for r in rows]



# --- Product roadmap: what the freed budget builds -------------------------------
# Wave order is a product decision: value and data readiness first, dependencies second.
ROADMAP = [
    ("document_extraction", "Now", "Highest value, ready data, minimal risk, value already measured in most teams.",
     "Invoice and delivery note extraction for two divisions, human check below 90 % confidence",
     "Documents processed without manual touch"),
    ("email_triage", "Now", "Small and proven. Rules first, a small model second, a large model only when needed.",
     "Shared triage for support inboxes, routing rules per division",
     "Tickets routed correctly on first try"),
    ("knowledge_search", "Next", "Largest user base but weak data and no measured value. Fix the content first. "
     "The chatbot depends on it.", "Search over cleaned policy and product documents, with sources shown",
     "Questions answered without a ticket"),
    ("content_generation", "Next", "Many duplicates, moderate value. One pipeline with brand voice as configuration.",
     "Product texts for three brands with brand voice and legal check built in",
     "Texts published without rework"),
    ("customer_chatbot", "Later", "Highest spend, but needs knowledge search and CRM data first. EU AI Act "
     "transparency applies.", "Chatbot for one brand on top of knowledge search and a CRM connector",
     "Conversations resolved without an agent"),
]


def roadmap(assessed: list[dict] | None = None) -> list[dict]:
    """One row per shared component, with today's duplicates, spend and estimated value from the register."""
    assessed = assessed or assess_portfolio()
    rows = []
    for cap, wave, why, mvp, metric in ROADMAP:
        same = [i for i in assessed if i["capability"] == cap]
        rows.append({"component": SHARED_COMPONENT[cap], "wave": wave, "teams_today": len(same),
                     "divisions": len({i["division"] for i in same}),
                     "spend_today": sum(i["monthly_cost_eur"] for i in same),
                     "value_estimate": sum(i["value_eur_month"] for i in same),
                     "measured": sum(i["value_measured"] == "yes" for i in same),
                     "data_readiness": round(sum(i["data_readiness"] for i in same) / len(same), 1),
                     "why": why, "mvp": mvp, "north_star": metric})
    return rows


# --- CSM case: the same account seen from the vendor side ----------------------
HEALTH_WEIGHTS = {"adoption": 0.30, "measured_value": 0.25, "stakeholders": 0.20, "governance_fit": 0.15,
                  "sentiment": 0.10}


def health_score(signals: dict) -> int:
    """Account health 0..100 from signals in 0..1. Below 50 at risk, 70 and above healthy."""
    return round(100 * sum(w * signals[k] for k, w in HEALTH_WEIGHTS.items()))


def csm_account(tool: str = "CRM Suite") -> dict:
    """Fictiva as a customer of one vendor: AI revenue, what is at risk, health today."""
    feats = [e for e in load_embedded() if e["tool"] == tool]
    arr = 12 * sum(e["monthly_cost_eur"] for e in feats)
    at_risk = 12 * sum(e["monthly_cost_eur"] for e in feats if e["decision"] in ("Replace", "Disable"))
    licensed = [e for e in feats if e["licensed_users"]]
    today = {
        "adoption": sum(e["active_users"] for e in licensed) / sum(e["licensed_users"] for e in licensed),
        "measured_value": 0.0,                      # no feature has a measured business metric yet
        "stakeholders": 2 / 5,                      # Sales Ops and Customer Service; not AI team, procurement, works council
        "governance_fit": sum(e["decision"] not in ("Replace", "Disable") for e in feats) / len(feats),
        "sentiment": 0.6,                           # assumption
    }
    return {"features": feats, "arr": arr, "at_risk": at_risk, "signals": today, "health": health_score(today)}


# --- Ask the register: does this already exist? -----------------------------------
# The retrieval step of a RAG design. ponytail: word overlap plus a synonym list stands in for embedding search;
# production would retrieve by embeddings and let an LLM answer from the retrieved entries, citing them.
CONCEPTS = {
    "chatbot": "chatbot bot assistant chat faq conversation",
    "return": "return retour refund",
    "meeting": "meeting call transcri minutes notes recap podcast",
    "invoice": "invoice bill receipt expense",
    "document": "document pdf form contract delivery customs extract",
    "search": "search find knowledge wiki question q&a answer policy archive",
    "text": "text write writer copy content description article headline newsletter",
    "email": "email mail ticket inbox rout triage complaint sort",
    "forecast": "forecast predict demand eta",
    "image": "image picture photo visual design",
    "summary": "summar recap digest commentary report",
    "code": "code coding developer programming",
    "hiring": "cv applicant candidate recruit hiring job",
    "price": "price pricing markdown discount",
    "customer": "customer shopper reader client",
}
STOP = set("a an the for of to and or in on with that our we us my it is are be can some something tool ai "
           "do does have has already any there which who what".split())


def _concepts(text: str) -> set[str]:
    words = {w for w in "".join(c if c.isalnum() or c == "&" else " " for c in text.lower()).split() if w not in STOP}
    found = {k for k, syn in CONCEPTS.items() for w in words for root in syn.split() if w.startswith(root)}
    return found | {w.rstrip("s") for w in words if len(w) > 3}


def ask_register(query: str, initiatives: list[dict], embedded: list[dict], top: int = 8) -> list[dict]:
    """Entries that match a plain-language question, best first. Empty if nothing fits."""
    q = _concepts(query)
    if not q:
        return []
    hits = []
    for kind, rows, title in (("Own project", initiatives, "name"), ("Built into software", embedded, "feature")):
        for r in rows:
            doc = _concepts(" ".join([r[title], r.get("tool", ""), r["description"], r["capability"].replace("_", " ")]))
            score = len(q & doc) + 0.5 * len(q & _concepts(r[title]))   # a match in the title counts extra
            if score >= 1:
                hits.append({**r, "kind": kind, "title": r[title], "score": score})
    hits.sort(key=lambda h: -h["score"])
    best = hits[0]["score"] if hits else 0
    return [h for h in hits if h["score"] >= best / 2][:top]


# --- Requests: divisions ask, the central team reviews ---------------------------
REQUESTS = Path(__file__).parent / "data" / "requests.csv"
ACTIONS = ["Approve pilot", "Redirect", "Needs info", "Reject"]
EXPECTED_ACTION = {"Go": "Approve pilot", "Scale (shared component)": "Approve pilot", "Strategic bet": "Approve pilot",
                   "Merge": "Redirect", "Buy": "Redirect", "No AI needed": "Redirect", "Fix data first": "Needs info",
                   "Deprioritize": "Reject", "Stop (zombie)": "Reject", "Red line": "Reject"}
VALUE_LEVEL = {1: 1_000, 2: 3_000, 3: 10_000, 4: 25_000}  # by how many people have the problem; rules need only the order


def load_requests() -> list[dict]:
    with REQUESTS.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["reach"] = int(r["reach"])
    return rows


def infer_facts(name: str, portfolio: list[dict]) -> dict:
    """The divisions describe a problem. The facts the rules need come from the most similar projects in the
    register; the reviewer can correct them."""
    hit = next(iter(ask_register(name, portfolio, [])), None)
    cap = hit["capability"] if hit else "other"
    same = [p for p in portfolio if p["capability"] == cap] if hit else []
    if not same:
        return {"capability": cap, "task_profile": "language", "risk_domain": "internal_low", "data_readiness": 3,
                "monthly_cost_eur": 2_000}
    common = lambda k: max({p[k] for p in same}, key=lambda v: sum(p[k] == v for p in same))
    return {"capability": cap, "task_profile": common("task_profile"), "risk_domain": common("risk_domain"),
            "data_readiness": sorted(p["data_readiness"] for p in same)[len(same) // 2],
            "monthly_cost_eur": sorted(p["monthly_cost_eur"] for p in same)[len(same) // 2]}


def assess_request(req: dict, portfolio: list[dict], leads: dict[str, str], facts: dict | None = None) -> dict:
    """Pre-assessment for the reviewer: inferred facts, the rule outcome, what is missing, the suggested action."""
    f = facts or infer_facts(req["name"], portfolio)
    idea = {"id": req["id"], "name": req["name"], "status": "Idea", "value_eur_month": VALUE_LEVEL[req["reach"]],
            "value_measured": "no", "target_users": 0, "active_users": 0, **f}
    if idea["capability"] == "meeting_assistant":
        idea["task_profile"] = "commodity"
    r = {**idea, **assess(idea, leads.get(idea["capability"]))}
    missing = [k for k in ("metric", "baseline") if not req.get(k, "").strip()]
    expected = EXPECTED_ACTION[r["decision"]]
    if missing and expected == "Approve pilot":
        expected = "Needs info"
    return {**r, "facts": f, "missing": missing, "expected_action": expected}


if __name__ == "__main__":  # self-check
    p = {r["id"]: r for r in assess_portfolio()}
    assert len(p) == 63
    assert p["G10"]["ai_act"] == "Prohibited" and p["G10"]["decision"] == "Red line"
    assert p["P01"]["decision"] == p["G01"]["decision"] == "Red line"
    assert p["M04"]["decision"] == "No AI needed"            # KPI commentary on structured data
    assert p["C02"]["decision"] == "Stop (zombie)"           # trend radar, 8 % adoption
    assert p["L01"]["decision"] == "Scale (shared component)" and p["G02"]["decision"] == "Merge"
    assert p["F16"]["decision"] == "Buy"
    assert p["F10"]["decision"] == "Fix data first"
    assert p["F13"]["decision"] == "Strategic bet"
    assert p["P04"]["decision"] == "Go"
    assert p["M07"]["decision"] == "Deprioritize"            # AI travel articles: poor ROI
    assert all(r["decision"] in DECISIONS for r in p.values())
    e_rows, i_rows = load_embedded(), list(p.values())
    ids = lambda q: [h["id"] for h in ask_register(q, i_rows, e_rows)]
    assert "F01" in ids("customer chatbot for returns")
    assert {"E02", "F16"} <= set(ids("something that summarizes meetings"))
    assert "C06" in ids("read invoices automatically") and ids("zzz qqq") == []
    assert ask_register("our sales team spends an hour a day sorting customer emails", i_rows, [])[0]["capability"] == "email_triage"
    stale = {i["id"] for i in load() if is_stale(i)}
    assert "C02" in stale and "F01" not in stale              # zombie unconfirmed since spring, flagship confirmed
    assert cost_per_user({"monthly_cost_eur": 6500, "active_users": 5200}) == 1.25
    lead_of = find_leads(load())
    q = {r["id"]: assess_request(r, i_rows, lead_of) for r in load_requests()}
    assert q["R-011"]["decision"] == "Merge" and q["R-012"]["decision"] == "Red line"
    assert q["R-014"]["decision"] == "No AI needed" and q["R-015"]["decision"] == "Merge"
    assert q["R-013"]["missing"] == ["baseline"] and q["R-013"]["expected_action"] == "Needs info"
    lo, base, hi = (freed(list(p.values()), SCENARIOS[k]) for k in SCENARIOS)
    assert lo < base < hi and base == sum(r["cost_freed"] for r in p.values())
    print(f"freed/month: {lo:,.0f} | {base:,.0f} | {hi:,.0f}")
    from collections import Counter
    print(Counter(r["decision"] for r in p.values()).most_common())
    e = {r["id"]: r for r in load_embedded()}
    assert e["E13"]["decision"] == "Disable" and e["E13"]["ai_act"] == "High"   # candidate ranking
    assert e["E04"]["decision"] == e["E18"]["decision"] == "Disable"          # on by default, unreviewed
    assert e["E09"]["decision"] == "Replace" and e["E07"]["decision"] == "Replace"  # group platform
    assert e["E03"]["decision"] == e["E16"]["decision"] == "Replace"          # second tool, same capability
    assert e["E17"]["decision"] == e["E11"]["decision"] == "Disable"          # paid, under 20 % use
    assert e["E19"]["decision"] == e["E20"]["decision"] == "Pilot"
    assert e["E01"]["decision"] == e["E08"]["decision"] == e["E12"]["decision"] == "Activate"
    print(Counter(r["decision"] for r in e.values()).most_common(), sum(r["cost_freed"] for r in e.values()))
    r = roadmap()
    assert [x["wave"] for x in r] == ["Now", "Now", "Next", "Next", "Later"] and r[0]["value_estimate"] == 179_000
    a = csm_account()
    assert a["arr"] == 146_400 and a["at_risk"] == 60_000 and a["health"] < 50
    assert health_score(dict.fromkeys(HEALTH_WEIGHTS, 1.0)) == 100
    print(f"CSM account: ARR {a['arr']:,} | at risk {a['at_risk']:,} | health {a['health']}")
    print("OK")
