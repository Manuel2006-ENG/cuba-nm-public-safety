import streamlit as st
import pandas as pd

st.title("Cuba, NM Public Safety Dashboard")

st.subheader("Violent Crime Rate Comparison")

data = pd.DataFrame({
    "Location": ["Cuba, NM", "New Mexico", "United States"],
    "Violent Crime Rate": [927, 717, 359]
})

st.bar_chart(data, x="Location", y="Violent Crime Rate")

st.caption("Violent crime rate per 100,000 residents.")
