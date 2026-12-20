from src.theme import apply_theme

apply_theme()
from src.theme import apply_theme
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

apply_theme()

# ==================================================
# 1. CONFIGURATION
# ==================================================

NAVY = "#193B78"
BLUE = "#608BC1"
LIGHT_BLUE = "#CBDCEB"
BURGUNDY = "#930031"
CREAM = "#F3F3E0"
HIGH = "#C94C4C"
MEDIUM = "#E5A83B"
LOW = "#4B956B"

st.set_page_config(
    page_title="Model Insights | Sentinel",
    page_icon="",
    layout="wide"
)

# ==================================================
# 2. CUSTOM STYLING
# ==================================================

st.markdown("""
<style>
/* FORCE CREAM BACKGROUND ON STREAMLIT BORDERED CARDS */

div[data-testid="stVerticalBlockBorderWrapper"],
div[data-testid="stVerticalBlockBorderWrapper"] > div,
div[data-testid="stVerticalBlockBorderWrapper"] [data-testid="stVerticalBlock"] {
    background-color: #F3F3E0 !important;
    background: #F3F3E0 !important;
}

/* Burgundy card accent */
div[data-testid="stVerticalBlockBorderWrapper"] {
    border: 1px solid #E5DFC9 !important;
    border-top: 3px solid #930031 !important;
    border-radius: 13px !important;
}

/* Preserve transparent inner elements */
div[data-testid="stVerticalBlockBorderWrapper"] p,
div[data-testid="stVerticalBlockBorderWrapper"] h1,
div[data-testid="stVerticalBlockBorderWrapper"] h2,
div[data-testid="stVerticalBlockBorderWrapper"] h3 {
    background: transparent !important;
}
/* Main page */
.block-container {
    padding-top: 2.2rem;
    padding-bottom: 3rem;
}

/* Page heading */
.hero-title {
    color: #193B78;
    font-size: 39px;
    font-weight: 800;
    letter-spacing: -1px;
    margin-bottom: 5px;
}

.hero-subtitle {
    color: #7B879B;
    font-size: 14px;
    margin-bottom: 25px;
}

.hero-line {
    height: 4px;
    width: 65px;
    background: #930031;
    border-radius: 10px;
    margin: 12px 0 15px 0;
}

/* Section headings */
.section-heading {
    color: #193B78;
    font-size: 22px;
    font-weight: 750;
    margin-top: 12px;
    margin-bottom: 3px;
}

.section-subtitle {
    color: #8792A5;
    font-size: 12px;
    margin-bottom: 18px;
}

/* Container cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #F3F3E0 !important;
    border: 1px solid #E5DFC9 !important;
    border-top: 3px solid #930031 !important;
    border-radius: 13px;
    padding: 8px;
    box-shadow: 0 3px 12px rgba(25, 59, 120, 0.045);
}

/* Keep nested card content transparent */
div[data-testid="stVerticalBlockBorderWrapper"] [data-testid="stVerticalBlock"] {
    background: transparent !important;
}
/* Metric labels */
.metric-label {
    color: #7B879B;
    font-size: 12px;
    font-weight: 650;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

/* Metric values */
.metric-value {
    color: #193B78;
    font-size: 31px;
    font-weight: 800;
    margin: 8px 0 4px 0;
}

/* Metric descriptions */
.metric-description {
    color: #929BAD;
    font-size: 11px;
}

/* Burgundy highlight */
.burgundy-text {
    color: #930031;
    font-weight: 750;
}

/* Observation heading */
.observation-title {
    color: #193B78;
    font-size: 16px;
    font-weight: 750;
    margin-bottom: 7px;
}

/* Summary box */
.summary-box {
    background: #F3F3E0;
    border-left: 4px solid #930031;
    border-radius: 10px;
    padding: 18px 20px;
    color: #193B78;
    line-height: 1.7;
    font-size: 13px;
}

/* Small labels */
.info-label {
    color: #930031;
    font-size: 10px;
    font-weight: 750;
    letter-spacing: 1px;
    text-transform: uppercase;
}

hr {
    border-color: #E5E8EE;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. PAGE HEADER
# ==================================================

st.markdown("""
<div class="info-label">SENTINEL / MODEL INTELLIGENCE</div>
<div class="hero-title">Model Insights</div>
<div class="hero-line"></div>
<div class="hero-subtitle">
Evaluate model performance, understand prediction behaviour
and explore the factors influencing customer churn.
</div>
""", unsafe_allow_html=True)


# ==================================================
# 4. MODEL OVERVIEW
# ==================================================

st.markdown(
    '<div class="section-heading">Model Overview</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Configuration of the selected prediction model</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3, gap="medium")

with col1:
    with st.container(border=True):
        st.markdown('<div class="metric-label">Selected Model</div>',
                    unsafe_allow_html=True)
        st.markdown(
            f'<div class="metric-value">{ "XGBoost" }</div>',
            unsafe_allow_html=True
        )
        st.caption("Gradient boosting classifier")

with col2:
    with st.container(border=True):
        st.markdown('<div class="metric-label">Classification Type</div>',
                    unsafe_allow_html=True)
        st.markdown(
            '<div class="metric-value">Binary</div>',
            unsafe_allow_html=True
        )
        st.caption("Churn: Yes / No")

with col3:
    st.markdown('<div class="info-label">SELECTED THRESHOLD</div>',
                unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown(
            '<div class="metric-value">0.40</div>',
            unsafe_allow_html=True
        )
        st.caption("Selected for higher churn recall")


# ==================================================
# 5. MODEL PERFORMANCE
# ==================================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">Model Performance</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">'
    'Held-out test dataset evaluation using a 0.40 classification threshold'
    '</div>',
    unsafe_allow_html=True
)

accuracy = 0.7864
precision = 0.5880
recall = 0.6524
f1_score = 0.6185
balanced_accuracy = 0.7436


def metric_card(column, label, value, description):
    with column:
        with st.container(border=True):
            st.markdown(
                f'<div class="metric-label">{label}</div>',
                unsafe_allow_html=True
            )
            st.markdown(
                f'<div class="metric-value">{value}</div>',
                unsafe_allow_html=True
            )
            st.markdown(
                f'<div class="metric-description">{description}</div>',
                unsafe_allow_html=True
            )


m1, m2, m3 = st.columns(3, gap="medium")

metric_card(
    m1, "Accuracy",
    f"{accuracy * 100:.2f}%",
    "Overall correct predictions"
)

metric_card(
    m2, "Precision",
    f"{precision * 100:.2f}%",
    "Reliability of positive churn predictions"
)

metric_card(
    m3, "Recall",
    f"{recall * 100:.2f}%",
    "Actual churners correctly identified"
)

st.write("")

m4, m5 = st.columns(2, gap="medium")

metric_card(
    m4, "F1 Score",
    f"{f1_score * 100:.2f}%",
    "Balance between precision and recall"
)

metric_card(
    m5, "Balanced Accuracy",
    f"{balanced_accuracy * 100:.2f}%",
    "Average recall across both classes"
)


# ==================================================
# 6. THRESHOLD COMPARISON
# ==================================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">Classification Threshold Analysis</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">'
    'Understand how changing the probability threshold affects churn detection. '
    'The following results are from the validation dataset.'
    '</div>',
    unsafe_allow_html=True
)

threshold_data = pd.DataFrame({

    "Threshold": [0.30, 0.40, 0.50, 0.60, 0.70],

    "Accuracy": [
        0.7657, 0.8119, 0.8075, 0.7915, 0.7835
    ],

    "Precision": [
        0.5420, 0.6364, 0.6881, 0.7133, 0.7670
    ],

    "Recall": [
        0.7559, 0.6789, 0.5017, 0.3579, 0.2642
    ],

    "F1 Score": [
        0.6313, 0.6570, 0.5803, 0.4766, 0.3930
    ],

    "Balanced Accuracy": [
        0.7626, 0.7694, 0.7098, 0.6530, 0.6176
    ]

})

chart_col, info_col = st.columns([2.2, 1], gap="large")

with chart_col:

    fig_threshold = go.Figure()

    metrics = [
        ("Precision", BLUE),
        ("Recall", BURGUNDY),
        ("F1 Score", NAVY)
    ]

    for metric, color in metrics:
        fig_threshold.add_trace(
            go.Scatter(
                x=threshold_data["Threshold"],
                y=threshold_data[metric],
                name=metric,
                mode="lines+markers",
                line=dict(color=color, width=3),
                marker=dict(size=9),
                hovertemplate=(
                    "Threshold: %{x:.2f}<br>"
                    + metric + ": %{y:.2%}<extra></extra>"
                )
            )
        )

    fig_threshold.add_vline(
        x=0.40,
        line_dash="dot",
        line_color=BURGUNDY,
        line_width=2,
        annotation_text="Selected: 0.40",
        annotation_position="top right"
    )

    fig_threshold.update_layout(
        height=420,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        yaxis=dict(
            title="Performance Score",
            tickformat=".0%",
            range=[0, 1],
            gridcolor="#E9EDF2"
        ),
        xaxis=dict(
            title="Classification Threshold",
            tickvals=[0.30, 0.40, 0.50, 0.60, 0.70],
            gridcolor="#F1F3F6"
        ),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0
        ),
        font=dict(color=NAVY),
        margin=dict(l=15, r=15, t=55, b=35),
        hovermode="x unified"
    )

    st.plotly_chart(
        fig_threshold,
        use_container_width=True
    )

with info_col:

    st.markdown("#### Selected Threshold")

    with st.container(border=True):
        st.markdown(
            '<div class="info-label">CURRENT CONFIGURATION</div>',
            unsafe_allow_html=True
        )
        st.markdown(
            '<div class="metric-value">0.40</div>',
            unsafe_allow_html=True
        )
        st.markdown(
            "The selected threshold prioritises identifying "
            "potential churners rather than relying on the default 0.50."
        )

    st.write("")

    with st.container(border=True):
        st.markdown("#### Threshold Trade-off")
        st.markdown(
            "**Lower threshold**",
            unsafe_allow_html=True
        )
        st.caption("Can identify more potential churners, but may increase false positives.")

        st.markdown(
            "**Higher threshold**",
            unsafe_allow_html=True
        )
        st.caption("Can improve precision, but may miss more actual churners.")


st.markdown("#### Threshold Evaluation")

st.dataframe(
    threshold_data.style.format({
        "Threshold": "{:.2f}",
        "Accuracy": "{:.2%}",
        "Precision": "{:.2%}",
        "Recall": "{:.2%}",
        "F1 Score": "{:.2%}",
        "Balanced Accuracy": "{:.2%}"
    }).highlight_max(
        subset=["F1 Score", "Balanced Accuracy"],
        color="#F3F3E0"
    ),
    use_container_width=True,
    hide_index=True
)


# ==================================================
# 7. FEATURE IMPORTANCE
# ==================================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">Feature Importance</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">'
    'The most influential features in the trained XGBoost model, '
    'based on the previously extracted feature importance values.'
    '</div>',
    unsafe_allow_html=True
)

feature_data = pd.DataFrame({

    "Feature": [
        "Month-to-month Contract",
        "Fiber Optic Internet",
        "No Online Security",
        "Two-year Contract",
        "No Tech Support",
        "DSL Internet",
        "No Internet Service",
        "Phone Service",
        "Tenure",
        "One-year Contract",
        "Electronic Check",
        "Multiple Lines",
        "Streaming Movies",
        "Paperless Billing",
        "Streaming TV"
    ],

    "Importance": [
        0.362227,
        0.101597,
        0.080649,
        0.030302,
        0.029811,
        0.028303,
        0.025732,
        0.022350,
        0.021382,
        0.020256,
        0.017975,
        0.015976,
        0.015581,
        0.014220,
        0.013857
    ]

})

feature_data = feature_data.sort_values(
    "Importance",
    ascending=True
)

fig_features = px.bar(
    feature_data,
    x="Importance",
    y="Feature",
    orientation="h",
    color="Importance",
    color_continuous_scale=[
        LIGHT_BLUE,
        BLUE,
        NAVY,
        BURGUNDY
    ],
    text=feature_data["Importance"].apply(
        lambda x: f"{x:.3f}"
    )
)

fig_features.update_traces(
    textposition="outside",
    cliponaxis=False,
    marker_line_width=0
)

fig_features.update_layout(
    height=620,
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    xaxis_title="Feature Importance",
    yaxis_title="",
    coloraxis_showscale=False,
    font=dict(color=NAVY),
    xaxis=dict(
        gridcolor="#E9EDF2",
        zeroline=False
    ),
    margin=dict(l=15, r=65, t=25, b=35)
)

st.plotly_chart(
    fig_features,
    use_container_width=True
)

st.caption(
    "Note: Feature importance indicates the model's relative "
    "reliance on features. It does not establish causation."
)


# ==================================================
# 8. MODEL INTERPRETATION
# ==================================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">Key Model Observations</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">'
    'Important patterns identified from the model feature importance results'
    '</div>',
    unsafe_allow_html=True
)

observation1, observation2 = st.columns(2, gap="medium")

with observation1:
    with st.container(border=True):
        st.markdown(
            '<div class="info-label">01 / CONTRACT TYPE</div>',
            unsafe_allow_html=True
        )
        st.markdown("#### Month-to-month Contracts")
        st.write(
            "Month-to-month contracts have the highest feature "
            "importance in the trained model."
        )

        st.markdown(
            '<div class="burgundy-text">Importance: 0.3622</div>',
            unsafe_allow_html=True
        )

with observation2:
    with st.container(border=True):
        st.markdown(
            '<div class="info-label">02 / INTERNET SERVICE</div>',
            unsafe_allow_html=True
        )
        st.markdown("#### Fiber Optic Internet")
        st.write(
            "Fiber optic internet service is another important "
            "feature influencing model predictions."
        )

        st.markdown(
            '<div class="burgundy-text">Importance: 0.1016</div>',
            unsafe_allow_html=True
        )

observation3, observation4 = st.columns(2, gap="medium")

with observation3:
    with st.container(border=True):
        st.markdown(
            '<div class="info-label">03 / CUSTOMER SUPPORT</div>',
            unsafe_allow_html=True
        )
        st.markdown("#### Support Services")
        st.write(
            "The absence of online security and technical "
            "support contributes to the model's predictions."
        )

with observation4:
    with st.container(border=True):
        st.markdown(
            '<div class="info-label">04 / CUSTOMER TENURE</div>',
            unsafe_allow_html=True
        )
        st.markdown("#### Customer Tenure")
        st.write(
            "Customer tenure also contributes to the model's "
            "understanding of churn patterns."
        )


# ==================================================
# 9. MODEL EVALUATION SUMMARY
# ==================================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">Evaluation Summary</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">'
    'Overall assessment of the selected churn prediction model'
    '</div>',
    unsafe_allow_html=True
)

with st.container(border=True):

    st.markdown(
        '<div class="info-label">FINAL MODEL ASSESSMENT</div>',
        unsafe_allow_html=True
    )

    st.markdown("### XGBoost Model Assessment")

    st.markdown(
        f"""
        <div class="summary-box">
            The selected XGBoost model achieved an accuracy of
            <b>{accuracy:.2%}</b> and a recall of
            <b>{recall:.2%}</b> on the held-out test dataset
            at a classification threshold of 0.40.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown(
        """
        **Why was 0.40 selected?**

        The threshold was selected to improve the identification
        of potential churners compared with using the default
        0.50 threshold.
        """
    )

    st.write("")

    st.markdown(
        """
        **Business implication**

        This approach supports a retention-focused strategy,
        where identifying more customers who may leave is
        an important business objective.
        """
    )

# ==================================================
# 10. FOOTER
# ==================================================

st.markdown("---")

st.markdown(
    """
    <div style="
        text-align:center;
        color:#929BAD;
        font-size:11px;
        padding:12px 0 5px 0;
        letter-spacing:1px;
    ">
        SENTINEL &nbsp; | &nbsp; CUSTOMER INTELLIGENCE PLATFORM
    </div>
    """,
    unsafe_allow_html=True
)
