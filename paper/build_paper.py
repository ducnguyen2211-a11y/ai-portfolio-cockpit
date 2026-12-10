"""Builds paper/whitepaper.html, a short AI value report with one big number per page. Print to PDF with a browser.

Run from the repo root:  python paper/build_paper.py
"""
import pathlib
import sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from cockpit import SCENARIOS, SHARED_COMPONENT, assess_portfolio, freed, load_embedded  # noqa: E402

# ---------------------------------------------------------------- numbers from the Fictiva test case
A = assess_portfolio()
SPEND = sum(i["monthly_cost_eur"] for i in A)
LO, HI = (freed(A, SCENARIOS[k]) for k in ("Conservative", "Optimistic"))
BUCKET = {"Scale (shared component)": "Build", "Go": "Build", "Strategic bet": "Build",
          "Merge": "Consolidate", "Buy": "Consolidate", "Fix data first": "Rework", "No AI needed": "Rework",
          "Stop (zombie)": "Stop", "Deprioritize": "Stop", "Red line": "Stop"}
BUCKETS = Counter(BUCKET[i["decision"]] for i in A)
DUPES = sum(i["capability"] in SHARED_COMPONENT for i in A)
E = load_embedded()
UNREVIEWED = sum(e["status"] == "On by default" and e["reviewed"] == "no" for e in E)
assert (len(A), SPEND, BUCKETS["Build"], DUPES, UNREVIEWED) == (63, 149_400, 19, 29, 3)

BLUE = "#1e3a2b"
COLORS = {"Build": BLUE, "Consolidate": "#8fa98a", "Rework": "#d9b56a", "Stop": "#b4623b"}
pct = lambda x: f"{x * 100:.0f}"

SOURCES = [
    ("Zylo (2026), SaaS Management Index", "https://zylo.com/news/2026-saas-management-index"),
    ("Gartner (2024), poll on GenAI in software products, via Accounting Today", "https://accountingtoday.com/news/80-of-software-vendors-to-offer-gen-ai-by-2026-up-from-1-last-year-says-gartner-poll"),
    ("Gartner (2025), 40 % of enterprise apps will feature AI agents by 2026", "https://www.gartner.com/en/newsroom/press-releases/2025-08-26-gartner-predicts-40-percent-of-enterprise-apps-will-feature-task-specific-ai-agents-by-2026-up-from-less-than-5-percent-in-2025"),
    ("BCG (2024), Where's the Value in AI?", "https://media-publications.bcg.com/BCG-Wheres-the-Value-in-AI.pdf"),
    ("McKinsey (2025), The state of AI in 2025", "https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai-2025"),
    ("Gartner (2024), 30 % of GenAI projects abandoned after proof of concept", "https://www.gartner.com/en/newsroom/press-releases/2024-07-29-gartner-predicts-30-percent-of-generative-ai-projects-will-be-abandoned-after-proof-of-concept-by-end-of-2025"),
    ("RAND (2024), The Root Causes of Failure for AI Projects", "https://www.rand.org/pubs/research_reports/RRA2680-1.html"),
    ("UK Government Digital Service (2025), Microsoft 365 Copilot Experiment", "https://www.gov.uk/government/publications/microsoft-365-copilot-experiment-cross-government-findings-report"),
    ("Brynjolfsson, Li & Raymond (2025), Generative AI at Work, Quarterly Journal of Economics", "https://www.nber.org/papers/w31161"),
    ("Cui, Demirer, Jaffe, Musolff, Peng & Salz (2025), The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers, Management Science", "https://pubsonline.informs.org/doi/10.1287/mnsc.2025.00535"),
    ("Makridakis, Spiliotis & Assimakopoulos (2022), M5 accuracy competition, International Journal of Forecasting", "https://econpapers.repec.org/RePEc:eee:intfor:v:38:y:2022:i:4:p:1346-1364"),
    ("Noy & Zhang (2023), Experimental evidence on the productivity effects of generative AI, Science", "https://economics.mit.edu/sites/default/files/inline-files/Noy_Zhang_1_0.pdf"),
    ("UK Department for Business and Trade (2025), Copilot pilot evaluation", "https://www.gov.uk/government/publications/microsoft-365-copilot-pilot-dbt-evaluation-report"),
    ("Humlum & Vestergaard (2025), Large Language Models, Small Labor Market Effects", "https://bfi.uchicago.edu/working-paper/large-language-models-small-labor-market-effects/"),
    ("BetterUp Labs and Stanford Social Media Lab (2025), AI-generated workslop, Harvard Business Review", "https://www.betterup.com/workslop"),
    ("Brynjolfsson, Jin & McElheran (2021), The Power of Prediction: Predictive Analytics, Workplace Complements, and Business Performance", "https://digitaleconomy.stanford.edu/publication/the-power-of-prediction-predictive-analytics-workplace-complements-and-business-performance"),
    ("BCG (2025), AI at Work: Momentum Builds, but Gaps Remain", "https://www.bcg.com/publications/2025/ai-at-work-momentum-builds-but-gaps-remain"),
    ("BCG (2026), AI is reshaping jobs faster than companies are reshaping work", "https://www.bcg.com/press/3june2026-ai-reshaping-jobs-faster-than-companies-reshaping-work"),
    ("David (1990), The Dynamo and the Computer, American Economic Review", "https://ideas.repec.org/p/cla/levarc/115.html"),
    ("Brynjolfsson, Rock & Syverson (2021), The Productivity J-Curve", "https://www.nber.org/papers/w25148"),
    ("EU AI Act, Article 4: AI literacy", "https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-4"),
]


