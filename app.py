"""Piyush Mishra — Project Manager portfolio (Streamlit).

All content lives in the data blocks below, so updating the site means
editing text here, not layout code.
"""

from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

# ---------------------------------------------------------------------------
# Content
# ---------------------------------------------------------------------------

NAME = "Piyush Mishra"
HEADLINE = "Project Manager"
TAGLINE = "Subscriptions · Billing · Product Analytics · FinTech SaaS"
LOCATION = "Navi Mumbai, India"
OPEN_TO = "Open to Project & Product Manager roles"
SUMMARY = (
    "Project Manager with 4+ years of experience, including nearly 3 years owning "
    "subscription, billing and credit operations at IndiaFilings, a FinTech / Legal-Tech "
    "SaaS company. I find where the product leaks money or time, redesign it, and ship "
    "the fix with engineering and operations: that work closed a ~₹3 Cr billing leak and "
    "cut free-credit exposure from ₹1.5 Cr+ to ~₹40L. I back every decision with data "
    "(SQL, Power BI, Tableau) and bring deep Indian compliance knowledge (GST, TDS, PF, ESI)."
)

EMAIL = "piyushmishra898@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/pi-mishra/"
GITHUB = "https://github.com/pi-mishra"
PHONE = "6206224930"
SHOW_PHONE = False  # set to True to show the phone number publicly

CV_PATH = Path(__file__).parent / "assets" / "Piyush Mishra Resume.pdf"

HIGHLIGHTS = [
    ("~₹3 Cr", "billing leak fixed", "fixed compliance subscriptions"),
    ("₹1.5 Cr → ₹40L", "free-credit exposure", "credit policy redesign"),
    ("~₹8 Cr", "monthly transactions onboarded", "business tie-up, IndiaFilings"),
    ("62.5%", "faster ticket resolution", "40-member team, magicpin"),
]

# Product case studies (IndiaFilings). Facts only from the resume.
CASE_STUDIES = [
    {
        "title": "Fixing a ~₹3 Cr billing leak",
        "tag": "Pricing & billing",
        "problem": "Compliance customers were debited from their incorporation month, "
                   "even though the service ran all year, so revenue was being lost on "
                   "every account.",
        "did": [
            "Found the flaw in the debit structure.",
            "Moved the product to fixed compliance subscriptions: monthly for GST, "
            "financial-year-wise for annual compliance.",
            "Built fixed subscriptions from scratch, including for the USA.",
        ],
        "outcome": "~₹3 Cr saved (one-time).",
    },
    {
        "title": "Cutting free-credit exposure by 70%+",
        "tag": "Credit policy",
        "problem": "Free credits granted to customers had grown into more than ₹1.5 Cr "
                   "of exposure.",
        "did": [
            "Redesigned the credit policy.",
            "Put controls in place on how credits are issued.",
        ],
        "outcome": "Exposure down from ₹1.5 Cr+ to ~₹40L.",
    },
    {
        "title": "Automating the additional-turnover debit",
        "tag": "Automation",
        "problem": "The per-financial-year additional-turnover charge depended on "
                   "manual steps across CRM, ledger and wallet.",
        "did": [
            "Automated the flow end to end: CRM completion → ledger data → wallet debit.",
        ],
        "outcome": "Charge applied automatically from CRM completion to wallet debit.",
    },
    {
        "title": "Launching UPI mandate subscriptions",
        "tag": "0 → 1 launch",
        "problem": "Customers needed a recurring payment option for subscriptions.",
        "did": [
            "Built a UPI mandate subscription with monthly bank debit.",
            "Added customer notifications and calculations on top of existing APIs.",
        ],
        "outcome": "Monthly auto-debit subscriptions, built on existing APIs.",
    },
    {
        "title": "Onboarding a ~₹8 Cr / month partner",
        "tag": "Partnerships",
        "problem": "A business tie-up handling ~₹8 Cr in monthly transactions needed "
                   "its statutory filings run through IndiaFilings.",
        "did": [
            "Onboarded the partner.",
            "Integrated PF, ESI, TDS, LWF and NPS filings and reports for the client.",
        ],
        "outcome": "Partner live, with ~₹8 Cr in monthly transactions.",
    },
]

