import streamlit as st
import math

st.title("🧪 Scientific Calculator")

# Input
num = st.number_input("Enter a number", value=0.0)

# Operation Groups
operation = st.selectbox(
    "Choose Operation",
    [
        "Add", "Subtract", "Multiply", "Divide",
        "Square", "Square Root",
        "Log (base 10)", "Natural Log (ln)",
        "Sine", "Cosine", "Tangent",
        "Exponential (e^x)", "Power (x^y)"
    ]
)

# Additional number for some operations
if operation in ["Add", "Subtract", "Multiply", "Divide", "Power (x^y)"]:
    num2 = st.number_input("Enter second number", value=0.0)

# Calculate
if st.button("Calculate"):
    try:
        if operation == "Add":
            result = num + num2

        elif operation == "Subtract":
            result = num - num2

        elif operation == "Multiply":
            result = num * num2

        elif operation == "Divide":
            if num2 == 0:
                result = "Error: Cannot divide by zero"
            else:
                result = num / num2

        elif operation == "Square":
            result = num ** 2

        elif operation == "Square Root":
            if num < 0:
                result = "Error: Negative number has no real square root"
            else:
                result = math.sqrt(num)

        elif operation == "Log (base 10)":
            if num <= 0:
                result = "Error: Log undefined for non-positive numbers"
            else:
                result = math.log10(num)

        elif operation == "Natural Log (ln)":
            if num <= 0:
                result = "Error: ln undefined for non-positive numbers"
            else:
                result = math.log(num)

        elif operation == "Sine":
            result = math.sin(math.radians(num))

        elif operation == "Cosine":
            result = math.cos(math.radians(num))

        elif operation == "Tangent":
            result = math.tan(math.radians(num))

        elif operation == "Exponential (e^x)":
            result = math.exp(num)

        elif operation == "Power (x^y)":
            result = num ** num2

        st.success(f"Result: {result}")

    except Exception as e:
        st.error(f"Error: {e}")
