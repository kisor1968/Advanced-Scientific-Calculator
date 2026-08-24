import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import statistics as stats
from sympy import symbols, parse_expr, integrate, diff, Integral, Limit, lambdify, prod

# Page Configuration
st.set_page_config(
    page_title="Python Calculator by Dr. Kisor Mukhopadhyay",
    page_icon="🧮",
    layout="centered"
)

st.title("🧮 Python Calculator")
st.markdown("Developed by **Dr. Kisor Mukhopadhyay**")
st.markdown("---")

# Sidebar Category Selection
category = st.sidebar.selectbox(
    "Select Operation Category",
    [
        "Basic Arithmetic",
        "Scientific & Trigonometric",
        "Statistical Operations",
        "Calculus (Integration & Differentiation)",
        "Definite Integral",
        "Function Plotting",
        "Limits"
    ]
)

# --- 1. Basic Arithmetic ---
if category == "Basic Arithmetic":
    st.subheader("Basic Arithmetic Operations")
    operation = st.selectbox("Choose Operation", ["Division", "Remainder", "Power (x^y)", "Percentage"])
    
    a = st.number_input("First Number (a):", value=0.0)
    b = st.number_input("Second Number (b):", value=0.0)
    
    if st.button("Calculate"):
        if operation == "Division":
            result = "Division by 0" if b == 0 else a / b
            st.success(f"Division = {result}")
        elif operation == "Remainder":
            result = "Division by 0" if b == 0 else (a % b)
            st.success(f"Remainder = {result}")
        elif operation == "Power (x^y)":
            if a == 0 or b > 500:
                st.error("x Zero or y > 500 is not valid to take power of it")
            else:
                st.success(f"x^y = {a**b}")
        elif operation == "Percentage":
            result = (a / 100) * b
            st.success(f"{a}% of {b} = {result}")

# --- 2. Scientific & Trigonometric ---
elif category == "Scientific & Trigonometric":
    st.subheader("Scientific & Trigonometric Functions")
    operation = st.selectbox(
        "Choose Operation",
        ["Square root", "Sin", "Cos", "Tan", "Log (base 10)", "Natural Log (ln)", "Exponential (exp)", "Inverse (1/x)", "Factorial"]
    )
    
    num = st.number_input("Enter Number:", value=0.0)
    
    if st.button("Calculate"):
        try:
            if operation == "Square root":
                res = "Complex root" if num < 0 else np.sqrt(num)
            elif operation == "Sin":
                res = np.sin(num)
            elif operation == "Cos":
                res = np.cos(num)
            elif operation == "Tan":
                res = np.tan(num)
            elif operation == "Log (base 10)":
                res = np.log10(num)
            elif operation == "Natural Log (ln)":
                res = np.log(num)
            elif operation == "Exponential (exp)":
                res = np.exp(num)
            elif operation == "Inverse (1/x)":
                res = "Division by 0" if num == 0 else (1 / num)
            elif operation == "Factorial":
                res = "Error: Use whole numbers for factorial" if num < 0 or not num.is_integer() else np.prod(range(1, int(num) + 1))
            
            st.success(f"Result: {res}")
        except Exception as e:
            st.error(f"⚠️ Calculation error: {e}")

# --- 3. Statistical Operations ---
elif category == "Statistical Operations":
    st.subheader("Statistical Operations on a Dataset")
    operation = st.selectbox(
        "Choose Operation",
        ["Addition of numbers", "Sum of squares", "Mean", "Median", "Mode", "Standard Deviation", "Variance", "Product of numbers"]
    )
    
    user_input = st.text_input("Enter numbers separated by commas:", "2.5, 4, 6.1, 3")
    
    if st.button("Calculate"):
        try:
            numbers = [float(item.strip()) for item in user_input.split(",") if item.strip()]
            if not numbers:
                st.warning("Please enter valid numbers.")
            else:
                if operation == "Addition of numbers":
                    res = np.sum(numbers)
                elif operation == "Sum of squares":
                    res = sum(i**2 for i in numbers)
                elif operation == "Mean":
                    res = np.mean(numbers)
                elif operation == "Median":
                    res = np.median(numbers)
                elif operation == "Mode":
                    res = stats.mode(numbers)
                elif operation == "Standard Deviation":
                    res = stats.stdev(numbers)
                elif operation == "Variance":
                    res = stats.variance(numbers)
                elif operation == "Product of numbers":
                    res = prod(numbers)
                
                st.success(f"Result:\n{res}")
        except ValueError:
            st.error("⚠️ Please write only valid numbers separated by commas!")

