import streamlit as st
from src.prediction import Insurance_Prediction

st.title("Insurance Prediction App")
st.write("This app predicts the insurance premium based on user input.")

Age = st.number_input('Enter Age: ')
Annual_Income_LPA = st.number_input('Enter Annual Income (in LPA): ')
Policy_Term_Years = st.number_input('Enter Policy Term (in years): ')
Sum_Assured_Lakhs = st.number_input('Enter Sum Assured (in lakhs): ')

if st.button('Predict'):
    model = Insurance_Prediction()
    result = model.prediction(Age, Annual_Income_LPA, Policy_Term_Years, Sum_Assured_Lakhs)
    st.success(result)