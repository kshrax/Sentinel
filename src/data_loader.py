
from pathlib import Path
import pandas as pd
import streamlit as st

# Project root directory
BASE_DIR = Path(__file__).resolve().parents[1]

PROFILE_PATH = (
    BASE_DIR / "data" / "processed" / "customer_profiles.pkl"
)

DATASET_PATH = (
    BASE_DIR / "data" / "processed" / "cleaned_customer_churn.csv"
)


@st.cache_data
def load_customer_profiles():

    if not PROFILE_PATH.exists():
        raise FileNotFoundError(
            f"Customer profiles not found: {PROFILE_PATH}"
        )

    return pd.read_pickle(PROFILE_PATH)


@st.cache_data
def load_cleaned_dataset():

    if not DATASET_PATH.exists():
        raise FileNotFoundError(
            f"Cleaned dataset not found: {DATASET_PATH}"
        )

    return pd.read_csv(DATASET_PATH)
