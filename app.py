"""Piyush Mishra — Data Analyst portfolio (Streamlit).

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
HEADLINE = "Data Analyst"
TAGLINE = "SQL · Power BI · Python · Tableau"
LOCATION = "Navi Mumbai, India"
SUMMARY = (
    "I turn sales, churn and operations data into decisions. I currently report "
    "directly to the CEO and business head at IndiaFilings, where my analysis drives "
    "sales strategy and customer retention. I came to analytics from a BBA in Finance: "
    "analysing team performance and customer tickets in an operations role showed me "
    "how much a well-framed number can change a decision, and I have been building on "
    "that ever since."
)

EMAIL = "piyushmishra898@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/pi-mishra/"
GITHUB = "https://github.com/pi-mishra"
PHONE = "6206224930"
SHOW_PHONE = False  # set to True to show the phone number publicly

CV_PATH = Path(__file__).parent / "assets" / "Piyush Mishra Data Analyst.pdf"

HIGHLIGHTS = [
    ("62.5%", "faster ticket resolution", "40 → 15 min at magicpin"),
    ("40", "member team coordinated", "Customer Success, magicpin"),
    ("30%", "faster task completion", "via new SOPs and workflows"),
    ("0.97", "R² on sales forecasting", "Rossmann prediction model"),
]

EXPERIENCE = [
    {
        "role": "Process Manager · Data Analyst",
        "company": "IndiaFilings",
        "period": "Feb 2024 – Present",
        "place": "Navi Mumbai",
        "points": [
            "Analyse sales, churn and credit data to give the CEO and business head "
            "actionable recommendations on sales strategy and customer retention.",
            "Use data to find and ship process improvements with cross-functional teams, "
            "lifting sales and customer-service quality.",
            "Query, clean and visualise data in SQL, Excel and Tableau; present findings "
            "to technical and non-technical audiences.",
        ],
    },
    {
        "role": "Customer Success Associate",
        "company": "magicpin",
        "period": "Aug 2021 – Jun 2022",
        "place": "Remote",
        "points": [
            "Coordinated a team of 40 and cut average ticket resolution time by 62.5% "
            "(40 → 15 minutes), raising customer satisfaction.",
            "Ran ACPT analysis in SQL and Excel; the insights improved team productivity "
            "and efficiency.",
            "Co-wrote workflows and SOPs for the new fashion department, improving task "
            "completion time by 30%.",
        ],
    },
    {
        "role": "Business Development Associate",
        "company": "Inpravia Global",
        "period": "Nov 2020 – Jul 2021",
        "place": "Remote",
        "points": [
            "Built and managed client relationships, growing sales by up to 6%.",
            "Shaped online marketing approaches for product and service promotion.",
        ],
    },
]

SKILLS = {
    "Analysis & BI": ["SQL", "Power BI", "DAX", "Tableau", "Excel", "Google Sheets"],
    "Python & ML": ["Python", "Pandas", "NumPy", "Scikit-learn", "Matplotlib", "Seaborn"],
    "Focus areas": ["Data cleaning", "Data visualisation", "Business analysis", "Forecasting"],
    "Ways of working": ["Leadership", "Problem solving", "Communication", "Teamwork",
                        "Conflict resolution"],
}

EDUCATION = [
    ("B.B.A. Finance", "Ranchi College"),
    ("Predictive Analytics", "IIM Bangalore"),
    ("Analyzing & Visualizing Data with Power BI", "PwC"),
    ("Data Analytics Consulting", "KPMG"),
    ("Full Stack Data Science", "AlmaBetter · coursework complete, certificate pending"),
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
  <div class="eyebrow">{LOCATION} · Open to Data Analyst roles</div>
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

tab_work, tab_projects, tab_skills = st.tabs(["Experience", "Projects", "Skills & Education"])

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
    html('<div class="section-title">Selected projects</div>')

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
                    f'<span class="chip{"" if i < 2 else " plain"}">{s}</span>'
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
    f'<div class="foot">Let\'s talk data. &nbsp;{" &nbsp;·&nbsp; ".join(contact)}'
    f'<br><br>© {NAME}</div>'
)
