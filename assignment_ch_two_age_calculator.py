import streamlit as st
st.title("Age Calculator")
st.subheader("Calculate your age based on your date of birth")

st.write("Enter your date of birth to find out your age.")

from datetime import date

date_of_birth = st.date_input("Select your date of birth", min_value=date(1900, 1, 1), max_value=date.today())

if st.button("Calculate Age"):
    today = date.today()
    age = today.year - date_of_birth.year - ((today.month, today.day) < (date_of_birth.month, date_of_birth.day))
    st.success(f"You are {age} years old!")

st.slider("Select your age", 0, 100, age if 'age' in locals() else 0)