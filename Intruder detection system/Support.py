import streamlit as st

st.title("Customer Support")

with st.form("support_form"):
    st.write("Report an issue or request assistance")
    user_email = st.text_input("Your Email")
    issue = st.text_area("Describe the issue")
    submitted = st.form_submit_button("Submit")

if submitted:
    # Here save ticket to a file or database
    st.success("Thank you for your submission. Support will get back to you.")
