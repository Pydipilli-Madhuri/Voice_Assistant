from gtts import gTTS
import os

def speak(text, lang):
    tts = gTTS(text=text, lang=lang)
    filename = "response.mp3"
    tts.save(filename)
    os.system(f"start {filename}")
