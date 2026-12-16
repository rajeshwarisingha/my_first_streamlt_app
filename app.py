
import streamlit as st

st.title("Surprise 🎁")

name = st.text_input("Enter your name:")

if st.button("Submit"):
    if name:
        st.success(f"I love you, {name} ❤️")
    else:
        st.warning("Please enter your name!")