def bar(parts, total):
    """One 100 % bar with a 2px surface gap and direct labels."""
    out, x = ['<svg viewBox="0 0 640 90" width="640" style="max-width:100%;height:auto" xmlns="http://www.w3.org/2000/svg">'], 0.0
    for name, n in parts:
        w = n / total * 640
        out.append(f'<rect x="{x + 1:.1f}" y="4" width="{w - 2:.1f}" height="40" rx="20" fill="{COLORS[name]}"/>'
                   f'<text x="{x + 6:.1f}" y="70" font-size="18" font-weight="800" fill="#1b1f1a">{n}</text>'
                   f'<text x="{x + 6:.1f}" y="88" font-size="12" fill="#5f5b54">{name}</text>')
        x += w
    return "".join(out) + "</svg>"


def jcurve():
    base = 140
    pts = [(30, base), (120, base + 34), (210, base + 40), (290, base + 6), (380, base - 46), (500, base - 92),
           (650, base - 108)]
    d = "M" + " C".join([f"{pts[0][0]},{pts[0][1]}"] + [
        f"{(a[0] + b[0]) / 2},{a[1]} {(a[0] + b[0]) / 2},{b[1]} {b[0]},{b[1]}" for a, b in zip(pts, pts[1:])])
    return (f'<svg viewBox="0 0 680 220" width="680" style="max-width:100%;height:auto" xmlns="http://www.w3.org/2000/svg">'
            f'<line x1="30" x2="670" y1="{base}" y2="{base}" stroke="#f4eee2" stroke-opacity=".45" stroke-dasharray="3 6"/>'
            f'<path d="{d}" fill="none" stroke="#f4eee2" stroke-width="5" stroke-linecap="round"/>'
            f'<text x="40" y="{base + 72}" font-size="16" fill="#f4eee2" fill-opacity=".8">First: new processes, skills, data</text>'
            f'<text x="440" y="{base - 122}" font-size="16" fill="#f4eee2" fill-opacity=".8">Then: the gain</text>'
            f'<text x="670" y="{base - 10}" font-size="13" fill="#f4eee2" fill-opacity=".6" text-anchor="end">before</text></svg>')


def page(cls, body, src="", n=None):
    return (f'<section class="p {cls}">{body}'
            f'<div class="foot"><span>{src}</span><span>{n or ""}</span></div></section>')


def hero(num, text, cls=""):
    return f'<div class="hero {cls}"><b>{num}</b><span>{text}</span></div>'


def support(*items):
    return f'<div class="support{" three" if len(items) == 3 else ""}">' + "".join(f'<div><b>{n}</b><span>{t}</span></div>' for n, t in items) + "</div>"


def head(tag, title, sub=""):
    return (f'<p class="pill">{tag}</p><h2>{title}</h2>' + (f'<p class="sub">{sub}</p>' if sub else ""))


