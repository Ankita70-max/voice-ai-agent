# 🎙️ Voice-Controlled Local AI Agent

## 🚀 Overview
This project is a Voice-Controlled Local AI Agent that can:
- Accept audio input (microphone or file)
- Convert speech to text (STT)
- Detect user intent
- Execute local actions like file creation, code generation, and summarization
- Display the full pipeline in a clean UI

---

## 🧠 Features

### 🎤 Audio Input
- Microphone recording
- Upload audio files (.wav/.mp3)

### 📝 Speech-to-Text
- Uses Whisper model via HuggingFace Transformers

### 🎯 Intent Detection
Supports:
- Create file
- Write code
- Summarize text
- General chat

### ⚙️ Tool Execution
- File creation in `output/` folder
- Dynamic code generation
- Text summarization

### 💻 User Interface
Built using Streamlit, showing:
- Transcription
- Detected intent
- Action performed
- Final result

---

## 📂 Project Structure
voice_ai_agent/
│── app.py
│── requirements.txt
│── README.md
│── output/ (generated files)


---

##  Setup Instructions

### 1. Clone / Extract Project

### 2. Install Dependencies
```bash
pip install -r requirements.txt

3. Run Application
streamlit run app.py

4. Open in Browser
http://localhost:8501