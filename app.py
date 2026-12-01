import urllib.parse
from pathlib import Path

import pandas as pd
import streamlit as st

# ------------------------------------------------------------------
# CONFIG
# ------------------------------------------------------------------
st.set_page_config(
    page_title="Divakar Singh | Data Analyst & Power BI Developer",
    page_icon="📊",
    layout="wide",
)

NAME = "Divakar Singh"
TAGLINE = "Aspiring Data Analyst · Power BI Developer"
EMAIL = "ds6642343@gmail.com"
PHONE = "+91 9125642094"
LOCATION = "Kushinagar, Uttar Pradesh"
LINKEDIN = "https://www.linkedin.com/in/divakar-singh-3655702a6"
GITHUB = "https://github.com/05divakar/Bird-Species-Observation-Analysis.git"
RESUME_PATH = Path(__file__).parent / "Divakar_Singh_Resume.pdf"

# ------------------------------------------------------------------
# CONTENT  (edit here; the layout below reads from these lists)
# Leave a link as "" and its button simply won't show.
# ------------------------------------------------------------------
PROJECTS = [
    {
        "title": "Superstore Sales Performance & Profitability Dashboard",
        "tools": ["Power BI", "SQL", "Excel"],
        "summary": "4-page Power BI dashboard tracking $2.3M+ in sales. SQL window functions and CTEs "
                   "used for regional profit margins, YoY growth and customer segmentation.",
        "problem": "Leadership needed one view of profitability by region, growth trends and customer segments.",
        "github": "", "live": "",
    },
    {
        "title": "HR Workforce Analytics & Attrition Diagnostic System",
        "tools": ["Power BI", "Excel", "Power Query"],
        "summary": "Automated HR dashboard tracking attrition, employee performance and department "
                   "attendance. DAX calculations isolate the key drivers of employee flight risk.",
        "problem": "HR needed to understand why employees leave and which teams are at risk.",
        "github": "", "live": "",
    },
    {
        "title": "Retail Customer Sales & Market Basket Analysis",
        "tools": ["SQL", "Excel", "Power BI"],
        "summary": "Analyzed transactional retail records with SQL aggregations and GROUP BY logic; "
                   "identified top-performing SKU clusters and basket affinities.",
        "problem": "Merchandising teams needed data on which products are bought together.",
        "github": "", "live": "",
    },
    {
        "title": "Flight Delay & Airline Operational Dashboard",
        "tools": ["Power BI", "Python", "Excel"],
        "summary": "Preprocessed 100k+ flight records with Python; interactive dashboard tracking "
                   "carrier on-time rates, delay categories, airport efficiency and turnaround KPIs.",
        "problem": "Operations teams needed to see which airlines and airports drive delay-related KPIs.",
        "github": "", "live": "",
    },
    {
        "title": "Bird Species Observation Analysis Dashboard",
        "tools": ["Python", "PostgreSQL", "Streamlit"],
        "summary": "Cleaned and merged 3,463 Forest and Grassland bird-observation records, stored them "
                   "in PostgreSQL and built a Streamlit dashboard with KPIs, filters, charts and tables.",
        "problem": "Researchers needed to explore species distribution, observation trends and locations.",
        "github": "https://github.com/05divakar/Bird-Species-Observation-Analysis",
        "live": "",
    },
    {
        "title": "Hotel Booking Analysis",
        "tools": ["Python", "SQL", "Power BI"],
        "summary": "Analyzed 86,129 bookings across 29 attributes: seasonality, stay duration, lead time "
                   "and cancellations; compared City vs Resort hotels.",
        "problem": "Hospitality managers needed insight into booking channels, occupancy and revenue lost to cancellations.",
        "github": "", "live": "",
    },
    {
        "title": "Shopify Sales & Customer Analytics Dashboard",
        "tools": ["Power BI", "SQL", "Excel"],
        "summary": "End-to-end Power BI suite analyzing 7K+ orders and 4.60M revenue, with customer "
                   "lifetime value and cohort retention metrics across product categories.",
        "problem": "An e-commerce brand needed visibility into product revenue, repeat purchases and daily order trends.",
        "github": "", "live": "",
    },
    {
        "title": "IT Support & Incident Resolution Dashboard",
        "tools": ["Power BI", "SQL", "Excel"],
        "summary": "Dashboard tracking 11.9K+ tickets, resolution turnaround, daily volumes and tag "
                   "classifications.",
        "problem": "Operations leadership needed to triage incidents and clear 4,571 high-priority cases.",
        "github": "", "live": "",
    },
]

