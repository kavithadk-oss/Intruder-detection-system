import streamlit as st

page = st.sidebar.selectbox("Choose a page", ["Home", "Dashboard", "Logs", "Support"])

if page == "Home":
    import Home
elif page == "Dashboard":
    import Dashboard
elif page == "Logs":
    import Logs
elif page == "Support":
    import Support