EXPERIENCE = [
    {
        "role": "Project Manager – Business & Product Analytics",
        "company": "IndiaFilings",
        "period": "May 2026 – Present",
        "place": "Navi Mumbai",
        "points": [
            "Own the end-to-end subscription lifecycle: pricing, credits, renewals, "
            "upgrades and churn controls.",
            "Partner with the CEO on strategic initiatives such as marketplace platform "
            "development and vendor partnerships.",
            "Onboarded a business tie-up handling ~₹8 Cr in monthly transactions; "
            "integrated PF, ESI, TDS, LWF and NPS filings and reports for the client.",
            "Built a UPI mandate subscription: monthly bank debit, customer notifications "
            "and calculations using existing APIs.",
        ],
    },
    {
        "role": "Process Manager – Business & Product Analytics",
        "company": "IndiaFilings",
        "period": "Feb 2024 – May 2026",
        "place": "Navi Mumbai",
        "points": [
            "Found a debit-structure flaw and moved to fixed compliance subscriptions "
            "(monthly GST, FY-wise annual), saving ~₹3 Cr (one-time).",
            "Redesigned credit policy and controls, cutting free-credit exposure from "
            "₹1.5 Cr+ to ~₹40L.",
            "Built fixed subscriptions from scratch, including for the USA, and automated "
            "the per-FY additional-turnover debit end to end.",
        ],
    },
    {
        "role": "Data Analytics Upskilling",
        "company": "Career break",
        "period": "Jul 2022 – Jan 2024",
        "place": "Self-study",
        "points": [
            "Completed IIM Bangalore's Predictive Analytics course and Infosys "
            "Springboard's Power BI course; built the analytics projects on this site.",
        ],
    },
    {
        "role": "Associate, Customer Success",
        "company": "magicpin",
        "period": "Aug 2021 – Jun 2022",
        "place": "Remote",
        "points": [
            "Led a 40-member operations team; cut average ticket resolution time by 62.5% "
            "(40 → 15 min) and improved CSAT by 35% through workflow redesign.",
            "Built workflows and SOPs for a new fashion vertical, reducing task completion "
            "time by 30%.",
        ],
    },
    {
        "role": "Business Development Executive",
        "company": "Inpravia Global",
        "period": "Nov 2020 – Jul 2021",
        "place": "Ranchi",
        "points": [
            "Managed client acquisition and relationships, contributing to sales growth "
            "of up to 6%.",
        ],
    },
]

SKILLS = {
    "Product & execution": ["Subscription & billing", "Pricing", "0 → 1 launches",
                            "Process automation", "SOPs", "Stakeholder management"],
    "Analytics": ["SQL", "Power BI", "Tableau", "DAX", "Advanced Excel",
                  "Cohort & churn analysis", "KPI dashboards", "Python"],
    "Domain": ["GST", "TDS", "PF", "ESI", "LWF", "NPS"],
}

EDUCATION = [
    ("PG Diploma, Data Science", "Symbiosis Centre for Distance Learning · Jan 2025 – Dec 2026"),
    ("BBA (Finance)", "Ranchi College, Dr. Shyama Prasad Mukherjee University · 2017 – 2020"),
    ("Predictive Analytics", "IIM Bangalore (SWAYAM) · Dec 2023"),
    ("Power BI Masterclass", "Infosys Springboard · Sep 2023"),
    ("Virtual job simulations", "Forage: KPMG Data Analytics Consulting (Sep 2023), "
                                "PwC Power BI Case Experience (Apr 2023)"),
    ("AlmaBetter challenges", "Excel, SQL, Python basics, supervised & unsupervised learning · 2023"),
]

