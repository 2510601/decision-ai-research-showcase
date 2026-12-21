from __future__ import annotations

import streamlit as st
import plotly.graph_objects as go


# ============================================================
# DECISION LAB
# Behavioral-economics-based personalized AI decision research
# Shareable educational exhibition app
# ============================================================

st.set_page_config(
    page_title="Decision Lab | 개인화 AI 의사결정 연구",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------------------
# 1. Confirmed final-result data
# ----------------------------
# Only figures explicitly available from the user's FINAL experiment summary
# are entered here. Missing exact results are deliberately not fabricated.

MAE_BASELINE = 0.015291
MAE_FINAL = 0.011291
MAE_REDUCTION_PCT = (MAE_BASELINE - MAE_FINAL) / MAE_BASELINE * 100

ADVICE_EVENTS = 113
TOTAL_DECISIONS = 279
DIRECTION_MATCHES = 60
DIRECTION_ACCURACY_PCT = DIRECTION_MATCHES / ADVICE_EVENTS * 100
ADVICE_RATE_PCT = ADVICE_EVENTS / TOTAL_DECISIONS * 100

P03_BEARISH_WEIGHT_RANGE = (0.2118, 0.2200)
P03_BULLISH_WEIGHT_RANGE = (0.6161, 0.6282)

# Exact return and drawdown values confirmed in the final experiment summary.
# Do not add an exact 50% or 100% drawdown because those figures were not provided.
H3_CONFIRMED_RETURNS = {
    "25% 수용": 12.06,
    "100% 수용": 14.11,
}
H3_25_MDD = -6.98

PROFILES = [
    ("P01", "균형형", "특정 편향을 상대적으로 강하게 두지 않은 기준 유형"),
    ("P02", "낮은 손실회피", "손실에 대한 민감도가 상대적으로 낮은 유형"),
    ("P03", "높은 손실회피", "손실에 대한 민감도가 상대적으로 높은 유형"),
