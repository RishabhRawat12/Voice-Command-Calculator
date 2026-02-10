"""
Main application entry point.
Connects GUI, voice input, parsing, and evaluation.
"""

import tkinter as tk
from voice.speech import get_voice_input
from voice.tts import speak
from parser.parser import process_input
from parser.evaluator import evaluate_expression

class VoiceCalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Voice Command Calculator")
        self.root.geometry("420x300")

        tk.Label(root, text="Voice Command Calculator",
                 font=("Arial", 14, "bold")).pack(pady=20)

        self.status = tk.Label(root, text="Status: Ready", fg="blue")
        self.status.pack()

        self.result = tk.Label(root, text="Result: --",
                               font=("Arial", 11), wraplength=380)
        self.result.pack(pady=20)

        self.button = tk.Button(
            root, text="🎤 Start Listening",
            command=self.handle_voice,
            bg="#2E7D32", fg="white",
            padx=15, pady=5
        )
        self.button.pack()

        self.root.after(500, lambda: speak("Calculator is ready"))

    def handle_voice(self):
        self.button.config(state="disabled")
        self.status.config(text="Status: Listening...", fg="blue")
        self.root.update()

        spoken_text = get_voice_input()

        if not spoken_text:
            self.status.config(text="Status: Could not recognize", fg="red")
            speak("I didn't catch that")
        else:
            try:
                expr = process_input(spoken_text)
                result = evaluate_expression(expr)

                final_result = int(result) if result == int(result) else round(result, 4)
                self.result.config(
                    text=f"Heard: \"{spoken_text}\"\nResult: {final_result}"
                )
                self.status.config(text="Status: Success", fg="green")
                speak(f"The result is {final_result}")

            except Exception as e:
                error_message = str(e)

                self.result.config(text=f"Error: {error_message}")
                self.status.config(text="Status: Error", fg="red")

                speak(error_message)


        self.button.config(state="normal")

if __name__ == "__main__":
    root = tk.Tk()
    app = VoiceCalculatorApp(root)
    root.mainloop()