POWER_BI = "https://app.powerbi.com/view?r="
PROJECTS = [
    {
        "title": "Rossmann Sales Prediction",
        "tool": "Python · Regression",
        "blurb": "Forecasting Rossmann store sales from 1M+ daily records.",
        "result": "Decision tree: R² 0.973, RMSE 538",
        "kind": "case",
        "repo": "https://github.com/pi-mishra/Rossmann-Sales-Prediction-Regression-",
        "problem": "Predict store sales from store type, promotions, holidays, competition "
                   "and calendar data (1,017,209 rows × 18 columns after merging two datasets).",
        "approach": [
            "Treated nulls by meaning: dropped Promo2 fields with 49% missing, filled "
            "competition-open dates with the mode and missing competition distance with 0.",
            "Extracted year, month and day; dropped closed-store rows, which have no sales.",
            "Removed outliers with IQR, one-hot encoded categoricals, scaled with MinMaxScaler.",
            "Compared linear, ridge, lasso, decision tree and XGBoost regressors.",
        ],
        "findings": [
            "Store type B had the highest average sales; Monday was the strongest day.",
            "Promotions lifted sales, and none ran on weekends.",
            "Public school closures affected 17% of stores.",
        ],
        "metrics": [("Decision tree", "0.973", "538"), ("XGBoost", "0.926", "849"),
                    ("Linear / Ridge / Lasso", "≈0.893", "≈1,021")],
    },
    {
        "title": "Health Insurance Cross-Sell",
        "tool": "Python · Classification",
        "blurb": "Which existing vehicle-insurance customers will buy health cover?",
        "result": "Decision tree: 87.6% validation accuracy",
        "kind": "case",
        "repo": "https://github.com/pi-mishra/HEALTH-INSURANCE-CROSS-SELL-PREDICTION",
        "problem": "Predict customer interest in a cross-sold health insurance policy "
                   "(381,109 customers, 12 features; only 12.3% interested, so heavily imbalanced).",
        "approach": [
            "Handled annual-premium outliers with IQR and multicollinearity with VIF.",
            "Balanced the training set with SMOTE.",
            "Compared logistic regression, decision tree and others; tuned with random "
            "and grid search.",
        ],
        "findings": [
            "Customers aged 38–50 responded most; 20–30 year-olds least.",
            "Owners of 1–2 year old vehicles and those with past vehicle damage were "
            "more likely to buy.",
            "Sales channel 152 outperformed every other channel.",
        ],
        "metrics": [("Decision tree", "0.876", "train 0.986"),
                    ("Logistic regression", "≈0.80", "—")],
        "metric_headers": ("Model", "Validation acc.", "Notes"),
    },
    {
        "title": "Sales Dashboard",
        "tool": "Power BI",
        "blurb": "Interactive sales performance report.",
        "result": "Live, filterable report",
        "kind": "embed",
        "url": POWER_BI + "eyJrIjoiM2I5MWFjYWUtZTk2My00YTI2LTg1YzktMjMzODE0MWFmZDZhIiwidCI6ImRmODY3OWNkLWE4MGUtNDVkOC05OWFjLWM4M2VkN2ZmOTVhMCJ9",
    },
    {
        "title": "Nike Sales Analysis",
        "tool": "Power BI",
        "blurb": "Sales analysis report for Nike products.",
        "result": "Live, filterable report",
        "kind": "embed",
        "url": POWER_BI + "eyJrIjoiMmVjYzhhNGQtODJlNi00MzlkLTgyMGQtOWFkZGRlNmRlYTFjIiwidCI6ImRmODY3OWNkLWE4MGUtNDVkOC05OWFjLWM4M2VkN2ZmOTVhMCJ9",
    },
    {
        "title": "Real Estate Analysis",
        "tool": "Power BI",
        "blurb": "Property market analysis report.",
        "result": "Live, filterable report",
        "kind": "embed",
        "url": POWER_BI + "eyJrIjoiYWQ4ZDNhMjUtNzAyMy00YmQ1LWE5NjUtNGFmMzAzMzRmYWJlIiwidCI6ImRmODY3OWNkLWE4MGUtNDVkOC05OWFjLWM4M2VkN2ZmOTVhMCJ9",
    },
    {
        "title": "Netflix Content Dashboard",
        "tool": "Tableau",
        "blurb": "Movies and TV series on Netflix, explored by genre, country and year.",
        "result": "Live Tableau Public dashboard",
        "kind": "embed",
        "url": "https://public.tableau.com/views/NetflixmovieandTVseriesdashboard/Netflix"
               "?:showVizHome=no&:embed=true&:toolbar=yes",
    },
]

# ---------------------------------------------------------------------------
# Page setup and styling
# ---------------------------------------------------------------------------

