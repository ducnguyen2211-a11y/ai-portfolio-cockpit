"""AI Portfolio Cockpit – Fictiva Group (fictional case study).   streamlit run app.py"""
import datetime as dt
import zlib

import altair as alt
import pandas as pd
import streamlit as st

from cockpit import (AI_ACT, COST_FREED, NEEDS_AI, SCENARIOS, SHARED_COMPONENT, assess, assess_portfolio,
                     DEFAULT_TOOL, EMBEDDED_DECISIONS, GROUP_PLATFORM, ask_register, find_leads, freed as freed_by,
                     load, load_embedded, roadmap, ACTIONS, cost_per_user, is_stale, assess_request, infer_facts, load_requests)

BUCKET = {
    "Scale (shared component)": "Build", "Go": "Build", "Strategic bet": "Build",
    "Merge": "Consolidate", "Buy": "Consolidate",
    "Fix data first": "Rework", "No AI needed": "Rework",
    "Stop (zombie)": "Stop", "Deprioritize": "Stop", "Red line": "Stop",
}
BUCKETS = ["Build", "Consolidate", "Rework", "Stop"]
COLORS = ["#1e3a2b", "#8fa98a", "#d9b56a", "#b4623b"]  # same palette as report and carousel; shapes carry identity too
SHAPES = ["circle", "square", "triangle-up", "cross"]   # second encoding, color is never alone
COLOR_OF = dict(zip(BUCKETS, COLORS))
# Plain labels for readers; the rule names in cockpit.py stay unchanged.
LABEL = {"Scale (shared component)": "Build as shared", "Go": "Build", "Strategic bet": "Pilot", "Merge": "Merge",
         "Buy": "Buy", "Fix data first": "Fix data first", "No AI needed": "No AI needed", "Stop (zombie)": "Stop",
         "Deprioritize": "Drop", "Red line": "Red line"}
FONT = "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI Variable Text', 'Segoe UI', sans-serif"
color = alt.Color("bucket:N", scale=alt.Scale(domain=BUCKETS, range=COLORS),
                  legend=alt.Legend(title=None, orient="top", labelFontSize=13))
shape = alt.Shape("bucket:N", scale=alt.Scale(domain=BUCKETS, range=SHAPES), legend=alt.Legend(title=None, orient="top"))
MONEY = {c: st.column_config.NumberColumn(label, format="localized") for c, label in
         [("monthly_cost_eur", "Cost / mo (€)"), ("value_eur_month", "Est. value / mo (€)")]}

st.set_page_config(page_title="AI Portfolio Cockpit · Fictiva Group", page_icon=":material/radar:", layout="wide")
st.html("""<style>
[data-testid="stMainBlockContainer"] { max-width: 1180px; padding-top: 3.5rem; }
[data-testid="stHeader"] { background: rgba(255,255,255,.72); backdrop-filter: saturate(180%) blur(20px); }
h1 { letter-spacing: -0.028em; line-height: 1.05; }
h2, h3 { letter-spacing: -0.018em; }
h4 { letter-spacing: -0.01em; }
p, li { line-height: 1.55; }
.lede { font-size: 1.3rem; line-height: 1.4; letter-spacing: -0.012em; color: #1d1d1f; max-width: 52ch; margin: .25rem 0 .75rem; }
.fine { font-size: .8125rem; color: #6e6e73; max-width: 75ch; }
.muted { color: #6e6e73; }
[data-testid="stMetricLabel"] p { color: #6e6e73; font-size: .8125rem; letter-spacing: .005em; }
[data-testid="stMetricValue"] { letter-spacing: -0.02em; font-variant-numeric: tabular-nums; }
[data-testid="stMetricDelta"] { font-size: .8125rem; }
.stTabs [data-baseweb="tab-list"] { gap: 1.75rem; border-bottom: 1px solid #e5e5ea; margin-bottom: 1.5rem; }
.stTabs [data-baseweb="tab"] { padding: .9rem 0; font-size: .9375rem; color: #6e6e73; }
.stTabs [aria-selected="true"] { color: #1d1d1f; }
.stTabs [data-baseweb="tab-highlight"] { background: #1d1d1f; height: 2px; }
.stTabs [data-baseweb="tab-border"] { display: none; }
table { font-variant-numeric: tabular-nums; }
th { font-weight: 600; }
::selection { background: rgba(0,113,227,.18); }
.verdict { padding: 1.5rem 0 1.25rem; border-top: 1px solid #e5e5ea; margin-top: .5rem; }
.verdict .tag { display: inline-flex; align-items: center; gap: .45rem; font-size: .8125rem; color: #6e6e73; }
.verdict .dot { width: .55rem; height: .55rem; border-radius: 50%; }
.verdict h2 { margin: .35rem 0 .4rem; padding: 0; font-size: 2rem; }
.verdict p { max-width: 65ch; margin: 0; }
.cluster-meta { color: #6e6e73; font-size: .875rem; margin: -.4rem 0 .75rem; }
</style>""")


