import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/keys/"

st.title("AI-Powered KMS Dashboard 🚀")

# List all keys
if st.button("Show Keys"):
    response = requests.get(API_URL)
    keys = response.json()
    st.write(keys)

# Create new key
st.subheader("Add New Key")
name = st.text_input("Key Name")
value = st.text_input("Key Value")

if st.button("Create Key"):
    payload = {"name": name, "value": value}
    response = requests.post(f"{API_URL}create?name={name}&value={value}")
    st.write(response.json())
