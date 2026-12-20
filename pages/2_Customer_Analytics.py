from src.theme import apply_theme

apply_theme()
import streamlit as st
import pandas as pd
import plotly.express as px

from src.data_loader import load_cleaned_dataset
from components.cards import metric_card, section_header


# --------------------------------------------------
# COLOURS
# --------------------------------------------------

NAVY = "#193B78"
BLUE = "#608BC1"
LIGHT_BLUE = "#CBDCEB"
HIGH = "#C94C4C"
MEDIUM = "#E5A83B"
LOW = "#4B956B"


# --------------------------------------------------
# PAGE STYLING
# --------------------------------------------------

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

div[data-testid="stPlotlyChart"] {
    background: white;
    border: 1px solid #E8EDF3;
    border-radius: 15px;
    padding: 10px;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

try:
    df = load_cleaned_dataset()

except Exception as error:
    st.error(f"Unable to load customer dataset: {error}")
    st.stop()


# --------------------------------------------------
# DATA VALIDATION
# --------------------------------------------------

required_columns = [
    "customerID",
    "gender",
    "SeniorCitizen",
    "Partner",
    "Dependents",
    "tenure",
    "PhoneService",
    "InternetService",
    "Contract",
    "PaymentMethod",
    "MonthlyCharges",
    "TotalCharges",
    "Churn"
]

missing = [col for col in required_columns if col not in df.columns]

if missing:
    st.error(f"Missing dataset columns: {missing}")
    st.stop()


# Convert numerical columns
df["tenure"] = pd.to_numeric(df["tenure"], errors="coerce")
df["MonthlyCharges"] = pd.to_numeric(
    df["MonthlyCharges"], errors="coerce"
)
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"], errors="coerce"
)

df = df.dropna(subset=["tenure", "MonthlyCharges", "TotalCharges"])

# Normalize churn labels
df["Churn"] = df["Churn"].astype(str).str.strip().str.title()


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div class="page-heading">Customer Analytics</div>
<div class="page-subtitle">
Explore customer demographics, service usage and churn behaviour.
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# FILTERS
# --------------------------------------------------

section_header(
    "Customer Filters",
    "Select customer segments to explore the dataset"
)

f1, f2, f3, f4 = st.columns(4)

with f1:
    contract_filter = st.multiselect(
        "Contract",
        options=sorted(df["Contract"].dropna().unique()),
        default=sorted(df["Contract"].dropna().unique())
    )

with f2:
    internet_filter = st.multiselect(
        "Internet Service",
        options=sorted(df["InternetService"].dropna().unique()),
        default=sorted(df["InternetService"].dropna().unique())
    )

with f3:
    payment_filter = st.multiselect(
        "Payment Method",
        options=sorted(df["PaymentMethod"].dropna().unique()),
        default=sorted(df["PaymentMethod"].dropna().unique())
    )

with f4:
    churn_filter = st.multiselect(
        "Churn Status",
        options=sorted(df["Churn"].dropna().unique()),
        default=sorted(df["Churn"].dropna().unique())
    )


# Apply filters
filtered_df = df[
    df["Contract"].isin(contract_filter)
    & df["InternetService"].isin(internet_filter)
    & df["PaymentMethod"].isin(payment_filter)
    & df["Churn"].isin(churn_filter)
].copy()


if filtered_df.empty:
    st.warning("No customers match the selected filters.")
    st.stop()


# --------------------------------------------------
# KPI CALCULATIONS
# --------------------------------------------------

total_customers = len(filtered_df)

churned_customers = (filtered_df["Churn"] == "Yes").sum()

churn_rate = (
    churned_customers / total_customers * 100
    if total_customers else 0
)

average_tenure = filtered_df["tenure"].mean()

average_monthly_charges = filtered_df["MonthlyCharges"].mean()


# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

section_header(
    "Customer Overview",
    "Key statistics for the selected customer segment"
)

c1, c2, c3, c4 = st.columns(4, gap="medium")

with c1:
    metric_card(
        "Total Customers",
        f"{total_customers:,}",
        "Matching customer profiles",
        NAVY
    )

with c2:
    metric_card(
        "Churned Customers",
        f"{churned_customers:,}",
        "Customers who have left",
        HIGH
    )

with c3:
    metric_card(
        "Churn Rate",
        f"{churn_rate:.2f}%",
        "Within selected segment",
        HIGH
    )

with c4:
    metric_card(
        "Average Tenure",
        f"{average_tenure:.1f} months",
        f"Average monthly charge: ${average_monthly_charges:.2f}",
        BLUE
    )


st.markdown("<br>", unsafe_allow_html=True)


# --------------------------------------------------
# CHURN BY CONTRACT
# --------------------------------------------------

section_header(
    "Customer Churn Patterns",
    "Understand which customer segments experience higher churn"
)

left, right = st.columns(2, gap="large")