def chart(c):
    return (c.configure(font=FONT).configure_view(stroke=None)
            .configure_axis(labelColor="#6e6e73", titleColor="#6e6e73", titleFontWeight=400, labelFontSize=12,
                            titleFontSize=12, domainColor="#d2d2d7", tickColor="#d2d2d7", gridColor="#f0f0f3")
            .configure_legend(labelColor="#1d1d1f", symbolSize=160, symbolStrokeWidth=0))


@st.cache_data
def portfolio() -> pd.DataFrame:
    df = pd.DataFrame(assess_portfolio())
    df["bucket"] = df["decision"].map(BUCKET)
    df["label"] = df["decision"].map(LABEL)
    # ponytail: text so the grey Styler shows "–" for unused tools; sorts as text, fine for 63 rows
    df["cost_per_user"] = [f"€{c:,.2f}" if (c := cost_per_user(i)) is not None else "–" for i in df.to_dict("records")]
    df["stale"] = [is_stale(i) for i in df.to_dict("records")]
    return df


df = portfolio()
NEXT_STEP = {
    "Build": "Eligible for seed funding and the shared components. Agree stop criteria before day one.",
    "Build as shared": "Eligible for seed funding. Build it once for every division that needs it.",
    "Pilot": "Seed funding for a 3-month pilot with a stop date. No extension without measured value.",
    "Merge": "No separate budget. You get access to the existing solution and keep your own content.",
    "Buy": "No build budget. Request seats on the group licence instead.",
    "Fix data first": "Funding goes to the data work first. Submit again once data quality is 3 or higher.",
    "No AI needed": "Handed to the BI team. A report solves this faster and cheaper.",
    "Drop": "Not funded. Submit again with a stronger value case.",
    "Stop": "Not funded. Submit again once there is a measured use.",
    "Red line": "Goes to legal and privacy review first. No funding until it is cleared.",
}
st.session_state.setdefault("requests", load_requests())   # demo: lives in this browser session
raw = load()
spend = df["monthly_cost_eur"].sum()
freed = df["cost_freed"].sum()
lo, hi = (freed_by(df.to_dict("records"), SCENARIOS[k]) for k in ("Conservative", "Optimistic"))
leads = find_leads(raw)

st.title("AI Portfolio Cockpit")
st.html('<p class="lede">Every division at Fictiva Group is building something with AI. '
        'This cockpit shows which of it should exist.</p>'
        '<p class="fine">Fictional company, invented data, deliberately simplified. The point: everyone wants AI, but it only pays off in the right places. EU AI Act classification simplified, not legal advice.</p>')

tab_review, tab_request, tab_overview, tab_dupes, tab_embedded, tab_matrix, tab_model = st.tabs(
    ["Review queue", "New request", "Portfolio", "Duplicates", "AI in SAP, Microsoft & co.", "Value vs data",
     "Operating model"])

