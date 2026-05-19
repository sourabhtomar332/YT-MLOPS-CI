import streamlit as st

st.title("power calculator")

st.write("Enter number to calculate square, cube and fifth power")

n = st.number_input("enter an integer", value =1, step=1)

square = n**2
cube = n**3
fifth_power = n**5

st.write(f"square of {n} is : {square}")
st.write(f"cube of {n} is : {cube}")
st.write(f"the fifth power of {n}: {fifth_power}")

