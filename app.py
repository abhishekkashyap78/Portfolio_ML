import os
import streamlit as st

# =========================
# Page Config
# =========================
st.set_page_config(
    page_title="Abhishek Kashyap | ML Portfolio",
    page_icon="🤖",
    layout="wide",
)

# =========================
# Static Data (single source of truth)
# =========================
PROFILE = {
    "name": "Abhishek Kashyap",
    "role": "Data Analyst · ML Engineer",
    "tagline": "I turn raw numbers into dashboards people actually trust.",
    "skills": "Python, ML, SQL, Power BI, Streamlit",
    "photo": "abhishekkashyap.jpg",
    "resume": "Abhishek_Kashyap_Resume.pdf",
    "phone": "8755679321",
    "email": "abhishekkashyap@gmail.com",
    "github": "https://github.com/abhishekkashyap78",
    "location": "India",
}

# Accent palette — one accent per "widget category", echoing the BI-dashboard
# work this portfolio is actually showcasing.
ACCENT = {
    "powerbi": "#2DD4BF",   # teal
    "sql": "#F5A623",       # amber
    "ml": "#8B7CF6",        # violet
    "certs": "#F4679D",     # rose
}


@st.cache_data
def get_powerbi_projects():
    return [
        {
            "emoji": "🏅",
            "title": "Olympics Analysis Dashboard",
            "description": "An interactive dashboard analyzing Olympic medal trends across countries and sports.",
            "insights": ["Top-performing countries over time", "Medal distribution by sport & gender"],
            "tools": "Power BI, DAX, Excel",
            "link": "https://github.com/abhishekkashyap78/Olympics---power-bi",
        },
        {
            "emoji": "🦠",
            "title": "COVID-19 Analysis Dashboard",
            "description": "A global COVID-19 analysis showing confirmed cases, deaths, and recovery trends.",
            "insights": ["Country-wise impact comparison", "Daily growth trends"],
            "tools": "Power BI, SQL, Excel",
            "link": "https://github.com/abhishekkashyap78/Covid--19-",
        },
        {
            "emoji": "🏏",
            "title": "Sachin Tendulkar Career Analysis",
            "description": "A detailed analysis of Sachin Tendulkar's cricket career using match-wise data.",
            "insights": ["Performance by year and format", "Century & consistency analysis"],
            "tools": "Power BI, Excel",
            "link": "https://github.com/abhishekkashyap78/sachin-tendulka---Power-bi",
        },
        {
            "emoji": "🧑‍💼",
            "title": "HR Analytics Dashboard",
            "description": "HR dashboard focusing on employee attrition and performance metrics.",
            "insights": ["Attrition by department & experience", "Salary vs retention analysis"],
            "tools": "Power BI, DAX",
            "link": "https://github.com/abhishekkashyap78/Power-BI-project-on-HR-Analytics",
        },
        {
            "emoji": "🏏",
            "title": "IPL Analysis Dashboard",
            "description": "IPL match and player performance analysis across multiple seasons.",
            "insights": ["Top teams & players", "Toss impact on match results"],
            "tools": "Power BI, Excel",
            "link": "https://github.com/abhishekkashyap78/Ipl-Analysis-",
        },
    ]


@st.cache_data
def get_sql_projects():
    return [
        {
            "emoji": "🏦",
            "title": "Banking Automation System",
            "description": "SQL-based system for automating banking operations.",
            "insights": ["Account creation", "Transaction management", "Stored procedures & triggers"],
            "tools": "MySQL, SQL Server",
            "link": "https://github.com/abhishekkashyap78/Banking-Automation",
        },
    ]