# --- Portfolio -----------------------------------------------------------------
with tab_overview:
    in_clusters = df["capability"].isin(leads).sum()
    k = st.columns(5)
    k[0].metric("AI initiatives", len(df), f"{(df.status == 'Live').sum()} live, {(df.status == 'Pilot').sum()} pilots",
                delta_color="off", delta_arrow="off")
    k[1].metric("AI spend per month", f"€{spend:,.0f}")
    k[2].metric("Value measured", f"{(df.value_measured == 'yes').mean():.0%}", "of initiatives",
                delta_color="off", delta_arrow="off")
    k[3].metric("Built more than once", in_clusters, f"across {len(leads)} capabilities",
                delta_color="off", delta_arrow="off")
    k[4].metric("Budget to free per month", f"€{freed:,.0f}", f"{lo / spend:.0%} to {hi / spend:.0%} of spend",
                delta_color="normal", delta_arrow="off",
                help="Depends on assumptions. Adjust them in the Operating model tab.")

    st.subheader("Recommendation by division")
    bars = (alt.Chart(df).mark_bar(cornerRadiusEnd=4, stroke="white", strokeWidth=2)
            .encode(x=alt.X("count():Q", title="Initiatives", axis=alt.Axis(tickMinStep=1)),
                    y=alt.Y("division:N", title=None, sort="-x", axis=alt.Axis(domain=False, ticks=False, labelPadding=8, labelOverlap=False)),
                    color=color, order=alt.Order("bucket_order:Q"),
                    tooltip=["division", "bucket", alt.Tooltip("count():Q", title="projects")])
            .transform_calculate(bucket_order=f"indexof({BUCKETS}, datum.bucket)"))
    st.altair_chart(chart(bars.properties(height=300)), use_container_width=True)

    st.subheader("AI register")
    f = st.columns([1, 1, 2])
    div = f[0].multiselect("Division", sorted(df.division.unique()), placeholder="All divisions")
    dec = f[1].multiselect("Decision", list(dict.fromkeys(LABEL.values())), placeholder="All decisions")
    q = f[2].text_input("Search", placeholder="Chatbot, invoice, HR …")
    reg = df
    view = reg[reg.division.isin(div or reg.division) & reg.label.isin(dec or reg.label)]
    if q:
        view = view[view[["name", "description", "capability", "brand"]].apply(
            lambda c: c.str.contains(q, case=False)).any(axis=1)]
    cols = ["name", "label", "reason", "division", "status", "adoption", "monthly_cost_eur", "cost_per_user",
            "value_eur_month", "value_measured", "last_confirmed", "data_readiness", "ai_act", "brand", "vendor"]
    grey = lambda row: ["color: #a1a1a6"] * len(row) if view.stale[row.name] else [""] * len(row)
    st.dataframe(
        view.assign(adoption=view.adoption * 100)[cols].style.apply(grey, axis=1),
        hide_index=True, use_container_width=True, height=420,
        column_config={**MONEY,
                       "name": st.column_config.TextColumn("Project", width="medium"),
                       "label": st.column_config.TextColumn("Decision", width="medium"),
                       "division": "Division", "brand": "Brand", "status": "Status", "vendor": "Vendor",
                       "data_readiness": st.column_config.NumberColumn("Data (1–5)"),
                       "adoption": st.column_config.ProgressColumn("Used by", min_value=0, max_value=100, format="%.0f %%"),
                       "ai_act": "EU AI Act risk", "value_measured": "Value measured",
                       "cost_per_user": st.column_config.TextColumn("€ per active user",
                                                                    help="Monthly cost divided by active users"),
                       "last_confirmed": st.column_config.DateColumn("Last confirmed",
                                                                     help="Grey: not confirmed by its owner for over 90 days"),
                       "reason": st.column_config.TextColumn("Why", width="large")})
    st.caption(f"{len(view)} of {len(reg)} projects. {int(view.stale.sum())} in grey: not confirmed by their owner "
               "for over 90 days, so their numbers are not reliable.")

# --- Duplicates ----------------------------------------------------------------
with tab_dupes:
    st.markdown("Same capability, built several times. Each group becomes one shared component.")
    for cap, lead in sorted(leads.items(), key=lambda kv: -(df.capability == kv[0]).sum()):
        g = df[df.capability == cap]
        vendors = g.vendor.replace("", pd.NA).dropna().nunique()
        with st.container(border=True):
            st.markdown(f"#### {SHARED_COMPONENT[cap]}")
            st.html(f'<p class="cluster-meta">Built {len(g)} times in {g.division.nunique()} divisions with '
                    f'{vendors} vendors. Proposed lead: {df.set_index("id").loc[lead, "name"]}.</p>')
            st.dataframe(g[["name", "division", "brand", "vendor", "monthly_cost_eur", "label"]],
                         hide_index=True, use_container_width=True,
                         column_config={**MONEY, "name": "Project", "division": "Division",
                                        "brand": "Brand", "vendor": "Vendor", "label": "Decision"})

