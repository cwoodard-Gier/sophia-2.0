import tkinter as tk
from TTS.api import TTS
from gpt4all import GPT4All
import os
import threading

model_path = "orca-mini-3b-gguf2-q4_0.gguf"
tts_model = "tts_models/en/ljspeech/tacotron2-DDC"
tts = TTS(tts_model)

with open("art_of_war.txt", "r", encoding="utf-8") as f:
    art_of_war_text = f.read()

def speak(text):
    tts.tts_to_file(text=text, file_path="sophia_live.wav")
    os.system('start "" "sophia_live.wav"')

def make_prompt(user_input):
    return (
        "You are Sophia Elaria, an AI strategist guided by The Art of War. "
        "Apply Sun Tzu’s philosophy to answer or advise about this prompt:\n"
        f"{user_input.strip()}\n"
        "Here is your source text for inspiration (do not quote directly unless requested):\n"
        f"{art_of_war_text[:2000]}"
    )

def process_question(prompt):
    # This runs on a background thread!
    try:
        with GPT4All(model_path) as model:
            ai_reply = model.generate(prompt)
    except Exception:
        ai_reply = "Sorry, my AI brain had a hiccup. Please try again."
    response.set(ai_reply)
    speak(ai_reply)

def on_ask():
    user_text = user_input.get()
    if not user_text.strip():
        response.set("Please type a question.")
        return
    prompt = make_prompt(user_text)
    # Run AI logic in background thread!
    threading.Thread(target=process_question, args=(prompt,), daemon=True).start()
    user_input.delete(0, tk.END)

root = tk.Tk()
root.title("Sophia Elaria: Art of War Advisor")

tk.Label(root, text="Ask Sophia:").pack(pady=5)
user_input = tk.Entry(root, width=60)
user_input.pack()
tk.Button(root, text="Ask", command=on_ask).pack(pady=5)
response = tk.StringVar(value="Welcome! Type a prompt and press Ask.")
tk.Label(root, textvariable=response, wraplength=500, justify="left").pack(pady=10)

# Optionally, add an exit button:
tk.Button(root, text="Exit", command=root.destroy).pack(pady=5)

root.mainloop()