SKILLS = {
    "BI & Visualization": ["Power BI", "DAX", "Power Query", "Star Schema Modeling", "KPI Dashboards", "Streamlit"],
    "Database & SQL": ["PostgreSQL", "MySQL", "Window Functions", "CTEs", "Joins", "Subqueries", "Aggregations"],
    "Python": ["Pandas", "NumPy", "Matplotlib", "Seaborn"],
    "Excel": ["VLOOKUP / XLOOKUP", "Pivot Tables", "Power Query", "AI-assisted Excel"],
    "Analytics": ["EDA", "Data Cleaning & Wrangling", "KPI Reporting", "Market Basket Analysis", "Predictive Analytics"],
    "Tools": ["Git", "GitHub", "Machine Learning Fundamentals"],
}

EXPERIENCE = [
    {
        "role": "Data Analytics Intern",
        "org": "Labmentix",
        "period": "April 2026 – September 2026 · 6 months · Experience letter available",
        "points": [
            "Analyzed multi-departmental business datasets with SQL, Python (Pandas, NumPy) and Excel to uncover revenue trends and operational bottlenecks.",
            "Built centralized, interactive Power BI dashboards using DAX and Star Schema modeling, cutting manual executive reporting time by 35%.",
            "Cleaned, validated and transformed 50,000+ records to improve the reliability of reporting data.",
        ],
    },
    {
        "role": "Data Analytics Intern",
        "org": "InternSpark (issued by Alfido Tech)",
        "period": "March 2026 · 1 month",
        "points": [
            "Performed EDA on commercial datasets and built reusable Excel + SQL data-cleaning templates to evaluate core business KPIs.",
            "Turned findings into presentations and dashboards surfacing customer-retention patterns and growth opportunities.",
        ],
    },
]

# NOTE: two pairs below share the same ID in the original portfolio.
# Check your certificates and correct the IDs.
CERTIFICATIONS = [
    ("Microsoft Excel with AI Masterclass", "Skill Course (Satish Dhawale)", "07 May 2026", "SC-F26B88533A"),
    ("30-Days SQL Micro Course", "Skill Course by Learn More Pro", "24 Feb 2026", "SQ21T01"),
    ("Power BI 7-Hours Course", "Skill Course by Learn More Pro", "1 Jan 2026", "SQ21T01"),
    ("Data Analytics Internship (1 Month)", "InternSpark (issued by Alfido Tech)", "March 2026", "IS-2026-2166"),
    ("Data Science & Analytics Internship", "Vital Skills · Techkriti IIT Kanpur", "Aug–Sep 2024", "VS-SI-1224"),
    ("Python Programming Internship", "Vital Skills · Techkriti IIT Kanpur", "Jul–Aug 2024", "VS-SI-1224"),
    ("5-Day Python with Data Science Bootcamp", "Sipher Web Pvt. Ltd., KMCLU Lucknow", "18–22 Sep 2026", ""),
]

ACHIEVEMENTS = [
    ("Active NSS Volunteer", "Leads social outreach initiatives under the National Service Scheme."),
    ("Hackathons & Bootcamps", "Participated in university-wide hackathons and analytics bootcamps."),
    ("Workshops", "Excel with AI, SQL, Power BI and Machine Learning masterclasses."),
]

# ------------------------------------------------------------------
# STYLE
# ------------------------------------------------------------------
st.markdown(
    """
<style>
.block-container {padding-top: 2rem; max-width: 1150px;}
.eyebrow {font-family: monospace; letter-spacing: .15em; color: #22d3ee; font-size: .8rem; text-transform: uppercase;}
.hero h1 {font-size: 3rem; line-height: 1.1; margin: .3rem 0 .6rem 0;}
.grad {background: linear-gradient(90deg,#3b82f6,#22d3ee); -webkit-background-clip: text; -webkit-text-fill-color: transparent;}
.role {font-family: monospace; color: #34d399; font-size: 1.05rem;}
.muted {color: #94a3b8;}
.card {background: #111a2b; border: 1px solid #1e2a3f; border-radius: 14px; padding: 1.1rem 1.2rem; margin-bottom: .8rem;}
.card h4 {margin: 0 0 .4rem 0;}
.chip {display: inline-block; font-family: monospace; font-size: .72rem; color: #94a3b8; border: 1px solid #1e2a3f;
       border-radius: 999px; padding: 2px 10px; margin: 0 6px 6px 0; background: #0d1524;}
.problem {border-left: 3px solid #fbbf24; background: #162033; padding: .5rem .8rem; border-radius: 6px; margin-top: .6rem; font-size: .9rem;}
.stat {text-align: center;}
.stat b {display: block; font-family: monospace; font-size: 1.6rem;}
.stat span {color: #94a3b8; font-size: .85rem;}
</style>
""",
    unsafe_allow_html=True,
)