# Cover profile: drop a square photo at paper/img/profile.jpg; until then the initials show.
LINKEDIN = "https://www.linkedin.com/in/duc-nguyen-ngoc-"
PHOTO = ROOT / "paper" / "img" / "profile.jpg"
AVATAR = ('<img class="avatar" src="img/profile.jpg" alt="Duc Nguyen">' if PHOTO.exists()
          else '<div class="avatar">DN</div>')

P = []
P.append(page("cover", f"""
  <div class="grow"></div>
  <div class="cover-top"><p class="pill">AI Value Report 2026</p><p class="pill ghost">4-minute read</p></div>
  <h1>Which AI <em>should</em> exist?</h1>
  <p class="lead">Companies have more AI than ever.<br>Where it fits, it pays off.<br>The hard part is finding where.</p>
  <div class="grow"></div>
  <div class="cover-bottom">{AVATAR}<p class="byline">Duc Nguyen<span>Product Lead</span>
  <a href="{LINKEDIN}">{LINKEDIN.removeprefix("https://www.")}</a></p></div>
""", "Based on published research. The test case uses a fictional company and is deliberately simplified."))

P.append(page("", head("01 · The situation", "AI is <em>everywhere.</em>")
    + hero("305", "apps run by the average company.<br>Most of them now ship their own AI.")
    + support(("70&nbsp;%+", "of software vendors build GenAI into their products by 2026"),
              ("40&nbsp;%", "of enterprise apps will have AI agents by end of 2026, up from under 5&nbsp;%"))
    + '<p class="punch">Most AI isn\'t a project.<br>It arrives with the next update.</p>',
    "Zylo 2026 · Gartner 2024 · Gartner 2025 (forecasts)", 2))

P.append(page("", head("02 · The problem", "Value is <em>nowhere.</em>")
    + hero("74&nbsp;%", "of companies see no tangible value from AI yet.")
    + support(("39&nbsp;%", "see any effect on profit at all.<br>The other 61&nbsp;% see none."),
              ("30&nbsp;%", "of GenAI projects expected to be dropped after the pilot"))
    + '<p class="punch">Why AI projects fail most often:<br>nobody understood the problem first.</p>',
    "BCG 2024 · McKinsey 2025 · Gartner 2024 · RAND 2024", 3))

P.append(page("blue", head("03 · The paradox", "Faster is <em>not</em> better.")
    + hero("26&nbsp;min", "saved per day, reported by 20,000 UK civil servants<br>using an AI assistant.")
    + support(("But", "a UK ministry pilot found no evidence that the saved time raised productivity"),
              ("And", "in Denmark, across 11 office jobs:<br>no effect on pay or hours"))
    + '<p class="punch">The time is saved.<br>It just doesn\'t show up anywhere.</p>',
    "UK GDS 2025 · UK DBT 2025 · Humlum &amp; Vestergaard 2025", 4))

P.append(page("", head("04 · The catch", "More output is <em>not</em> better work.")
    + hero("40&nbsp;%", "of US desk workers received AI “workslop” last month.<br>Looks polished, says little.")
    + support(("~2&nbsp;h", "to deal with each piece of it"), ("$186", "lost per employee, per month"))
    + '<p class="punch">Ten emails written faster help nobody<br>if someone has to read and fix them.</p>',
    "BetterUp Labs and Stanford Social Media Lab, Harvard Business Review 2025 (survey, self-reported)", 5))

P.append(page("", head("05 · The missing piece", "Nobody planned for the <em>saved time.</em>")
    + hero("66&nbsp;%", "of regular AI users get little or no guidance<br>on what to do with the time they save.")
    + support(("36&nbsp;%", "feel properly trained in AI"), ("5&nbsp;h", "of training, after which regular use rises sharply"))
    + '<p class="punch">Licences are bought in a day.<br>Skills take months.</p>',
    "BCG AI at Work 2025 and 2026", 6))

P.append(page("blue", head("06 · We've seen this before", "Electricity took <em>40 years.</em>",
                           "Factories swapped steam engines for electric motors<br>and gained almost nothing for decades.<br>"
                           "The jump came once they rebuilt the factory around the new power.")
    + f'<div class="grow"></div><div class="chart">{jcurve()}</div><div class="grow"></div>'
    + '<p class="punch">AI on an old process is just a new motor.<br>Value comes from redesigning the work.</p>',
    "David 1990 · Brynjolfsson, Rock &amp; Syverson 2021 (J-curve, schematic)", 7))