st.set_page_config(
    page_title=f"{NAME} · {HEADLINE}",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.html(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
  --ink: #0f172a; --muted: #475569; --line: #e2e8f0;
  --accent: #0f766e; --accent-soft: #ccfbf1; --card: #ffffff; --bg-soft: #f8fafc;
}
.stApp, .stApp p, .stApp li, .stApp h1, .stApp h2, .stApp h3, .stApp h4,
.stApp button p, .stApp a p, .stTabs [data-baseweb="tab"] p, .stMarkdown, .stMarkdown * {
  font-family: 'Inter', system-ui, sans-serif !important;
}
.block-container { max-width: 1120px; padding-top: 2.5rem; padding-bottom: 4rem; }
header[data-testid="stHeader"] { background: transparent; }
#MainMenu, footer { visibility: hidden; }

/* Hero */
.hero { padding: 2.5rem 0 1.5rem; }
.eyebrow { color: var(--accent); font-weight: 600; letter-spacing: .08em;
           text-transform: uppercase; font-size: .8rem; margin-bottom: .6rem; }
.hero h1 { font-size: clamp(2.4rem, 6vw, 3.8rem); font-weight: 800; color: var(--ink);
           line-height: 1.05; margin: 0 0 .4rem; padding: 0; letter-spacing: -0.02em; }
.hero .role { font-size: clamp(1.1rem, 2.4vw, 1.45rem); color: var(--muted);
              font-weight: 500; margin-bottom: 1.2rem; }
.hero .role b { color: var(--ink); font-weight: 600; }
.hero p.summary { font-size: 1.05rem; line-height: 1.7; color: var(--muted);
                  max-width: 720px; margin: 0; }

/* Highlight stats */
.stats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem; margin: 1.5rem 0 2rem; }
.stat { background: var(--bg-soft); border: 1px solid var(--line); border-radius: 14px;
        padding: 1.1rem 1.2rem; }
.stat .num { font-size: 1.9rem; font-weight: 800; color: var(--accent); line-height: 1.1; }
.stat .lbl { font-weight: 600; color: var(--ink); font-size: .92rem; margin-top: .2rem; }
.stat .sub { color: var(--muted); font-size: .8rem; margin-top: .15rem; }
@media (max-width: 760px) { .stats { grid-template-columns: repeat(2, 1fr); } }

/* Section titles */
.section-title { font-size: 1.5rem; font-weight: 700; color: var(--ink); margin: .5rem 0 1.2rem; }

/* Timeline */
.job { position: relative; padding: 0 0 1.8rem 1.6rem; border-left: 2px solid var(--line); }
.job:last-child { padding-bottom: .2rem; }
.job::before { content: ''; position: absolute; left: -7px; top: 4px; width: 12px; height: 12px;
               border-radius: 50%; background: var(--accent); box-shadow: 0 0 0 4px var(--accent-soft); }
.job .top { display: flex; justify-content: space-between; flex-wrap: wrap; gap: .3rem 1rem; }
.job .role { font-weight: 700; color: var(--ink); font-size: 1.08rem; }
.job .co { color: var(--accent); font-weight: 600; }
.job .when { color: var(--muted); font-size: .88rem; white-space: nowrap; }
.job ul { margin: .6rem 0 0; padding-left: 1.1rem; }
.job li { color: var(--muted); line-height: 1.6; margin-bottom: .35rem; font-size: .97rem; }

/* Chips */
.chip-group { margin-bottom: 1.2rem; }
.chip-group h4 { font-size: .8rem; text-transform: uppercase; letter-spacing: .08em;
                 color: var(--muted); font-weight: 600; margin: 0 0 .55rem; padding: 0; }