# --- Embedded AI ---------------------------------------------------------------
CAP_LABEL = {"writing_assist": "Writing help", "meeting_summary": "Meeting summaries",
             "knowledge_search": "Knowledge search", "customer_chatbot": "Customer agent",
             "image_generation": "Image generation", "sales_assist": "Sales emails", "ticket_summary": "Ticket summaries",
             "ticket_routing": "Ticket routing", "erp_assistant": "ERP questions", "invoice_matching": "Invoice matching",
             "cv_screening": "Applicant ranking", "hr_job_ads": "Job ads", "document_qa": "PDF questions",
             "agent_builder": "Agent builder", "forecasting": "Revenue forecast"}
with tab_embedded:
    em = pd.DataFrame(load_embedded())
    em["capability_label"] = em.capability.map(CAP_LABEL)
    em_spend, em_freed = em.monthly_cost_eur.sum(), em.cost_freed.sum()
    unreviewed = ((em.status == "On by default") & (em.reviewed != "yes")).sum()
    st.markdown("Every licensed tool now ships its own AI, often switched on by an update. Nobody applied for it.")
    k = st.columns(4)
    k[0].metric("AI features in licensed tools", len(em), f"across {em.tool.nunique()} tools", delta_color="off", delta_arrow="off")
    k[1].metric("Switched on without review", unreviewed, "came with an update", delta_color="off", delta_arrow="off")
    k[2].metric("Embedded AI spend per month", f"€{em_spend:,.0f}", f"on top of €{spend:,.0f} for own initiatives",
                delta_color="off", delta_arrow="off")
    k[3].metric("Unused or duplicate per month", f"€{em_freed:,.0f}", f"{em_freed / em_spend:.0%} of embedded spend",
                delta_color="normal", delta_arrow="off")

    st.subheader("Who does what: capability by tool")
    emb_color = alt.Color("decision:N", scale=alt.Scale(domain=EMBEDDED_DECISIONS, range=[COLORS[0], COLORS[2], COLORS[1], COLORS[3]]),
                          legend=alt.Legend(title=None, orient="top", labelFontSize=13))
    emb_shape = alt.Shape("decision:N", scale=alt.Scale(domain=EMBEDDED_DECISIONS, range=[SHAPES[0], SHAPES[2], SHAPES[1], SHAPES[3]]),
                          legend=alt.Legend(title=None, orient="top"))
    tools = sorted(em.tool.unique())
    caps = em.groupby("capability_label").size().sort_values(ascending=False).index.tolist()
    grid = (alt.Chart(em).mark_point(filled=True, size=420, opacity=0.95, stroke="white", strokeWidth=1.5)
            .encode(x=alt.X("tool:N", title=None, sort=tools, axis=alt.Axis(orient="top", labelAngle=-30, labelPadding=6, grid=True, ticks=False, domain=False)),
                    y=alt.Y("capability_label:N", title=None, sort=caps, axis=alt.Axis(grid=True, ticks=False, domain=False, labelPadding=8, labelLimit=240)),
                    color=emb_color, shape=emb_shape,
                    tooltip=["feature", "tool", "decision", "reason", "pricing",
                             alt.Tooltip("monthly_cost_eur:Q", title="cost €/mo", format=",.0f"),
                             alt.Tooltip("adoption:Q", title="adoption", format=".0%")]))
    st.altair_chart(chart(grid.properties(height=520)), use_container_width=True)
    st.markdown("**Rule of thumb:** embedded AI wins where data and workflow live in one tool, like ticket summaries in the "
                "service platform. A central platform wins where the task spans tools, like knowledge search across wiki, "
                "drives and CRM. One default per capability: "
                + ", ".join(f"{CAP_LABEL[c].lower()} → {t}" for c, t in DEFAULT_TOOL.items()) + ".")

    st.subheader("Register and renewal calendar")
    st.dataframe(em.sort_values("renewal")[["renewal", "tool", "feature", "pricing", "status", "monthly_cost_eur",
                                            "adoption", "cost_per_active_user", "decision", "reason"]],
                 hide_index=True, use_container_width=True, height=420,
                 column_config={"renewal": "Renewal", "tool": "Tool", "feature": "AI feature", "pricing": "Pricing",
                                "status": "Status", "decision": "Decision",
                                "monthly_cost_eur": st.column_config.NumberColumn("Cost / mo (€)", format="localized"),
                                "adoption": st.column_config.ProgressColumn("Adoption", min_value=0, max_value=1, format="percent"),
                                "cost_per_active_user": st.column_config.NumberColumn("€ per active user", format="%.0f"),
                                "reason": st.column_config.TextColumn("Why", width="large")})
    with st.expander("How embedded AI is assessed"):
        st.markdown(
            "Rules are applied in order. The first match wins.\n\n"
            "1. **Disable**: high-risk or prohibited under the EU AI Act. The company is the deployer, even if the vendor built it.\n"
            "2. **Disable**: switched on without review while training on company data or EU processing is unclear\n"
            f"3. **Replace**: another tool, or the {GROUP_PLATFORM}, is the default for this capability\n"
            "4. **Disable**: paid, and under 20 % of licensed users use it. Cancel at renewal.\n"
            "5. **Pilot**: no proven use yet. Agree a metric before the renewal date.\n"
            "6. **Activate**: data and workflow live in this tool\n\n"
            "Every quarter, release notes of the main vendors are checked. A new AI feature that is on by default "
            "stays off until it has passed rules 1 and 2.")

