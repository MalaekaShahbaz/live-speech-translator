import streamlit as st

st.title("🎙 AI Live Speech Translator")

st.write("A web-based system for translating live speech into subtitles.")

st.subheader("Choose Languages")

source_language = st.selectbox(
    "Source Language:",
    [
        "Automatic Detection",
        "English",
        "Urdu",
        "Arabic",
        "Spanish",
        "French"
    ]
)

target_language = st.selectbox(
    "Translate To:",
    [
        "Urdu",
        "Arabic",
        "Spanish",
        "Italian",
        "French",
        "German",
        "Chinese",
        "Japanese",
        "Korean",
        "Hindi",
        "Punjabi",
        "Turkish",
        "Russian",
        "Portuguese",
        "Dutch",
        "Persian",
        "Bengali",
        "Indonesian",
        "Malay"
    ]
)

st.subheader("Microphone")

col1, col2, col3 = st.columns(3)

with col1:
    st.button("Start")

with col2:
    st.button("Stop")

with col3:
    st.button("Clear")

st.subheader("Status")

st.info("Ready to listen")

st.subheader("Original Speech")

st.text_area("", "Speech will appear here...", height=120, disabled=True)

st.subheader("Translated Subtitle")

st.text_area("", "Translation will appear here...", height=120, disabled=True)