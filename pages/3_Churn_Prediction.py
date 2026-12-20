from src.theme import apply_theme

apply_theme()
import streamlit as st
import pandas as pd
import numpy as np
import joblib

from pathlib import Path


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_PATH = BASE_DIR / "models" / "xgb_pipeline.pkl"

THRESHOLD = 0.40

NAVY = "#193B78"
BLUE = "#608BC1"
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

.result-card {
    background: white;
    border: 1.5px solid #930031;
    border-radius: 15px;
    padding: 22px;
    margin: 10px 0;
    box-shadow: 0 3px 10px rgba(147, 0, 49, 0.05);
}
/* Burgundy buttons */
div[data-testid="stFormSubmitButton"] button,
div[data-testid="stButton"] button,
div[data-testid="stDownloadButton"] button {
    background-color: #930031 !important;
    color: white !important;
    border: 1px solid #930031 !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
}

/* Button hover */
div[data-testid="stFormSubmitButton"] button:hover,
div[data-testid="stButton"] button:hover,
div[data-testid="stDownloadButton"] button:hover {
    background-color: #A9435D !important;
    border-color: #A9435D !important;
    color: white !important;
}
/* Cream fill for form inputs */
div[data-baseweb="select"] > div {
    background-color: #F3F3E0 !important;
}

/* Cream fill for dropdown menus */
div[data-baseweb="popover"],
ul[data-testid="stSelectboxVirtualDropdown"] {
    background-color: #F3F3E0 !important;
}

/* Cream fill for number inputs */
div[data-testid="stNumberInput"] input {
    background-color: #F3F3E0 !important;
}

/* Cream fill for radio buttons */
div[data-testid="stRadio"] label > div:first-child {
    background-color: #F3F3E0 !important;
}

/* Cream fill for file uploader */
div[data-testid="stFileUploader"] section {
    background-color: #F3F3E0 !important;
}

/* =====================================
   SENTINEL - CREAM INPUT THEME
   ===================================== */

/* Select boxes and dropdown controls */
div[data-baseweb="select"] > div {
    background-color: #F3F3E0 !important;
}

/* Dropdown menu */
div[data-baseweb="popover"],
div[role="listbox"],
ul[data-testid="stSelectboxVirtualDropdown"] {
    background-color: #F3F3E0 !important;
}

/* Dropdown options */
li[role="option"],
div[role="option"] {
    background-color: #F3F3E0 !important;
    color: #193B78 !important;
}

/* Dropdown option hover and selection */
li[role="option"]:hover,
div[role="option"]:hover {
    background-color: #E8DFC9 !important;
}

/* Text inputs */
div[data-testid="stTextInput"] input {
    background-color: #F3F3E0 !important;
}

/* Number inputs */
div[data-testid="stNumberInput"] input {
    background-color: #F3F3E0 !important;
}

/* Text areas */
div[data-testid="stTextArea"] textarea {
    background-color: #F3F3E0 !important;
}

/* Date and time inputs */
div[data-testid="stDateInput"] input,
div[data-testid="stTimeInput"] input {
    background-color: #F3F3E0 !important;
}

/* Radio buttons and checkboxes */
div[data-testid="stRadio"] label,
div[data-testid="stCheckbox"] label {
    background-color: transparent !important;
}

/* File uploader */
div[data-testid="stFileUploader"] section {
    background-color: #F3F3E0 !important;
}

/* Slider track */
div[data-testid="stSlider"] [data-baseweb="slider"] {
    background-color: #F3F3E0 !important;
}

/* Cream focus areas */
div[data-baseweb="select"] > div:focus-within,
div[data-testid="stNumberInput"] input:focus,
div[data-testid="stTextInput"] input:focus,
div[data-testid="stTextArea"] textarea:focus {
    border-color: #930031 !important;
    box-shadow: 0 0 0 1px #930031 !important;
}


.result-label {
    color: #8993A4;
    font-size: 12px;
    font-weight: 600;
}

.result-value {
    color: #193B78;
    font-size: 28px;
    font-weight: 800;
    margin-top: 8px;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# MODEL LOADING
# --------------------------------------------------

@st.cache_resource
def load_model():

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Model not found at: {MODEL_PATH}"
        )

    return joblib.load(MODEL_PATH)


try:
    model = load_model()

except Exception as error:
    st.error(f"Unable to load the XGBoost model: {error}")
    st.info(
        "Check that xgb_pipeline.pkl exists inside the models folder."
    )
    st.stop()


# --------------------------------------------------
# FEATURE DEFINITIONS
# --------------------------------------------------

NUMERICAL_FEATURES = [
    "tenure",
    "MonthlyCharges",
    "TotalCharges"
]

CATEGORICAL_FEATURES = [
    "gender",
    "SeniorCitizen",
    "Partner",
    "Dependents",
    "PhoneService",
    "MultipleLines",
    "InternetService",
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport",
    "StreamingTV",
    "StreamingMovies",
    "Contract",
    "PaperlessBilling",
    "PaymentMethod"
]

FEATURES = NUMERICAL_FEATURES + CATEGORICAL_FEATURES


