
import streamlit as st
import joblib
import numpy as np

model = joblib.load("rice_model.pkl")

st.set_page_config(page_title="Rice Classification App")

st.title("🌾 Rice Classification App")
st.write("Predict Rice Type: Cammeo or Osmancik")

area = st.number_input("Area")
perimeter = st.number_input("Perimeter")
major_axis = st.number_input
minor_axis = st.number_input("Minor Axis Length")
eccentricity = st.number_input("Eccentricity")
convex_area = st.number_input("Convex Area")
extent = st.number_input("Extent")

if st.button("Predict"):
    data = np.array([[area, perimeter, major_axis, minor_axis,
                      eccentricity, convex_area, extent]])
    prediction = model.predict(data)[0]

    if prediction == "Cammeo":
        st.success("🌾 Rice Type: Cammeo")
    else:
        st.success("🌾 Rice Type: Osmancik")
