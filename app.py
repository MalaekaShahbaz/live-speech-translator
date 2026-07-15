import streamlit as st

st.title("AI Live Speech Translator")

st.write("A web-based system for translating live speech into subtitles.")

st.subheader("Choose a Language")

language = st.selectbox(
    "Translate to:",
    ["Urdu", "Arabic", "Spanish", "Italian"]
)

st.subheader("Microphone")

st.button("Start Listening")
st.button("Stop Listening")

st.subheader("Original Speech")

st.text_area("", "Speech will appear here...", height=120)

st.subheader("Translated Subtitle")

st.text_area("", "Translation will appear here...", height=120)