# --- 4. Calculus (Integration & Differentiation) ---
elif category == "Calculus (Integration & Differentiation)":
    sub_choice = st.selectbox("Choose Calculus Operation", ["Indefinite Integration", "Differentiation"])
    expr_str = st.text_input("Enter an algebraic expression (e.g., x**2 + 2*x + 1):", "x**2 + 2*x + 1")
    
    if st.button("Compute"):
        try:
            x = symbols('x')
            expression = parse_expr(expr_str.lower())
            if sub_choice == "Indefinite Integration":
                res = integrate(expression, x)
                st.success(f"The analytical result of the integration is:\n${res}$" if False else f"The analytical result of the integration is:\n {res}")
            else:
                res = diff(expression, x)
                st.success(f"The analytical result of the differentiation is:\n {res}")
        except Exception as e:
            st.error(f"⚠️ Invalid expression: {e}")

# --- 5. Definite Integral ---
elif category == "Definite Integral":
    st.subheader("Definite Integral Evaluation")
    expr_str = st.text_input("Enter an algebraic expression (e.g., x**2):", "x**2")
    col1, col2 = st.columns(2)
    with col1:
        lower = st.text_input("Enter lower limit:", "0")
    with col2:
        upper = st.text_input("Enter upper limit:", "1")
        
    if st.button("Compute Definite Integral"):
        try:
            x = symbols('x')
            expression = parse_expr(expr_str.lower())
            n_integral = Integral(expression, (x, float(lower), float(upper)))
            res = n_integral.evalf()
            st.success(f"The numerical result of the definite integral is:\n{res}")
        except Exception as e:
            st.error(f"⚠️ Error in inputs: {e}")

# --- 6. Function Plotting ---
elif category == "Function Plotting":
    st.subheader("Plot a Function of x")
    expr_str = st.text_input("Enter an algebraic expression to plot (e.g., sin(x)):", "sin(x)")
    col1, col2 = st.columns(2)
    with col1:
        start = st.number_input("Lower limit of plot:", value=-10.0)
    with col2:
        stop = st.number_input("Upper limit of plot:", value=10.0)
        
    if st.button("Generate Plot"):
        try:
            x = symbols('x')
            expression = parse_expr(expr_str.lower())
            f = lambdify(x, expression, 'numpy')
            x_val = np.linspace(start, stop, 100)
            expr_val = f(x_val)
            
            fig, ax = plt.subplots()
            ax.plot(x_val, expr_val)
            ax.set_title(f"Plot of {expression}")
            ax.set_xlabel("X-axis", fontsize=12)
            ax.set_ylabel("f(X)", fontsize=12)
            ax.grid(True)
            
            st.pyplot(fig)
        except Exception as e:
            st.error(f"⚠️ Could not plot expression: {e}")

# --- 7. Limits ---
elif category == "Limits":
    st.subheader("Evaluate Limits")
    expr_str = st.text_input("Enter an algebraic expression (e.g., sin(x)/x):", "sin(x)/x")
    limit_val = st.text_input("Give limiting value:", "0")
    
    if st.button("Evaluate Limit"):
        try:
            x = symbols('x')
            expr = parse_expr(expr_str.lower())
            f = Limit(expr, x, float(limit_val))
            res = f.doit()
            st.success(f"The result of the limit:\n{res}")
        except Exception as e:
            st.error(f"⚠️ Error evaluating limit: {e}")