import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="My First Streamlit App title change",
    page_icon="🚀",
    layout="wide"
)

# Title
st.title("🚀 My First Streamlit Application")

# Header
st.header("Welcome to Streamlit")

# Text
st.write("This is my first Python Web Application.")

# Input
name = st.text_input("Enter Your Name")

# Button
if st.button("Submit"):
    st.success(f"Hello, {name}! Welcome to Streamlit.")
