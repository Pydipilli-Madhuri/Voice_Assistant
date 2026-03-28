from audio import record_audio, play_audio
from speech_to_text import transcribe
from language import detect_lang
from response import generate_response
from tts import speak

while True:
    print("Listening...")
    audio_file = record_audio()

    print("Processing...")
    text = transcribe(audio_file)
    print("You said:", text)

    if "exit" in text.lower():
        print("Exiting...")
        break

    lang = detect_lang(text)
    print("Detected Language:", lang)

    response = generate_response(text, lang)
    print("Response:", response)

    speak(response, lang)