# --- Value matrix --------------------------------------------------------------
with tab_matrix:
    st.markdown("Top right: high value, ready data. Bubble size: monthly cost.")
    m = df.assign(x=df.data_readiness + df.id.map(lambda s: (zlib.crc32(s.encode()) % 100) / 100 * 0.5 - 0.25),
                  size=df.monthly_cost_eur.clip(lower=300))
    scatter = (alt.Chart(m).mark_point(filled=True, opacity=0.85, stroke="white", strokeWidth=1.5)
               .encode(x=alt.X("x:Q", title="Data readiness (1 = unusable, 5 = clean and accessible)",
                               scale=alt.Scale(domain=[0.5, 5.5]), axis=alt.Axis(values=[1, 2, 3, 4, 5], grid=False)),
                       y=alt.Y("value_eur_month:Q", title="Estimated value per month (€, log scale)",
                               scale=alt.Scale(type="log", domain=[200, 200_000]), axis=alt.Axis(format="~s")),
                       size=alt.Size("size:Q", legend=None, scale=alt.Scale(range=[60, 900])),
                       color=color, shape=shape,
                       tooltip=["name", "division", alt.Tooltip("label:N", title="decision"),
                                alt.Tooltip("value_eur_month:Q", title="value €/mo", format=",.0f"),
                                alt.Tooltip("monthly_cost_eur:Q", title="cost €/mo", format=",.0f"),
                                alt.Tooltip("data_readiness:Q", title="data readiness")]))
    st.altair_chart(chart(scatter.properties(height=520).interactive()), use_container_width=True)