P.append(page("", head("07 · The good news", "Where it fits, AI <em>works.</em>",
                       "GenAI for service, code and writing, machine learning for forecasts.<br>Each pays off in the right place.")
    + hero("15&nbsp;%", "more customer issues solved per hour<br>by 5,000 support agents with an AI assistant.")
    + support(("26&nbsp;%", "more coding tasks completed by 4,867 developers, mostly newer hires"),
              ("20&nbsp;%+", "more accurate sales forecasts with machine learning, on 42,840 Walmart series"),
              ("40&nbsp;%", "less time on writing tasks, with 18&nbsp;% better quality"))
    + '<p class="punch">AI is worth the investment.<br>It just has to go to the right places.</p>',
    "Brynjolfsson, Li &amp; Raymond 2025 · Cui et al. 2025 · Makridakis et al. 2022 · Noy &amp; Zhang 2023", 8))

RULES = [("Red line", "Banned or high-risk under the EU AI Act?"),
         ("No AI needed", "Numbers already in a table? A report is cheaper."),
         ("Buy", "Meeting notes, transcription? One licence for all."),
         ("Stop", "Under 20 % of users after 8 weeks? End it."),
         ("Drop", "Low value? Not worth building."),
         ("Merge", "Another team built the same? Join them."),
         ("Fix data first", "Bad data? AI will be confidently wrong."),
         ("Pilot", "Big chance, unproven? Short pilot with a stop date."),
         ("Build", "Clear value, good data, low risk? Go.")]
P.append(page("", head("08 · The fix", "Nine questions for <em>every</em> AI project.",
                       "Asked in order. The first yes decides.<br>Each one fits in a sentence.")
    + '<ol class="rules">' + "".join(f"<li><b>{r}</b><span>{t}</span></li>" for r, t in RULES) + "</ol>",
    "Derived from Gartner, RAND, BCG and the EU AI Act. Thresholds are starting points.", 9))

# ---------------------------------------------------------------- how the approach works, shown on the Fictiva case
BY_ID = {i["id"]: i for i in A}


def case(pid, verdict, question):
    i = BY_ID[pid]
    val = f"€{i['value_eur_month']:,} a month, " + ("measured" if i["value_measured"] == "yes" else "only estimated")
    rows = [("Costs", f"€{i['monthly_cost_eur']:,} a month"), ("Value", val),
            ("Data quality", f"{i['data_readiness']} of 5")]
    return (f'<div class="case"><p class="cname">{i["name"]}</p><p class="cdiv">{i["division"]}</p><dl>'
            + "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in rows)
            + f'</dl><p class="cq">{question}</p><p class="cv">{verdict}</p></div>')


assert BY_ID["C02"]["decision"] == "Stop (zombie)" and BY_ID["F01"]["decision"] == "Merge" and BY_ID["F09"]["decision"] == "Go"
P.append(page("", head("09 · How it works", "Three projects. Three <em>decisions.</em>",
                       "Tested on <b>Fictiva Group</b>, a fictional group with 6 divisions,<br>"
                       "25 brands and 63 AI projects. Same nine questions for each.")
    + '<div class="cases">'
    + case("C02", "Stop", "Q4: Hardly anyone uses it after 8 weeks, and no value is measured.")
    + case("F01", "Merge", "Q6: Another division already runs the same chatbot. Use theirs.")
    + case("F09", "Build", "None of Q1–Q8 applies: clear value, good data, low risk.")
    + "</div>"
    + '<p class="punch">No gut feeling. The same facts<br>lead to the same decision, every time.</p>',
    "Fictiva Group is fictional. All three projects are in the live demo.", 10))

P.append(page("", head("10 · The result", "63 AI projects. <em>19</em> worth keeping.",
                       "All 63 Fictiva projects through the nine questions.<br>Deliberately simplified: the point is not the exact number,<br>but where AI pays off and where it doesn't.")
    + hero(f"{pct(LO / SPEND)}–{pct(HI / SPEND)}&nbsp;%", "of AI spend brings no real value.", "wide")
    + support((str(DUPES), "projects built the same thing more than once"),
              (str(len(E)), f"AI features hidden in licensed tools,<br>{UNREVIEWED} switched on by an update"))
    + f'<div class="grow"></div><div class="chart">{bar([(b, BUCKETS[b]) for b in COLORS], len(A))}</div>'
    + '<p class="legend"><b>Build</b> keep and invest · <b>Consolidate</b> merge or buy one licence<br>'
      '<b>Rework</b> fix the data or drop the AI · <b>Stop</b> end it or govern it</p>',
    "Fictiva Group is fictional. Data, rules and a live demo are open source.", 11))

