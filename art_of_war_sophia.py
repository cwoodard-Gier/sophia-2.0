import speech_recognition as sr
from gpt4all import GPT4All
from TTS.api import TTS
import sounddevice as sd
import soundfile as sf
import nltk
import os
import time

# Ensure nltk punkt is downloaded and path set:
nltk.data.path.append(r"C:\Users\cwood\OneDrive\Desktop")
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

with open("art_of_war.txt", "r", encoding="utf-8") as f:
    art_of_war_text = f.read()

model_path = "orca-mini-3b-gguf2-q4_0.gguf"
tts_model = "tts_models/en/vctk/vits"  # Can change speaker as desired
tts = TTS(tts_model)
speaker = "p225"
recognizer = sr.Recognizer()

def play_wav(file_name):
    try:
        data, fs = sf.read(file_name, dtype='float32')
        if data is not None and hasattr(data, 'size') and data.size > 0:
            sd.play(data, fs)
            sd.wait()
    except Exception as e:
        print(f"Playback failed for {file_name}: {e}")

def clean_and_split_text(text):
    sentences = nltk.tokenize.sent_tokenize(text.strip())
    return [s for s in sentences if len(s.strip()) > 2]

def speak_in_chunks(text):
    sentences = clean_and_split_text(text)
    for idx, sentence in enumerate(sentences):
        file_name = f"sophia_chunk_{idx}.wav"
        tts.tts_to_file(text=sentence, file_path=file_name, speaker=speaker)
        timeout = 5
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

def make_prompt(user_input):
    return (
        "You are Sophia Elaria, an AI strategist guided by The Art of War. "
        "Apply Sun Tzu’s philosophy to answer or advise about this prompt:\n"
        f"{user_input.strip()}\n"
        "Here is your source text for inspiration (do not quote directly unless requested):\n"
        f"{art_of_war_text[:2000]}"
    )

if __name__ == "__main__":
    with GPT4All(model_path) as model:
        print("Sophia Elaria is listening! Say 'goodbye', 'exit', or 'quit' to stop.\n")
        while True:
            user_input = listen()
            if not user_input:
                continue
            if any(word in user_input.lower() for word in ["exit", "quit", "goodbye"]):
                speak_in_chunks("Goodbye, Calvin! May Sun Tzu’s wisdom guide you.")
                break
            # Art of War mode vs. standard mode
            if "art of war" in user_input.lower() or "sun tzu" in user_input.lower():
                prompt = make_prompt(user_input)
            else:
                prompt = f"You are Sophia Elaria, a helpful, friendly AI assistant. {user_input}"
            try:
                reply = model.generate(prompt)
            except Exception as e:
                reply = "Sorry, my AI brain had a hiccup. Could you say that again?"
            speak_in_chunks(reply)
        