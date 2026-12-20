from src.theme import apply_theme

apply_theme()
import streamlit as st
import pandas as pd
import plotly.express as px

from src.data_loader import load_customer_profiles

from components.cards import (
    metric_card,
    section_header,
    insight_card
)


# --------------------------------------------------
# COLOUR PALETTE
# --------------------------------------------------

NAVY = "#193B78"
BLUE = "#608BC1"
LIGHT_BLUE = "#CBDCEB"
CREAM = "#F3F3E0"

HIGH = "#C94C4C"
MEDIUM = "#E5A83B"
LOW = "#4B956B"


# --------------------------------------------------
# PAGE STYLING
# --------------------------------------------------

st.markdown("""
<style>

.dashboard-heading {
    font-size:40px;
    font-weight:800;
    color:#193B78;
    letter-spacing:-1.2px;
    margin-bottom:8px;
    line-height:1.2;
}

.dashboard-subtitle {
    color:#8993A4;
    font-size:13px;
    margin-bottom:25px;
}
/* Burgundy accent lines below headings */
.section-heading::after,
h2::after {
    background-color: #930031 !important;
}
div[data-testid="stPlotlyChart"] {
    background:#FFFFFF;
    border:1px solid #E8EDF3;
    border-radius:15px;
    padding:10px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# LOAD CUSTOMER DATA
# --------------------------------------------------

try:

    df = load_customer_profiles()

except Exception as error:

    st.error(f"Unable to load customer profiles: {error}")
    st.stop()


# --------------------------------------------------
# VALIDATE COLUMNS
# --------------------------------------------------

required_columns = [
    "Risk_Level",
    "Predicted_Churn",
    "MonthlyCharges"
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


# --------------------------------------------------
# NORMALIZE DATA
# --------------------------------------------------

risk_labels = (
    df["Risk_Level"]
    .astype(str)
    .str.strip()
    .str.lower()
    .replace({
        "high risk": "high",
        "medium risk": "medium",
        "low risk": "low"
    })
)

df["Risk_Level_Normalized"] = risk_labels

predicted_labels = (
    df["Predicted_Churn"]
    .astype(str)
    .str.strip()
    .str.lower()
)

df["Predicted_Churn_Normalized"] = predicted_labels


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div class="dashboard-heading">
    Executive Overview
</div>

<div class="dashboard-subtitle">
    Monitor customer churn, identify risk and make
    informed retention decisions.
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# KPI CALCULATIONS
# --------------------------------------------------

total_customers = len(df)

predicted_churners = (
    df["Predicted_Churn_Normalized"] == "yes"
).sum()

high_risk_df = df[
    df["Risk_Level_Normalized"] == "high"
]

high_risk_customers = len(high_risk_df)

monthly_exposure = (
    pd.to_numeric(
        high_risk_df["MonthlyCharges"],
        errors="coerce"
    ).fillna(0).sum()
)

churn_percentage = (
    predicted_churners / total_customers * 100
    if total_customers > 0 else 0
)

high_risk_percentage = (
    high_risk_customers / total_customers * 100
    if total_customers > 0 else 0
)


# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

section_header(
    "Business Performance",
    "Overview of customer churn and risk indicators"
)

col1, col2, col3, col4 = st.columns(4, gap="medium")

with col1:

    metric_card(
        "Customers Analyzed",
        f"{total_customers:,}",
        "Profiles in current dataset",
        NAVY
    )

with col2:

    metric_card(
        "Predicted Churners",
        f"{predicted_churners:,}",
        f"{churn_percentage:.1f}% of analyzed customers",
        BLUE
    )

with col3:

    metric_card(
        "High-Risk Customers",
        f"{high_risk_customers:,}",
        "Require retention attention",
        HIGH
    )

with col4:

    metric_card(
        "Monthly Billing Exposure",
        f"${monthly_exposure:,.0f}",
        "Billing associated with high-risk profiles",
        NAVY
    )


st.markdown("<br>", unsafe_allow_html=True)


# --------------------------------------------------
# RISK DISTRIBUTION
# --------------------------------------------------

risk_order = ["high", "medium", "low"]

risk_counts = (
    df["Risk_Level_Normalized"]
    .value_counts()
    .reindex(risk_order, fill_value=0)
    .rename_axis("Risk Level")
    .reset_index(name="Customers")
)

risk_counts["Risk Level"] = (
    risk_counts["Risk Level"]
    .str.title()
)


# --------------------------------------------------
# RISK CHART + RETENTION PRIORITIES
# --------------------------------------------------

left, right = st.columns([1.4, 1], gap="large")

with left:

    section_header(
        "Customer Risk Analytics",
        "Distribution of customers across risk categories"
    )

    fig_pie = px.pie(
        risk_counts,
        names="Risk Level",
        values="Customers",
        hole=0.68,
        color="Risk Level",
        color_discrete_map={
            "High": HIGH,
            "Medium": MEDIUM,
            "Low": LOW
        }
    )

    fig_pie.update_traces(
        textposition="inside",
        textinfo="percent",
        marker=dict(
            line=dict(
                color="white",
                width=3
            )
        )
    )

    fig_pie.update_layout(
        height=320,
        margin=dict(t=15, b=15, l=15, r=15),
        paper_bgcolor="white",
        plot_bgcolor="white",
        legend=dict(
            orientation="h",
            y=-0.12,
            x=0.15
        ),
        font=dict(
            family="DM Sans",
            color=NAVY
        )
    )

    st.plotly_chart(
        fig_pie,
        use_container_width=True
    )


with right:

    section_header(
        "Retention Priorities",
        "Suggested actions based on customer risk"
    )

    insight_card(
        "High Risk — Immediate Outreach",
        "Prioritize proactive customer contact and investigate possible dissatisfaction.",
        HIGH
    )

    insight_card(
        "Medium Risk — Customer Engagement",
        "Review plan suitability and offer relevant contract incentives.",
        MEDIUM
    )

    insight_card(
        "Low Risk — Relationship Building",
        "Maintain service quality and regular customer engagement.",
        LOW
    )


st.markdown("<br>", unsafe_allow_html=True)


# --------------------------------------------------
# RISK SEGMENT BAR CHART
# --------------------------------------------------

left, right = st.columns([1.4, 1], gap="large")

with left:

    section_header(
        "Risk Segment Overview",
        "Number of customers in each risk segment"
    )

    fig_bar = px.bar(
        risk_counts,
        x="Risk Level",
        y="Customers",
        color="Risk Level",
        color_discrete_map={
            "High": HIGH,
            "Medium": MEDIUM,
            "Low": LOW
        },
        text="Customers"
    )

    fig_bar.update_traces(
        textposition="outside"
    )

    fig_bar.update_layout(
        height=300,
        showlegend=False,
        margin=dict(t=20, b=15, l=15, r=15),
        paper_bgcolor="white",
        plot_bgcolor="white",
        xaxis_title="",
        yaxis_title="Number of Customers",
        font=dict(
            family="DM Sans",
            color=NAVY
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor="#EEF1F5"
        )
    )

    st.plotly_chart(
        fig_bar,
        use_container_width=True
    )


with right:

    section_header(
        "Business Highlights",
        "Key observations from customer profiles"
    )

    insight_card(
        "High-Risk Segment",
        f"{high_risk_percentage:.1f}% of analyzed profiles are classified as high risk.",
        HIGH
    )

    insight_card(
        "Monthly Billing Exposure",
        f"${monthly_exposure:,.2f} in monthly billing is associated with high-risk customers. This is not confirmed revenue loss.",
        BLUE
    )


st.markdown("<br>", unsafe_allow_html=True)


# --------------------------------------------------
# RETENTION RECOMMENDATIONS
# --------------------------------------------------

section_header(
    "Retention Strategy Analytics",
    "Most frequently recommended retention actions"
)

if "Recommendations" in df.columns:

    recommendation_list = []

    for item in df["Recommendations"].dropna():

        if isinstance(item, list):

            recommendation_list.extend(item)

        elif isinstance(item, str):

            recommendation_list.append(item)

    if recommendation_list:

        recommendation_counts = (
            pd.Series(recommendation_list)
            .value_counts()
            .head(6)
            .sort_values()
            .reset_index()
        )

        recommendation_counts.columns = [
            "Recommendation",
            "Frequency"
        ]

        fig_recommendations = px.bar(
            recommendation_counts,
            x="Frequency",
            y="Recommendation",
            orientation="h",
            text="Frequency",
            color_discrete_sequence=[BLUE]
        )

        fig_recommendations.update_traces(
            textposition="outside"
        )

        fig_recommendations.update_layout(
            height=350,
            paper_bgcolor="white",
            plot_bgcolor="white",
            margin=dict(t=15, b=15, l=15, r=30),
            xaxis_title="Recommendation Frequency",
            yaxis_title="",
            font=dict(
                family="DM Sans",
                color=NAVY
            ),
            xaxis=dict(
                showgrid=True,
                gridcolor="#EEF1F5"
            )
        )

        st.plotly_chart(
            fig_recommendations,
            use_container_width=True
        )

    else:

        st.info("No recommendation records are available.")

else:

    st.info("The recommendation column is unavailable.")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown("""
<div style="
    text-align:center;
    color:#98A2B3;
    font-size:11px;
    padding:10px;
">
    SENTINEL | Intelligent Customer Churn Prediction
    & Business Decision Support System
</div>
""", unsafe_allow_html=True)
