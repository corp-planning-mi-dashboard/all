# -*- coding: utf-8 -*-
"""
Created on Mon Mar 30 13:16:01 2026

@author: nirasha.t
"""

import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Simple Dashboard", layout="wide")

st.title("Corporate Planning Dashboard")
st.write("Simple trial dashboard")

data = pd.DataFrame({
    "Product": ["Leasing", "Micro Auto", "Gold Loan", "FD"],
    "Actual": [120, 95, 140, 160],
    "Target": [100, 100, 130, 150]
})

data["Achievement %"] = (data["Actual"] / data["Target"]) * 100

col1, col2, col3 = st.columns(3)
col1.metric("Total Actual", f"{data['Actual'].sum():,.0f}")
col2.metric("Total Target", f"{data['Target'].sum():,.0f}")
col3.metric("Avg Achievement", f"{data['Achievement %'].mean():.1f}%")

st.subheader("Performance Table")
st.dataframe(data, use_container_width=True)

st.subheader("Actual vs Target")
fig = px.bar(
    data.melt(id_vars="Product", value_vars=["Actual", "Target"]),
    x="Product",
    y="value",
    color="variable",
    barmode="group"
)
st.plotly_chart(fig, use_container_width=True)