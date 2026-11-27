import streamlit as st
st.title("Student Performance Dashboard")
st.header("Student Overview")
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Students", 150)
with col2:
    st.metric("Average Marks", 78)
with col3:
    st.metric("Highest Marks", 98)
