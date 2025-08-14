
import streamlit as st
import pandas as pd
import numpy as np

# Title
st.title("TA Allocation Assistant (Demo)")
st.subheader("Smart Matching for Temporary Accommodation")

# Step 1: Input Property Info
st.header("Step 1: Property Information")

location = st.selectbox("Location", ["East Ham", "Stratford", "Canning Town"])
rent = st.slider("Monthly Rent (£)", 500, 2500, 1200)
level = st.radio("Floor Level", ["Ground", "First", "Second+", "No Preference"])
school_nearby = st.checkbox("School Nearby Required")
public_transport = st.checkbox("Near Public Transport")
accessible = st.checkbox("Wheelchair Accessible")

# Step 2: Load Mock Applicants
data = {
    "Applicant": ["A. Rahman", "S. Ali", "J. Smith"],
    "Has Children": [True, False, True],
    "Needs Accessibility": [False, True, False],
    "Wants School Nearby": [True, False, True],
    "Income (£)": [900, 1300, 1000],
    "Prefers Ground Floor": [False, True, True],
    "Public Transport Required": [True, True, False]
}
df = pd.DataFrame(data)

st.header("Step 2: Applicant Pool")
st.dataframe(df)

# Step 3: Matching Logic
st.header("Step 3: ML-Based Matching Score (Mock)")
scores = []
for idx, row in df.iterrows():
    score = 0
    score += 1 if row["Income (£)"] >= rent else 0
    score += 1 if not accessible or row["Needs Accessibility"] else 0
    score += 1 if not school_nearby or row["Wants School Nearby"] else 0
    score += 1 if not public_transport or row["Public Transport Required"] else 0
    score += 1 if level == "Ground" and row["Prefers Ground Floor"] else 0
    scores.append(score)

df["Match Score (1-5)"] = scores
st.dataframe(df.sort_values("Match Score (1-5)", ascending=False))

# Step 4: Recommendation
top_match = df.loc[df["Match Score (1-5)"].idxmax()]
st.success(f"🏠 Recommended Applicant: {top_match['Applicant']} (Score: {top_match['Match Score (1-5)']}/5)")

st.caption("This is a basic prototype. SHAP explainability and model integration can be added in future versions.")