def chips(items):
    return "".join(f'<span class="chip">{i}</span>' for i in items)


def card(html):
    st.markdown(f'<div class="card">{html}</div>', unsafe_allow_html=True)


# ------------------------------------------------------------------
# TABS (navigation)
# ------------------------------------------------------------------
tab_home, tab_projects, tab_exp, tab_skills, tab_certs, tab_contact = st.tabs(
    ["🏠 Home", "📁 Projects", "💼 Experience", "🛠 Skills", "🎓 Education & Certs", "✉️ Contact"]
)

# ---------------------------- HOME ----------------------------
with tab_home:
    left, right = st.columns([1.2, 1], gap="large")
    with left:
        st.markdown(
            f"""
<div class="hero">
<div class="eyebrow">● Data Analyst Portfolio</div>
<h1>Turning Data Into <span class="grad">Actionable Business Insights.</span></h1>
<div class="role">{TAGLINE}</div>
<p class="muted" style="margin-top:.8rem">
Data Analyst and AI &amp; Data Science student with 6 months of internship experience, skilled in SQL, Python,
Power BI and Excel. I build dashboards, analyze business data and turn datasets into decisions.
</p>
</div>
""",
            unsafe_allow_html=True,
        )
        b1, b2, b3, b4 = st.columns(4)
        if RESUME_PATH.is_file():
            b1.download_button(
                "Download resume", RESUME_PATH.read_bytes(),
                file_name="Divakar_Singh_Resume.pdf", mime="application/pdf",
            )
        else:
            st.warning(f"Resume file not found: {RESUME_PATH.name}")
        b2.link_button("LinkedIn", LINKEDIN)
        b3.link_button("GitHub", GITHUB)
        b4.link_button("Email", f"mailto:{EMAIL}")

    with right:
        with st.container(border=True):
            st.caption("analytics_overview.pbix · ⚠ Illustrative sample data, for design demonstration only")
            m1, m2 = st.columns(2)
            m1.metric("Total Sales", "$128,400", "sample")
            m2.metric("Total Profit", "$34,200", "sample")
            m3, m4 = st.columns(2)
            m3.metric("Customers", "1,860")
            m4.metric("Growth", "18%", "QoQ")
            sample = pd.DataFrame(
                {"Sales": [92, 98, 95, 108, 105, 116, 112, 128]},
                index=["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug"],
            )
            st.line_chart(sample, height=150)

    st.write("")
    s1, s2, s3, s4 = st.columns(4)
    for col, (val, lab) in zip(
        [s1, s2, s3, s4],
        [(f"{len(PROJECTS)}+", "Analytics Projects"), ("Power BI", "Dashboard Development"),
         ("6 Months", "Analytics Experience"), ("2027", "Expected Graduation")],
    ):
        col.markdown(f'<div class="card stat"><b>{val}</b><span>{lab}</span></div>', unsafe_allow_html=True)

    st.markdown('<div class="eyebrow">● About</div>', unsafe_allow_html=True)
    st.subheader("About Me")
    st.write(
        "I'm a B.Tech Computer Science Engineering student specializing in Artificial Intelligence & Data Science, "
        "building a career at the intersection of business analysis and data visualization. I turn raw, messy data "
        "into clear, decision-ready dashboards using SQL for querying, Excel for cleaning and reporting, Python for "
        "analysis and Power BI for interactive visualization and DAX-driven KPI tracking."
    )
    st.markdown("**My workflow:** Collect → Clean → Transform → Analyze → Build Dashboard → Generate Insights → Recommend Actions")

# --------------------------- PROJECTS -------------------------
with tab_projects:
    st.markdown('<div class="eyebrow">● Projects</div>', unsafe_allow_html=True)
    st.subheader("Featured Analytics Projects")
    st.caption("Real-world business questions solved through data.")

    all_tools = sorted({t for p in PROJECTS for t in p["tools"]})
    choice = st.radio("Filter by tool", ["All"] + all_tools, horizontal=True)
    shown = [p for p in PROJECTS if choice == "All" or choice in p["tools"]]

    cols = st.columns(2, gap="medium")
    for i, p in enumerate(shown):
        with cols[i % 2]:
            card(
                f'<div style="float:right">{chips(p["tools"])}</div>'
                f'<h4>{p["title"]}</h4><p class="muted">{p["summary"]}</p>'
                f'<div class="problem"><b style="color:#fbbf24">Business problem:</b> {p["problem"]}</div>'
            )
            b1, b2 = st.columns(2)
            if p["github"]:
                b1.link_button("GitHub", p["github"], key=f"gh{i}{choice}")
            if p["live"]:
                b2.link_button("Live Dashboard", p["live"], key=f"lv{i}{choice}")

