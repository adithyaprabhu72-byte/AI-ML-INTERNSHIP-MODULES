import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("house_price_model.pkl")

st.title("House Price Prediction System")

st.write("Enter house details to predict the price.")

area = st.number_input("Area (sq.ft)", min_value=100, value=2000)
bedrooms = st.number_input("Number of Bedrooms", min_value=1, value=3)
age = st.number_input("House Age (years)", min_value=0, value=5)

if st.button("Predict House Price"):

    input_data = pd.DataFrame({
        "Area": [area],
        "Bedrooms": [bedrooms],
        "Age": [age]
    })

    prediction = model.predict(input_data)

    st.success("Predicted House Price")
    st.write("₹", round(prediction[0], 2))