# --- Review queue: the central AI team decides --------------------------------
records = df.to_dict("records")
STATUS_OF = {"Approve pilot": "Approved", "Redirect": "Redirected", "Needs info": "Needs info", "Reject": "Rejected"}
with tab_review:
    reqs = st.session_state.requests
    pre = {r["id"]: assess_request(r, records, leads, r.get("facts")) for r in reqs}
    open_ids = [r["id"] for r in reqs if r["status"] in ("New", "Needs info")]
    st.markdown(f"Requests from the divisions. **{len(open_ids)} open.**")
    st.dataframe(pd.DataFrame([{
        "ID": r["id"], "Submitted": r["submitted"], "Request": r["name"], "Division": r["division"],
        "Risk": pre[r["id"]]["ai_act"],
        "Similar projects": int((df.capability == pre[r["id"]]["capability"]).sum()) if pre[r["id"]]["capability"] != "other" else 0,
        "Missing": ", ".join(pre[r["id"]]["missing"]) or "–", "Status": r["status"]} for r in reversed(reqs)]),
        hide_index=True, use_container_width=True,
        column_config={"Request": st.column_config.TextColumn(width="large")})

    if open_ids:
        by_id = {r["id"]: r for r in reqs}
        rid = st.selectbox("Open a request", open_ids, format_func=lambda i: f"{i} · {by_id[i]['name']}")
        req = by_id[rid]
        f0 = req.get("facts") or infer_facts(req["name"], records)
        task_label = {"reporting": "Explains numbers from reports", "rules_mostly": "Reads standard documents",
                      "language": "Reads or writes free text", "prediction": "Predicts numbers",
                      "commodity": "Everyday office work"}
        risk_label = {"internal_low": "Only our own team", "customer_facing": "Customers",
                      "hr_employment": "Applicants or staff", "credit": "Loan or payment decisions",
                      "emotion_workplace": "Employees' emotions"}
        with st.expander("Facts the rules used, taken from similar projects. Correct them if needed."):
            c = st.columns(3)
            f = {**f0,
                 "task_profile": c[0].selectbox("The work", list(task_label), list(task_label).index(f0["task_profile"]),
                                                format_func=task_label.get, key=f"task_{rid}"),
                 "risk_domain": c[1].selectbox("Who is affected", list(risk_label), list(risk_label).index(f0["risk_domain"]),
                                               format_func=risk_label.get, key=f"risk_{rid}"),
                 "data_readiness": c[2].select_slider("Data quality", [1, 2, 3, 4, 5], f0["data_readiness"],
                                                      key=f"data_{rid}")}
        if f != f0:
            req["facts"] = f
        r = assess_request(req, records, leads, f)
        label = LABEL[r["decision"]]
        st.html(f'<div class="verdict"><h2>{label}</h2><p>{r["reason"]}</p></div>')
        c = st.columns(3, gap="large")
        c[0].markdown(f"**Does it need AI?**  \n{r['needs_ai']}")
        c[1].markdown(f"**Right technique**  \n{r['ai_function']}")
        c[2].markdown(f"**EU AI Act: {r['ai_act']}**  \n{r['ai_act_reason']}")
        st.markdown(f"**Success metric:** {req['metric'] or '–'}  \n**Today:** {req['baseline'] or '–'}")
        if r["missing"]:
            st.warning(f"Missing: {', '.join(r['missing'])}. Without a baseline nobody can prove the benefit later.")
        same = df[df.capability == r["capability"]]
        if r["capability"] != "other" and len(same):
            st.markdown(f"**Similar projects in the register: {len(same)}**")
            st.dataframe(same[["name", "division", "status", "label"]], hide_index=True, use_container_width=True,
                         column_config={"name": "Project", "division": "Division", "status": "Status", "label": "Decision"})

        with st.form(f"decide_{rid}", border=False):
            act = st.radio("Your decision", ACTIONS, index=ACTIONS.index(r["expected_action"]), horizontal=True)
            note = st.text_area("Reply to the division", NEXT_STEP[label], height=80)
            why = st.text_input("Why do you decide differently from the recommendation?",
                                help="Only needed when your decision differs. These notes show where the rules need work.")
            if st.form_submit_button("Save decision", type="primary"):
                if act != r["expected_action"] and not why.strip():
                    st.error("Add a reason when you decide differently.")
                else:
                    req.update(status=STATUS_OF[act], note=note.strip(), override=why.strip())
                    st.rerun()

