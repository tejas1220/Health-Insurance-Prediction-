# 🏥 Health Insurance Cost Prediction System

## 📌 Project Overview

The **Health Insurance Cost Prediction System** is a Machine Learning-based application designed to predict an individual's medical insurance charges based on personal and lifestyle-related factors.

The project uses historical insurance data to identify patterns and relationships between factors such as age, gender, BMI, number of children, smoking habits, and geographical region to estimate insurance costs.

A **Random Forest Regression** model is implemented to generate predictions, and the trained model is integrated into an interactive **Streamlit web application**, allowing users to enter their details and receive estimated insurance charges in real time.

## 🎯 Project Objectives

- Predict medical insurance costs using Machine Learning.
- Understand the impact of personal and lifestyle factors on insurance charges.
- Perform Exploratory Data Analysis (EDA) to identify important patterns.
- Build and evaluate a regression model.
- Develop an interactive web application for real-time predictions.

## 📊 Dataset Information

The dataset contains information about individuals and their medical insurance charges.

**Features used:**

| Feature | Description |
|---|---|
| Age | Age of the individual |
| Sex | Gender of the individual |
| BMI | Body Mass Index |
| Children | Number of dependents |
| Smoker | Smoking status (Yes/No) |
| Region | Residential geographical region |
| Charges | Medical insurance cost (Target Variable) |

## ⚙️ Technologies & Tools Used

- **Programming Language:** Python
- **Data Manipulation:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn
- **Model:** Random Forest Regressor
- **Web Framework:** Streamlit
- **Development Environment:** Jupyter Notebook, VS Code
- **Model Serialization:** Pickle

## 🔍 Project Workflow

1. **Data Collection:** Imported the health insurance dataset.
2. **Data Cleaning:** Checked missing values, duplicate records, and data consistency.
3. **Exploratory Data Analysis (EDA):** Analyzed relationships between insurance charges and different features.
4. **Data Preprocessing:** Encoded categorical variables and prepared data for model training.
5. **Model Training:** Trained a Random Forest Regression model.
6. **Model Evaluation:** Evaluated model performance using regression evaluation metrics.
7. **Model Saving:** Saved the trained model using Pickle.
8. **Web Application:** Integrated the trained model with Streamlit.
9. **Prediction:** Enabled users to enter personal details and obtain estimated insurance charges.

## 🤖 Machine Learning Model

**Random Forest Regression**

Random Forest Regression is an ensemble learning algorithm that combines multiple decision trees to produce more reliable predictions.

It is used in this project to predict medical insurance charges based on individual characteristics and lifestyle factors.

## 🌐 Application Features

- Interactive and user-friendly interface.
- Input fields for personal and lifestyle information.
- Real-time insurance cost prediction.
- Machine Learning model integration.
- Automated prediction using the trained Random Forest model.

🏥 Health-Insurance-Prediction/
│
├── 📓 Health_Insurance_Prediction.ipynb
│   └── Data Analysis, EDA & Model Training
│
├── 📊 Health_Insurance.csv
│   └── Dataset
│
├── 🌐 Health_Insurance_app.py
│   └── Streamlit Web Application
│
└── 📄 README.md
    └── Project Documentation


## 👨‍💻 Author

**Tejas Vitthal Dubal**

BE – Artificial Intelligence & Data Science

**Skills:** Python | Machine Learning | Data Science | Pandas | NumPy | Scikit-learn | Streamlit
