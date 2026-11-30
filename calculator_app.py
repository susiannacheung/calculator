import streamlit as st
def basic_calculate(num1, num2, operation):
    if operation == "Add":
        return num1 + num2
    elif operation == "Subtract":
        return num1 - num2
    elif operation == "Multiply":
        return num1 * num2
    elif operation == "Divide":
        return num1 / num2 if num2 != 0 else "Error: Division by zero"


def scientific_calculate(operation, value, power):
    if operation == "Square Root":
        return math.sqrt(value) if value >= 0 else "Error: negative number"
    elif operation == "Power":
        return math.pow(value, power)
    elif operation == "Sin":
        return math.sin(math.radians(value))
    elif operation == "Cos":
        return math.cos(math.radians(value))
    elif operation == "Tan":
        return math.tan(math.radians(value))
    elif operation == "Log (base 10)":
        return math.log10(value) if value > 0 else "Error: value must be greater than 0"
    elif operation == "Ln (natural log)":
        return math.log(value) if value > 0 else "Error: value must be greater than 0"

    
# Title
st.title("Basic Web Calculator")

# Input fields
num1 = st.number_input("Enter first number", value=0.0)
num2 = st.number_input("Enter second number", value=0.0)

# Operation selection
operation = st.selectbox("Choose operation", ["Add", "Subtract", "Multiply", "Divide"])

# Calculate
if st.button("Calculate"):
    result = basic_calculate(num1, num2, operation)
    st.success(f"Result: {result}")

import math

st.header("Scientific Functions")
operation_sci = st.selectbox("Choose scientific operation", ["Square Root", "Power", "Sin", "Cos", "Tan", "Log (base 10)", "Ln (natural log)"])

value = st.number_input("Enter value", value=0.0)
power = st.number_input("Enter power (if applicable)", value=2.0)

if st.button("Calculate Scientific"):
    result = scientific_calculate(operation_sci, value, power)
    st.success(f"Result: {result}")