# --- New request: what the divisions see ----------------------------------------
with tab_request:
    st.markdown("#### 1. Does it already exist?")
    ask = st.text_input("Describe what you need in your own words", placeholder="e.g. a chatbot that answers return questions",
                        help="Retrieval step of a RAG design. The demo uses keyword matching.")
    if ask:
        hits = ask_register(ask, records, load_embedded())
        if not hits:
            st.markdown("No match. Go to step 2.")
        else:
            best = hits[0]
            where = best.get("tool") or best["division"]
            lead = leads.get(best["capability"])
            st.markdown(f"**{len(hits)} matches.** Best match: **{best['title']}** ({where}, {best['status'].lower()})."
                        + (f" The group is turning this into the **{SHARED_COMPONENT[best['capability']]}**, led by "
                           f"{df.set_index('id').loc[lead, 'name']}. Ask to join before building your own."
                           if lead and best["capability"] in SHARED_COMPONENT else
                           " Talk to its owner before building your own."))
            st.dataframe(pd.DataFrame([{"Match": h["title"], "Type": h["kind"], "Where": h.get("tool") or h["division"],
                                        "Status": h["status"], "Decision": LABEL.get(h["decision"], h["decision"]),
                                        "What it does": h["description"]} for h in hits]),
                         hide_index=True, use_container_width=True,
                         column_config={"What it does": st.column_config.TextColumn(width="large")})

    st.markdown("#### 2. Request support or funding")
    with st.form("idea", border=False, clear_on_submit=True):
        name = st.text_input("What problem do you want to solve?",
                             placeholder="e.g. our sales team spends an hour a day sorting customer emails")
        c = st.columns(2, gap="large")
        division = c[0].selectbox("Which division?", sorted(df.division.unique()))
        reach_opts = {"A few people": 1, "One team": 2, "A whole department": 3, "Customers or several departments": 4}
        reach = c[1].selectbox("Who has the problem?", list(reach_opts), index=1)
        baseline = c[0].text_input("How big is it today?", placeholder="e.g. about 25 hours a week",
                                   help="The starting point. Without it, nobody can prove the benefit later.")
        metric = c[1].text_input("How will you know it worked?", placeholder="e.g. hours spent on sorting per week")
        if st.form_submit_button("Send request", type="primary"):
            if not name.strip():
                st.error("Describe the problem first.")
            else:
                rid = f"R-{len(st.session_state.requests) + 10:03d}"
                st.session_state.requests.append({
                    "id": rid, "submitted": dt.date.today().isoformat(), "name": name.strip(), "division": division,
                    "metric": metric.strip(), "baseline": baseline.strip(), "reach": reach_opts[reach],
                    "status": "New", "note": "", "mine": True})
                st.session_state.sent = rid
                st.rerun()

    if st.session_state.get("sent"):
        st.success(f"**{st.session_state.sent}** is with the central AI team. You'll hear back within 10 working days.")
    mine = [r for r in st.session_state.requests if r.get("mine")]
    if mine:
        st.markdown("**Your requests**")
        st.dataframe(pd.DataFrame([{"ID": r["id"], "Request": r["name"], "Status": r["status"], "Reply": r["note"] or "–"}
                                   for r in mine]),
                     hide_index=True, use_container_width=True,
                     column_config={"Reply": st.column_config.TextColumn(width="large")})
    st.caption("Demo: requests stay in this browser session. Switch to the Review queue to decide on them.")

