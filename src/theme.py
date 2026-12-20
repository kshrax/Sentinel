
import streamlit as st

def apply_theme():
    st.markdown("""
    <style>

    /* Main application background */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background-color: #EAF2F8 !important;
}

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #FFFFFF !important;
    }

    /* Main headings - Navy blue */
    h1, h2, h3,
    .stMarkdown h1,
    .stMarkdown h2,
    .stMarkdown h3,
    .section-heading,
    .hero-title {
        color: #193B78 !important;
    }

    /* Sidebar brand heading */
    [data-testid="stSidebar"] h1,
    .sentinel-brand {
        color: #193B78 !important;
    }

    /* Dashboard cards */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFDF5 !important;
        border: 1px solid #CBDCEB !important;
        border-radius: 12px !important;
    }

    div[data-testid="stVerticalBlockBorderWrapper"]:hover {
        border-color: #608BC1 !important;
        transition: border-color 0.2s ease;
    }

    /* Section accent */
    .brown-accent {
        border-left: 4px solid #608BC1;
        padding-left: 12px;
    }

    .brown-divider {
        border-bottom: 1px solid #CBDCEB;
        margin: 12px 0;
    }

    /* Primary buttons */
    .stButton > button,
    .stFormSubmitButton > button,
    .stDownloadButton > button {
        background-color: #930031 !important;
        color: #FFFFFF !important;
        border: 1px solid #930031 !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        transition: all 0.2s ease-in-out;
    }

    /* Button hover */
    .stButton > button:hover,
    .stFormSubmitButton > button:hover,
    .stDownloadButton > button:hover {
        background-color: #A9435D !important;
        border-color: #A9435D !important;
        color: #FFFFFF !important;
    }

    /* Button focus */
    .stButton > button:focus,
    .stFormSubmitButton > button:focus,
    .stDownloadButton > button:focus {
        box-shadow: 0 0 0 2px rgba(147, 0, 49, 0.2) !important;
    }

    </style>
    """, unsafe_allow_html=True)
