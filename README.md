# 🧠 ML Portfolio – Iris Classifier (Streamlit App)

This is a **Machine Learning portfolio project** built by **Abhishek**.  
It showcases how I take a model from **training** to **deployment** using **Streamlit**.

---

## 🚀 Project Overview

- Problem: Classify **Iris flowers** into three species based on their measurements.
- Type: **Multi-class classification**
- Tech:
  - Python
  - Scikit-learn (RandomForestClassifier)
  - Streamlit
  - Joblib

The app includes:
- A **Home** page with my introduction
- A **Projects** page describing my work
- A **Live ML Demo** (Iris classifier)
- A **Contact** section to reach me

---

## 🧪 Machine Learning Details

- **Dataset**: Iris dataset from `sklearn.datasets`
- **Features**:
  - Sepal length (cm)
  - Sepal width (cm)
  - Petal length (cm)
  - Petal width (cm)
- **Target**:
  - Setosa
  - Versicolor
  - Virginica

### Pipeline

1. Load the Iris dataset  
2. Split into **train** and **test** sets  
3. Scale features using **StandardScaler**  
4. Train a **RandomForestClassifier**  
5. Evaluate model using **accuracy** and **classification report**  
6. Save the following artifacts:
   - `model.pkl`
   - `scaler.pkl`
   - `feature_names.pkl`
   - `target_names.pkl`

Training code is in: **`train_model.py`**  
Streamlit app code is in: **`app.py`**

---

## 🛠️ How to Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/your-username/ml-portfolio-iris.git
cd ml-portfolio-iris
