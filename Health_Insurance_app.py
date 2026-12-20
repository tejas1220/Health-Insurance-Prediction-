
import streamlit as st
import pandas as pd
import os
import pickle

# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="HealthCare | Insurance Predictor",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# LOAD MODEL
# ==========================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "Health_Insurance_model.pkl")

try:
    if not os.path.isfile(model_path):
        st.error(f"Model file not found: {model_path}")
        st.stop()

    with open(model_path, "rb") as file:
        model = pickle.load(file)

except Exception as e:
    st.error("Unable to load the prediction model.")
    st.exception(e)
    st.stop()


# ==========================================
# PREMIUM UI DESIGN
# ==========================================
st.markdown("""
<style>

/* Main background */
.stApp {
    background: #F3F6FA;
    color: #1D2939;
}

.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 1rem;
}

/* Header */
.hero {
    background: linear-gradient(120deg, #102A43 0%, #164E63 65%, #0F766E 100%);
    padding: 38px 40px;
    border-radius: 18px;
    margin-bottom: 28px;
    box-shadow: 0 8px 25px rgba(16,42,67,0.12);
}

.hero-tag {
    color: #99F6E4;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
}

.hero h1 {
    color: white !important;
    font-size: 34px;
    font-weight: 750;
    margin: 12px 0 8px 0;
}

.hero p {
    color: #D5E7ED;
    font-size: 15px;
    margin: 0;
}

/* Section heading */
.section-heading {
    color: #102A43;
    font-size: 21px;
    font-weight: 750;
    margin: 15px 0 5px 0;
}

.section-subtitle {
    color: #667085;
    font-size: 13px;
    margin-bottom: 20px;
}

/* Form containers */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: white;
    border: 1px solid #E4EAF1;
    border-radius: 15px;
    padding: 20px;
    box-shadow: 0 3px 12px rgba(16,42,67,0.035);
}

/* Labels */
label {
    color: #344054 !important;
    font-weight: 600 !important;
}

/* Input boxes */
div[data-baseweb="input"] > div,
div[data-baseweb="select"] > div {
    background: #FAFCFE;
    border-radius: 9px;
    border-color: #DCE4EC;
}

/* Button */
div.stButton > button {
    width: 100%;
    height: 52px;
    background: #0F766E;
    color: white;
    border: none;
    border-radius: 10px;
    font-size: 16px;
    font-weight: 700;
    transition: 0.2s ease;
}

div.stButton > button:hover {
    background: #115E59;
    color: white;
    border: none;
}

/* Result */
.result-box {
    background: linear-gradient(120deg, #102A43, #164E63);
    border-radius: 16px;
    padding: 28px;
    text-align: center;
    margin-top: 18px;
    box-shadow: 0 7px 20px rgba(16,42,67,0.12);
}

.result-label {
    color: #B7D8DF;
    font-size: 14px;
    font-weight: 600;
}

.result-amount {
    color: #FFFFFF;
    font-size: 40px;
    font-weight: 800;
    margin: 12px 0;
}

.result-note {
    color: #B7D8DF;
    font-size: 13px;
}

/* Footer */
.footer {
    text-align: center;
    padding: 22px 10px;
    color: #667085;
    font-size: 12px;
    line-height: 1.8;
}

hr {
    border-color: #E4EAF1;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================
st.markdown("""
<div class="hero">
    <div class="hero-tag">HEALTHCARE INTELLIGENCE PLATFORM</div>
    <h1>Medical Insurance Predictor</h1>
    <p>
        Estimate medical insurance charges through
        intelligent machine learning predictions.
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# INFORMATION
# ==========================================
st.markdown("""
<div style="
    background:#E6F4F1;
    border:1px solid #B8E4DA;
    border-radius:11px;
    padding:14px 18px;
    color:#115E59;
    font-size:14px;
    margin-bottom:22px;
">
    <b>Welcome to HealthCare Predictor</b><br>
    Enter your details to receive an estimated insurance cost.
</div>
""", unsafe_allow_html=True)


# ==========================================
# INPUT FORM
# ==========================================
st.markdown(
    '<div class="section-heading">Customer Information</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Provide your personal, health and lifestyle details below.</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2, gap="large")

with col1:
    with st.container(border=True):
        st.markdown("#### Personal Details")

        age = st.number_input(
            "Age (Years)",
            min_value=18,
            max_value=100,
            value=25
        )

        sex = st.selectbox(
            "Gender",
            ["Male", "Female"]
        )

        bmi = st.number_input(
            "BMI (Body Mass Index)",
            min_value=10.0,
            max_value=60.0,
            value=28.5,
            step=0.1
        )

with col2:
    with st.container(border=True):
        st.markdown("#### Health & Lifestyle")

        children = st.number_input(
            "Number of Children",
            min_value=0,
            max_value=10,
            value=0
        )

        smoker = st.selectbox(
            "Smoking Status",
            ["No", "Yes"]
        )

        region = st.selectbox(
            "Residential Region",
            ["northeast", "northwest", "southeast", "southwest"]
        )


# ==========================================
# PREDICTION
# ==========================================
st.markdown(
    '<div class="section-heading">Insurance Cost Estimation</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Click below to generate your estimated insurance charges.</div>',
    unsafe_allow_html=True
)

if st.button("Calculate Insurance Charges"):

    try:
        # Encode categorical values
        sex_encoded = 1 if sex == "Male" else 0
        smoker_encoded = 1 if smoker == "Yes" else 0

        # Input dataframe
        input_data = pd.DataFrame([{
            "age": age,
            "sex": sex_encoded,
            "bmi": bmi,
            "children": children,
            "smoker": smoker_encoded,
            "region_northeast": int(region == "northeast"),
            "region_northwest": int(region == "northwest"),
            "region_southeast": int(region == "southeast"),
            "region_southwest": int(region == "southwest")
        }])

        # Engineered features
        if hasattr(model, "feature_names_in_"):

            expected = list(model.feature_names_in_)

            if "bmi_smoker" in expected:
                input_data["bmi_smoker"] = bmi * smoker_encoded

            if "age_smoker" in expected:
                input_data["age_smoker"] = age * smoker_encoded

            if "age_squared" in expected:
                input_data["age_squared"] = age ** 2

            if "bmi_squared" in expected:
                input_data["bmi_squared"] = bmi ** 2

            input_data = input_data.reindex(
                columns=expected,
                fill_value=0
            )

        # Predict
        prediction = float(model.predict(input_data)[0])

        # Result
        st.success("Prediction generated successfully!")

        st.markdown(f"""
        <div class="result-box">
            <div class="result-label">
                ESTIMATED MEDICAL INSURANCE CHARGES
            </div>
            <div class="result-amount">
                ₹ {prediction:,.2f}
            </div>
            <div class="result-note">
                Indian Rupees (INR) | Random Forest Prediction
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.caption(
            "Note: This is a machine learning estimate, not an "
            "official insurance quotation."
        )

    except Exception as e:
        st.error("Prediction failed. Please verify the model inputs.")
        st.exception(e)


# ==========================================
# FOOTER
# ==========================================
st.divider()

st.markdown("""
<div class="footer">
    <b>HealthCare | Medical Insurance Prediction System</b><br>
    Developed with Python · Pandas · Scikit-learn · Random Forest · Streamlit
    <br>
    Machine Learning Project | © 2026
</div>
""", unsafe_allow_html=True)