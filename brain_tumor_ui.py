import streamlit as st
import joblib
import os
import numpy as np
from PIL import Image 

model = joblib.load(r"brain_tumor.joblib")

st.title("Brain Tumor Classification")
st.markdown("Hello")

uploader = st.file_uploader("Upload MRI Report",type= ["jpeg", "jpg","png"])

if uploader:
    st.image(uploader)

if st.button("Check Report"):
    img = Image.open(uploader)
    # print(img)
    img = img.convert("L")
    img = img.resize((128,128))
    img = np.array(img)
    img = img.flatten() / 255.0
    img = img.reshape(1,-1)
    print(img.ndim)
    prediction = model.predict(img)
    print(prediction[0])
    if prediction[0] == 0:
        st.write("Prediction == No Tumor")
    else:
        st.write("Prediction == Positive Tumor")