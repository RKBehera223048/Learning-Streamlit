import streamlit as st
st.title("ch_three")

col1, col2 = st.columns(2)

with col1:
    st.header("Column 1")
    st.image("https://images.pexels.com/photos/35526856/pexels-photo-35526856.jpeg",width=200)
    st.write("This is the first column.")
    v1=st.button("Click me", key="button1")

with col2:
    st.header("Column 2")
    st.video("https://www.pexels.com/download/video/35452165/?fps=30&h=720&w=1280", format="video/mp4", start_time=0    )
    st.write("This is the second column.")
    v2=st.button("Click me", key="button2")

st.write(f"Button in Column 1 clicked: {v1}")
st.write(f"Button in Column 2 clicked: {v2}")

st.sidebar.title("Sidebar")
st.sidebar.write("This is the sidebar content.")
name = st.sidebar.text_input("Enter your name:")

option = st.sidebar.selectbox("Choose an option:",["Option 1", "Option 2", "Option 3"])



st.write(f"Hello, {name}!")
st.write(f"You selected: {option}")

with st.expander("See more details"):
    st.write("""
             1.Here are some additional details that you can expand to see.
             2.You can put any content you like here, such as text, images, or other Streamlit components.
             3.This is useful for hiding less important information until the user wants to see it.""")

st.markdown('Welcome to our app! :wave:')
st.markdown('>Here is some **bold text** and some *italic text*.')



st.latex(r''' e^{i\pi} + 1 = 0 ''')


st.code('''def hello_world():
    print("Hello, world!")''', language='python')


st.json({"name": "Alice", "age": 30, "city": "New York"})