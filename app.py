import streamlit as st
import pandas as pd
import joblib
import plotly.graph_objects as go

# =========================
# Load Model
# =========================

model = joblib.load("credit_default_model.pkl")

# =========================
# Page Configuration
# =========================

st.set_page_config(
    page_title="CreditScope",
    page_icon="🏦",
    layout="wide"
)

# =========================
# Custom CSS
# =========================

st.markdown(
    """
    <style>

    .stApp {
        background: linear-gradient(
            135deg,
            #F1F5F9 0%,
            #E2E8F0 40%,
            #CBD5E1 100%
        );
    }

    .hero-card {
        background: linear-gradient(
            135deg,
            #0F4C81,
            #123C69,
            #1E3A8A
        );
        padding: 36px;
        border-radius: 22px;
        color: white;
        text-align: center;
        box-shadow: 0px 10px 28px rgba(15,76,129,0.30);
        margin-bottom: 30px;
    }

    .hero-title {
        font-size: 46px;
        font-weight: 800;
        margin-bottom: 8px;
    }

    .hero-subtitle {
        font-size: 22px;
        font-weight: 500;
        margin-bottom: 10px;
    }

    .hero-text {
        font-size: 16px;
        color: #E2E8F0;
    }

    .metric-card {
        background: rgba(255,255,255,0.92);
        padding: 24px;
        border-radius: 18px;
        text-align: center;
        box-shadow: 0px 4px 14px rgba(0,0,0,0.08);
        border: 1px solid #E5E7EB;
        backdrop-filter: blur(6px);
    }

    .metric-title {
        font-size: 15px;
        color: #64748B;
        margin-bottom: 8px;
    }

    .metric-value {
        font-size: 32px;
        font-weight: 800;
        color: #0F4C81;
    }

    .section-title {
        font-size: 28px;
        font-weight: 800;
        color: #0F172A;
        margin-top: 25px;
        margin-bottom: 15px;
    }

    .result-card-red {
        background-color:#FEF2F2;
        padding:28px;
        border-radius:20px;
        border:1px solid #FCA5A5;
        margin-top:20px;
    }

    .result-card-green {
        background-color:#ECFDF5;
        padding:28px;
        border-radius:20px;
        border:1px solid #86EFAC;
        margin-top:20px;
    }

    .footer {
        text-align:center;
        color:#64748B;
        padding:30px;
        font-size:14px;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# =========================
# Sidebar
# =========================

with st.sidebar:
    st.image(
        "https://img.icons8.com/color/96/bank-building.png",
        width=90
    )

    st.title("CreditScope")

    st.markdown("---")

    st.success("Model Accuracy: 93.09%")

    st.markdown(
        """
        ### Platform Features

        ✅ Credit Default Prediction  
        ✅ Risk Probability Score  
        ✅ Customer Credit Assessment  
        ✅ Report Generation  
        ✅ Banking Analytics Support
        """
    )

    st.markdown("---")

    st.markdown(
        """
        ### Technologies

        - Python  
        - Pandas  
        - Scikit-Learn  
        - Random Forest  
        - Streamlit  
        - Plotly
        """
    )

    st.info("AI-powered credit risk assessment tool.")

# =========================
# Hero Section
# =========================

st.markdown(
    """
    <div class="hero-card">
        <div class="hero-title">🏦 CreditScope</div>
        <div class="hero-subtitle">AI-Powered Credit Risk Assessment Platform</div>
        <div class="hero-text">
            Predict loan default risk using machine learning, financial indicators,
            demographic data, and credit history.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

# =========================
# Executive Metrics
# =========================

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        """
        <div class="metric-card">
            <div class="metric-title">Model Accuracy</div>
            <div class="metric-value">93.09%</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        """
        <div class="metric-card">
            <div class="metric-title">Dataset Size</div>
            <div class="metric-value">32,581</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        """
        <div class="metric-card">
            <div class="metric-title">Prediction Target</div>
            <div class="metric-value">Loan Default</div>
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("---")

# =========================
# Input Section
# =========================

st.markdown(
    '<div class="section-title">Credit Default Risk Predictor</div>',
    unsafe_allow_html=True
)

with st.form("credit_form"):

    col1, col2, col3 = st.columns(3)

    with col1:
        age = st.number_input(
            "Customer Age",
            min_value=18,
            max_value=100,
            value=30
        )

        income = st.number_input(
            "Annual Income",
            min_value=0,
            value=50000
        )

        emp_length = st.number_input(
            "Employment Length (Years)",
            min_value=0.0,
            value=5.0
        )

        home = st.selectbox(
            "Home Ownership",
            ["MORTGAGE", "OTHER", "OWN", "RENT"]
        )

    with col2:
        loan_amount = st.number_input(
            "Loan Amount",
            min_value=0,
            value=10000
        )

        interest_rate = st.number_input(
            "Interest Rate",
            min_value=0.0,
            value=10.0
        )

        loan_percent_income = st.number_input(
            "Loan Percent of Income",
            min_value=0.0,
            max_value=1.0,
            value=0.20
        )

        loan_intent = st.selectbox(
            "Loan Purpose",
            [
                "DEBTCONSOLIDATION",
                "EDUCATION",
                "HOMEIMPROVEMENT",
                "MEDICAL",
                "PERSONAL",
                "VENTURE"
            ]
        )

    with col3:
        loan_grade = st.selectbox(
            "Loan Grade",
            ["A", "B", "C", "D", "E", "F", "G"]
        )

        previous_default = st.selectbox(
            "Previous Default on File",
            ["N", "Y"]
        )

        credit_history = st.number_input(
            "Credit History Length",
            min_value=0,
            value=5
        )

    submitted = st.form_submit_button(
        "Predict Default Risk"
    )

# =========================
# Encoding
# =========================

home_map = {
    "MORTGAGE": 0,
    "OTHER": 1,
    "OWN": 2,
    "RENT": 3
}

intent_map = {
    "DEBTCONSOLIDATION": 0,
    "EDUCATION": 1,
    "HOMEIMPROVEMENT": 2,
    "MEDICAL": 3,
    "PERSONAL": 4,
    "VENTURE": 5
}

grade_map = {
    "A": 0,
    "B": 1,
    "C": 2,
    "D": 3,
    "E": 4,
    "F": 5,
    "G": 6
}

default_map = {
    "N": 0,
    "Y": 1
}

# =========================
# Prediction
# =========================

if submitted:

    input_data = pd.DataFrame({
        "person_age": [age],
        "person_income": [income],
        "person_home_ownership": [home_map[home]],
        "person_emp_length": [emp_length],
        "loan_intent": [intent_map[loan_intent]],
        "loan_grade": [grade_map[loan_grade]],
        "loan_amnt": [loan_amount],
        "loan_int_rate": [interest_rate],
        "loan_percent_income": [loan_percent_income],
        "cb_person_default_on_file": [default_map[previous_default]],
        "cb_person_cred_hist_length": [credit_history]
    })

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]
    risk_score = probability * 100

    if risk_score < 40:
        risk_category = "Low Risk"
    elif risk_score < 70:
        risk_category = "Medium Risk"
    else:
        risk_category = "High Risk"

    st.markdown("---")
    st.markdown(
        '<div class="section-title">Prediction Result</div>',
        unsafe_allow_html=True
    )

    gauge_fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=risk_score,
            title={"text": "Default Risk Score"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "#0F4C81"},
                "steps": [
                    {"range": [0, 40], "color": "#DCFCE7"},
                    {"range": [40, 70], "color": "#FEF3C7"},
                    {"range": [70, 100], "color": "#FEE2E2"},
                ],
            },
        )
    )

    st.plotly_chart(
        gauge_fig,
        use_container_width=True
    )

    st.metric(
        "Default Risk Probability",
        f"{risk_score:.1f}%"
    )

    st.progress(float(probability))

    st.info(
        f"Risk Category: {risk_category}"
    )

    if prediction == 1:

        st.markdown(
            f"""
            <div class="result-card-red">
                <h2 style="color:#B91C1C;">High Default Risk</h2>
                <p style="font-size:18px;color:#7F1D1D;">
                    This customer is more likely to default on the loan.
                </p>
                <h1 style="color:#B91C1C;">Risk Score: {risk_score:.1f}%</h1>
            </div>
            """,
            unsafe_allow_html=True
        )

        recommendation = """
Additional credit review required.
Consider stricter loan terms or additional guarantees.
"""

        st.warning(
            """
Recommended Action:

• Additional credit review required  
• Consider stricter loan terms  
• Request additional guarantees
"""
        )

    else:

        st.markdown(
            f"""
            <div class="result-card-green">
                <h2 style="color:#047857;">Low Default Risk</h2>
                <p style="font-size:18px;color:#064E3B;">
                    This customer is unlikely to default on the loan.
                </p>
                <h1 style="color:#047857;">Risk Score: {risk_score:.1f}%</h1>
            </div>
            """,
            unsafe_allow_html=True
        )

        recommendation = """
Customer is eligible for standard review.
Suitable for normal approval process.
"""

        st.success(
            """
Recommended Action:

• Customer is eligible for standard review  
• Suitable for normal approval process
"""
        )

    st.markdown("---")
    st.markdown(
        '<div class="section-title">Customer Profile</div>',
        unsafe_allow_html=True
    )

    profile = pd.DataFrame({
        "Field": [
            "Age",
            "Annual Income",
            "Employment Length",
            "Home Ownership",
            "Loan Amount",
            "Interest Rate",
            "Loan Percent of Income",
            "Loan Purpose",
            "Loan Grade",
            "Previous Default",
            "Credit History Length"
        ],
        "Value": [
            age,
            income,
            emp_length,
            home,
            loan_amount,
            interest_rate,
            loan_percent_income,
            loan_intent,
            loan_grade,
            previous_default,
            credit_history
        ]
    })

    st.table(profile)

    report = pd.DataFrame({
        "Risk Score": [round(risk_score, 2)],
        "Risk Category": [risk_category],
        "Prediction": [
            "Default Risk" if prediction == 1 else "No Default Risk"
        ],
        "Recommendation": [recommendation]
    })

    csv = report.to_csv(index=False)

    st.download_button(
        label="📥 Download Risk Report",
        data=csv,
        file_name="credit_risk_report.csv",
        mime="text/csv"
    )

# =========================
# Footer
# =========================

st.markdown("---")

st.markdown(
    """
    <div class="footer">
        CreditScope © 2026<br>
        Customer Credit Risk & Banking Analytics Platform
    </div>
    """,
    unsafe_allow_html=True
)