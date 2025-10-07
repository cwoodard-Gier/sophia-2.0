from TTS.api import TTS
import os

model_name = "tts_models/en/vctk/vits"
tts = TTS(model_name)

# List available speakers for extra flexibility
print("Available speakers:", tts.speakers)

# Set the speaker (change this to hear different voices)
speaker_id = "p225"  # Try p227, p231, etc.

# Input sentence (easy to edit/extend)
text = input("Enter the sentence Sophia should speak (or press Enter for default):\n") \
       or "Hello Calvin, this is Sophia Elaria with a soft and natural voice."

file_name = f"sophia_soft_{speaker_id}.wav"
tts.tts_to_file(
    text=text,
    file_path=file_name,
    speaker=speaker_id
)

print(f"Speech created using speaker {speaker_id}. Listen to {file_name} in your folder!")

# Optional: Play immediately if desired
try:
    # Uses Windows default audio player
    os.system(f'start "" "{file_name}"')
except Exception as e:
    print(f"Could not auto play audio: {e}")