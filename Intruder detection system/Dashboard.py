import streamlit as st
import pandas as pd

st.title("Intrusion Detection Dashboard")

# Example: show dummy real-time detected intrusions table
data = {
    "Time": ["2025-10-16 21:30", "2025-10-16 21:35"],
    "Source IP": ["192.168.0.10", "10.0.0.5"],
    "Event": ["Unauthorized login attempt", "Multiple failed logins"],
    "Severity": ["High", "Medium"]
}
df = pd.DataFrame(data)
st.table(df)
