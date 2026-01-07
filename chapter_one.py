import streamlit as st

st.title("Welcome to Streamlit App")
st.subheader("Your gateway to interactive AI experiences")
st.text("Explore various AI models and engage in dynamic conversations.")
st.write("This app allows you to interact with AI models in a seamless and user-friendly way.")

model_name=st.selectbox("Choose an AI Model", ["Model A", "Model B", "Model C"])
input_text=st.text_area("Chat with the AI", "Type your message here...")
st.button("Send Message")

st.write(f"You selected: {model_name}")

st.success("This is a placeholder for AI interaction functionality.")