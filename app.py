import streamlit as st
import pandas as pd

st.title("TA Allocation Matching Assistant")
st.markdown("This demo app ranks applicants based on their preferences and a new property's features.")

st.header("Step 1: Input New Property Features")
rent = st.number_input("Rent (£)", min_value=100, max_value=3000, value=950)
school_distance = st.slider("Distance to School (km)", 0.0, 5.0, 0.3, step=0.1)
accessible = st.selectbox("Wheelchair Accessible", ["Yes", "No"])
park_distance = st.slider("Distance to Park (km)", 0.0, 5.0, 2.0, step=0.1)

# Normalize feature values to score (0.0 to 1.0)
property_features = {
    "Affordability": 1.0 if rent <= 1000 else 0.5 if rent <= 1200 else 0.0,
    "Accessibility": 1.0 if accessible == "Yes" else 0.0,
    "School": 1.0 if school_distance <= 1 else 0.5 if school_distance <= 2 else 0.0,
    "Parks": 1.0 if park_distance <= 1 else 0.5 if park_distance <= 2 else 0.0
}

st.header("Step 2: Applicant Preferences")
applicants = [
    {"Name": "A. Rahman", "Affordability": 0.8, "Accessibility": 1.0, "School": 0.9, "Parks": 0.4},
    {"Name": "S. Ali", "Affordability": 1.0, "Accessibility": 0.0, "School": 0.6, "Parks": 0.3},
    {"Name": "J. Smith", "Affordability": 0.9, "Accessibility": 0.8, "School": 0.7, "Parks": 0.6},
]

# Calculate score = sum(weight * feature score)
results = []
for applicant in applicants:
    score = sum(applicant[crit] * property_features[crit] for crit in property_features)
    results.append({"Name": applicant["Name"], "Match Score": round(score, 2)})

# Display ranked applicants
st.header("Step 3: Ranked Applicants")
df = pd.DataFrame(results).sort_values("Match Score", ascending=False).reset_index(drop=True)
st.dataframe(df)

st.success(f"Top Recommendation: {df.iloc[0]['Name']} (Score: {df.iloc[0]['Match Score']})")
