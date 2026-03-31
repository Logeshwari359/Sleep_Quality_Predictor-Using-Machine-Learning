#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import streamlit as st
import pandas as pd
import pickle
import os

# Safely get the path of the model relative to this script
model_path = os.path.join(os.path.dirname(__file__), "decision_tree_model.pkl")

# Load trained model
try:
    with open(model_path, "rb") as f:
        model = pickle.load(f)
except FileNotFoundError:
    st.error(f"Model file not found at {model_path}. Please place decision_tree_model.pkl in the same folder.")
    st.stop()

st.title("Sleep Quality Predictor")

# Input from user
stress = st.slider("Select Stress Level", 0.0, 10.0, 5.0)

# Predict button
if st.button("Predict Sleep Quality"):

    new_data = pd.DataFrame({
        'Gender':[1],
        'Age':[25],
        'Sleep Duration':[7],
        'Physical Activity Level':[30],
        'Stress Level':[stress],
        'BMI Category':[1],
        'Heart Rate':[70],
        'Daily Steps':[5000],
        'Sleep Disorder':[0],
        'Systolic Blood Pressure':[120],
        'Diastolic Blood Pressure':[80]
    })

    prediction = model.predict(new_data)

    if prediction[0] >= 7:
        result = "High Sleep Quality"
    else:
        result = "Low Sleep Quality"

    st.success("Sleep Quality: " + result)

