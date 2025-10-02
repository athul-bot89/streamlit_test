import streamlit as st

st.title("Streamlit Demo App")
st.write("This is a simple demo of a Streamlit app running in a dev container.")

if st.button("Say Hello"):
    st.success("Hello from Streamlit!")

    