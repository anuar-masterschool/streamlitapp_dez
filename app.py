import streamlit as st
import numpy as np
import pandas as pd

st.write("# Halloo")
name = st.text_input("Enter your name:")

name_upper = name.upper()
st.write(name_upper)

age = st.slider("How old are you?")

st.write("in dog year you are:")
st.write(age/7)

values = st.multiselect("Choose your favorite fruits:", ["Apple", "Banana", "Orange", "Grapes", "Mango", "Strawberry"])
store_id = st.number_input("Store Id:", value=0)

df = pd.read_csv("./data_daily.csv")






col1, col2, col3 = st.columns(3)

with col1:
    st.write("This is your data")
    st.write(df)

with col2:
    st.write("This is your plot")
    st.line_chart(df['Receipt_Count'])

with col3:
    st.write("This is your data in col 3")

st.write("This is your data outside of the columns  dgggggggggggggggggggggggggggggggggggggggggggggggggggggggggggggggggggg")


with st.sidebar:
    st.write("## Sidebar")
    st.write("This is the sidebar content.")

    name = st.text_input("Enter your name:", "Guest")

    st.write(f"Hello, {name}!")