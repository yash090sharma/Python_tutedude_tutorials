import streamlit as st
st.title("Welcome to Streamlit!")
name = st.text_input("Enter name:")
if st.button("Greet Me", type='primary'):
    if name:
        st.write(f"Hello! {name}")
    else:
        st.write("Enter a name.")