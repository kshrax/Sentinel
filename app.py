
import streamlit as st

st.set_page_config(
    page_title="Sentinel | Customer Intelligence",
    page_icon="S",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# GLOBAL STYLING
# --------------------------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #F5F7FA;
}

/* Hide default Streamlit elements */

#MainMenu, footer {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background: transparent;
}

/* Main workspace */

.block-container {
    padding-top: 2.5rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid #E8EDF3;
}

section[data-testid="stSidebar"] .block-container {
    padding: 1.5rem 1rem;
}

/* Sidebar branding */

.sentinel-logo {
    font-size: 32px;
    font-weight: 800;
    letter-spacing: -1px;
    color:  #930031;
    padding: 10px 5px 5px 5px;
}

.sentinel-caption {
    font-size: 10px;
    letter-spacing: 1.5px;
    color: #8993A4;
    padding: 0 5px 25px 5px;
}

/* Navigation cards */

div[data-testid="stPageLink"] {
    margin-bottom: 9px;
}

div[data-testid="stPageLink"] a {
    display: flex;
    align-items: center;
    background: #F5F7FA;
    border: 1px solid #E8EDF3;
    border-radius: 11px;
    padding: 12px 14px;
    color: #52627A !important;
    font-size: 14px;
    font-weight: 600;
    text-decoration: none;
    transition: all 0.2s ease;
}

div[data-testid="stPageLink"] a:hover {
    background: #EAF0F8;
    border-color: #CBDCEB;
    color: #193B78 !important;
}

/* Buttons */

.stButton button {
    background: #193B78;
    color: white;
    border: none;
    border-radius: 9px;
}

.stButton button:hover {
    background: #608BC1;
    color: white;
}

/* Dividers */

hr {
    border-color: #E8EDF3;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# PAGE DEFINITIONS
# --------------------------------------------------

overview = st.Page(
    "pages/1_Executive_Overview.py",
    title="Executive Overview",
    default=True
)

analytics = st.Page(
    "pages/2_Customer_Analytics.py",
    title="Customer Analytics"
)

prediction = st.Page(
    "pages/3_Churn_Prediction.py",
    title="Churn Prediction"
)

retention = st.Page(
    "pages/4_Risk_Retention.py",
    title="Risk & Retention"
)

insights = st.Page(
    "pages/5_Model_Insights.py",
    title="Model Insights"
)

pages = [
    overview,
    analytics,
    prediction,
    retention,
    insights
]

# Hide automatic navigation.
# We'll create our own sidebar navigation.

navigation = st.navigation(pages, position="hidden")


# --------------------------------------------------
# CUSTOM SIDEBAR
# --------------------------------------------------

with st.sidebar:

    # Branding
    st.markdown("""
    <div class="sentinel-logo">SENTINEL</div>
    <div class="sentinel-caption">
        CUSTOMER INTELLIGENCE
    </div>
    """, unsafe_allow_html=True)

    # Navigation cards
    st.page_link(
        overview,
        label="Executive Overview",
        icon=":material/dashboard:"
    )

    st.page_link(
        analytics,
        label="Customer Analytics",
        icon=":material/analytics:"
    )

    st.page_link(
        prediction,
        label="Churn Prediction",
        icon=":material/psychology:"
    )

    st.page_link(
        retention,
        label="Risk & Retention",
        icon=":material/groups:"
    )

    st.page_link(
        insights,
        label="Model Insights",
        icon=":material/monitoring:"
    )


# Run selected page
navigation.run()
