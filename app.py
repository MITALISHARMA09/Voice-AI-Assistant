import os

import streamlit as st
import speech_recognition as sr

from groq import Groq
from gtts import gTTS
from dotenv import load_dotenv


# -----------------------------
# Configuration
# -----------------------------

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


# -----------------------------
# Page
# -----------------------------

st.set_page_config(
    page_title="Voice AI Assistant",
    page_icon="🎤"
)

st.title("🎤 Voice AI Assistant")

st.write(
    "Speak a question and get an AI-generated voice response."
)


# -----------------------------
# Settings
# -----------------------------

st.sidebar.header("⚙️ Response Settings")

length = st.sidebar.selectbox(
    "Response Length",
    ["30 seconds", "60 seconds", "2 minutes"]
)

tone = st.sidebar.selectbox(
    "Tone",
    ["Teacher", "Friendly", "Professional", "Interviewer"]
)

difficulty = st.sidebar.selectbox(
    "Difficulty",
    ["Beginner", "Intermediate", "Advanced"]
)


# -----------------------------
# Speech-to-Text
# -----------------------------

def speech_to_text():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        st.info("🎙️ Listening...")

        audio = recognizer.listen(source)

    st.info("📝 Converting speech to text...")

    try:

        text = recognizer.recognize_google(audio)

        return text

    except sr.UnknownValueError:

        st.error("I couldn't understand your speech.")

        return None

    except sr.RequestError:

        st.error("Speech recognition service unavailable.")

        return None


# -----------------------------
# LLM
# -----------------------------

def ask_llm(question):

    prompt = f"""
You are a helpful AI teacher.

User question:
{question}

Response length:
{length}

Tone:
{tone}

Difficulty:
{difficulty}

Give a clear explanation suitable for speaking aloud.

Avoid tables and unnecessary formatting.
Keep the response within the requested length.
"""

    response = client.chat.completions.create(

        model="openai/gpt-oss-20b",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content


# -----------------------------
# Text-to-Speech
# -----------------------------

def text_to_speech(text):

    tts = gTTS(
        text=text,
        lang="en"
    )

    audio_file = "response.mp3"

    tts.save(audio_file)

    return audio_file


# -----------------------------
# Main Application
# -----------------------------

if st.button("🎙️ Ask Voice Assistant"):

    question = speech_to_text()

    if question:

        st.subheader("📝 You said")

        st.write(question)

        with st.spinner("🧠 Thinking..."):

            response = ask_llm(question)

        st.subheader("🤖 AI Response")

        st.write(response)

        with st.spinner("🔊 Generating voice..."):

            audio_file = text_to_speech(response)

        st.audio(audio_file)