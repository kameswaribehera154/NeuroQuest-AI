import streamlit as st
import random

st.markdown("""
<style>
...
</style>
""", unsafe_allow_html=True)st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #10002b, #240046, #3c096c);
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

.stButton > button {
    background: linear-gradient(90deg, #7209b7, #4361ee);
    color: white;
    border-radius: 12px;
    border: none;
    padding: 10px 25px;
}

.stButton > button:hover {
    background: #4cc9f0;
    color: #10002b;
}
</style>
""", unsafe_allow_html=True)
