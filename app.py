import streamlit as st

# =========================
# Page Config
# =========================
st.set_page_config(
    page_title="Abhishek Kashyap | ML Portfolio",
    page_icon="🤖",
    layout="wide"
)

# =========================
# THEME TOGGLE
# =========================
theme = st.sidebar.toggle("🌙 Dark Mode")

if theme:
    st.markdown(
        """
        <style>
        body {
            background-color: #0e1117;
            color: white;
        }
        .stApp {
            background-color: #0e1117;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

# =========================
# Sidebar Navigation
# =========================
st.sidebar.title("👨‍💻 Abhishek Kashyap's Portfolio")

page = st.sidebar.radio(
    "Navigate",
    [
        "🏠 Home",
        "📂 Projects",
        "📄 Resume",
        "🧪 ML Demo: Iris Classifier",
        "📧 ML Demo: Spam Classifier",
        "🍔 ML Demo: Food Sentiment Analyzer",
        "📬 Contact"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("**Role:** Aspiring Data Analyst / ML Engineer")
st.sidebar.markdown("**Skills:** Python, ML, SQL, Power BI, Streamlit")
st.sidebar.markdown("---")
st.sidebar.markdown("Built with ❤️ using Streamlit")

# =========================
# HOME PAGE
# =========================
if page == "🏠 Home":
    st.title("👋 Hi, I'm Abhishek Kashyap")
    st.subheader("Data Analyst | Machine Learning Enthusiast")

    col1, col2 = st.columns([1, 2])

    with col1:
        try:
            st.image("abhishekkashyap.jpg", width=180)
        except:
            st.write("📸 Add abhishekkashyap.jpg")

    with col2:
        st.markdown("""
        ### About Me
        - Passionate about **Data Science & Machine Learning**
        - Strong interest in **Analytics & Business Insights**
        - Love building **end-to-end projects**

        ### What this Portfolio Shows
        - 📊 Power BI dashboards  
        - 🗄️ SQL analytics projects  
        - 🤖 ML & Computer Vision projects  
        """)

    st.markdown("---")

    c1, c2, c3 = st.columns(3)
    c1.metric("Projects", "12+")
    c2.metric("Primary Skill", "Python")
    c3.metric("Focus", "Data & ML")

# =========================
# PROJECTS PAGE
# =========================
elif page == "📂 Projects":
    st.title("📂 My Projects")
    st.markdown("A categorized view of my **Power BI, SQL, and Machine Learning projects**.")

    st.markdown("## 📊 Power BI Projects")
    st.markdown("### 🏅 Olympics Analysis — Power BI")
    st.markdown("[🔗 View Project](https://github.com/abhishekkashyap78/Olympics---power-bi)")

    st.markdown("### 🦠 COVID-19 Analysis Dashboard — Power BI")
    st.markdown("[🔗 View Project](https://github.com/abhishekkashyap78/Covid--19-)")

    st.markdown("### 🏏 Sachin Tendulkar Career Analysis — Power BI")
    st.markdown("[🔗 View Project](https://github.com/abhishekkashyap78/sachin-tendulka---Power-bi)")

    st.markdown("### 🧑‍💼 HR Analytics Dashboard — Power BI")
    st.markdown("[🔗 View Project](https://github.com/abhishekkashyap78/Power-BI-project-on-HR-Analytics)")

    st.markdown("### 🏏 IPL Analysis Dashboard — Power BI")
    st.markdown("[🔗 View Project](https://github.com/abhishekkashyap78/Ipl-Analysis-)")

    st.markdown("---")

    st.markdown("## 🗄️ SQL Projects")
    st.markdown("""
    ### 🔹 Banking Automation System (SQL)
    - Account creation & transaction automation
    - Stored procedures, triggers & transactions
    """)
    st.markdown("[🔗 View Project](https://github.com/abhishekkashyap78/Banking-Automation)")

    st.markdown("---")

    st.markdown("## 🤖 Machine Learning Projects")
    st.markdown("""
    - Iris Flower Classification  
    - Spam Message Classifier  
    - Food Sentiment Analyzer  
    - Face Identification System (Tkinter + OpenCV)
    """)

# =========================
# RESUME PAGE
# =========================
elif page == "📄 Resume":
    st.title("📄 Resume")
    st.subheader("Abhishek Kashyap — Data Analyst | ML Enthusiast")

    st.markdown("""
    ### 🧾 Professional Summary
    Aspiring Data Analyst and Machine Learning Engineer with hands-on experience
    in SQL automation, Power BI dashboards, and end-to-end ML applications.
    """)

    st.markdown("""
    ### 🛠️ Technical Skills
    - Python, SQL  
    - Pandas, NumPy, Power BI  
    - Machine Learning, NLP, Computer Vision  
    - Streamlit, Git, GitHub
    """)

    st.markdown("""
    ### 📌 Key Projects
    - Face Identification System  
    - Food Sentiment Analyzer  
    - Spam Message Classifier  
    - Banking Automation System  
    - Power BI Dashboards
    """)

    st.markdown("### ⬇️ Download Resume")
    try:
        with open("Abhishek_Kashyap_Resume.pdf", "rb") as f:
            st.download_button(
                "📄 Download Resume (PDF)",
                f,
                file_name="Abhishek_Kashyap_Resume.pdf",
                mime="application/pdf"
            )
    except:
        st.warning("Resume PDF not found.")

# =========================
# DEMO PAGES
# =========================
elif page == "🧪 ML Demo: Iris Classifier":
    st.title("🧪 Iris Flower Classifier")
    st.success("🌸 Predicted Species: Setosa (Demo)")

elif page == "📧 ML Demo: Spam Classifier":
    st.title("📧 Spam Classifier")
    if st.button("Predict"):
        st.success("✅ Not Spam (Demo)")

elif page == "🍔 ML Demo: Food Sentiment Analyzer":
    st.title("🍔 Food Sentiment Analyzer")
    if st.button("Analyze"):
        st.success("😊 Positive Sentiment (Demo)")

# =========================
# CONTACT PAGE
# =========================
elif page == "📬 Contact":
    st.title("📬 Contact Me")
    st.markdown("""
    **📞 Phone:** 8755679321  
    **📧 Email:** abhishekkashyap@gmail.com  
    **🐙 GitHub:** https://github.com/abhishekkashyap78  
    **📍 Location:** India
    """)
    st.write("Thank you for visiting my portfolio 🙌")
