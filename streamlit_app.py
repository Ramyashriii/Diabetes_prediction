import streamlit as st
import numpy as np
import pickle

# Load model
model = pickle.load(open("D:\\RamyaSri\\Documents\\Ml_projects\\diabeties_prediction\\model.pkl", "rb"))

st.title("🩺 Diabetes Prediction App")

st.write("Enter patient details:")

# Inputs
pregnancies = st.number_input("Pregnancies", 0, 20, 1)
glucose = st.number_input("Glucose Level", 0, 200, 100)
blood_pressure = st.number_input("Blood Pressure", 0, 150, 70)
skin_thickness = st.number_input("Skin Thickness", 0, 100, 20)
insulin = st.number_input("Insulin Level", 0, 900, 80)
bmi = st.number_input("BMI", 0.0, 70.0, 25.0)
diabetes_pedigree = st.number_input("Diabetes Pedigree Function", 0.0, 2.5, 0.5)
age = st.number_input("Age", 1, 120, 30)

# Prediction
if st.button("Predict"):
    try:
        input_data = np.array([[
            pregnancies, glucose, blood_pressure,
            skin_thickness, insulin, bmi,
            diabetes_pedigree, age
        ]])

        prediction = model.predict(input_data)

        if prediction[0] == 0:
            st.success("✅ The person is NOT diabetic")
        else:
            st.error("⚠️ The person IS diabetic")

    except Exception as e:
        st.error(f"Error: {e}")