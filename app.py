import os
import streamlit as st
from transformers import pipeline
import sounddevice as sd
import scipy.io.wavfile as wav

st.title("Voice AI Agent")

stt = pipeline("automatic-speech-recognition", model="openai/whisper-small")
summarizer = pipeline("text-generation", model="gpt2")
output_dir = "output"
os.makedirs(output_dir, exist_ok=True)

def record_audio(duration=5, fs=16000):
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()
    file_path = "temp.wav"
    wav.write(file_path, fs, recording)
    return file_path

def detect_intent(text):
    text = text.lower()
    if "create" in text and "file" in text:
        return "create_file"
    elif "code" in text:
        return "write_code"
    elif "summarize" in text:
        return "summarize"
    else:
        return "chat"

def execute_intent(intent, text):
    if intent == "create_file":
        path = os.path.join(output_dir, "file.txt")
        with open(path, "w") as f:
            f.write("File created successfully.")
        return f"✅ File created at: {path}"

    elif intent == "write_code":
        path = os.path.join(output_dir, "code.py")
        code = generate_code(text)   # <-- dynamic code generation
        with open(path, "w") as f:
            f.write(code)
        return f"✅ Code written to: {path}"

    elif intent == "summarize":
        try:
            result = summarizer("Summarize this text in short: " + text, max_length=80)
            return result[0]['generated_text']
        except:
            return "⚠️ Summarization failed. Try shorter text."

    else:
        return "🤖 Chat: Hello! I can create files, write code, and summarize text."
    

def generate_code(text):
    text = text.lower()
    
    if "retry" in text:
        return """def retry():
    for i in range(3):
        print("Retrying...")"""
    
    elif "hello" in text:
        return """print("Hello World")"""
        code = generate_code(text)
        open(path, "w").write(code)
    
    elif "sum" in text:
        return """def sum_numbers(a, b):
    return a + b"""
    
    else:
        return """# Generated code
print("Task not recognized")"""
if st.button("Record"):
    audio = record_audio()
    text = stt(audio)["text"]
    st.write(text)

text = st.text_area("Input")

if st.button("Run"):
    intent = detect_intent(text)
    st.write(intent)
    result = execute_intent(intent, text)
    st.write(result)

