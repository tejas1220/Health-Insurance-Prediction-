# 🏥 Health Insurance Cost Prediction System

## 📌 Project Overview

The **Health Insurance Cost Prediction System** is a Machine Learning-based application developed to estimate an individual's medical insurance charges based on personal, demographic, and lifestyle-related factors.

The project uses historical health insurance data to analyze relationships between different features, including age, gender, Body Mass Index (BMI), number of children, smoking habits, and geographical region.

A **Random Forest Regression** algorithm is used to predict insurance costs. The trained Machine Learning model is integrated with an interactive **Streamlit web application**, allowing users to enter their information and receive estimated insurance charges in real time.

The main objective of this project is to demonstrate how Machine Learning can be applied to real-world regression problems through data analysis, model development, and web application integration.

---

## 🎯 Project Objectives

- Develop a Machine Learning model to predict health insurance costs.
- Analyze the relationship between personal characteristics and insurance charges.
- Perform Exploratory Data Analysis (EDA) to discover meaningful insights.
- Apply data preprocessing and feature engineering techniques.
- Train and evaluate a Random Forest Regression model.
- Build an interactive Streamlit application for real-time predictions.
- Understand the practical implementation of an end-to-end Machine Learning project.

---

## 📊 Dataset Information

The project uses a Health Insurance dataset containing information about individuals and their corresponding medical insurance charges.

### Dataset Features

| Feature | Description |
|---|---|
| Age | Age of the individual |
| Sex | Gender of the individual |
| BMI | Body Mass Index |
| Children | Number of dependent children |
| Smoker | Smoking status (Yes/No) |
| Region | Residential geographical region |
| Charges | Medical insurance cost (Target Variable) |

**Target Variable:** `Charges`

**Problem Type:** Supervised Machine Learning – Regression.

---

## ⚙️ Technologies & Tools Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Pandas | Data Manipulation and Analysis |
| NumPy | Numerical Computation |
| Matplotlib | Data Visualization |
| Seaborn | Statistical Visualization |
| Scikit-learn | Machine Learning |
| Random Forest Regressor | Prediction Model |
| Streamlit | Web Application Development |
| Pickle | Model Serialization |
| Jupyter Notebook | Data Analysis and Model Development |
| VS Code | Application Development |

---

## 🔍 Project Workflow

The project follows an end-to-end Machine Learning workflow:

**1. Data Collection**
- Imported the health insurance dataset using Pandas.
- Examined dataset dimensions, columns, and data types.

**2. Data Cleaning**
- Checked missing values and duplicate records.
- Identified data inconsistencies.
- Prepared the dataset for further analysis.

**3. Exploratory Data Analysis (EDA)**
- Analyzed the distribution of insurance charges.
- Studied the relationship between age and insurance costs.
- Examined the impact of smoking habits on medical charges.
- Analyzed BMI and insurance cost relationships.
- Used different visualization techniques to identify patterns.

**4. Data Preprocessing**
- Prepared numerical and categorical features.
- Applied categorical encoding techniques.
- Separated independent and dependent variables.
- Split the dataset into training and testing sets.

**5. Model Building**
- Implemented Random Forest Regression.
- Trained the model using the prepared training dataset.
- Generated insurance cost predictions.

**6. Model Evaluation**
- Evaluated the model using regression performance metrics.
- Compared actual and predicted insurance charges.
- Analyzed model performance.

**7. Model Integration**
- Saved the trained Machine Learning model using Pickle.
- Integrated the model into the Streamlit application.

**8. Web Application Development**
- Developed an interactive user interface using Streamlit.
- Added input fields for individual information.
- Displayed estimated insurance charges based on user inputs.

---

## 🤖 Machine Learning Algorithm

### Random Forest Regression

Random Forest Regression is an ensemble Machine Learning algorithm that combines multiple Decision Trees to generate predictions.

In this project, Random Forest Regression is used to estimate medical insurance charges based on individual characteristics and lifestyle factors.

**Why Random Forest Regression?**

- Handles complex relationships between features.
- Captures nonlinear patterns in data.
- Combines multiple decision trees for prediction.
- Reduces the risk of overfitting compared with a single decision tree.

---

## 📂 Project Structure

```text
Health-Insurance-Prediction/
│
├── 📓 Health_Insurance_Prediction.ipynb
│   └── Data Analysis, EDA & Model Training
│
├── 📊 Health_Insurance.csv
│   └── Health Insurance Dataset
│
├── 🌐 Health_Insurance_app.py
│   └── Streamlit Web Application
│
└── 📄 README.md
    └── Project Documentation
```

## 👨‍💻 Author

**Tejas Vitthal Dubal**

🎓 BE – Artificial Intelligence & Data Science

**Technical Skills:**

Python | Machine Learning | Data Science | Pandas | NumPy | Matplotlib | Seaborn | Scikit-learn | Streamlit



---

⭐ **If you find this project useful, consider giving this repository a star!**
