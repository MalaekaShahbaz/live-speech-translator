# AI live-speech-translator
AI-based web system for live speech translation and subtitles, designed to support international students in real-time communication.

# Overview:
This project focuses on the development and evaluation of an AI-based live speech translation and subtitle system designed to support international students during lectures, online meetings, interviews, and virtual learning sessions.

International students may experience communication challenges when spoken language is not their first language. Although platforms such as Microsoft Teams and Zoom provide captioning and translation features, access can be limited, translation quality may vary, and users may still struggle to follow conversations in real time.

This project aims to create a web-based system that converts spoken audio into text, translates it into a selected target language, and displays the translated output as subtitles through a user-friendly interface.

The system is intended for educational and accessibility support purposes only and is not designed for legal, medical, or safety-critical translation tasks.

# Research Aim:
To develop and evaluate an AI-powered speech translation and subtitle system that supports international students by improving real-time communication, accessibility, and language understanding.

# Objectives:
Develop a speech-to-text system using AI-based speech recognition
Translate recognised speech into a selected target language
Generate and display translated subtitles through a web-based interface
Support audio recording and/or audio file upload functionality
Evaluate transcription accuracy, translation quality, response time, and usability
Compare system performance across different speech conditions, accents, and languages
Explore ethical considerations relating to audio processing, privacy, and AI-based translation

# Technologies Used:
Python
Streamlit
Whisper / Faster-Whisper
Translation APIs or open-source translation models
Pandas
NumPy
Matplotlib
GitHub
Visual Studio Code
Pytest

# Project Structure:
ai-live-speech-translator/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_literature_review_notes.ipynb
│   ├── 02_audio_testing.ipynb
│   ├── 03_speech_recognition_testing.ipynb
│   └── 04_translation_evaluation.ipynb
│
├── src/
│   ├── audio_capture.py
│   ├── speech_recognition.py
│   ├── translation.py
│   ├── subtitle_generation.py
│   ├── evaluation.py
│   └── utils.py
│
├── dashboard/
│   └── app.py
│
├── outputs/
│   ├── transcripts/
│   ├── translations/
│   ├── figures/
│   └── evaluation_results/
│
├── tests/
│
├── requirements.txt
├── README.md
└── .gitignore

# System Features:
The proposed system will include:
Microphone-based speech input
Audio file upload functionality
Speech-to-text conversion
Translation into a selected target language
Live subtitle display
User-friendly web interface
Support for multiple target languages
Basic transcript and translation output
Performance evaluation using accuracy and response-time metrics

# Methodology:
The project will follow an Agile and iterative development methodology. This approach is suitable because the system will need to be built, tested, improved, and evaluated in stages.

The main development stages include:
1. # Literature Review:
Research will be carried out on automatic speech recognition, neural machine translation, real-time subtitle generation, accessibility technologies, and AI-based communication support systems.

2. # System Design:
The system architecture will be designed using a modular structure. The main modules will include audio capture, speech recognition, translation, subtitle generation, and the user interface.

3. # System Development:
The system will be developed using Python and Streamlit. Whisper or Faster-Whisper will be used for speech recognition, while translation will be handled using translation APIs or open-source translation models.

4. # Testing:
Functional testing, integration testing, performance testing, and user acceptance testing will be carried out to check whether the system works correctly.

5. # Evaluation:
The system will be evaluated using Word Error Rate, translation accuracy, response time, and user satisfaction feedback.

# Evaluation Metrics:
The system will be evaluated using:
Word Error Rate
Translation accuracy
Response time
User satisfaction scores
Usability feedback
Performance across different accents and speech conditions

# Stakeholders:
The main stakeholders for this project include:
International students
University lecturers
Online learners
Multilingual professionals
Accessibility users
Researchers in Artificial Intelligence and Human-Computer Interaction

# Expected Outcomes:
The expected outcomes of this project include:
A working AI-based speech translation and subtitle system
A speech recognition module for converting audio into text
A translation module for converting recognised text into another language
A subtitle generation interface for displaying translated subtitles
An evaluation report discussing transcription accuracy, translation quality, latency, and usability
Recommendations for future development and improvement

# Ethical Considerations: 
This project involves the processing of audio data, so privacy and responsible data use are important considerations. Any speech recordings used during testing will be handled for research purposes only and anonymised where necessary.

The system is intended to support communication and accessibility. It should not be used as a replacement for professional translation in legal, medical, or safety-critical situations.

The project will also consider limitations such as translation errors, speech recognition mistakes, accent bias, language bias, and real-time processing delays.

# Current Status:
Project currently in development.

Planned stages include:
Literature review
System design
Speech recognition implementation
Translation module development
Subtitle interface development
Testing and evaluation
Dissertation write-up

# Future Improvements:
Potential future improvements include:
Integration with online meeting platforms such as Zoom or Microsoft Teams
Automatic language detection
Text-to-speech playback of translated content
Support for longer lecture and meeting recordings
Floating subtitle window
Improved user interface design
Additional languages
Cloud deployment
Enhanced evaluation with larger participant groups
Limitations

# Project Scope:
This project will focus on developing a web-based AI speech translation and subtitle system for international students. The main scope includes speech-to-text conversion, translation into selected target languages, subtitle generation, audio recording or upload functionality, and evaluation of transcription accuracy, translation quality, response time, and usability.

The system will be developed as an academic prototype using Python, Streamlit, and AI-based speech recognition models such as Whisper or Faster-Whisper. The project may also include optional features such as transcript export, automatic language detection, text-to-speech playback, and improved subtitle customisation if time allows.

Advanced features such as direct Zoom or Microsoft Teams integration, enterprise-scale cloud deployment, voice cloning, and support for every language worldwide will be considered future improvements rather than core project requirements.

# Author
Malaeka Shahbaz
MENG Computer Science final year at Leeds Beckett 

# Dissertation Title
Development and Evaluation of an AI-Based Live Speech Translation and Subtitle System for International Students
