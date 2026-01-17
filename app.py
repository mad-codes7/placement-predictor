import streamlit as st
import pickle
import numpy as np

model, scaler = pickle.load(open("model.pkl", "rb"))

st.title("Placement Predictor")

iq = st.number_input("Enter IQ of the student", 0.0, 200.0, 100.0)
cgpa = st.number_input("Enter CGPA of the student", 0.0, 10.0, 5.0)

if st.button("Predict"):
    X = np.array([[cgpa, iq]])   
    X_scaled = scaler.transform(X)
    prediction = model.predict(X_scaled)

    if prediction[0] == 1:
        st.success("Placement Ho Jaayega 🎉")
    else:
        st.error("Placement Nahi Ho Paayega ❌")
