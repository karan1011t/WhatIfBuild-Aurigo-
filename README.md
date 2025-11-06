# WhatIfBuild — What-If Analysis with Explainable AI (Aurigo Hackathon 2025)

**WhatIfBuild** is a prototype interactive dashboard for construction capital planning. It lets users tweak project assumptions (size, duration, material/labor estimates, risk, contingency) and instantly see predicted total cost and an explanation (SHAP) of which features drive the prediction. Supports optional LLM-based natural-language explanations.

## Demo
- Streamlit app: `app.py`
- Demo uses synthetic data for quick deployment. Replace with real historical project data for production.

## How to run (quick)
1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
