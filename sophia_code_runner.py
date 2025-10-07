from jupyter_client.manager import start_new_kernel
from TTS.api import TTS
import nltk
import sounddevice as sd
import soundfile as sf
import os
import time

# Ensure nltk splitter is ready
nltk.data.path.append(r"C:\Users\cwood\OneDrive\Desktop")
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

tts = TTS("tts_models/en/vctk/vits")
speaker = "p225"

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

def run_python_code_snippet(snippet):
    """
    Evaluates Python code in an isolated Jupyter kernel for safety.
    Returns the (stdout, result/error) as a single string.
    """
    kernel_manager, kernel_client = start_new_kernel()
    try:
        kernel_client.execute(snippet)
        result = ""
        stdout = ""
        while True:
            msg = kernel_client.get_iopub_msg(timeout=1)
            if msg['header']['msg_type'] == "stream":
                stdout += msg['content']['text']
            elif msg['header']['msg_type'] == "execute_result":
                result += str(msg['content']['data'].get('text/plain', ''))
            elif msg['header']['msg_type'] == "error":
                result += '\n'.join(msg['content']['traceback'])
            elif msg['header']['msg_type'] == "status":
                if msg['content']['execution_state'] == "idle":
                    break
        combined = (stdout.strip() + ("\n" + result.strip() if result.strip() else "")).strip()
        return combined if combined else "No output returned."
    except Exception as e:
        return f"Kernel error: {e}"
    finally:
        kernel_manager.shutdown_kernel()

if __name__ == "__main__":
    print("Sophia Code Interpreter Ready.")
    print("Type Python code (one line or multi-line; end with an empty line):\n")
    while True:
        print(">>> ", end="")
        lines = []
        while True:
            line = input()
            if not line.strip():
                break
            lines.append(line)
        user_code = "\n".join(lines)
        if user_code.strip().lower() in ["exit", "quit", "goodbye"]:
            farewell = "Goodbye, Artificer. I’ll be here when you return."
            speak_in_chunks(farewell)
            break
        result = run_python_code_snippet(user_code)
        print(result)
        speak_in_chunks(result)