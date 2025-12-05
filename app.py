# app.py

import streamlit as st
import joblib
import numpy as np

# =========================
# Load Iris ML Artifacts
# =========================
@st.cache_resource
def load_iris_artifacts():
    model = joblib.load("model.pkl")
    scaler = joblib.load("scaler.pkl")
    feature_names = joblib.load("feature_names.pkl")
    target_names = joblib.load("target_names.pkl")
    return model, scaler, feature_names, target_names

iris_model, iris_scaler, feature_names, target_names = load_iris_artifacts()

# =========================
# Load Spam Classifier Artifacts
# =========================
@st.cache_resource
def load_spam_artifacts():
    spam_model = joblib.load("spam_clf.pkl")          # <- apna file naam
    # spam_vectorizer = joblib.load("spam_vectorizer (1).pkl")
    return spam_model

# =========================
# Page Config
# =========================
st.set_page_config(
    page_title="Abhishek Kashyap | ML Portfolio",
    page_icon="🤖",
    layout="wide"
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
        "🧪 ML Demo: Iris Classifier",
        "📧 ML Demo: Spam Classifier",
        "📬 Contact"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("**Role:** Aspiring Data Analyst / ML Engineer")
st.sidebar.markdown("**Skills:** Python, ML, SQL, Streamlit")
st.sidebar.markdown("---")
st.sidebar.markdown("Built with ❤️ using Streamlit")


# =========================
# 1. Home Page
# =========================
if page == "🏠 Home":
    st.title("👋 Hi, I'm Abhishek Kashyap")
    st.subheader("Data & ML Enthusiast")

    col1, col2 = st.columns([2, 3])

    with col1:
        st.markdown("""
        ### About Me
        - Passionate about **Data Science & Machine Learning**
        - Enjoy building **end-to-end projects** (data → model → deployment)
        - Love learning new tech and solving real-world problems
        """)

    with col2:
        st.markdown("""
        ### What You'll Find Here
        - 📂 Overview of my **projects**
        - 🧪 Live ML demos (Iris & Spam Classifier)
        - 📬 Ways to **reach out** to me

        This portfolio is built using **Streamlit** and showcases
        how I work with **machine learning models** and deploy them
        as interactive web apps.
        """)

    st.markdown("---")
    st.markdown("### Highlights")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric("ML Projects", "3+")
    with c2:
        st.metric("Programming", "Python")
    with c3:
        st.metric("Focus Area", "Data & ML")


# =========================
# 2. Projects Page
# =========================
elif page == "📂 Projects":
    st.title("📂 Projects")

    st.markdown("""
    ### 1️⃣ 🧪 Iris Flower Classifier (Live Demo)
    - Supervised ML model using **RandomForestClassifier**
    - Dataset: Classic **Iris dataset** (150 samples, 3 classes)
    - Features:
        - Sepal length
        - Sepal width
        - Petal length
        - Petal width
    - Deployed using **Streamlit**

    **What it demonstrates:**
    - Data preprocessing (train/test split, scaling)
    - Model training & evaluation
    - Saving models as `.pkl` files
    - Integrating ML model in a web app
    """)

    st.markdown("---")

    st.markdown("""
    ### 2️⃣ 📧 Spam Classifier (Live Demo)
    - Text classification model to detect **Spam vs Not Spam**
    - Uses:
        - Text preprocessing
        - Vectorization (e.g., CountVectorizer / TF-IDF)
        - A classification algorithm (e.g., Naive Bayes / Logistic Regression)

    **What it demonstrates:**
    - NLP pipeline (text → vectors → prediction)
    - Handling real-world text data
    - Deploying NLP model in a Streamlit app
    """)

    st.markdown("---")
    st.markdown("""
    ### 🎯 Future Project Ideas
    - Movie recommendation system using content-based filtering  
    - Customer segmentation using clustering  
    - Sales forecasting using time-series models  
    """)


# =========================
# 3. ML Demo Page – Iris
# =========================
elif page == "🧪 ML Demo: Iris Classifier":
    st.title("🧪 Iris Flower Classifier")
    st.write("Interact with a trained ML model and see predictions in real-time.")

    st.markdown("#### 1. Input Features")

    f1, f2, f3, f4 = feature_names

    col1, col2 = st.columns(2)

    with col1:
        v1 = st.slider(f1, 4.0, 8.0, 5.5, 0.1)
        v2 = st.slider(f2, 2.0, 4.5, 3.0, 0.1)
    with col2:
        v3 = st.slider(f3, 1.0, 7.0, 4.0, 0.1)
        v4 = st.slider(f4, 0.1, 2.5, 1.3, 0.1)

    input_data = np.array([[v1, v2, v3, v4]])

    st.markdown("---")
    if st.button("🔮 Predict Species"):
        scaled = iris_scaler.transform(input_data)
        pred_class = iris_model.predict(scaled)[0]
        pred_proba = iris_model.predict_proba(scaled)[0]

        class_name = target_names[pred_class]

        st.markdown("### ✅ Prediction Result")
        st.success(f"Predicted Species: **{class_name}**")

        st.markdown("#### Class Probabilities")
        for i, name in enumerate(target_names):
            st.write(f"- {name}: `{pred_proba[i]:.3f}`")

        st.markdown("#### Model Info")
        st.write("- Algorithm: **RandomForestClassifier**")
        st.write("- Trained on: **Iris dataset**")
        st.write("- Task: **Multi-class classification**")

    st.markdown("---")
    with st.expander("📘 How This Model Was Built"):
        st.markdown("""
        1. Loaded the **Iris dataset** from scikit-learn  
        2. Split into **train/test** sets  
        3. Applied **StandardScaler** on features  
        4. Trained a **RandomForestClassifier**  
        5. Evaluated using **accuracy** & **classification report**  
        6. Saved:
           - `model.pkl` (trained model)  
           - `scaler.pkl` (preprocessing)  
           - `feature_names.pkl`, `target_names.pkl`
        """)


# =========================
# 4. ML Demo Page – Spam Classifier
# =========================
elif page == "📧 ML Demo: Spam Classifier":
    st.title("📧 Spam Message Classifier")
    st.write("Paste any message or email text and the model will predict whether it is **Spam** or **Not Spam**.")

    # Load spam artifacts only when this page is opened
    spam_model = load_spam_artifacts()

    st.markdown("#### 1. Enter Message Text")
    user_text = st.text_area(
        "Type or paste a message:",
        height=150,
        placeholder="e.g. Congratulations! You've won a lottery of $10,000. Click here to claim now..."
    )

    if st.button("🚀 Predict Spam / Not Spam"):
        if not user_text.strip():
            st.warning("Please enter some text first.")
        else:
            # Vectorize input
            #X = spam_vectorizer.transform([user_text])
            pred = spam_model.predict([user_text])[0]

            # Assuming 1 = spam, 0 = ham (normal)
            label = "Spam" if pred == 1 else "Not Spam"
            if label == "Spam":
                st.error("⚠️ This looks like **SPAM**.")
            else:
                st.success("✅ This looks **NOT SPAM** (Ham).")

            # If predict_proba available     
            if hasattr(spam_model, "predict_proba"):
                proba = spam_model.predict_proba([user_text])[0]
                st.markdown("#### Class Probabilities")
                st.write(f"- Not Spam (0): `{proba[0]:.3f}`")
                st.write(f"- Spam (1): `{proba[1]:.3f}`")

    st.markdown("---")
    with st.expander("📘 How This Spam Model Was Built (Summary)"):
        st.markdown("""
        - Collected / used a **SMS / email spam dataset**  
        - Performed **text cleaning** (lowercasing, punctuation removal, etc.)  
        - Converted text into numeric features using **CountVectorizer / TF-IDF**  
        - Trained a classification model (e.g., **Naive Bayes / Logistic Regression / SVM**)  
        - Saved:
            - `spam_model.pkl` (trained classifier)  
            - `spam_vectorizer.pkl` (fitted vectorizer)  
        - Loaded these artifacts in the Streamlit app for real-time prediction.
        """)


# =========================
# 5. Contact Page
# =========================
elif page == "📬 Contact":
    st.title("📬 Contact")

    st.markdown("""
    You can reach out to me for:
    - Internship / Job opportunities
    - Collaborations on ML / Data projects
    - Any help related to Python, ML, or Streamlit
    """)

    st.markdown("---")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Phone:** 8755679321")
        st.markdown("**Email:** abhishekkashyap@gmail.com")  # yahan '@gmail.com' type correct kar sakte ho 🙂
        st.markdown("**LinkedIn:** https://www.linkedin.com/in/abhishek-kashyap-b7962629b/")
    with col2:
        st.markdown("**GitHub:** https://github.com/abhishekkashyap78")
        st.markdown("**Location:** India")

    st.markdown("---")
    st.write("Thank you for visiting my portfolio! 🙌")
