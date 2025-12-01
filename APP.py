import streamlit as st

st.set_page_config(page_title="Simple Calculator", layout="centered")

st.title("🧮 Simple Calculator")

st.write("Enter two numbers and choose an operation.")

num1 = st.number_input("First number", value=0.0)
num2 = st.number_input("Second number", value=0.0)

operation = st.selectbox(
    "Select operation",
    ("Add (+)", "Subtract (-)", "Multiply (×)", "Divide (÷)")
)

if st.button("Calculate"):
    try:
        if operation == "Add (+)":
            st.success(f"Result: {num1 + num2}")
        elif operation == "Subtract (-)":
            st.success(f"Result: {num1 - num2}")
        elif operation == "Multiply (×)":
            st.success(f"Result: {num1 * num2}")
        elif operation == "Divide (÷)":
            if num2 == 0:
                st.error("Division by zero is not allowed.")
            else:
                st.success(f"Result: {num1 / num2}")
    except Exception as e:
        st.error(f"Error: {e}")
