import streamlit as st


def load_css():
    with open("style.css") as css_file:
        st.markdown(
            f"<style>{css_file.read()}</style>",
            unsafe_allow_html=True
        )


load_css()

st.markdown(
    '<div class="main-title">🎙 AI Live Speech Translator</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="main-description">'
    'Translate live speech into subtitles in your chosen language.'
    '</div>',
    unsafe_allow_html=True
)

st.markdown('<div class="section-card">', unsafe_allow_html=True)

st.subheader("Choose Languages")

source_language = st.selectbox(
    "Spoken language",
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
    "Translate to",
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

st.markdown("</div>", unsafe_allow_html=True)

st.markdown('<div class="section-card">', unsafe_allow_html=True)

st.subheader("Microphone")

button1, button2, button3 = st.columns(3)

with button1:
    start_button = st.button(
        "🎤 Start",
        use_container_width=True
    )

with button2:
    stop_button = st.button(
        "⏹ Stop",
        use_container_width=True
    )

with button3:
    clear_button = st.button(
        "Clear",
        use_container_width=True
    )

st.markdown(
    '<div class="status-ready">Status: Ready to listen</div>',
    unsafe_allow_html=True
)

st.markdown("</div>", unsafe_allow_html=True)

st.subheader("Original Speech")

st.text_area(
    "Original transcript",
    "Speech will appear here...",
    height=120,
    disabled=True,
    label_visibility="collapsed"
)

st.subheader("Translated Subtitle")

st.markdown(
    '<div class="subtitle-box">'
    'Translation will appear here...'
    '</div>',
    unsafe_allow_html=True
)