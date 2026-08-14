import streamlit as st

st.title("BMI Calculator App")

name = st.sidebar.text_input("Enter your Name")

height = float(st.sidebar.number_input("Height in meter"))
weight = float(st.sidebar.number_input("Weight in kg"))


def health(bmi, result):
    st.header(" Report ")

    if bmi < 18.5:
        st.write(result)
        st.warning("You are underweight")

    elif 18.5 <= bmi <= 24.9:
        st.write(result)
        st.success("You are normal")

    elif 25 <= bmi <= 29.9:
        st.write(result)
        st.warning("You are overweight")

    else:
        st.write(result)
        st.error("You are obese")


if st.sidebar.button("Check BMI"):

    if height > 0:

        bmi = weight / (height ** 2)

        result = f"Welcome {name}, your BMI is: {bmi:.2f}"

        health(bmi, result)

    else:
        st.sidebar.error("Please enter a valid height.")

st.image("weightbmi.png", width=600)