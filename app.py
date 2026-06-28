from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(page_title="Loan Risk Analytics", page_icon="🏦", layout="wide")

ASSET_DIR = Path(__file__).resolve().parent / "assets"
ER_PATH = ASSET_DIR / "loan-er-diagram.png"


st.markdown(
    """
    <style>
    .stApp { background: linear-gradient(135deg, #f8fafc 0%, #eef7f4 100%); }
    .hero {
        padding: 28px;
        border-radius: 18px;
        background: linear-gradient(120deg, #0f766e, #134e4a);
        color: white;
        margin-bottom: 20px;
    }
    .hero h1 { margin: 0; font-size: 42px; font-weight: 900; }
    .hero p { font-size: 17px; line-height: 1.55; }
    .metric-card {
        background: white;
        border: 1px solid #dbe4e0;
        border-left: 7px solid #0f766e;
        border-radius: 14px;
        padding: 18px;
        box-shadow: 0 12px 28px rgba(15, 23, 42, .08);
    }
    .metric-label { color: #64748b; font-size: 12px; font-weight: 800; text-transform: uppercase; }
    .metric-value { color: #0f172a; font-size: 30px; font-weight: 900; margin-top: 4px; }
    .note {
        background: #fff7ed;
        border: 1px solid #fed7aa;
        border-radius: 14px;
        padding: 16px;
        color: #7c2d12;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


st.markdown(
    """
    <div class="hero">
      <h1>Loan Risk Analytics and Approval Recommendation System</h1>
      <p>
        Public portfolio demo by Miritika Sivasankaran. This app explains the completed banking
        risk analytics project, shows the business metrics, and provides an interactive risk-rule
        calculator without exposing private customer data.
      </p>
    </div>
    """,
    unsafe_allow_html=True,
)

metrics = [
    ("Joined customer records", "51,336"),
    ("High-risk customers", "13,334"),
    ("Logistic Regression accuracy", "93.19%"),
    ("ROC-AUC", "95.92%"),
]

cols = st.columns(4)
for col, (label, value) in zip(cols, metrics):
    col.markdown(
        f"<div class='metric-card'><div class='metric-label'>{label}</div><div class='metric-value'>{value}</div></div>",
        unsafe_allow_html=True,
    )

st.divider()

tab_overview, tab_calculator, tab_architecture = st.tabs(
    ["Project Overview", "Risk Rule Calculator", "Architecture"]
)

with tab_overview:
    st.subheader("Business Objective")
    st.write(
        "The project helps a bank identify risky loan applicants before approval by combining "
        "internal banking records with external CIBIL credit data. The solution supports credit "
        "risk teams with portfolio dashboards, predictive risk classification, and approval "
        "recommendation rules."
    )

    left, right = st.columns(2)
    with left:
        st.markdown("#### What was built")
        st.write(
            "- SQL cleaning and merged analysis view using PROSPECTID\n"
            "- Power BI dashboards for portfolio risk and product/credit behavior\n"
            "- Python Logistic Regression model for high-risk classification\n"
            "- Streamlit decision-support workflow for loan recommendation"
        )
    with right:
        st.markdown("#### Main risk indicators")
        st.write(
            "- Credit score below 600\n"
            "- More than 2 missed payments\n"
            "- More than 2 delinquency events\n"
            "- More than 10 enquiries\n"
            "- Credit card or personal loan utilization above 75%"
        )

    chart_df = pd.DataFrame(
        {
            "Risk Group": ["Low / Moderate Risk", "High Risk"],
            "Customers": [38002, 13334],
        }
    )
    fig = px.pie(chart_df, values="Customers", names="Risk Group", hole=0.52)
    st.plotly_chart(fig, use_container_width=True)

with tab_calculator:
    st.subheader("Interactive Risk Rule Calculator")
    st.caption("This calculator mirrors the public business rules from the final presentation.")

    c1, c2, c3 = st.columns(3)
    credit_score = c1.number_input("Credit score", min_value=300, max_value=900, value=680, step=5)
    missed_payments = c2.number_input("Missed payments", min_value=0, max_value=20, value=0)
    delinquencies = c3.number_input("Delinquency events", min_value=0, max_value=20, value=0)

    c4, c5, c6 = st.columns(3)
    enquiries = c4.number_input("Total credit enquiries", min_value=0, max_value=50, value=3)
    cc_util = c5.slider("Credit card utilization", 0, 150, 35, format="%d%%")
    pl_util = c6.slider("Personal loan utilization", 0, 150, 30, format="%d%%")

    reasons = []
    if credit_score < 600:
        reasons.append("Credit score below 600")
    if missed_payments > 2:
        reasons.append("More than 2 missed payments")
    if delinquencies > 2:
        reasons.append("More than 2 delinquency events")
    if enquiries > 10:
        reasons.append("More than 10 credit enquiries")
    if cc_util > 75:
        reasons.append("Credit card utilization above 75%")
    if pl_util > 75:
        reasons.append("Personal loan utilization above 75%")

    severe_count = sum(
        [
            credit_score < 600,
            missed_payments > 5,
            delinquencies > 5,
            enquiries > 15,
            cc_util > 100,
            pl_util > 100,
        ]
    )

    if severe_count >= 2 or len(reasons) >= 4:
        st.error("Recommendation: Reject / Very Strict Review")
    elif reasons:
        st.warning("Recommendation: Manual Review")
    else:
        st.success("Recommendation: Approve")

    st.write("Triggered reasons:", reasons if reasons else ["No major warning indicators triggered"])

with tab_architecture:
    st.subheader("Data Model")
    if ER_PATH.exists():
        st.image(str(ER_PATH), caption="Loan Risk Analytics ER Diagram", use_container_width=True)
    st.markdown(
        """
        <div class="note">
        Note: The original trained model and customer-level dataset were not included in the local
        folder provided for public deployment. This public version is intentionally safe for GitHub
        and recruiter review because it does not expose sensitive banking records.
        </div>
        """,
        unsafe_allow_html=True,
    )

st.divider()
st.write("Built by Miritika Sivasankaran | Data Analyst and aspiring AI Software Engineer")
