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















# import os
# import streamlit as st
# from transformers import pipeline
# import sounddevice as sd
# import scipy.io.wavfile as wav

# # ---------- CONFIG ----------
# st.set_page_config(page_title="Voice AI Agent", layout="wide")

# # ---------- LOAD MODELS ----------
# @st.cache_resource
# def load_models():
#     stt = pipeline("automatic-speech-recognition", model="openai/whisper-small")
#     generator = pipeline("text-generation", model="gpt2")  # safe fallback
#     return stt, generator

# stt, generator = load_models()

# # ---------- OUTPUT DIR ----------
# output_dir = "output"
# os.makedirs(output_dir, exist_ok=True)

# # ---------- AUDIO RECORD ----------
# def record_audio(duration=5, fs=16000):
#     recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
#     sd.wait()
#     file_path = "temp.wav"
#     wav.write(file_path, fs, recording)
#     return file_path

# # ---------- INTENT DETECTION ----------
# def detect_intent(text):
#     text = text.lower()
#     if "create" in text and "file" in text:
#         return "create_file"
#     elif "code" in text:
#         return "write_code"
#     elif "summarize" in text:
#         return "summarize"
#     else:
#         return "chat"

# # ---------- CODE GENERATION ----------
# def generate_code(text):
#     text = text.lower()

#     if "retry" in text:
#         return """def retry():
#     for i in range(3):
#         print("Retrying...")"""

#     elif "hello" in text:
#         return """print("Hello World")"""

#     elif "sum" in text or "add" in text:
#         return """def add(a, b):
#     return a + b"""

#     else:
#         return """# Generated code
# print("Task not recognized")"""

# # ---------- EXECUTION ----------
# def execute_intent(intent, text):
#     if intent == "create_file":
#         path = os.path.join(output_dir, "file.txt")
#         with open(path, "w") as f:
#             f.write("File created successfully.")
#         return f"File created at: {path}"

#     elif intent == "write_code":
#         path = os.path.join(output_dir, "code.py")
#         code = generate_code(text)
#         with open(path, "w") as f:
#             f.write(code)
#         return f"Code written to: {path}"

#     elif intent == "summarize":
#         result = generator("Summarize this text: " + text, max_length=80)
#         return result[0]['generated_text']

#     else:
#         result = generator(text, max_length=50)
#         return result[0]['generated_text']

# # ---------- UI ----------
# st.title("🎙️ Voice-Controlled AI Agent")
# st.markdown("Speech → Intent → Action")

# # Sidebar
# st.sidebar.title("⚙️ Input Options")
# mode = st.sidebar.radio("Choose Input Mode", ["Text", "Upload Audio", "Record Audio"])

# user_text = ""

# # ---------- INPUT ----------
# st.header("📥 Input")

# if mode == "Text":
#     user_text = st.text_area("Enter your command")

# elif mode == "Upload Audio":
#     audio_file = st.file_uploader("Upload Audio", type=["wav", "mp3"])
#     if audio_file:
#         with open("temp.wav", "wb") as f:
#             f.write(audio_file.read())
#         user_text = stt("temp.wav")["text"]
#         st.success("Audio processed!")

# elif mode == "Record Audio":
#     if st.button("🎤 Record (5 sec)"):
#         audio_path = record_audio()
#         user_text = stt(audio_path)["text"]
#         st.success("Recording complete!")

# # ---------- RUN ----------
# if st.button("🚀 Run Agent"):
#     if not user_text:
#         st.warning("Please provide input")
#     else:
#         st.divider()

#         # Step 1
#         st.subheader("📝 Transcription")
#         st.info(user_text)

#         # Step 2
#         intent = detect_intent(user_text)
#         st.subheader("🎯 Intent")
#         st.success(intent)

#         # Step 3
#         result = execute_intent(intent, user_text)
#         st.subheader("⚙️ Result")
#         st.code(result)

#         st.divider()
#         st.success("✅ Done!")