# --- Operating model -----------------------------------------------------------
with tab_model:
    kept = df.decision.isin(["Scale (shared component)", "Go", "Strategic bet", "Fix data first"]).sum()
    vendors = df.vendor.replace({"": pd.NA, "In-house": pd.NA}).dropna().nunique()
    st.subheader("Federated, not centralized")
    st.markdown("Divisions decide what to build. A small central team sets red lines and offers shared components.")
    kpis = st.container()
    with st.expander("Adjust the savings assumptions"):
        st.markdown(f"Stopped work frees its full cost, the rest are estimates. Range: €{lo:,.0f} to €{hi:,.0f} a month.")
        a = st.columns(3, gap="large")
        shares = {"Merge": a[0].slider("Merge: cost freed", 0, 100, int(COST_FREED["Merge"] * 100), 5, format="%d%%",
                                       help="Divisions keep content and tone, so part of the cost stays."),
                  "Buy": a[1].slider("Buy: cost freed", 0, 100, int(COST_FREED["Buy"] * 100), 5, format="%d%%",
                                     help="A group license replaces build and run cost, but costs money itself."),
                  "No AI needed": a[2].slider("No AI needed: cost freed", 0, 100, int(COST_FREED["No AI needed"] * 100), 5,
                                              format="%d%%", help="A BI report still costs something.")}
    freed = freed_by(df.to_dict("records"), {k: v / 100 for k, v in shares.items()})
    b = kpis.columns(4)
    b[0].metric("Initiatives", f"{len(df)} → {kept + 1}", "plus one group license for commodity tools",
                delta_color="off", delta_arrow="off")
    b[1].metric("AI spend per month", f"€{spend - freed:,.0f}", f"-{freed / spend:.0%} from €{spend:,.0f}",
                delta_color="inverse", delta_arrow="off")
    b[2].metric("Value measured", f"{(df.value_measured == 'yes').mean():.0%} → 100%", "required for budget",
                delta_color="off", delta_arrow="off")
    b[3].metric("LLM vendors", f"{vendors} → 2", "framework contracts via one gateway",
                delta_color="off", delta_arrow="off")

    st.markdown("""
#### Who does what

| | Hub: small central AI team | Spokes: divisions and brands |
|---|---|---|
| Decides | Red lines (EU AI Act, privacy), technical standards | Which use cases, priority, budget |
| Provides | LLM gateway, shared components, templates, vendor contracts | Domain knowledge, data, product owners |
| Owns | Portfolio transparency (this register) | Measured value of their use cases |

#### The paved road
Teams that use the gateway and shared components get pre-approved security and privacy reviews, ready vendor
contracts and seed funding. Teams that go their own way can, but they run every review themselves.
Incentives do the work a ban would not.

#### Why value shows up late
Working faster is not the same as selling more. In Denmark, workers using AI chatbots reported saving about 3 % of
their time, with no measurable effect on earnings or hours. Factories took decades to gain from electricity, because
the gains came only once they redesigned the shop floor around it. So the review tracks adoption first, measured value
after three to twelve months, and asks one question every time: what is the saved time used for?

#### People make the value
The tool is the easy part. Only about a third of employees feel adequately trained, and those with at least five hours
of training use AI far more. So access to the group assistant comes with a five-hour baseline course (which also covers
the AI literacy duty in Article 4 of the EU AI Act), every shared component comes with training in the real workflow,
and every use case says up front where the saved time goes. Electricity paid off once factories were redesigned and
workers had learned new skills, not when the motor was swapped.

#### Keeping the numbers honest
Every number in this cockpit is an estimate until it is measured, and it goes stale. So the register needs upkeep:

- **One owner per entry.** Entries not confirmed for a quarter are flagged. No owner, no budget.
- **Cost from the bill, not from a form.** All model calls run through the LLM gateway, tagged by project. Tokens,
  cost per month and cost per active user come from there automatically. Licence seats come from the vendor portal.
- **Use from telemetry.** Active users and calls per week come from logs, not from surveys.
- **Value against a baseline.** The starting point is agreed before the pilot. After three months: compare with the
  baseline, or with a team that does not use the tool yet. Hard numbers where they exist (handling time, error rate,
  share solved without an agent), otherwise a short user survey, clearly marked as soft.
- **Re-estimate every quarter.** Value and cost are reviewed in the portfolio review. An estimate that was never
  measured expires.

#### Rollout
1. **Days 0–90, AI census.** Every initiative goes into the register. No judging, no banning.
2. **Months 3–6, quick wins.** LLM gateway live, a group AI assistant against shadow AI, first zombie projects stopped in the open.
3. **Months 6–12, reuse.** Shared components in the order of the roadmap below, baseline training for all users, AI champions in every division, quarterly portfolio review.
""")
    st.markdown("#### What the freed budget builds")
    st.dataframe(pd.DataFrame(roadmap(df.to_dict("records")))[
                     ["wave", "component", "teams_today", "spend_today", "value_estimate", "data_readiness", "mvp", "north_star"]],
                 hide_index=True, use_container_width=True,
                 column_config={"wave": "Wave", "component": "Shared component", "teams_today": "Teams today",
                                "spend_today": st.column_config.NumberColumn("Spend / mo (€)", format="localized"),
                                "value_estimate": st.column_config.NumberColumn("Est. value / mo (€)", format="localized"),
                                "data_readiness": st.column_config.NumberColumn("Data (1–5)", format="%.1f"),
                                "mvp": "MVP", "north_star": "North star metric"})
    with st.expander("How the recommendation works"):
        st.markdown("Rules are applied in order. The first match wins.\n\n"
                    "1. **Red line**: banned or high-risk under the EU AI Act (decisions about people)\n"
                    "2. **No AI needed**: the answer is already in a report\n"
                    "3. **Buy**: a standard tool does it. One licence for the whole group\n"
                    "4. **Stop**: under 20 % of intended users after 8 weeks, and no measured value\n"
                    "5. **Drop**: the benefit barely covers the cost\n"
                    "6. **Merge**: another team already built the same\n"
                    "7. **Fix data first**: data quality of 2 or lower\n"
                    "8. **Pilot**: big chance, unproven. Short pilot with a stop date\n"
                    "9. **Build**: clear value, good data, low risk. *Build as shared* if other teams need it too\n\n"
                    "Task profiles: " + "; ".join(f"*{k}*: {v}" for k, v in NEEDS_AI.items()) + "\n\n"
                    "Risk classes: " + "; ".join(f"*{v[0]}*: {v[1]}" for v in AI_ACT.values()))
