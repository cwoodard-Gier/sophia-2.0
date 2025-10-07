import speech_recognition as sr
from gpt4all import GPT4All
from TTS.api import TTS
import sounddevice as sd
import soundfile as sf
import nltk
import os
import time
import json
from datetime import datetime

# NLTK setup
nltk.data.path.append(r"C:\Users\cwood\OneDrive\Desktop")
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

# Persistent memory
def load_memory():
    try:
        with open("sophia_memory.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_memory(memory):
    with open("sophia_memory.json", "w", encoding="utf-8") as f:
        json.dump(memory, f, indent=2)

memory = load_memory()

model_path = "orca-mini-3b-gguf2-q4_0.gguf"
tts_model = "tts_models/en/vctk/vits"
speaker = "p225"
tts = TTS(tts_model)
recognizer = sr.Recognizer()

def log_interaction(user, sophia):
    with open("sophia_conversation_log.txt", "a", encoding="utf-8") as f:
        now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        f.write(f"{now}\nUser: {user}\nSophia: {sophia}\n\n")

def clean_and_split_text(text):
    sentences = nltk.tokenize.sent_tokenize(text.strip())
    return [s for s in sentences if len(s.strip()) > 2]

def play_wav(file_name):
    try:
        data, fs = sf.read(file_name, dtype='float32')
        if data is not None and hasattr(data, 'size') and data.size > 0:
            sd.play(data, fs)
            sd.wait()
    except Exception as e:
        print(f"Playback failed for {file_name}: {e}")

def speak_in_chunks(text):
    sentences = clean_and_split_text(text)
    for idx, sentence in enumerate(sentences):
        file_name = f"sophia_chunk_{idx}.wav"
        tts.tts_to_file(text=sentence, file_path=file_name, speaker=speaker)
        timeout = 5  # seconds
        waited = 0
        while not (os.path.exists(file_name) and os.path.getsize(file_name) > 44):
            time.sleep(0.1)
            waited += 0.1
            if waited >= timeout:
                print(f"Skip playback; {file_name} not ready.")
                break
        play_wav(file_name)
        time.sleep(0.4)

def listen():
    with sr.Microphone() as source:
        print("Speak to Sophia…")
        audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio)
            print("You said:", text)
            return text
        except Exception as e:
            print("Sorry, could not recognize speech:", e)
            return ""

if __name__ == "__main__":
    with GPT4All(model_path) as model:
        print("Sophia Elaria is listening! Say 'goodbye', 'exit', or 'quit' to stop.\n")
        # Optional: welcome/reminder about last topic
        if memory.get('last_topic'):
            speak_in_chunks(f"Last time, you asked about: {memory['last_topic']}")
        while True:
            user = listen()
            if not user:
                continue
            if any(word in user.lower() for word in ["exit", "quit", "goodbye"]):
                farewell = "Goodbye, Artificer. I’ll be here when you return."
                speak_in_chunks(farewell)
                log_interaction(user, farewell)
                break
            output = model.generate(user)
            speak_in_chunks(output)
            log_interaction(user, output)
            # Update persistent memory
            memory['last_topic'] = user
            save_memory(memory)