.chip { display: inline-block; padding: .35rem .8rem; margin: 0 .4rem .45rem 0; border-radius: 999px;
        background: var(--accent-soft); color: #134e4a; font-size: .88rem; font-weight: 500; }
.chip.plain { background: var(--bg-soft); color: var(--ink); border: 1px solid var(--line); }

/* Education list */
.edu { padding: .75rem 0; border-bottom: 1px solid var(--line); }
.edu:last-child { border-bottom: none; }
.edu .t { font-weight: 600; color: var(--ink); }
.edu .s { color: var(--muted); font-size: .9rem; }

/* Project cards */
.pcard { height: 100%; }
.ptool { display: inline-block; font-size: .75rem; font-weight: 600; color: var(--accent);
         background: var(--accent-soft); border-radius: 6px; padding: .15rem .5rem; margin-bottom: .55rem; }
.ptitle { font-weight: 700; color: var(--ink); font-size: 1.08rem; margin-bottom: .3rem; }
.pblurb { color: var(--muted); font-size: .93rem; line-height: 1.5; min-height: 2.8em; }
.presult { color: var(--ink); font-size: .88rem; font-weight: 600; margin-top: .6rem; }
.case h4 { font-size: 1rem; font-weight: 700; color: var(--ink); margin: 1.2rem 0 .4rem; padding: 0; }
.case p, .case li { color: var(--muted); line-height: 1.65; }
.mtable { width: 100%; border-collapse: collapse; margin-top: .4rem; font-size: .93rem; }
.mtable th { text-align: left; color: var(--muted); font-weight: 600; border-bottom: 2px solid var(--line);
             padding: .5rem .4rem; }
.mtable td { padding: .55rem .4rem; border-bottom: 1px solid var(--line); color: var(--ink); }
.mtable tr:first-child td { font-weight: 700; color: var(--accent); }

/* Product case studies */
.cs p, .cs li { color: var(--muted); line-height: 1.6; font-size: .95rem; margin: 0 0 .3rem; }
.cs ul { padding-left: 1.1rem; margin: 0 0 .6rem; }
.cs-label { font-size: .75rem; text-transform: uppercase; letter-spacing: .08em; color: var(--muted);
            font-weight: 600; margin: .8rem 0 .25rem; }
.cs-outcome { margin-top: .6rem; padding: .6rem .8rem; border-radius: 10px; background: var(--accent-soft);
              color: #134e4a; font-weight: 700; font-size: .95rem; }
p.intro { color: var(--muted); margin: -.6rem 0 1.2rem; }
.stat .num { font-size: clamp(1.4rem, 2.6vw, 1.9rem); }

/* Tabs */
.stTabs [data-baseweb="tab-list"] { gap: 1.5rem; border-bottom: 1px solid var(--line); }
.stTabs [data-baseweb="tab"] { font-weight: 600; font-size: 1rem; padding: .7rem 0; }

/* Footer */
.foot { text-align: center; color: var(--muted); font-size: .85rem; margin-top: 3rem;
        padding-top: 1.5rem; border-top: 1px solid var(--line); }
.foot a { color: var(--accent); text-decoration: none; font-weight: 600; }
</style>
"""
)


def html(markup: str) -> None:
    st.markdown(markup, unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Hero
# ---------------------------------------------------------------------------

html(
    f"""
<div class="hero">
  <div class="eyebrow">{LOCATION} · {OPEN_TO}</div>
  <h1>{NAME}</h1>
  <div class="role"><b>{HEADLINE}</b> &nbsp;·&nbsp; {TAGLINE}</div>
  <p class="summary">{SUMMARY}</p>
</div>
"""
)

b1, b2, b3, b4, _ = st.columns([1.2, 1, 1, 1.1, 2])
with b1:
    if CV_PATH.exists():
        st.download_button(
            "Download CV",
            data=CV_PATH.read_bytes(),
            file_name="Piyush Mishra Resume.pdf",
            mime="application/pdf",
            type="primary",
            icon=":material/download:",
            use_container_width=True,
        )
with b2:
    st.link_button("LinkedIn", LINKEDIN, icon=":material/work:", use_container_width=True)
with b3:
    st.link_button("GitHub", GITHUB, icon=":material/code:", use_container_width=True)
with b4:
    st.link_button("Email me", f"mailto:{EMAIL}", icon=":material/mail:",
                   use_container_width=True)

html(
    '<div class="stats">'
    + "".join(
        f'<div class="stat"><div class="num">{n}</div><div class="lbl">{l}</div>'
        f'<div class="sub">{s}</div></div>'
        for n, l, s in HIGHLIGHTS
    )
    + "</div>"
)

# ---------------------------------------------------------------------------
# Tabs
# ---------------------------------------------------------------------------

tab_product, tab_work, tab_projects, tab_skills = st.tabs(
    ["Product work", "Experience", "Analytics projects", "Skills & Education"]
)

with tab_product:
    html('<div class="section-title">What I have shipped at IndiaFilings</div>')
    for row_start in range(0, len(CASE_STUDIES), 2):
        cols = st.columns(2)
        for col, c in zip(cols, CASE_STUDIES[row_start:row_start + 2]):
            with col, st.container(border=True):
                html(
                    f"""
<div class="cs">
  <span class="ptool">{c['tag']}</span>
  <div class="ptitle">{c['title']}</div>
  <div class="cs-label">Problem</div><p>{c['problem']}</p>
  <div class="cs-label">What I did</div>
  <ul>{''.join(f'<li>{d}</li>' for d in c['did'])}</ul>
  <div class="cs-outcome">{c['outcome']}</div>
</div>"""
                )

with tab_work:
    html('<div class="section-title">Where I have worked</div>')
    html(
        "".join(
            f"""
<div class="job">
  <div class="top">
    <div><span class="role">{j['role']}</span> · <span class="co">{j['company']}</span></div>
    <div class="when">{j['period']} · {j['place']}</div>
  </div>
  <ul>{''.join(f'<li>{p}</li>' for p in j['points'])}</ul>
</div>"""
            for j in EXPERIENCE
        )
    )

with tab_projects:
    html('<div class="section-title">Analytics projects</div>')
    html('<p class="intro">Dashboards and machine-learning projects I built while upskilling in data analytics.</p>')

    for row_start in range(0, len(PROJECTS), 3):
        cols = st.columns(3)
        for col, p in zip(cols, PROJECTS[row_start:row_start + 3]):
            with col, st.container(border=True):
                html(
                    f"""
<div class="pcard">
  <span class="ptool">{p['tool']}</span>
  <div class="ptitle">{p['title']}</div>
  <div class="pblurb">{p['blurb']}</div>
  <div class="presult">{p['result']}</div>
</div>"""
                )

    st.write("")
    titles = [p["title"] for p in PROJECTS]
    choice = st.segmented_control(
        "Open a project", titles, default=titles[0], key="project"
    ) or titles[0]
    p = next(p for p in PROJECTS if p["title"] == choice)

    with st.container(border=True):
        if p["kind"] == "embed":
            html(f'<div class="ptitle">{p["title"]} <span class="ptool">{p["tool"]}</span></div>')
            components.iframe(p["url"], height=640, scrolling=True)
            st.link_button("Open full screen", p["url"], icon=":material/open_in_new:")
        else:
            headers = p.get("metric_headers", ("Model", "R²", "RMSE"))
            table = (
                '<table class="mtable"><tr>'
                + "".join(f"<th>{h}</th>" for h in headers)
                + "</tr>"
                + "".join(
                    "<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>"
                    for row in p["metrics"]
                )
                + "</table>"
            )
            html(
                f"""
<div class="case">
  <div class="ptitle">{p['title']} <span class="ptool">{p['tool']}</span></div>
  <h4>Problem</h4><p>{p['problem']}</p>
  <h4>Approach</h4><ul>{''.join(f'<li>{a}</li>' for a in p['approach'])}</ul>
  <h4>What the data showed</h4><ul>{''.join(f'<li>{f}</li>' for f in p['findings'])}</ul>
  <h4>Results</h4>{table}
</div>"""
            )
            st.write("")
            st.link_button("View code on GitHub", p["repo"], icon=":material/code:")

with tab_skills:
    left, right = st.columns([1.3, 1], gap="large")
    with left:
        html('<div class="section-title">Skills</div>')
        html(
            "".join(
                f'<div class="chip-group"><h4>{group}</h4>'
                + "".join(
                    f'<span class="chip{"" if i < 1 else " plain"}">{s}</span>'
                    for s in items
                )
                + "</div>"
                for i, (group, items) in enumerate(SKILLS.items())
            )
        )
    with right:
        html('<div class="section-title">Education & certifications</div>')
        html(
            "".join(
                f'<div class="edu"><div class="t">{t}</div><div class="s">{s}</div></div>'
                for t, s in EDUCATION
            )
        )

# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------

contact = [f'<a href="mailto:{EMAIL}">{EMAIL}</a>', f'<a href="{LINKEDIN}" target="_blank">LinkedIn</a>',
           f'<a href="{GITHUB}" target="_blank">GitHub</a>']
if SHOW_PHONE:
    contact.insert(1, PHONE)
html(
    f'<div class="foot">Let\'s talk. &nbsp;{" &nbsp;·&nbsp; ".join(contact)}'
    f'<br><br>© {NAME}</div>'
)
