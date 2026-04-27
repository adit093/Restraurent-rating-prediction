import streamlit as st
import pickle
import numpy as np

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

st.set_page_config(page_title="Location Based Analysis", layout="centered")

st.title("📍 Location Based Prediction App")
st.write("Enter details to get prediction")

# ---- INPUTS (modify based on your model) ----
# Example inputs (replace with your actual features)

feature1 = st.number_input("Feature 1", value=0.0)
feature2 = st.number_input("Feature 2", value=0.0)
feature3 = st.number_input("Feature 3", value=0.0)

# ---- PREDICTION ----
if st.button("Predict"):
    input_data = np.array([[feature1, feature2, feature3]])
    
    prediction = model.predict(input_data)

    st.success(f"Prediction: {prediction[0]}")