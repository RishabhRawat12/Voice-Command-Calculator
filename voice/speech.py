"""
Handles microphone input and speech recognition.
"""

import speech_recognition as sr

def get_voice_input():
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
            return recognizer.recognize_google(audio)
    except Exception:
        return None
