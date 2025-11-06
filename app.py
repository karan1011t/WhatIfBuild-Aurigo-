# app.py (numpy/pandas-free minimal WhatIfBuild)
import streamlit as st
import os
from dotenv import load_dotenv
load_dotenv()

st.set_page_config(page_title="WhatIfBuild — Minimal What-If", layout="wide")
st.title("🔧 WhatIfBuild")

st.markdown("""

""")

# -------- Precomputed model info (copied from a synthetic fit) --------
# feature order: project_size_k, duration_weeks, material_cost, labor_cost, risk_factor, contingency_pct
FEATURE_NAMES = ["project_size_k", "duration_weeks", "material_cost", "labor_cost", "risk_factor", "contingency_pct"]

# Demo coefficients and means (deterministic, produce sensible totals)
COEFS = [820.0, 1500.0, 1.05, 0.95, 50400.0, 300000.0]
FEATURE_MEANS = [50.0, 30.0, 25000.0, 60000.0, 0.45, 0.07]
INTERCEPT = 50000.0
TRAIN_MAE = 18000

st.sidebar.markdown(f"**Model:** Demo linear model  •  **Train MAE (demo):** ₹{TRAIN_MAE:,}")

# -------- Inputs for base scenario --------
st.header("1) Base scenario — enter project assumptions")
col1, col2, col3 = st.columns(3)
with col1:
    project_size_k = st.number_input("Project size (k units)", min_value=5.0, max_value=500.0, value=50.0, step=1.0)
    duration_weeks = st.number_input("Planned duration (weeks)", min_value=1.0, max_value=520.0, value=30.0, step=1.0)
with col2:
    material_cost = st.number_input("Estimated material cost (₹)", min_value=0.0, value=project_size_k * 500.0, step=1000.0)
    labor_cost = st.number_input("Estimated labor cost (₹)", min_value=0.0, value=duration_weeks * 2000.0, step=1000.0)
with col3:
    risk_factor = st.slider("Risk factor (0 low — 1 high)", 0.0, 1.0, 0.25, 0.01)
    contingency_pct = st.slider("Contingency (%)", 0.0, 0.25, 0.05, 0.005)

base_input = [project_size_k, duration_weeks, material_cost, labor_cost, risk_factor, contingency_pct]

# -------- Prediction function (pure Python) --------
def predict(vals):
    s = INTERCEPT
    for c, v in zip(COEFS, vals):
        s += c * v
    return s

base_pred = predict(base_input)
st.metric("Predicted Total Cost (Base)", f"₹{int(base_pred):,}")

# -------- What-if scenario inputs --------
st.header("2) What-If scenario")
colA, colB, colC = st.columns(3)
with colA:
    wf_project_size_k = st.number_input("WF: Project size (k)", min_value=5.0, max_value=500.0, value=project_size_k, step=1.0, key="wf1")
with colB:
    wf_duration_weeks = st.number_input("WF: Duration (weeks)", min_value=1.0, max_value=520.0, value=duration_weeks, step=1.0, key="wf2")
with colC:
    wf_material_cost = st.number_input("WF: Material cost (₹)", min_value=0.0, value=material_cost, step=1000.0, key="wf3")
colD, colE = st.columns(2)
with colD:
    wf_labor_cost = st.number_input("WF: Labor cost (₹)", min_value=0.0, value=labor_cost, step=1000.0, key="wf4")
with colE:
    wf_risk_factor = st.slider("WF: Risk factor", 0.0, 1.0, step=0.01, value=risk_factor, key="wf5")
wf_contingency_pct = st.slider("WF: Contingency (%)", 0.0, 0.25, value=contingency_pct, step=0.005, key="wf6")

wf_input = [wf_project_size_k, wf_duration_weeks, wf_material_cost, wf_labor_cost, wf_risk_factor, wf_contingency_pct]
wf_pred = predict(wf_input)
delta = wf_pred - base_pred
st.metric("Predicted Total Cost (What-If)", f"₹{int(wf_pred):,}", delta=f"₹{int(delta):,}")

# -------- Simple explainability (coef * (value - mean)) --------
st.header("3) Simple explainability")
def contributions(vals):
    contribs = []
    for coef, val, mean in zip(COEFS, vals, FEATURE_MEANS):
        contribs.append(coef * (val - mean))
    return contribs

base_contrib = contributions(base_input)
wf_contrib = contributions(wf_input)
delta_contrib = [wf - b for wf, b in zip(wf_contrib, base_contrib)]

# show numeric table
rows = []
for name, bv, wv, bc, wc, dc in zip(FEATURE_NAMES, base_input, wf_input, base_contrib, wf_contrib, delta_contrib):
    rows.append({
        "feature": name,
        "base_value": f"{bv:,}",
        "wf_value": f"{wv:,}",
        "base_contrib": f"₹{int(bc):,}",
        "wf_contrib": f"₹{int(wc):,}",
        "Δ contrib": f"₹{int(dc):,}"
    })

st.table(rows)

st.markdown("**Interpretation:** Each feature's contribution approximates how much that feature adds/subtracts to the total predicted cost (demo numbers). Positive Δ contrib means that feature caused the cost to increase in the what-if scenario.")

st.caption("This minimal demo uses fixed coefficients for speed. Post-hackathon, swap in the actual model (NumPy/scikit-learn + SHAP) when you have a proper environment.")
