# 🎤 Day 3 — Voice AI Assistant

A simple **Voice AI Assistant** built with Python and Streamlit that converts speech into text, sends the text to an LLM, and converts the AI response back into speech.

This project was built as part of a **7-Day AI Challenge** to understand the fundamentals of voice-based AI applications.

## 🚀 How It Works

```text
🎙️ User Voice
      ↓
Speech-to-Text
      ↓
📝 Text
      ↓
LLM (Groq)
      ↓
💬 AI Response
      ↓
Text-to-Speech (gTTS)
      ↓
🔊 Audio Response
```

## ✨ Features

- 🎙️ Voice input through microphone
- 📝 Speech-to-Text conversion
- 🧠 AI-powered responses using Groq LLM
- 🔊 Text-to-Speech using gTTS
- 🎛️ Customizable response settings
- ⏱️ Response length selection
- 👨‍🏫 Response tone selection
- 📚 Difficulty level selection
- 🌐 Simple Streamlit web interface

## 🛠️ Technologies Used

- **Python**
- **Streamlit** — Web interface
- **Groq API** — LLM inference
- **SpeechRecognition** — Speech-to-Text
- **PyAudio** — Microphone input
- **gTTS** — Text-to-Speech
- **python-dotenv** — Environment variable management

## 📁 Project Structure

```text
Day3-Voice-AI-Assistant/
│
├── .venv/
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd Day3-Voice-AI-Assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

**Windows PowerShell:**

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

If PyAudio causes an installation issue on Windows:

```bash
pip install pipwin
pipwin install pyaudio
```

## 🔑 API Key Setup

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace `your_groq_api_key` with your actual Groq API key.

**Never upload `.env` to GitHub.**

Your `.gitignore` should contain:

```text
.venv/
.env
__pycache__/
*.pyc
```

## ▶️ Run the Application

Start Streamlit:

```bash
streamlit run app.py
```

The application will open in your browser.

Click:

```text
🎙️ Start Speaking
```

Then ask something like:

> "Give me a 30 second explanation of APIs."

The application will:

1. Listen to your voice.
2. Convert speech into text.
3. Send the question to the Groq LLM.
4. Generate an AI response.
5. Convert the response into speech.
6. Play the generated audio.

## 🎛️ Response Controls

The application allows you to customize:

### Response Length

```text
30 seconds
60 seconds
2 minutes
```

### Tone

```text
Teacher
Friendly
Professional
Interviewer
```

### Difficulty

```text
Beginner
Intermediate
Advanced
```

These settings are included in the prompt sent to the LLM.

## 🧠 Concepts Learned

### 1. Speech-to-Text (STT)

Converts:

```text
🎙️ Speech
   ↓
📝 Text
```

Example:

```text
"Explain neural networks"
```

becomes:

```text
Explain neural networks
```

### 2. Large Language Model

The text is sent to the LLM:

```text
User Question
     ↓
    LLM
     ↓
AI Response
```

### 3. Text-to-Speech (TTS)

The generated response is converted into speech:

```text
💬 AI Response
      ↓
     gTTS
      ↓
🔊 Audio
```

## 🔄 Complete Pipeline

```text
                VOICE AI PIPELINE

🎙️ User
   │
   ↓
Speech Recognition
   │
   ↓
📝 Transcribed Text
   │
   ↓
Groq LLM
   │
   ↓
💬 Generated Response
   │
   ↓
gTTS
   │
   ↓
🔊 Audio
```

## 🎯 Example

### User

> "What is machine learning?"

### AI

> "Machine learning is a branch of artificial intelligence where computers learn patterns from data and use those patterns to make predictions or decisions without being explicitly programmed for every task."

The response is then converted into audio and played in the application.

## 🚀 Future Improvements

Possible upgrades for the next version:

- 🔊 Realtime voice conversation
- ⚡ Streaming speech responses
- 🧠 Conversation memory
- 🎤 Better speech recognition using Whisper
- 🗣️ More natural TTS voices
- 🎯 Mock interview mode
- 📊 Interview performance scoring
- 🤖 AI Agent integration
- 🔌 MCP tool integration
- 🔄 n8n workflow integration

## 📚 Learning Outcomes

- How Speech-to-Text works
- How to integrate an LLM API
- How Text-to-Speech works
- Prompt engineering
- API integration
- Environment variable management
- Streamlit application development
- Building multimodal AI pipelines

## 👩‍💻 7-Day AI Challenge

**Day 3 — Voice AI Assistant**

The goal of this challenge is to build one working AI product every day while learning modern AI technologies through hands-on projects.

### Day 3 Focus

```text
STT → LLM → TTS
```

---