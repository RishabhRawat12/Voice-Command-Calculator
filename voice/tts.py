"""
Text-to-speech output using a persistent engine.
"""

import pyttsx3

_engine = pyttsx3.init()

def speak(text):
    try:
        _engine.say(text)
        _engine.runAndWait()
    except Exception:
        pass
