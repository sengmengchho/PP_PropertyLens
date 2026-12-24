"""PP PropertyLens entrypoint.

The app uses st.navigation so page titles, icons, and ordering are explicit.
Page scripts live in app_pages/ (not pages/) so Streamlit does not fall back to
its legacy automatic multipage sidebar.
"""

from pathlib import Path

import streamlit as st

from components.styles import inject_global_css

APP_DIR = Path(__file__).resolve().parent

st.set_page_config(
    page_icon=str(APP_DIR / "assets" / "favicon.png"),
    layout="wide",
    initial_sidebar_state="auto",
)

inject_global_css()

pages = {
    "Estimate": [
        st.Page(
            "app_pages/Price_Estimator.py",
            title="Price estimator",
            icon=":material/calculate:",
            url_path="estimate",
            default=True,
        ),
    ],
    "Explore the market": [
        st.Page(
            "app_pages/Market_Insights.py",
            title="Market insights",
            icon=":material/insights:",
            url_path="market-insights",
        ),
        st.Page(
            "app_pages/Budget_Advisor.py",
            title="Budget advisor",
            icon=":material/savings:",
            url_path="budget-advisor",
        ),
    ],
    "Transparency": [
        st.Page(
            "app_pages/Model_Performance.py",
            title="Model performance",
            icon=":material/monitoring:",
            url_path="model-performance",
        ),
        st.Page(
            "app_pages/About_Methodology.py",
            title="About & methodology",
            icon=":material/info:",
            url_path="about",
        ),
    ],
}

navigation = st.navigation(pages)

with st.sidebar:
    st.caption(
        "Advertised asking prices in Phnom Penh. "
        "Not an official property valuation."
    )

navigation.run()
