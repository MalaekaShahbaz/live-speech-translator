import streamlit as st


# Load the CSS file used for the dashboard design
def load_css():
    with open("style.css") as css_file:
        st.markdown(
            f"<style>{css_file.read()}</style>",
            unsafe_allow_html=True
        )


load_css()


# Main heading and short description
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


# Language selection section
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


# Microphone section
st.subheader("Microphone")

audio_recording = st.audio_input(
    "Press the microphone button and record a short message"
)

if audio_recording is not None:
    st.success("Recording received successfully.")

    # Lets the user listen to the recording before it is processed
    st.audio(audio_recording)

    st.info(
        "The next development stage will convert this recording into text."
    )
else:
    st.info("Status: Ready to record")


# Transcript area
st.subheader("Original Speech")

st.text_area(
    "Original transcript",
    value="Speech will appear here...",
    height=120,
    disabled=True,
    label_visibility="collapsed"
)


# Translated subtitle area
st.subheader("Translated Subtitle")

st.markdown(
    '<div class="subtitle-box">'
    'Translation will appear here...'
    '</div>',
    unsafe_allow_html=false
)

