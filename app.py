import streamlit as st
import numpy as np
import pandas as pd

st.title("Streamlit input text")


name=st.text_input("Enter your name:")
if name:
    st.write("hello", name)


age=st.slider("Select your age:" , 0,100,18)
st.write("Your age is: ", age)

options=["Python", "C++","Java","C"]
choice=st.selectbox("Coding language", options)
st.write("Your preffered coding language", choice)


upload_file=st.file_uploader("Upload any CSV file" , type="csv")
if upload_file is not None:
    df=pd.read_csv(upload_file)
    st.write(df)




