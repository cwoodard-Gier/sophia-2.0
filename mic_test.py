import speech_recognition as sr

def mic_test():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Mic Test — Say something!")
        print("Listening...")
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio)
        print("You said:", text)
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
    except sr.RequestError as e:
        print(f"Could not request results from Google Speech Recognition service; {e}")
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    mic_test()