# --------------------------------------------------
# VALIDATION AND PREDICTION
# --------------------------------------------------

def predict_customers(customer_data):

    customer_data = customer_data.copy()

    missing_columns = [
        col for col in FEATURES
        if col not in customer_data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    customer_data = customer_data[FEATURES]

    probabilities = model.predict_proba(customer_data)[:, 1]

    predictions = (probabilities >= THRESHOLD).astype(int)

    results = customer_data.copy()

    results["Churn_Probability"] = probabilities
    results["Predicted_Churn"] = np.where(
        predictions == 1, "Yes", "No"
    )

    results["Risk_Level"] = results[
        "Churn_Probability"
    ].apply(classify_risk)

    results["Recommendations"] = results.apply(
        generate_recommendations,
        axis=1
    )

    return results


def classify_risk(probability):

    if probability >= 0.60:
        return "High"

    elif probability >= 0.30:
        return "Medium"

    return "Low"


def generate_recommendations(row):

    actions = []

    if row["Contract"] == "Month-to-month":
        actions.append(
            "Offer a suitable long-term contract incentive"
        )

    if row["tenure"] <= 12:
        actions.append(
            "Schedule proactive customer engagement"
        )

    if row["MonthlyCharges"] >= 80:
        actions.append(
            "Review plan suitability and pricing alternatives"
        )

    if row["OnlineSecurity"] == "No":
        actions.append(
            "Present relevant online security options"
        )

    if row["TechSupport"] == "No":
        actions.append(
            "Arrange a technical support check-in"
        )

    if row["PaymentMethod"] == "Electronic check":
        actions.append(
            "Encourage convenient automatic payment options"
        )

    if not actions:
        actions.append(
            "Maintain regular customer engagement"
        )

    return " | ".join(actions)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div class="page-heading">Churn Prediction</div>
<div class="page-subtitle">
Predict customer churn risk and generate actionable retention recommendations.
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# PREDICTION MODE
# --------------------------------------------------

mode = st.radio(
    "Choose Prediction Mode",
    ["Individual Prediction", "Batch Prediction"],
    horizontal=True
)

st.divider()


# ==================================================
# INDIVIDUAL PREDICTION
# ==================================================

if mode == "Individual Prediction":

    st.subheader("Individual Customer Assessment")

    st.caption(
        "Enter customer information to estimate their probability of churn."
    )

    with st.form("individual_prediction_form"):

        # CUSTOMER INFORMATION

        st.markdown("### Customer Information")

        c1, c2, c3 = st.columns(3)

        with c1:
            gender = st.selectbox(
                "Gender",
                ["Female", "Male"]
            )

            senior = st.selectbox(
                "Senior Citizen",
                [0, 1],
                format_func=lambda x: "Yes" if x == 1 else "No"
            )

        with c2:
            partner = st.selectbox(
                "Partner",
                ["Yes", "No"]
            )

            dependents = st.selectbox(
                "Dependents",
                ["Yes", "No"]
            )

        with c3:
            tenure = st.number_input(
                "Tenure (Months)",
                min_value=0,
                max_value=72,
                value=12
            )

        st.divider()

        # SERVICE INFORMATION

        st.markdown("### Service Information")

        c1, c2, c3 = st.columns(3)

        with c1:
            phone = st.selectbox(
                "Phone Service",
                ["Yes", "No"]
            )

            multiple_lines = st.selectbox(
                "Multiple Lines",
                ["No phone service", "No", "Yes"]
            )

        with c2:
            internet = st.selectbox(
                "Internet Service",
                ["DSL", "Fiber optic", "No"]
            )

            online_security = st.selectbox(
                "Online Security",
                ["No", "Yes", "No internet service"]
            )

        with c3:
            online_backup = st.selectbox(
                "Online Backup",
                ["No", "Yes", "No internet service"]
            )

            device_protection = st.selectbox(
                "Device Protection",
                ["No", "Yes", "No internet service"]
            )

        c1, c2, c3 = st.columns(3)

        with c1:
            tech_support = st.selectbox(
                "Tech Support",
                ["No", "Yes", "No internet service"]
            )

        with c2:
            streaming_tv = st.selectbox(
                "Streaming TV",
                ["No", "Yes", "No internet service"]
            )

        with c3:
            streaming_movies = st.selectbox(
                "Streaming Movies",
                ["No", "Yes", "No internet service"]
            )

        st.divider()

        # BILLING INFORMATION

        st.markdown("### Billing Information")

        c1, c2, c3 = st.columns(3)

        with c1:
            contract = st.selectbox(
                "Contract",
                [
                    "Month-to-month",
                    "One year",
                    "Two year"
                ]
            )

            paperless = st.selectbox(
                "Paperless Billing",
                ["Yes", "No"]
            )

        with c2:
            payment = st.selectbox(
                "Payment Method",
                [
                    "Electronic check",
                    "Mailed check",
                    "Bank transfer (automatic)",
                    "Credit card (automatic)"
                ]
            )

        with c3:
            monthly_charges = st.number_input(
                "Monthly Charges ($)",
                min_value=0.0,
                max_value=1000.0,
                value=70.0
            )

            total_charges = st.number_input(
                "Total Charges ($)",
                min_value=0.0,
                max_value=100000.0,
                value=840.0
            )

        submitted = st.form_submit_button(
            "Predict Customer Churn",
            use_container_width=True
        )

    if submitted:

        customer = pd.DataFrame([{
            "gender": gender,
            "SeniorCitizen": senior,
            "Partner": partner,
            "Dependents": dependents,
            "tenure": tenure,
            "PhoneService": phone,
            "MultipleLines": multiple_lines,
            "InternetService": internet,
            "OnlineSecurity": online_security,
            "OnlineBackup": online_backup,
            "DeviceProtection": device_protection,
            "TechSupport": tech_support,
            "StreamingTV": streaming_tv,
            "StreamingMovies": streaming_movies,
            "Contract": contract,
            "PaperlessBilling": paperless,
            "PaymentMethod": payment,
            "MonthlyCharges": monthly_charges,
            "TotalCharges": total_charges
        }])

        try:
            results = predict_customers(customer)

            probability = results.iloc[0][
                "Churn_Probability"
            ]

            prediction = results.iloc[0][
                "Predicted_Churn"
            ]

            risk = results.iloc[0]["Risk_Level"]

            recommendations = results.iloc[0][
                "Recommendations"
            ]

            st.divider()

            st.subheader("Prediction Results")

            c1, c2, c3 = st.columns(3)

            with c1:
                st.markdown(
                    f"""
                    <div class="result-card">
                        <div class="result-label">
                            CHURN PROBABILITY
                        </div>
                        <div class="result-value">
                            {probability * 100:.2f}%
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            with c2:
                st.markdown(
                    f"""
                    <div class="result-card">
                        <div class="result-label">
                            PREDICTED CHURN
                        </div>
                        <div class="result-value">
                            {prediction}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            with c3:
                risk_color = {
                    "High": HIGH,
                    "Medium": MEDIUM,
                    "Low": LOW
                }[risk]

                st.markdown(
                    f"""
                    <div class="result-card">
                        <div class="result-label">
                            RISK CATEGORY
                        </div>
                        <div class="result-value"
                             style="color:{risk_color}">
                            {risk}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            st.markdown("### Churn Probability")

            st.progress(float(probability))

            st.markdown("### Recommended Retention Actions")

            for action in recommendations.split(" | "):
                st.markdown(f"- {action}")

            st.caption(
                "Prediction threshold: 40%. "
                "Risk categories are separate probability bands."
            )

        except Exception as error:
            st.error(f"Prediction failed: {error}")


# ==================================================
# BATCH PREDICTION
# ==================================================

else:

    st.subheader("Batch Customer Prediction")

    st.caption(
        "Upload a CSV file containing customer information "
        "to predict churn for multiple customers."
    )

    st.info(
        "Your CSV must contain all 19 model features. "
        "The Churn target column is not required."
    )

    uploaded_file = st.file_uploader(
        "Upload Customer CSV",
        type=["csv"]
    )

    if uploaded_file is not None:

        try:
            batch_df = pd.read_csv(uploaded_file)

            st.markdown("### Uploaded Dataset")

            st.write(
                f"Total uploaded customers: {len(batch_df):,}"
            )

            st.dataframe(
                batch_df.head(5),
                use_container_width=True
            )

            missing_columns = [
                col for col in FEATURES
                if col not in batch_df.columns
            ]

            if missing_columns:

                st.error(
                    "The uploaded file is missing these columns: "
                    + ", ".join(missing_columns)
                )

            else:

                if st.button(
                    "Generate Batch Predictions",
                    use_container_width=True
                ):

                    with st.spinner(
                        "Analyzing customer records..."
                    ):

                        results = predict_customers(batch_df)

                    st.success(
                        "Customer predictions generated successfully."
                    )

                    st.markdown("### Batch Prediction Summary")

                    total = len(results)

                    predicted_churners = (
                        results["Predicted_Churn"] == "Yes"
                    ).sum()

                    high_risk = (
                        results["Risk_Level"] == "High"
                    ).sum()

                    average_probability = (
                        results["Churn_Probability"].mean() * 100
                    )

                    c1, c2, c3, c4 = st.columns(4)

                    c1.metric("Customers", f"{total:,}")

                    c2.metric(
                        "Predicted Churners",
                        f"{predicted_churners:,}"
                    )

                    c3.metric(
                        "High Risk",
                        f"{high_risk:,}"
                    )

                    c4.metric(
                        "Average Churn Probability",
                        f"{average_probability:.2f}%"
                    )

                    st.markdown("### Prediction Results")

                    st.dataframe(
                        results,
                        use_container_width=True,
                        hide_index=True
                    )

                    csv_data = results.to_csv(
                        index=False
                    ).encode("utf-8")

                    st.download_button(
                        "Download Prediction Results",
                        data=csv_data,
                        file_name="sentinel_churn_predictions.csv",
                        mime="text/csv",
                        use_container_width=True
                    )

        except Exception as error:

            st.error(
                f"Unable to process uploaded CSV: {error}"
            )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption("SENTINEL | Churn Prediction")
