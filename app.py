import streamlit as st
st.sidebar.title("Filters")

subject = st.sidebar.selectbox(
    "Choose a subject",
    ["Maths", "Science", "English"]
)

st.write("Selected subject:", subject)
