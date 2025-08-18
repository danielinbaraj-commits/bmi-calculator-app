import streamlit as st

st.title("BMI Calculator")

# Input fields
weight = st.number_input("Enter your weight (kg)", min_value=1.0)
height = st.number_input("Enter your height (cm)", min_value=1.0)

# Calculate BMI
if weight and height:
    height_m = height / 100
    bmi = weight / (height_m ** 2)
    st.write(f"Your BMI is: **{bmi:.2f}**")

    # Interpretation
    if bmi < 18.5:
        st.warning("You are underweight.")
    elif 18.5 <= bmi < 24.9:
        st.success("You have a normal weight.")
    elif 25 <= bmi < 29.9:
        st.info("You are overweight. Plan regular exercise")
    else:
        st.error("You are obese.Discuss with your Doctor")