P.append(page("blue", head("11 · What makes it work", "People make the <em>value.</em>",
                           "In 30,000+ US factories, prediction tools paid off only where<br>skilled workers, solid IT or well-designed workflows were in place.") + """
  <ol class="moves">
    <li><b>Train people before they get the tool.</b><br>Five hours turn most people into regular users.<br>Include where AI gets things wrong.</li>
    <li><b>Decide where the saved time goes.</b><br>Say 30 minutes a day saved on reports go into customer calls. Unplanned, the time just disappears.</li>
    <li><b>Give every AI project one responsible person.</b><br>Not to run the tool, but to change how the team works.</li>
    <li><b>Talk openly about jobs.</b><br>People who fear for their job hide how much time AI saves them.</li>
    <li><b>Count, don't ask.</b><br>After 8&nbsp;weeks: who really uses it?<br>After 3–12&nbsp;months: did it pay off?</li>
  </ol>
  <p class="punch">A tool nobody learned to use is a cost.<br>Trained people turn it into value.</p>
""", "Brynjolfsson, Jin &amp; McElheran 2021 · BCG 2025 · EU AI Act Article 4 (AI literacy)", 12))

P.append(page("", head("12 · Staying up to date", "A list nobody updates is <em>worthless.</em>",
                       "Every number starts as a guess, and it gets old.<br>The list needs care, not just a first count.") + """
  <ol class="moves">
    <li><b>One way in.</b><br>Teams describe their problem in a short form. A central team decides.</li>
    <li><b>Know where you start.</b><br>How big is the problem today? Without that, nobody can show the gain later.</li>
    <li><b>Take costs from the invoice.</b><br>All AI use runs through one central access point, so the cost of each project is counted, not guessed.</li>
    <li><b>Count real use.</b><br>How many people use a tool comes from the system, not from a survey.</li>
    <li><b>One owner per project.</b><br>Not updated for three months? It gets flagged.</li>
  </ol>
  <p class="punch">Deciding once is easy.<br>Keeping the list true is the real work.</p>
""", "In the demo: request form, cost per user, outdated entries in grey.", 13))

P.append(page("", head("In one page", "Six things to <em>remember.</em>") + """
  <ol class="takeaways">
    <li><b>AI pays off where it fits.</b><br>GenAI in service, code and writing, machine learning in forecasts.</li>
    <li><b>Find the right places first.</b> Nine questions before anyone builds.</li>
    <li><b>Aim for better work,</b> not just faster work.</li>
    <li><b>Give it time.</b> Measure use first, money later.</li>
    <li><b>Invest in people.</b> Trained teams get the most out of it.</li>
    <li><b>Know what you have.</b> Much AI comes with your software. Keep the list current.</li>
  </ol>
  <div class="grow"></div>
  <a class="cta" href="https://github.com/ducnguyen2211-a11y/ai-portfolio-cockpit"><div><b>Try the test case live</b><span>github.com/ducnguyen2211-a11y/ai-portfolio-cockpit</span></div><p>→</p></a>
""", "", 14))

P.append(page("refs", '<p class="pill">Sources</p><h3>Where the numbers come from</h3><ol>'
              + "".join(f"<li>{t}. <span>{u}</span></li>" for t, u in SOURCES) + "</ol>"
              '<p class="fine">Forecasts and surveys use different samples and definitions. They show direction, not '
              'exact counts. EU AI Act points are simplified and not legal advice. Fictiva Group is fictional.</p>', "", 15))

CSS = (ROOT / "paper" / "paper.css").read_text(encoding="utf-8")
FONT = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:ital,wght@0,400;0,500;0,700;0,800;1,500;1,700;1,800'
        '&display=swap" rel="stylesheet">')
html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Which AI should exist? AI Value Report</title>{FONT}
<style>{CSS}</style></head><body>{"".join(P)}</body></html>"""
(ROOT / "paper" / "whitepaper.html").write_text(html, encoding="utf-8")
print(f"OK: {len(P)} pages")