@st.cache_data
def get_ml_projects():
    return [
        {
            "emoji": "🌸",
            "title": "Iris Flower Classification",
            "description": "Built a supervised machine learning model to classify Iris flower species based on sepal and petal measurements.",
            "insights": ["Data preprocessing & feature selection", "Trained classification models", "Evaluated accuracy"],
            "tools": "Python, Pandas, Scikit-learn",
            "link": "https://github.com/abhishekkashyap78/iris-flower-classification",
        },
        {
            "emoji": "📧",
            "title": "Spam Message Classifier",
            "description": "Developed an NLP-based model to classify messages as Spam or Not Spam.",
            "insights": ["Text cleaning & vectorization (TF-IDF)", "Trained ML classification models", "Built prediction pipeline"],
            "tools": "Python, NLP, Scikit-learn",
            "link": "https://github.com/abhishekkashyap78/Spam-project",
        },
        {
            "emoji": "🍔",
            "title": "Food Sentiment Analyzer",
            "description": "A sentiment analysis system that classifies food reviews as Positive, Negative, or Neutral.",
            "insights": ["NLP preprocessing", "Sentiment modeling", "Streamlit-based interface"],
            "tools": "Python, NLP, Streamlit",
            "link": "https://github.com/abhishekkashyap78/Food-Sentiment-Analyzer",
        },
        {
            "emoji": "🧑‍🦰",
            "title": "Face Identification System",
            "description": "A real-time face identification system using computer vision and a GUI-based application.",
            "insights": ["Face detection & recognition", "Tkinter-based desktop interface", "Camera/video input processing"],
            "tools": "Python, OpenCV, Tkinter",
            "link": "https://github.com/abhishekkashyap78/Face_Identification_tkinter",
        },
    ]


@st.cache_data
def get_certificates():
    return [
        {"title": "DUCAT Data Analytics Professional Certificate", "platform": "DUCAT", "image": "certificates/ducat_certificate.jpg"},
        {"title": "Python Programming Certificate", "platform": "GUVI & HCL", "image": "certificates/python_certificate.jpg"},
        {"title": "Data Science Certificate", "platform": "Oracle", "image": "certificates/oracle_datascience.jpg"},
        {"title": "Internship Certificate", "platform": "S O Infotech (P) Ltd., Noida", "image": "certificates/internship_certificate.jpg"},
        {"title": "Virtual Internship", "platform": "IBM Developer Skills Network (Generative AI)", "image": "certificates/ibm_virtual_internship.jpg"},
        {"title": "Generative AI Professional Certificate", "platform": "Oracle", "image": "certificates/oracle_genai.jpg"},
        {"title": "Research Presentation", "platform": "ICTEM 2.0 (International Conference)", "image": "certificates/research_presentation.jpg"},
    ]


# =========================
# Theme tokens + global CSS
# =========================
def theme_tokens(dark: bool) -> dict:
    if dark:
        return {
            "bg": "#0F1117",
            "surface": "#171A23",
            "surface_2": "#1D2130",
            "border": "#262B38",
            "text": "#E7EAF1",
            "muted": "#9AA3B2",
        }
    return {
        "bg": "#F6F7FA",
        "surface": "#FFFFFF",
        "surface_2": "#F0F2F7",
        "border": "#E3E6EE",
        "text": "#1A1D27",
        "muted": "#5B6472",
    }


