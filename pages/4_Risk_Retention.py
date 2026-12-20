from src.theme import apply_theme

apply_theme()
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path


# ==================================================
# 1. CONFIGURATION
# ==================================================

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = (
    BASE_DIR
    / "data"
    / "processed"
    / "customer_profiles.pkl"
)

NAVY = "#193B78"
BLUE = "#608BC1"
LIGHT_BLUE = "#CBDCEB"

HIGH = "#C94C4C"
MEDIUM = "#E5A83B"
LOW = "#4B956B"


# ==================================================
# 2. PAGE STYLING
# ==================================================

st.markdown("""
<style>

.page-heading {
    font-size: 40px;
    font-weight: 800;
    color: #193B78;
    letter-spacing: -1px;
    margin-bottom: 5px;
}

.page-subtitle {
    font-size: 13px;
    color: #8993A4;
    margin-bottom: 25px;
}

.section-heading {
    font-size: 22px;
    font-weight: 700;
    color: #193B78;
    margin-top: 15px;
    margin-bottom: 5px;
}

.metric-card {
    background: white;
    border: 1px solid #E8EDF3;
    border-radius: 15px;
    padding: 20px;
    min-height: 125px;
    box-shadow: 0 3px 12px rgba(25, 59, 120, 0.04);
}

.metric-label {
    color: #8993A4;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    font-size: 30px;
    font-weight: 800;
    margin-top: 10px;
}

.metric-description {
    color: #8993A4;
    font-size: 11px;
    margin-top: 5px;
}

.customer-card {
    background: white;
    border: 1px solid #E8EDF3;
    border-radius: 15px;
    padding: 20px;
    min-height: 110px;
}

.customer-label {
    color: #8993A4;
    font-size: 12px;
    font-weight: 600;
}

.customer-value {
    color: #193B78;
    font-size: 25px;
    font-weight: 800;
    margin-top: 8px;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. LOAD CUSTOMER PROFILES
# ==================================================

@st.cache_data
def load_profiles():

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Customer profiles not found: {DATA_PATH}"
        )

    return pd.read_pickle(DATA_PATH)


try:
    df = load_profiles()

except Exception as error:
    st.error(f"Unable to load customer profiles: {error}")
    st.stop()


# ==================================================
# 4. DATA VALIDATION
# ==================================================

# Standardize customer ID column

if "CustomerID" in df.columns and "customerID" not in df.columns:
    df = df.rename(columns={"CustomerID": "customerID"})


required_columns = [
    "customerID",
    "Churn_Probability",
    "Risk_Level",
    "Predicted_Churn"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    st.error(
        f"Missing required columns: {missing_columns}"
    )
    st.stop()


# Convert probability to numeric

df["Churn_Probability"] = pd.to_numeric(
    df["Churn_Probability"],
    errors="coerce"
)

df = df.dropna(
    subset=["Churn_Probability"]
).copy()


# ==================================================
# 5. FIX RISK LABELS
# ==================================================

df["Risk_Level"] = (
    df["Risk_Level"]
    .astype(str)
    .str.strip()
    .str.lower()
)

risk_mapping = {
    "high": "High",
    "high risk": "High",
    "medium": "Medium",
    "medium risk": "Medium",
    "low": "Low",
    "low risk": "Low"
}

df["Risk_Level"] = df["Risk_Level"].map(
    risk_mapping
)


# Fill missing recommendations if necessary

if "Recommendations" not in df.columns:
    df["Recommendations"] = (
        "Maintain regular customer engagement"
    )

df["Recommendations"] = df[
    "Recommendations"
].fillna("Maintain regular customer engagement")


# ==================================================
# 6. HEADER
# ==================================================

st.markdown("""
<div class="page-heading">
    Risk & Retention Management
</div>

<div class="page-subtitle">
    Prioritize at-risk customers and manage targeted retention strategies.
</div>
""", unsafe_allow_html=True)


# ==================================================
# 7. KPI CALCULATIONS
# ==================================================

total_customers = len(df)

high_risk = (
    df["Risk_Level"] == "High"
).sum()

medium_risk = (
    df["Risk_Level"] == "Medium"
).sum()

low_risk = (
    df["Risk_Level"] == "Low"
).sum()


high_risk_billing = 0

if "MonthlyCharges" in df.columns:

    high_risk_billing = pd.to_numeric(
        df.loc[
            df["Risk_Level"] == "High",
            "MonthlyCharges"
        ],
        errors="coerce"
    ).sum()



# ==================================================
# 8. KPI CARDS
# ==================================================

st.markdown(
    '<div class="section-heading">Customer Risk Overview</div>',
    unsafe_allow_html=True
)

st.caption(
    "Overview of customers across different churn risk categories."
)

c1, c2, c3, c4 = st.columns(4, gap="medium")

with c1:
    with st.container(border=True):
        st.caption("TOTAL CUSTOMERS")
        st.markdown(
            f"<h2 style='color:{NAVY};'>{total_customers:,}</h2>",
            unsafe_allow_html=True
        )
        st.caption("Profiles analyzed")

with c2:
    with st.container(border=True):
        st.caption("HIGH-RISK CUSTOMERS")
        st.markdown(
            f"<h2 style='color:{HIGH};'>{high_risk:,}</h2>",
            unsafe_allow_html=True
        )
        st.caption("Require immediate attention")

with c3:
    with st.container(border=True):
        st.caption("MEDIUM-RISK CUSTOMERS")
        st.markdown(
            f"<h2 style='color:{MEDIUM};'>{medium_risk:,}</h2>",
            unsafe_allow_html=True
        )
        st.caption("Require monitoring")

with c4:
    with st.container(border=True):
        st.caption("LOW-RISK CUSTOMERS")
        st.markdown(
            f"<h2 style='color:{LOW};'>{low_risk:,}</h2>",
            unsafe_allow_html=True
        )
        st.caption("Relatively stable customers")

# ==================================================
# 9. RISK DISTRIBUTION CHART
# ==================================================

st.divider()

st.markdown(
    '<div class="section-heading">Risk Distribution</div>',
    unsafe_allow_html=True
)

st.caption(
    "Distribution of customers across predicted risk categories."
)

left, right = st.columns(2, gap="large")


with left:

    risk_counts = (
        df["Risk_Level"]
        .value_counts()
        .reindex(
            ["High", "Medium", "Low"],
            fill_value=0
        )
        .reset_index()
    )

    risk_counts.columns = [
        "Risk Level",
        "Customers"
    ]

    if risk_counts["Customers"].sum() > 0:

        fig_risk = px.pie(
            risk_counts,
            names="Risk Level",
            values="Customers",
            hole=0.65,
            color="Risk Level",
            color_discrete_map={
                "High": HIGH,
                "Medium": MEDIUM,
                "Low": LOW
            }
        )

        fig_risk.update_traces(
            textposition="inside",
            textinfo="percent+label",
            hole=0.65
        )

        fig_risk.update_layout(
            height=370,
            paper_bgcolor="white",
            plot_bgcolor="white",
            font=dict(color=NAVY),
            legend_title_text="Risk Category",
            margin=dict(t=30, b=20, l=20, r=20)
        )

        st.plotly_chart(
            fig_risk,
            use_container_width=True
        )

    else:
        st.warning(
            "No valid risk categories found in the customer profiles."
        )


# ==================================================
# 10. MONTHLY BILLING BY RISK
# ==================================================

with right:

    if "MonthlyCharges" in df.columns:

        billing_df = df.copy()

        billing_df["MonthlyCharges"] = pd.to_numeric(
            billing_df["MonthlyCharges"],
            errors="coerce"
        )

        billing_summary = (
            billing_df.groupby("Risk_Level")["MonthlyCharges"]
            .sum()
            .reindex(["High", "Medium", "Low"])
            .fillna(0)
            .reset_index()
        )

        billing_summary.columns = [
            "Risk Level",
            "Monthly Billing"
        ]

        fig_billing = px.bar(
            billing_summary,
            x="Risk Level",
            y="Monthly Billing",
            color="Risk Level",
            color_discrete_map={
                "High": HIGH,
                "Medium": MEDIUM,
                "Low": LOW
            },
            text_auto=",.0f"
        )

        fig_billing.update_layout(
            title="Monthly Billing by Risk Category",
            height=370,
            paper_bgcolor="white",
            plot_bgcolor="white",
            xaxis_title="Risk Category",
            yaxis_title="Monthly Billing ($)",
            showlegend=False,
            font=dict(color=NAVY),
            margin=dict(t=50, b=30, l=20, r=20)
        )

        st.plotly_chart(
            fig_billing,
            use_container_width=True
        )

    else:

        st.info(
            "MonthlyCharges is unavailable in this dataset."
        )


# ==================================================
# 11. RETENTION PRIORITY LIST
# ==================================================

st.divider()

st.markdown(
    '<div class="section-heading">Customer Priority List</div>',
    unsafe_allow_html=True
)

st.caption(
    "Identify customers who require retention attention. "
    "The list is sorted by churn probability."
)


# ==================================================
# 12. FILTERS
# ==================================================

f1, f2, f3 = st.columns(3)


with f1:

    risk_filter = st.multiselect(
        "Risk Category",
        ["High", "Medium", "Low"],
        default=["High", "Medium"]
    )


with f2:

    if "Contract" in df.columns:

        contract_options = sorted(
            df["Contract"].dropna().unique().tolist()
        )

        contract_filter = st.multiselect(
            "Contract Type",
            contract_options,
            default=contract_options
        )

    else:

        contract_filter = []


with f3:

    minimum_probability = st.slider(
        "Minimum Churn Probability",
        min_value=0,
        max_value=100,
        value=0,
        step=5
    )


# ==================================================
# 13. APPLY FILTERS
# ==================================================

filtered_df = df[
    df["Risk_Level"].isin(risk_filter)
    &
    (
        df["Churn_Probability"]
        >= minimum_probability / 100
    )
].copy()


if "Contract" in filtered_df.columns:

    filtered_df = filtered_df[
        filtered_df["Contract"].isin(contract_filter)
    ]


filtered_df = filtered_df.sort_values(
    "Churn_Probability",
    ascending=False
)


# ==================================================
# 14. CUSTOMER TABLE
# ==================================================

display_columns = [
    "customerID",
    "Churn_Probability",
    "Predicted_Churn",
    "Risk_Level"
]

optional_columns = [
    "Contract",
    "tenure",
    "MonthlyCharges",
    "Recommendations"
]

for col in optional_columns:

    if col in filtered_df.columns:
        display_columns.append(col)


table_df = filtered_df[
    display_columns
].copy()


table_df["Churn_Probability"] = (
    table_df["Churn_Probability"] * 100
).round(2)


table_df = table_df.rename(
    columns={
        "customerID": "Customer ID",
        "Churn_Probability": "Churn Probability (%)",
        "Predicted_Churn": "Predicted Churn",
        "Risk_Level": "Risk Level",
        "tenure": "Tenure (Months)",
        "MonthlyCharges": "Monthly Charges ($)",
        "Recommendations": "Recommended Actions"
    }
)


st.dataframe(
    table_df,
    use_container_width=True,
    hide_index=True,
    height=400
)

st.caption(
    f"Showing {len(filtered_df):,} customers."
)



# ==================================================
# 15. INDIVIDUAL CUSTOMER DETAILS
# ==================================================

st.divider()

st.markdown(
    '<div class="section-heading">Customer Retention Details</div>',
    unsafe_allow_html=True
)

st.caption(
    "Select a customer to view their risk profile and suggested actions."
)

if not filtered_df.empty:

    selected_customer = st.selectbox(
        "Select Customer",
        filtered_df["customerID"].tolist()
    )

    customer = filtered_df[
        filtered_df["customerID"] == selected_customer
    ].iloc[0]

    probability = customer["Churn_Probability"] * 100
    risk = customer["Risk_Level"]

    risk_color = {
        "High": HIGH,
        "Medium": MEDIUM,
        "Low": LOW
    }.get(risk, NAVY)

    # Customer information cards

    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:
        with st.container(border=True):
            st.caption("CUSTOMER ID")
            st.markdown(f"### {selected_customer}")
            st.caption("Unique customer identifier")

    with col2:
        with st.container(border=True):
            st.caption("CHURN PROBABILITY")
            st.markdown(
                f"<h2 style='color:{NAVY};'>{probability:.2f}%</h2>",
                unsafe_allow_html=True
            )
            st.caption("Estimated probability of churn")

    with col3:
        with st.container(border=True):
            st.caption("RISK CATEGORY")
            st.markdown(
                f"<h2 style='color:{risk_color};'>{risk}</h2>",
                unsafe_allow_html=True
            )
            st.caption("Predicted customer risk")

    # Retention recommendations

    st.markdown("### Recommended Retention Actions")

    recommendations = customer["Recommendations"]

    if isinstance(recommendations, str):

        actions = recommendations.split(" | ")

    elif isinstance(recommendations, (list, tuple)):

        actions = recommendations

    else:

        actions = ["Maintain regular customer engagement"]

    with st.container(border=True):

        for action in actions:
            st.markdown(f"- {action}")

    # Customer profile

    st.markdown("### Customer Profile")

    profile_columns = [
        "Contract",
        "tenure",
        "MonthlyCharges",
        "InternetService",
        "PaymentMethod"
    ]

    available_columns = [
        col for col in profile_columns
        if col in customer.index
    ]

    if available_columns:

        profile_col1, profile_col2, profile_col3 = st.columns(3)

        profile_columns_layout = [
            profile_col1,
            profile_col2,
            profile_col3
        ]

        for index, column in enumerate(available_columns):

            with profile_columns_layout[index % 3]:

                with st.container(border=True):

                    st.caption(column.replace("_", " ").upper())

                    st.markdown(
                        f"**{customer[column]}**"
                    )

else:

    st.warning(
        "No customers match the selected filters. "
        "Try changing your filters."
    )


# ==================================================
# 16. DOWNLOAD RETENTION REPORT
# ==================================================

st.divider()

st.markdown(
    '<div class="section-heading">Export Retention Report</div>',
    unsafe_allow_html=True
)

st.caption(
    "Download the customer priority list and recommendations."
)


csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8")


st.download_button(
    label="Download Retention Report",
    data=csv_data,
    file_name="sentinel_retention_report.csv",
    mime="text/csv",
    use_container_width=True
)


# ==================================================
# 17. FOOTER
# ==================================================

st.divider()

st.caption(
    "SENTINEL | Customer Intelligence Platform"
)
