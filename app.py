import streamlit as st
import pickle
import pandas as pd

# Load trained model
model = pickle.load(open("insurance_model.pkl", "rb"))

st.title("Insurance Charges Prediction (INR)")

st.write("Enter details below:")

# --- Inputs matching your dataset ---

age = st.number_input("Age", min_value=18, max_value=100, step=1)
sex = st.selectbox("Sex", ["Male", "Female"])
bmi = st.number_input("BMI", min_value=10.0, max_value=50.0, step=0.1)
children = st.number_input("Children", min_value=0, max_value=10, step=1)
smoker = st.selectbox("Smoker", ["Yes", "No"])
diabetes = st.selectbox("Diabetes", ["No", "Type 1", "Type 2"])
city_tier = st.selectbox("City Tier", ["Tier 1", "Tier 2", "Tier 3"])

# --- Prediction Button ---

if st.button("Predict Charges"):
    
    input_df = pd.DataFrame({
        "Age": [age],
        "Sex": [sex],
        "BMI": [bmi],
        "Children": [children],
        "Smoker": [smoker],
        "Diabetes": [diabetes],
        "City Tier": [city_tier]
    })
    
    prediction = model.predict(input_df)
    
    st.success(f"Estimated Insurance Charges: ₹ {prediction[0]:,.2f}")
