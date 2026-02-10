# 🎙️ Voice Command Calculator

A Python-based calculator that accepts **voice commands**, converts them into safe mathematical expressions, and returns results using both **text output and speech feedback**.

The project is designed with clean separation of concerns and avoids unsafe evaluation methods like `eval()`.

---

## 🚀 Features
- Voice-controlled mathematical calculations
- Supports:
  - Addition, subtraction, multiplication, division
  - Modulus and power operations
  - Square root and cube root
- Text-to-speech feedback for results
- Simple and interactive GUI built with Tkinter
- Robust error handling for:
  - Invalid expressions
  - Missing operands
  - Division by zero

---

## 🛠️ Technologies Used
- **Python 3.x**
- **Tkinter** – GUI framework
- **pyttsx3** – Text-to-speech engine
- **speech_recognition** – Speech-to-text conversion

---

## ▶️ How to Run

1. Install dependencies:
   ```bash
   pip install speechrecognition pyttsx3 pyaudio
2. Run the application:
  ```bash
  python main.py
