import streamlit as st
import pandas as pd

data = {
    "Student": ["Arun", "Bala", "Charan", "David"],
    "Maths": [85, 90, 78, 92],
    "Science": [88, 76, 95, 89]
}

df = pd.DataFrame(data)

st.subheader("Student Marks")
st.dataframe(df)