# -------------------------- EXPERIENCE ------------------------
with tab_exp:
    st.markdown('<div class="eyebrow">● Experience</div>', unsafe_allow_html=True)
    st.subheader("Professional Experience")
    for e in EXPERIENCE:
        pts = "".join(f"<li>{x}</li>" for x in e["points"])
        card(f'<h4>{e["role"]} — {e["org"]}</h4><div class="muted" style="font-family:monospace">{e["period"]}</div><ul>{pts}</ul>')

# --------------------------- SKILLS ---------------------------
with tab_skills:
    st.markdown('<div class="eyebrow">● Skills</div>', unsafe_allow_html=True)
    st.subheader("Technical Toolkit")
    cols = st.columns(2, gap="medium")
    for i, (group, items) in enumerate(SKILLS.items()):
        with cols[i % 2]:
            card(f"<h4>{group}</h4>{chips(items)}")

# ----------------------- EDUCATION & CERTS --------------------
with tab_certs:
    st.markdown('<div class="eyebrow">● Education</div>', unsafe_allow_html=True)
    st.subheader("Education")
    card(
        "<h4>B.Tech in Computer Science Engineering</h4>"
        '<div style="color:#34d399">Specialization: Artificial Intelligence & Data Science</div>'
        '<p class="muted">Khwaja Moinuddin Chishti Language University, Lucknow · 2023 – 2027 (Expected) · SGPA 7.5 / 10</p>'
        + chips(["Data Structures", "DBMS", "SQL", "Python", "Business Analytics", "Machine Learning"])
    )

    st.markdown('<div class="eyebrow">● Certifications</div>', unsafe_allow_html=True)
    st.subheader("Certifications")
    cols = st.columns(2, gap="medium")
    for i, (title, issuer, date, cid) in enumerate(CERTIFICATIONS):
        id_line = f"<br>ID: <code>{cid}</code>" if cid else ""
        with cols[i % 2]:
            card(f'<h4>🏅 {title}</h4><span class="muted">Issuer: {issuer}<br>Date: {date}{id_line}</span>')

    st.subheader("Achievements & Activities")
    cols = st.columns(3, gap="medium")
    for col, (t, d) in zip(cols, ACHIEVEMENTS):
        with col:
            card(f'<h4>{t}</h4><span class="muted">{d}</span>')

# --------------------------- CONTACT --------------------------
with tab_contact:
    st.markdown('<div class="eyebrow">● Contact</div>', unsafe_allow_html=True)
    st.subheader("Let's Turn Data Into Something Useful.")
    st.caption("Have a role, project, or dataset in mind? Send a message or reach out directly.")

    c1, c2 = st.columns([1.2, 1], gap="large")
    with c1:
        with st.form("contact_form"):
            name = st.text_input("Name", placeholder="Your full name")
            email = st.text_input("Email", placeholder="you@example.com")
            msg = st.text_area("Message", placeholder="Tell me a bit about the opportunity or project...")
            sent = st.form_submit_button("Prepare message")
        if sent:
            if not name.strip() or not msg.strip():
                st.warning("Please add your name and a message.")
            else:
                subject = urllib.parse.quote(f"Portfolio enquiry from {name.strip()}")
                body = urllib.parse.quote(f"{msg.strip()}\n\nFrom: {name.strip()} ({email.strip()})")
                st.success("Ready! Click below to send it from your email app.")
                st.link_button("Open in email app", f"mailto:{EMAIL}?subject={subject}&body={body}")
    with c2:
        card(
            f"<h4>{NAME}</h4><span class='muted'>{TAGLINE}</span><hr style='border-color:#1e2a3f'>"
            f"📧 {EMAIL}<br>📞 {PHONE}<br>📍 {LOCATION}<br>"
            f"🔗 <a href='{LINKEDIN}'>LinkedIn</a><br>💻 <a href='{GITHUB}'>GitHub</a>"
        )

st.divider()
st.caption(f"© 2026 {NAME}. Built with data, in mind.")