with left:

    contract_churn = (
        filtered_df.groupby(["Contract", "Churn"])
        .size()
        .reset_index(name="Customers")
    )

    fig_contract = px.bar(
        contract_churn,
        x="Contract",
        y="Customers",
        color="Churn",
        barmode="group",
        color_discrete_map={
            "Yes": HIGH,
            "No": LOW
        },
        text="Customers"
    )

    fig_contract.update_layout(
        title="Churn by Contract Type",
        height=350,
        paper_bgcolor="white",
        plot_bgcolor="white",
        xaxis_title="Contract",
        yaxis_title="Customers",
        font=dict(color=NAVY)
    )

    st.plotly_chart(
        fig_contract,
        use_container_width=True
    )


# --------------------------------------------------
# CHURN BY INTERNET SERVICE
# --------------------------------------------------

with right:

    internet_churn = (
        filtered_df.groupby(["InternetService", "Churn"])
        .size()
        .reset_index(name="Customers")
    )

    fig_internet = px.bar(
        internet_churn,
        x="InternetService",
        y="Customers",
        color="Churn",
        barmode="group",
        color_discrete_map={
            "Yes": HIGH,
            "No": LOW
        },
        text="Customers"
    )

    fig_internet.update_layout(
        title="Churn by Internet Service",
        height=350,
        paper_bgcolor="white",
        plot_bgcolor="white",
        xaxis_title="Internet Service",
        yaxis_title="Customers",
        font=dict(color=NAVY)
    )

    st.plotly_chart(
        fig_internet,
        use_container_width=True
    )


# --------------------------------------------------
# PAYMENT METHOD AND TENURE
# --------------------------------------------------

left, right = st.columns(2, gap="large")

with left:

    payment_churn = (
        filtered_df.groupby(["PaymentMethod", "Churn"])
        .size()
        .reset_index(name="Customers")
    )

    fig_payment = px.bar(
        payment_churn,
        x="PaymentMethod",
        y="Customers",
        color="Churn",
        barmode="group",
        color_discrete_map={
            "Yes": HIGH,
            "No": LOW
        }
    )

    fig_payment.update_layout(
        title="Churn by Payment Method",
        height=380,
        paper_bgcolor="white",
        plot_bgcolor="white",
        xaxis_title="Payment Method",
        yaxis_title="Customers",
        xaxis_tickangle=-25,
        font=dict(color=NAVY)
    )

    st.plotly_chart(
        fig_payment,
        use_container_width=True
    )


with right:

    fig_tenure = px.histogram(
        filtered_df,
        x="tenure",
        color="Churn",
        nbins=25,
        barmode="overlay",
        opacity=0.75,
        color_discrete_map={
            "Yes": HIGH,
            "No": LOW
        }
    )

    fig_tenure.update_layout(
        title="Customer Tenure Distribution",
        height=380,
        paper_bgcolor="white",
        plot_bgcolor="white",
        xaxis_title="Tenure (Months)",
        yaxis_title="Number of Customers",
        font=dict(color=NAVY)
    )

    st.plotly_chart(
        fig_tenure,
        use_container_width=True
    )


# --------------------------------------------------
# MONTHLY CHARGES
# --------------------------------------------------

section_header(
    "Customer Billing Analysis",
    "Explore the relationship between monthly charges and churn"
)

fig_charges = px.histogram(
    filtered_df,
    x="MonthlyCharges",
    color="Churn",
    nbins=30,
    barmode="overlay",
    opacity=0.7,
    color_discrete_map={
        "Yes": HIGH,
        "No": LOW
    }
)

fig_charges.update_layout(
    height=350,
    paper_bgcolor="white",
    plot_bgcolor="white",
    xaxis_title="Monthly Charges ($)",
    yaxis_title="Number of Customers",
    font=dict(color=NAVY)
)

st.plotly_chart(
    fig_charges,
    use_container_width=True
)


# --------------------------------------------------
# CUSTOMER DIRECTORY
# --------------------------------------------------

section_header(
    "Customer Directory",
    "Search and explore individual customer records"
)

search = st.text_input(
    "Search Customer ID",
    placeholder="Enter a customer ID..."
)

display_df = filtered_df.copy()

if search:
    display_df = display_df[
        display_df["customerID"]
        .astype(str)
        .str.contains(search, case=False, na=False)
    ]


display_columns = [
    "customerID",
    "gender",
    "SeniorCitizen",
    "tenure",
    "Contract",
    "InternetService",
    "PaymentMethod",
    "MonthlyCharges",
    "TotalCharges",
    "Churn"
]

st.dataframe(
    display_df[display_columns],
    use_container_width=True,
    hide_index=True,
    height=400
)

st.caption(
    f"Showing {len(display_df):,} of {total_customers:,} matching customers."
)


# --------------------------------------------------
# EXPORT
# --------------------------------------------------

csv_data = display_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Customer Data",
    data=csv_data,
    file_name="sentinel_customer_analytics.csv",
    mime="text/csv"
)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "SENTINEL | Customer Analytics"
)
