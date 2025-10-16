import streamlit as st
st.title("✅ Streamlit Test App")
st.write("Hello, this is a simple Streamlit app for testing!")

# Add an input and display it
name = st.text_input("Enter your name:")
if name:
    st.success(f"Hello, {name}! Streamlit is working fine.")

# Add a button
if st.button("Click me"):
    st.balloons()
    st.write("🎉 Button clicked!")