def load_css(dark: bool) -> None:
    t = theme_tokens(dark)
    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500;600&display=swap');

        html, body, .stApp {{
            background-color: {t['bg']} !important;
            color: {t['text']} !important;
            font-family: 'Inter', sans-serif;
        }}
        section[data-testid="stSidebar"] {{
            background-color: {t['surface']} !important;
            border-right: 1px solid {t['border']};
        }}
        section[data-testid="stSidebar"] * {{
            color: {t['text']} !important;
        }}
        h1, h2, h3 {{
            font-family: 'Space Grotesk', sans-serif !important;
            letter-spacing: -0.01em;
        }}
        p, li, span, label, div {{
            color: {t['text']};
        }}
        hr {{
            border-color: {t['border']} !important;
        }}

        /* Kicker / eyebrow label used at the top of every page and section */
        .kicker {{
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.78rem;
            letter-spacing: 0.14em;
            text-transform: uppercase;
            color: var(--accent, {ACCENT['powerbi']});
            display: flex;
            align-items: center;
            gap: 8px;
            margin-bottom: 6px;
        }}
        .kicker::before {{
            content: "";
            width: 8px;
            height: 8px;
            border-radius: 2px;
            background: var(--accent, {ACCENT['powerbi']});
            display: inline-block;
        }}

        /* KPI tiles on the home page */
        .kpi-row {{
            display: flex;
            gap: 16px;
            flex-wrap: wrap;
            margin-top: 8px;
        }}
        .kpi-tile {{
            flex: 1;
            min-width: 150px;
            background: {t['surface']};
            border: 1px solid {t['border']};
            border-top: 3px solid var(--accent);
            border-radius: 10px;
            padding: 16px 18px;
        }}
        .kpi-value {{
            font-family: 'Space Grotesk', sans-serif;
            font-size: 1.9rem;
            font-weight: 700;
            color: {t['text']};
        }}
        .kpi-label {{
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.72rem;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: {t['muted']};
            margin-top: 2px;
        }}

        /* Project / dashboard-widget cards */
        .dash-card {{
            background: {t['surface']};
            border: 1px solid {t['border']};
            border-top: 3px solid var(--accent);
            border-radius: 10px;
            padding: 18px 20px;
            margin-bottom: 16px;
            transition: transform 0.15s ease, box-shadow 0.15s ease;
        }}
        .dash-card:hover {{
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(0,0,0,0.12);
        }}
        .dash-card h3 {{
            margin: 0 0 8px 0;
            font-size: 1.15rem;
        }}
        .dash-desc {{
            color: {t['muted']};
            margin-bottom: 10px;
            font-size: 0.95rem;
        }}
        .dash-insights {{
            margin: 0 0 12px 18px;
            padding: 0;
            font-size: 0.9rem;
        }}
        .dash-insights li {{
            margin-bottom: 3px;
        }}
        .tool-pills {{
            margin-bottom: 12px;
        }}
        .tool-pill {{
            display: inline-block;
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.72rem;
            background: {t['surface_2']};
            border: 1px solid {t['border']};
            color: {t['muted']};
            padding: 3px 9px;
            border-radius: 20px;
            margin: 0 6px 6px 0;
        }}
        .dash-link {{
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.85rem;
            font-weight: 600;
            color: var(--accent) !important;
            text-decoration: none;
        }}
        .dash-link:hover {{
            text-decoration: underline;
        }}

        /* Contact card */
        .contact-card {{
            background: {t['surface']};
            border: 1px solid {t['border']};
            border-radius: 12px;
            padding: 22px 26px;
            max-width: 460px;
        }}
        .contact-row {{
            display: flex;
            gap: 12px;
            padding: 10px 0;
            border-bottom: 1px solid {t['border']};
        }}
        .contact-row:last-child {{
            border-bottom: none;
        }}
        .contact-label {{
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.72rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: {t['muted']};
            min-width: 90px;
        }}
        .contact-value a {{
            color: {t['text']};
        }}

        /* Streamlit native metric widgets (used sparingly) */
        div[data-testid="stMetric"] {{
            background-color: {t['surface']};
            border: 1px solid {t['border']};
            border-radius: 10px;
            padding: 10px 14px;
        }}

        /* Download button */
        div[data-testid="stDownloadButton"] button {{
            font-family: 'JetBrains Mono', monospace;
            border-radius: 8px;
            border: 1px solid {ACCENT['powerbi']};
            color: {ACCENT['powerbi']};
            background: transparent;
        }}
        div[data-testid="stDownloadButton"] button:hover {{
            background: {ACCENT['powerbi']};
            color: {t['bg']};
        }}

        @media (prefers-reduced-motion: reduce) {{
            .dash-card {{ transition: none !important; }}
            .dash-card:hover {{ transform: none !important; }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def page_header(kicker: str, title: str, subtitle: str = "", accent: str = ACCENT["powerbi"]) -> None:
    st.markdown(
        f"""
        <div style="--accent:{accent}">
            <div class="kicker">{kicker}</div>
            <h1 style="margin-top:0;">{title}</h1>
            {f'<p style="color:var(--muted);">{subtitle}</p>' if subtitle else ''}
        </div>
        """,
        unsafe_allow_html=True,
    )


# =========================
# Reusable render helpers
# =========================
def project_card_html(project: dict, accent: str) -> str:
    insights_html = "".join(f"<li>{point}</li>" for point in project["insights"])
    tools_html = "".join(
        f"<span class='tool-pill'>{tool.strip()}</span>" for tool in project["tools"].split(",")
    )
    return f"""
    <div class="dash-card" style="--accent:{accent};">
        <h3>{project['emoji']} {project['title']}</h3>
        <div class="dash-desc">{project['description']}</div>
        <ul class="dash-insights">{insights_html}</ul>
        <div class="tool-pills">{tools_html}</div>
        <a class="dash-link" href="{project['link']}" target="_blank">View project →</a>
    </div>
    """


def render_project_section(label: str, projects: list, accent: str) -> None:
    st.markdown(f'<div class="kicker" style="--accent:{accent}">{label}</div>', unsafe_allow_html=True)
    for project in projects:
        st.markdown(project_card_html(project, accent), unsafe_allow_html=True)
    st.write("")


def safe_image(path: str, **kwargs) -> None:
    """Show an image if it exists, otherwise show a friendly placeholder note."""
    if os.path.exists(path):
        st.image(path, **kwargs)
    else:
        st.info(f"Image not found: {path}")


# =========================
# Sidebar / Navigation
# =========================
dark_mode = st.sidebar.toggle("🌙 Dark Mode", value=True)
load_css(dark_mode)

st.sidebar.markdown(
    f"""
    <div class="kicker">Portfolio</div>
    <h2 style="margin-top:0;">{PROFILE['name']}</h2>
    """,
    unsafe_allow_html=True,
)

PAGES = ["🏠 Home", "📂 Projects", "📜 Certificates", "📄 Resume", "📬 Contact"]
page = st.sidebar.radio("Navigate", PAGES, label_visibility="collapsed")

st.sidebar.markdown("---")
st.sidebar.markdown(
    f"""
    <div class="kicker" style="--accent:{ACCENT['ml']}">Role</div>
    <p style="margin-top:-6px;">{PROFILE['role']}</p>
    <div class="kicker" style="--accent:{ACCENT['sql']}">Stack</div>
    <p style="margin-top:-6px;">{PROFILE['skills']}</p>
    """,
    unsafe_allow_html=True,
)
st.sidebar.caption("Built with Streamlit")


# =========================
# Page renderers
# =========================
def render_home() -> None:
    page_header("Portfolio", f"Hi, I'm {PROFILE['name']} 👋", PROFILE["tagline"], ACCENT["powerbi"])

    col1, col2 = st.columns([1, 2])
    with col1:
        safe_image(PROFILE["photo"], width=180)
    with col2:
        st.markdown(
            """
            ### About Me
            - Passionate about **Data Science & Analytics**
            - Strong interest in **Business Insights**
            - Experience with **Power BI, SQL & ML projects**

            ### Portfolio Highlights
            - 📊 Interactive Power BI Dashboards
            - 🗄️ SQL Automation Projects
            - 🤖 Machine Learning Applications
            """
        )

    st.write("")
    st.markdown(
        f"""
        <div class="kpi-row">
            <div class="kpi-tile" style="--accent:{ACCENT['powerbi']}">
                <div class="kpi-value">30</div>
                <div class="kpi-label">Power BI Dashboards in 30 Days</div>
            </div>
            <div class="kpi-tile" style="--accent:{ACCENT['sql']}">
                <div class="kpi-value">Python</div>
                <div class="kpi-label">Primary Skill</div>
            </div>
            <div class="kpi-tile" style="--accent:{ACCENT['ml']}">
                <div class="kpi-value">Data Analytics & ML</div>
                <div class="kpi-label">Focus</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_projects() -> None:
    page_header("30-Day Challenge", "30 Power BI Dashboards in 30 Days", "A month-long sprint turning business questions into interactive reports.", ACCENT["powerbi"])
    challenge_col, projects_col = st.columns([1, 2])
    with challenge_col:
        st.metric("Dashboards completed", "30 / 30")
    with projects_col:
        st.markdown("Selected dashboards from the challenge are featured below, alongside my SQL and machine learning work.")
        st.markdown("[Explore all 30 dashboards on GitHub](https://github.com/abhishekkashyap78/30-Days-30-Dashboards)")
    render_project_section("📊 Power BI", get_powerbi_projects(), ACCENT["powerbi"])
    render_project_section("🗄️ SQL", get_sql_projects(), ACCENT["sql"])
    render_project_section("🤖 Machine Learning", get_ml_projects(), ACCENT["ml"])


def render_certificates() -> None:
    page_header("Credentials", "My Certifications", accent=ACCENT["certs"])
    certs = get_certificates()
    cols = st.columns(3)
    for i, cert in enumerate(certs):
        with cols[i % 3]:
            with st.container(border=True):
                safe_image(cert["image"], use_container_width=True)
                st.markdown(f"**{cert['title']}**")
                st.caption(cert["platform"])


def render_resume() -> None:
    page_header("Resume", f"{PROFILE['name']}", "Data Analyst | ML Enthusiast", ACCENT["sql"])

    st.markdown(
        """
        ### 🧾 Professional Summary
        Aspiring Data Analyst and Machine Learning Engineer with hands-on experience
        in building Power BI dashboards, SQL automation systems, and end-to-end
        machine learning applications. Strong analytical mindset with a focus on
        transforming data into actionable business insights.

        ### 🛠️ Technical Skills
        - **Programming:** Python, SQL
        - **Data Analysis:** Pandas, NumPy, Excel, Power BI
        - **Machine Learning:** Supervised ML, NLP, Computer Vision
        - **Tools & Platforms:** Streamlit, Git, GitHub

        ### 📌 Key Projects
        - Completed 30 Power BI dashboards in 30 days
        - Face Identification System (OpenCV, Tkinter)
        - Food Sentiment Analyzer (NLP + Streamlit)
        - Spam Message Classifier (Machine Learning, NLP)
        - Banking Automation System (SQL, Stored Procedures)
        - Power BI Dashboards (HR, IPL, COVID-19, Olympics)
        """
    )

    st.write("")
    if os.path.exists(PROFILE["resume"]):
        with open(PROFILE["resume"], "rb") as f:
            st.download_button(
                label="📄 Download Resume (PDF)",
                data=f,
                file_name=os.path.basename(PROFILE["resume"]),
                mime="application/pdf",
            )
    else:
        st.warning("⚠️ Resume PDF not found. Please upload it to the project folder.")


def render_contact() -> None:
    page_header("Get in touch", "Contact Me", accent=ACCENT["ml"])
    st.markdown(
        f"""
        <div class="contact-card">
            <div class="contact-row">
                <div class="contact-label">Phone</div>
                <div class="contact-value">{PROFILE['phone']}</div>
            </div>
            <div class="contact-row">
                <div class="contact-label">Email</div>
                <div class="contact-value"><a href="mailto:{PROFILE['email']}">{PROFILE['email']}</a></div>
            </div>
            <div class="contact-row">
                <div class="contact-label">GitHub</div>
                <div class="contact-value"><a href="{PROFILE['github']}" target="_blank">{PROFILE['github']}</a></div>
            </div>
            <div class="contact-row">
                <div class="contact-label">Location</div>
                <div class="contact-value">{PROFILE['location']}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.write("")
    st.success("Thank you for visiting my portfolio 🙌")


PAGE_RENDERERS = {
    "🏠 Home": render_home,
    "📂 Projects": render_projects,
    "📜 Certificates": render_certificates,
    "📄 Resume": render_resume,
    "📬 Contact": render_contact,
}

PAGE_RENDERERS[page]()
