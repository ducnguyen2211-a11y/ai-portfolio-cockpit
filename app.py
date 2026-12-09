"""AI Portfolio Cockpit – Fictiva Group (fictional case study).   streamlit run app.py"""
import zlib

import altair as alt
import pandas as pd
import streamlit as st

from cockpit import (AI_ACT, COST_FREED, NEEDS_AI, SCENARIOS, SHARED_COMPONENT, assess, assess_portfolio,
                     DEFAULT_TOOL, EMBEDDED_DECISIONS, GROUP_PLATFORM, find_leads, freed as freed_by,
                     load, load_embedded, roadmap)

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
.start { margin: 0 0 2.25rem; }
.eyebrow { font-size: .8125rem; font-weight: 600; letter-spacing: .02em; color: #1e3a2b; margin: 0 0 .35rem; }
.start-lede { font-size: 1.05rem; color: #1d1d1f; max-width: 62ch; margin: 0 0 1rem; text-wrap: pretty; }
.exs { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: .9rem; margin-bottom: .9rem; }
.ex { background: #f5f2ea; border-radius: 16px; padding: 1.1rem 1.15rem 1.2rem; display: flex; flex-direction: column; }
.exn { font-weight: 600; font-size: 1.02rem; margin: 0; letter-spacing: -0.01em; }
.exd { color: #6e6e73; font-size: .8125rem; margin: .1rem 0 .7rem; }
.ex dl { margin: 0; padding: 0; font-size: .875rem; }
.ex dt { color: #6e6e73; font-size: .75rem; margin: .45rem 0 0; padding: 0; }
.ex dd { margin: 0; padding: 0; font-weight: 600; }
.exq { color: #424245; font-size: .875rem; margin: .85rem 0 .5rem; flex: 1; text-wrap: pretty; }
.exv { font-size: 2rem; font-weight: 700; letter-spacing: -0.03em; margin: 0; line-height: 1.1; color: #1d1d1f;
       display: flex; align-items: center; gap: .55rem; }
.stage { background: #f5f2ea; border-radius: 16px; padding: 1rem 1.1rem 1.1rem; height: 100%; }
.stage b { display: block; font-size: 2rem; letter-spacing: -0.03em; line-height: 1.1; }
.stage .st-name { font-weight: 600; margin: 0 0 .2rem; }
.stage .gate { color: #6e6e73; font-size: .8125rem; margin: .6rem 0 0; text-wrap: pretty; }
.exv .dot { width: .8rem; height: .8rem; border-radius: 50%; flex: none; }
@media (max-width: 760px) { .exs { grid-template-columns: 1fr; } }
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
    return df


df = portfolio()
raw = load()
spend = df["monthly_cost_eur"].sum()
freed = df["cost_freed"].sum()
lo, hi = (freed_by(df.to_dict("records"), SCENARIOS[k]) for k in ("Conservative", "Optimistic"))
leads = find_leads(raw)

st.title("AI Portfolio Cockpit")
st.html('<p class="lede">Every division at Fictiva Group is building something with AI. '
        'This cockpit shows which of it should exist.</p>'
        '<p class="fine">Fictiva Group is fictional: 6 divisions, 25 brands, 40,000 employees, all data invented. '
        'The patterns reflect typical large-enterprise structures. EU AI Act classification is simplified '
        'and not legal advice.</p>')

tab_overview, tab_check, tab_cio, tab_dupes, tab_embedded, tab_matrix, tab_model = st.tabs(
    ["Portfolio", "Check your idea", "CIO view", "Duplicates", "AI inside bought tools", "Value vs data", "Operating model"])

# --- Portfolio -----------------------------------------------------------------
EXAMPLES = [("C02", "Q4: hardly anyone uses it after 8 weeks, and no value is measured."),
            ("F01", "Q6: another division already runs the same chatbot. Use theirs."),
            ("F09", "None of the nine questions stops it: clear value, good data, low risk.")]


def example_card(pid: str, why: str) -> str:
    i = df.set_index("id").loc[pid]
    use = f"{i.active_users / i.target_users:.0%} of {i.target_users:,} people"
    val = f"€{i.value_eur_month:,.0f} a month, " + ("measured" if i.value_measured == "yes" else "only estimated")
    rows = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in
                   [("Costs", f"€{i.monthly_cost_eur:,.0f} a month"), ("Used by", use), ("Value", val),
                    ("Data quality", f"{i.data_readiness} of 5")])
    return (f'<div class="ex"><p class="exn">{i["name"]}</p><p class="exd">{i.division}</p><dl>{rows}</dl>'
            f'<p class="exq">{why}</p><p class="exv"><span class="dot" style="background:{COLOR_OF[i.bucket]}"></span>'
            f'{i.label}</p></div>')


with tab_overview:
    st.html('<div class="start"><p class="eyebrow">New here? Start with three projects</p>'
            '<p class="start-lede">Every AI project gets the same six facts and the same nine questions. '
            'The first question that applies decides. Here is what that looks like:</p>'
            '<div class="exs">' + "".join(example_card(pid, why) for pid, why in EXAMPLES) + '</div>'
            '<p class="fine">Then try your own idea in <b>Check your idea</b>, or browse all 63 projects below.</p></div>')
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
    view = df[df.division.isin(div or df.division) & df.label.isin(dec or df.label)]
    if q:
        view = view[view[["name", "description", "capability", "brand"]].apply(
            lambda c: c.str.contains(q, case=False)).any(axis=1)]
    st.dataframe(
        view.assign(adoption=view.adoption * 100)[["name", "label", "reason", "division", "status", "adoption", "monthly_cost_eur", "value_eur_month",
              "value_measured", "data_readiness", "ai_act", "brand", "vendor"]],
        hide_index=True, use_container_width=True, height=420,
        column_config={**MONEY,
                       "name": st.column_config.TextColumn("Project", width="medium"),
                       "label": st.column_config.TextColumn("Decision", width="medium"),
                       "division": "Division", "brand": "Brand", "status": "Status", "vendor": "Vendor",
                       "data_readiness": st.column_config.NumberColumn("Data (1–5)"),
                       "adoption": st.column_config.ProgressColumn("Used by", min_value=0, max_value=100, format="%.0f %%"),
                       "ai_act": "EU AI Act risk", "value_measured": "Value measured",
                       "reason": st.column_config.TextColumn("Why", width="large")})
    st.caption(f"{len(view)} of {len(df)} projects. Hover a cell in the Why column to read the full reason.")

# --- Duplicates ----------------------------------------------------------------
with tab_dupes:
    st.markdown("Different divisions keep building the same capability, each with its own vendor. "
                "Each group below becomes one shared component. Divisions keep their own content and tone of voice.")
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
    st.markdown("SAP, ServiceNow, Salesforce, Adobe, Notion, Microsoft: every licensed tool now ships its own AI. "
                "It arrives with an update, often switched on, with its cost hidden in the contract. "
                "Nobody applied for it, so nobody registered it.")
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
    st.caption("Sorted by contract renewal. The renewal date is the moment to cancel, renegotiate or consolidate.")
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
    st.markdown("Top right is where the money should go: high value and data that is ready to use. "
                "The bottom holds expensive experiments with little value. Bubble size shows monthly cost.")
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

# --- Idea check ----------------------------------------------------------------
with tab_check:
    st.markdown("Have an AI idea? Answer six questions and get a recommendation before anyone starts building.")
    with st.form("idea", border=False):
        name = st.text_input("What's the idea?", "AI that summarizes our weekly sales dashboard")
        cap_opts = {"Chatbot for customers": "customer_chatbot", "Read documents (invoices, forms …)": "document_extraction",
                    "Generate texts": "content_generation", "Search internal knowledge": "knowledge_search",
                    "Sort or route emails and tickets": "email_triage", "Summarize a dashboard or report": "dashboard_summary",
                    "Screen job applicants": "cv_screening", "Assess creditworthiness": "credit_decision",
                    "Meeting notes, transcription, coding help": "meeting_assistant", "Something else": "other"}
        cap_label = st.selectbox("What kind of solution is it?", list(cap_opts), index=5)
        c = st.columns(2, gap="large")
        task_opts = {"Summarize or comment on numbers that already sit in tables": "reporting",
                     "Mostly known formats or patterns, a few exceptions": "rules_mostly",
                     "Understand or write free text": "language",
                     "Predict a number or outcome from historical data": "prediction",
                     "Generic productivity task many tools already solve": "commodity"}
        task = c[0].radio("What does the work actually involve?", list(task_opts))
        who_opts = {"Internal employees only, low stakes": "internal_low",
                    "Customers interact with it or see its output": "customer_facing",
                    "It influences decisions about applicants or employees": "hr_employment",
                    "It influences credit or financial decisions about people": "credit",
                    "It analyses employees' emotions": "emotion_workplace"}
        who = c[1].radio("Who is affected?", list(who_opts))
        c = st.columns(3, gap="large")
        value = c[0].number_input("Estimated value per month (€)", 0, 1_000_000, 1500, step=500,
                                  help="Extra revenue, avoided cost, or hours saved × hourly cost. Hours saved only count if the time goes into work that pays. If you can't estimate it, that's an answer too.")
        cost = c[1].number_input("Expected run cost per month (€)", 0, 200_000, 2000, step=500)
        data = c[2].select_slider("Data readiness", [1, 2, 3, 4, 5], 4,
                                  help="1 = data doesn't exist or is locked away, 5 = clean, accessible, owned")
        submitted = st.form_submit_button("Assess idea", type="primary")

    if submitted:
        cap = cap_opts[cap_label]
        task_key = "commodity" if cap == "meeting_assistant" else task_opts[task]
        idea = {"id": "NEW", "name": name, "capability": cap, "task_profile": task_key, "risk_domain": who_opts[who],
                "status": "Idea", "monthly_cost_eur": cost, "value_eur_month": value, "value_measured": "no",
                "target_users": 0, "active_users": 0, "data_readiness": data}
        r = assess(idea, leads.get(cap))
        bucket = BUCKET[r["decision"]]
        st.html(f'<div class="verdict"><span class="tag"><span class="dot" style="background:{COLOR_OF[bucket]}"></span>'
                f'{bucket}</span><h2>{LABEL[r["decision"]]}</h2><p>{r["reason"]}</p></div>')
        c = st.columns(3, gap="large")
        c[0].markdown(f"**Does it need AI?**  \n{r['needs_ai']}")
        c[1].markdown(f"**Right technique**  \n{r['ai_function']}")
        c[2].markdown(f"**EU AI Act: {r['ai_act']}**  \n{r['ai_act_reason']}")
        same = df[df.capability == cap]
        if cap != "other" and len(same):
            st.markdown(f"**Already in the register {len(same)} times.** Talk to these teams before building.")
            st.dataframe(same[["name", "division", "vendor", "label"]], hide_index=True, use_container_width=True,
                         column_config={"name": "Project", "division": "Division", "vendor": "Vendor",
                                        "label": "Decision"})
        if bucket == "Build":
            st.markdown("**Kill criteria for the pilot**, agreed before day one:\n"
                        "- At least 20 % of target users active after 8 weeks\n"
                        f"- At least €{value * 0.5:,.0f} measured value per month after 3 months (half the estimate)\n"
                        "- For LLM features: at least 90 % pass rate on the evaluation set before launch\n"
                        "- Miss one and the pilot stops or is redesigned. No extension by default.")

# --- CIO view -------------------------------------------------------------------
with tab_cio:
    em_all = pd.DataFrame(load_embedded())
    hist = pd.read_csv("data/history.csv")
    now = {"quarter": "Q4 2026", "initiatives": len(df), "spend_eur": spend,
           "value_measured_share": (df.value_measured == "yes").mean(),
           "open_red_lines": int((df.decision == "Red line").sum()), "embedded_found": len(em_all)}
    hist = pd.concat([hist, pd.DataFrame([now])], ignore_index=True)
    st.markdown("One page for the board: five numbers with their trend since the AI census started, and the list "
                "of decisions that only the CIO can take. Earlier quarters are invented, like all Fictiva data.")
    prev = hist.iloc[-2]
    k = st.columns(5)
    # delta_color: only measured value is good when it rises; red lines are bad; found counts are neutral
    for col, (field, label, fmt, dfmt, dcolor) in zip(k, [
            ("initiatives", "Own AI projects found", "{:,.0f}", "{:+,.0f}", "off"),
            ("embedded_found", "AI features in bought tools", "{:,.0f}", "{:+,.0f}", "off"),
            ("spend_eur", "AI spend per month", "€{:,.0f}", "{:+,.0f} €", "off"),
            ("value_measured_share", "Value measured", "{:.0%}", "{:+.0f} pts", "normal"),
            ("open_red_lines", "Open red lines", "{:,.0f}", "{:+,.0f}", "inverse")]):
        delta = (now[field] - prev[field]) * (100 if field == "value_measured_share" else 1)
        col.metric(label, fmt.format(now[field]), dfmt.format(delta) + " vs Q3",
                   delta_color=dcolor, chart_data=hist[field].tolist(), chart_type="line", border=True)
    st.caption("Rising counts are good news here: the census is still finding AI that was already running. "
               "The number to watch is value measured. It decides budget.")

    st.subheader("Needs my decision")
    soon = em_all[(em_all.renewal <= "2027-03") & em_all.decision.isin(["Disable", "Replace"])]
    stop = df[df.decision.isin(["Stop (zombie)", "Deprioritize"]) & (df.status != "Idea")]
    red = df[df.decision == "Red line"]
    bets = df[df.decision == "Strategic bet"]
    PILOT_BUDGET = 4000  # invented: run cost per month a strategic-bet pilot may spend before its stop date
    todo = pd.DataFrame([
        ("Red line: switch off or send to legal review", ", ".join(red.name), red.monthly_cost_eur.sum(), "Now"),
        ("Stop in the open: no use, no measured value", ", ".join(stop.name), stop.monthly_cost_eur.sum(), "This quarter"),
        ("Confirm one shared lead per duplicated capability",
         ", ".join(SHARED_COMPONENT[c] for c in leads), df[df.decision == "Merge"].cost_freed.sum(), "Next review"),
        ("Cancel or replace AI features at renewal", ", ".join(soon.feature + " (" + soon.tool + ")"), soon.monthly_cost_eur.sum(),
         "Before " + pd.to_datetime(soon.renewal.min()).strftime("%b %Y")),
        ("Approve pilot budget with a stop date", ", ".join(bets.name) + f": 3-month pilot, stops unless value is measured",
         PILOT_BUDGET * len(bets), "Next review"),
    ], columns=["Decision", "What it covers", "eur", "By when"])
    st.markdown("| Decision | What it covers | € per month at stake | By when |\n|---|---|--:|---|\n" + "\n".join(
        f"| **{d}** | {w} | {e:,.0f} | {t} |" for d, w, e, t in todo.itertuples(index=False)))

    st.subheader("Every project has a stage, every stage has a gate")
    stages = [("Idea", (df.status == "Idea").sum(), "To pilot: in the register, red-line check passed, a baseline metric agreed."),
              ("Pilot", (df.status == "Pilot").sum(), "To live: at least 20 % of intended users after 8 weeks, value measured against the baseline."),
              ("Live", (df.status == "Live").sum(), "To group-wide: Finance signs off the value, and a second division wants it."),
              ("To retire", df.decision.isin(["Stop (zombie)", "Deprioritize", "Red line"]).sum(),
               "A pilot with no decision after 6 months lands on the list above automatically.")]
    c = st.columns(4)
    for col, (name, n, gate) in zip(c, stages):
        col.html(f'<div class="stage"><p class="st-name">{name}</p><b>{n}</b><p class="gate">{gate}</p></div>')

    st.subheader("How divisions and countries report")
    st.markdown("""Nobody fills in a survey. Reporting hangs on processes that already exist:

| Trigger | Who asks | Rule |
|---|---|---|
| Budget request | Finance | No register entry, no budget |
| Buying AI software | Procurement | The order needs a register ID |
| Access to the AI platform | IT | Access is tied to a register ID |
| Privacy review | Data protection | Reviewed projects are entered automatically |
| Contract renewal | Procurement | Usage is checked before anything is renewed |

Cost and usage come from invoices, cloud bills and log-ins. Only what no system knows is reported by hand:
purpose, intended users, value assumption and baseline. Ten fields, five minutes. Value counts as *measured* only
once Finance signs it off. Every division and country has an AI champion who keeps its part of the register. The
first 90 days are an amnesty: whoever reports is not stopped for it.""")

    st.subheader("Selling the group assistant")
    g = df.set_index("id").loc["G06"]
    buy = df[(df.decision == "Buy") & (df.id != "G06")]
    cop = em_all.set_index("id").loc["E01"]
    idle = cop.licensed_users - cop.active_users
    st.markdown(f"""The group assistant is {cop.feature}, now in phase 1 with {cop.licensed_users:,} seats.
The case for the board is not "30 % more productivity". It is:

- **Lower risk.** People already use public chatbots, often with company data. A safe assistant replaces that; a ban would not.
- **One contract instead of many.** It replaces {len(buy)} tools that divisions bought on their own, worth €{buy.monthly_cost_eur.sum():,.0f} a month.
- **Proof before scale.** The €{g.value_eur_month:,.0f} a month is an estimate. Phase 2, a basic seat for all 40,000 employees,
  starts only once three use cases show measured results.

For employees it is "a chatbot with our data and without a bad conscience". Access comes after a five-hour course,
every department gets its five best tasks as ready-made templates, and usage data is never used to rate people,
agreed with the works council. Not everyone needs the expensive seat: of {cop.licensed_users:,} premium
{cop.feature} seats, {idle:,} are unused. Taking back seats after 60 days without use saves
€{idle * cop.monthly_cost_eur / cop.licensed_users:,.0f} a month.

**What is tracked:** weekly active users, how many are still active after 30 and 90 days, and how many different tasks
they use it for. Time saved counts only when the team says what the time went into.""")

# --- Operating model -----------------------------------------------------------
with tab_model:
    kept = df.decision.isin(["Scale (shared component)", "Go", "Strategic bet", "Fix data first"]).sum()
    vendors = df.vendor.replace({"": pd.NA, "In-house": pd.NA}).dropna().nunique()
    st.subheader("Federated, not centralized")
    st.markdown("In a group with autonomous divisions, central control gets bypassed. A small central team sets "
                "the red lines and offers reusable components. Divisions decide what to build.")
    kpis = st.container()
    with st.expander("Adjust the savings assumptions"):
        st.markdown("Stopped work frees its full cost. The other shares are estimates. The defaults are the base case; "
                    f"across a conservative and an optimistic set the saving ranges from €{lo:,.0f} to €{hi:,.0f} per month.")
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

#### Rollout
1. **Days 0–90, AI census.** Every initiative goes into the register. No judging, no banning.
2. **Months 3–6, quick wins.** LLM gateway live, a group AI assistant against shadow AI, first zombie projects stopped in the open.
3. **Months 6–12, reuse.** Shared components in the order of the roadmap below, baseline training for all users, AI champions in every division, quarterly portfolio review.
""")
    st.markdown("#### What the freed budget builds")
    st.html('<p class="fine">Proven value and ready data first, dependencies before spend. '
                'The chatbot has the highest spend but goes last: it needs knowledge search, and that data is not ready.</p>')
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
