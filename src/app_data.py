"""Shared data access for the PP PropertyLens Streamlit app.

All pages read the same cached objects instead of loading the 3 MB listing
dataset multiple times per session.
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parents[1]

LISTINGS_PATH = PROJECT_ROOT / "data" / "gold" / "property_listings_geocoded.csv"
MODEL_METADATA_PATH = (
    PROJECT_ROOT / "models" / "propertylens_xgboost_final_metadata.json"
)
QA_RESULTS_PATH = PROJECT_ROOT / "data" / "qa" / "real_world_validation_results.csv"
GLOBAL_SHAP_PATH = PROJECT_ROOT / "data" / "model" / "global_shap_importance.csv"


@st.cache_data(show_spinner=False, max_entries=2, ttl="1h")
def load_listings() -> pd.DataFrame:
    """Load the cleaned, deduplicated listing dataset."""
    if not LISTINGS_PATH.exists():
        raise FileNotFoundError(
            f"Listing dataset not found: {LISTINGS_PATH}"
        )
    return pd.read_csv(LISTINGS_PATH)


@st.cache_data(show_spinner=False, max_entries=2, ttl="1h")
def load_model_metadata() -> dict:
    """Load the final model metadata used by the app."""
    if not MODEL_METADATA_PATH.exists():
        raise FileNotFoundError(
            f"Model metadata not found: {MODEL_METADATA_PATH}"
        )
    with MODEL_METADATA_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


@st.cache_data(show_spinner=False, max_entries=2, ttl="1h")
def load_qa_results() -> pd.DataFrame | None:
    """Load real-world QA results, if available."""
    if not QA_RESULTS_PATH.exists():
        return None
    return pd.read_csv(QA_RESULTS_PATH)


@st.cache_data(show_spinner=False, max_entries=2, ttl="1h")
def load_global_shap() -> pd.DataFrame | None:
    """Load global SHAP importance, if available."""
    if not GLOBAL_SHAP_PATH.exists():
        return None
    return pd.read_csv(GLOBAL_SHAP_PATH)
