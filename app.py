from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

st.set_page_config(page_title="EMIPredict AI", page_icon="💳", layout="wide")

st.title("EMIPredict AI — Intelligent Financial Risk Assessment Platform")
st.caption("Enterprise EMI eligibility, credit risk scoring, and safe borrowing recommendations.")

st.markdown(
    """
    ### Platform overview
    - Real-time EMI eligibility prediction
    - Safe monthly EMI estimate
    - DTI, affordability, and risk monitoring
    - MLflow experiment tracking and admin CRUD controls
    """
)

st.success("The application is ready. Use the left navigation to explore prediction, analytics, model metrics, and admin controls.")
