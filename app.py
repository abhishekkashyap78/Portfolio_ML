import streamlit as st
import os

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
        "📜 Certificates",
        "📄 Resume",
        "📬 Contact"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("**Role:** Aspiring Data Analyst / ML Engineer")
st.sidebar.markdown("**Skills:** Python, ML, SQL, Power BI, Streamlit")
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
        - Passionate about **Data Science & Analytics**
        - Strong interest in **Business Insights**
        - Experience with **Power BI, SQL & ML projects**

        ### Portfolio Highlights
        - 📊 Interactive Power BI Dashboards  
        - 🗄️ SQL Automation Projects  
        - 🤖 Machine Learning Applications  
        """)

    st.markdown("---")
    c1, c2, c3 = st.columns(3)
    c1.metric("Projects", "25+")
    c2.metric("Primary Skill", "Python")
    c3.metric("Focus", "Data Analytics & ML")

# =========================
# PROJECTS PAGE
# =========================
elif page == "📂 Projects":
    st.title("📂 My Projects")

    # ---------- POWER BI ----------
    st.markdown("## 📊 Power BI Projects")

    st.markdown("""
    ### 🏅 Olympics Analysis Dashboard
    **Description:**  
    An interactive dashboard analyzing Olympic medal trends across countries and sports.  

    **Key Insights:**  
    - Top-performing countries over time  
    - Medal distribution by sport & gender  

    **Tools:** Power BI, DAX, Excel  
    """)
    st.markdown("[🔗 View Project](https://github.com/abhishekkashyap78/Olympics---power-bi)")
    st.markdown("---")

    st.markdown("""
    ### 🦠 COVID-19 Analysis Dashboard
    **Description:**  
    A global COVID-19 analysis showing confirmed cases, deaths, and recovery trends.  

    **Key Insights:**  
    - Country-wise impact comparison  
    - Daily growth trends  

    **Tools:** Power BI, SQL, Excel  
    """)
    st.markdown("[🔗 View Project](https://github.com/abhishekkashyap78/Covid--19-)")
    st.markdown("---")

    st.markdown("""
    ### 🏏 Sachin Tendulkar Career Analysis
    **Description:**  
    A detailed analysis of Sachin Tendulkar’s cricket career using match-wise data.  

    **Key Insights:**  
    - Performance by year and format  
    - Century & consistency analysis  

    **Tools:** Power BI, Excel  
    """)
    st.markdown("[🔗 View Project](https://github.com/abhishekkashyap78/sachin-tendulka---Power-bi)")
    st.markdown("---")

    st.markdown("""
    ### 🧑‍💼 HR Analytics Dashboard
    **Description:**  
    HR dashboard focusing on employee attrition and performance metrics.  

    **Key Insights:**  
    - Attrition by department & experience  
    - Salary vs retention analysis  

    **Tools:** Power BI, DAX  
    """)
    st.markdown("[🔗 View Project](https://github.com/abhishekkashyap78/Power-BI-project-on-HR-Analytics)")
    st.markdown("---")

    st.markdown("""
    ### 🏏 IPL Analysis Dashboard
    **Description:**  
    IPL match and player performance analysis across multiple seasons.  

    **Key Insights:**  
    - Top teams & players  
    - Toss impact on match results  

    **Tools:** Power BI, Excel  
    """)
    st.markdown("[🔗 View Project](https://github.com/abhishekkashyap78/Ipl-Analysis-)")

    # ---------- SQL ----------
    st.markdown("---")
    st.markdown("## 🗄️ SQL Project")

    st.markdown("""
    ### 🏦 Banking Automation System
    **Description:**  
    SQL-based system for automating banking operations.

    **Features:**  
    - Account creation  
    - Transaction management  
    - Stored procedures & triggers  

    **Tools:** MySQL / SQL Server  
    """)
    st.markdown("[🔗 View Project](https://github.com/abhishekkashyap78/Banking-Automation)")

   
 # ---------- ML PROJECTS ----------
    st.markdown("---")
    st.markdown("## 🤖 Machine Learning Projects")

    st.markdown("""
    ### 🌸 Iris Flower Classification
    **Description:**  
    Built a supervised machine learning model to classify Iris flower species based on sepal and petal measurements.

    **What I Did:**  
    - Data preprocessing & feature selection  
    - Trained classification models  
    - Evaluated accuracy  

    **Tech Stack:** Python, Pandas, Scikit-learn  

    [🔗 View Project](https://github.com/abhishekkashyap78/iris-flower-classification)
    """)

    st.markdown("---")

    st.markdown("""
    ### 📧 Spam Message Classifier
    **Description:**  
    Developed an NLP-based model to classify messages as **Spam** or **Not Spam**.

    **What I Did:**  
    - Text cleaning & vectorization (TF-IDF)  
    - Trained ML classification models  
    - Built prediction pipeline  

    **Tech Stack:** Python, NLP, Scikit-learn  

    [🔗 View Project](https://github.com/abhishekkashyap78/Spam-project)
    """)

    st.markdown("---")

    st.markdown("""
    ### 🍔 Food Sentiment Analyzer
    **Description:**  
    A sentiment analysis system that classifies food reviews as **Positive, Negative, or Neutral**.

    **What I Did:**  
    - NLP preprocessing  
    - Sentiment modeling  
    - Streamlit-based interface  

    **Tech Stack:** Python, NLP, Streamlit  

    [🔗 View Project](https://github.com/abhishekkashyap78/Food-Sentiment-Analyzer)
    """)

    st.markdown("---")

    st.markdown("""
    ### 🧑‍🦰 Face Identification System
    **Description:**  
    A real-time face identification system using computer vision and a GUI-based application.

    **What I Did:**  
    - Face detection & recognition  
    - Tkinter-based desktop interface  
    - Camera/video input processing  

    **Tech Stack:** Python, OpenCV, Tkinter  

    [🔗 View Project](https://github.com/abhishekkashyap78/Face_Identification_tkinter)
    """)



# =========================
# CERTIFICATES PAGE
# =========================
elif page == "📜 Certificates":
    st.title("📜 My Certifications")

    certificates = [
        {
            "title": "🏅 DUCAT Data Analytics Professional Certificate",
            "platform": "DUCAT",
            "image": "certificates/ducat_certificate.jpg"
        },
        {
            "title": "🐍 Python Programming Certificate",
            "platform": "GUVI & HCL",
            "image": "certificates/python_certificate.jpg"
        },
        {
            "title": "📊 Data Science Certificate",
            "platform": "Oracle",
            "image": "certificates/oracle_datascience.jpg"
        },
        {
            "title": "💼 Internship Certificate",
            "platform": "S O Infotech (P) Ltd., Noida",
            "image": "certificates/internship_certificate.jpg"
        },
        {
            "title": "🤖 Virtual Internship",
            "platform": "IBM Developer Skills Network (Generative AI)",
            "image": "certificates/ibm_virtual_internship.jpg"
        },
        {
            "title": "✨ Generative AI Professional Certificate",
            "platform": "Oracle",
            "image": "certificates/oracle_genai.jpg"
        },
        {
            "title": "📖 Research Presentation",
            "platform": "ICTEM 2.0 (International Conference)",
            "image": "certificates/research_presentation.jpg"
        }
    ]

    for cert in certificates:
        st.subheader(cert["title"])
        st.write(f"**Platform:** {cert['platform']}")

        image_path = cert["image"]
        if os.path.exists(image_path):
            st.image(image_path, width=700)
        else:
            st.info(f"Image not found: {image_path}")

        st.markdown("---")
# =========================
# RESUME PAGE
# =========================
elif page == "📄 Resume":
    st.title("📄 Resume")
    st.subheader("Abhishek Kashyap — Data Analyst | ML Enthusiast")

    st.markdown("""
    ### 🧾 Professional Summary
    Aspiring Data Analyst and Machine Learning Engineer with hands-on experience
    in building Power BI dashboards, SQL automation systems, and end-to-end
    machine learning applications. Strong analytical mindset with a focus on
    transforming data into actionable business insights.
    """)

    st.markdown("""
    ### 🛠️ Technical Skills
    - **Programming:** Python, SQL  
    - **Data Analysis:** Pandas, NumPy, Excel, Power BI  
    - **Machine Learning:** Supervised ML, NLP, Computer Vision  
    - **Tools & Platforms:** Streamlit, Git, GitHub  
    """)

    st.markdown("""
    ### 📌 Key Projects
    - Face Identification System (OpenCV, Tkinter)  
    - Food Sentiment Analyzer (NLP + Streamlit)  
    - Spam Message Classifier (Machine Learning, NLP)  
    - Banking Automation System (SQL, Stored Procedures)  
    - Power BI Dashboards (HR, IPL, COVID-19, Olympics)  
    """)

    st.markdown("### ⬇️ Download Resume")

    try:
        with open("Abhishek_Kashyap_Resume.pdf", "rb") as f:
            st.download_button(
                label="📄 Download Resume (PDF)",
                data=f,
                file_name="Abhishek_Kashyap_Resume.pdf",
                mime="application/pdf"
            )
    except FileNotFoundError:
        st.warning("⚠️ Resume PDF not found. Please upload it to the project folder.")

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

    st.success("Thank you for visiting my portfolio 🙌")
