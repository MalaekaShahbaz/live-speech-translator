import streamlit as st


# Loads the dashboard styling from the CSS file
def load_css():
    with open("style.css") as css_file:
        st.markdown(
            f"<style>{css_file.read()}</style>",
            unsafe_allow_html=True
        )


load_css()


# Main title and short description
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


# Language selection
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


# Microphone recording
st.subheader("Microphone")

audio_recording = st.audio_input(
    "Record a short message",
    sample_rate=16000
)

if audio_recording is not None:
    st.success("Audio recorded successfully")

    # Plays the recording back so it can be checked
    st.audio(audio_recording)

    st.write("Recording is ready for speech recognition.")
else:
    st.info("Press the microphone button when you are ready to speak.")


# Transcript output
st.subheader("Original Speech")

st.text_area(
    "Original transcript",
    value="Speech will appear here...",
    height=120,
    disabled=True,
    label_visibility="collapsed"
)


# Translation output
st.subheader("Translated Subtitle")

st.markdown(
    '<div class="subtitle-box">'
    'Translation will appear here...'
    '</div>',
    unsafe_allow_html=True
)