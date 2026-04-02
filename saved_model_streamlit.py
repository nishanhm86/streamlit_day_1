import streamlit as st
import joblib
import numpy as np

model = joblib.load("model.pkl")

st.title("House Price Prediction")

st.write("Enter house information")

area = st.number_input("Area (sq. ft.):", value= 1000)
bedrooms = st.number_input("Number of Bedrooms:", value = 1, step = 1)
age = st.number_input("Age (Years):", value= 10)

if st.button("Predict Price"):
    features = np.array([[area, bedrooms, age]])
    prediction = model.predict(features)
    st.success(f"Predicted Price: {prediction}")
