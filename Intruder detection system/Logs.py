import streamlit as st
import pandas as pd

st.title("Intrusion Logs")

# Load logs from CSV or generate sample
logs = pd.read_csv("intrusion_logs.csv") if st.button("Load Logs") else pd.DataFrame()
st.dataframe(logs)
