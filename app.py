import streamlit as st
from main import parse_file
import json

st.title("Resume Parser - Compiler Design Project")
uploaded = st.file_uploader("Upload Resume (PDF/DOCX/TXT)", type=["pdf","docx","txt"])
if uploaded:
    path = "temp_resume." + uploaded.name.split('.')[-1]
    with open(path, "wb") as f:
        f.write(uploaded.read())
    result = parse_file(path)
    st.json(result)
