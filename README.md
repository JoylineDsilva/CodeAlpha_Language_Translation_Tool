# 🌐 Language Translator Web App

A simple **Flask-based Language Translator** that allows users to:
- Translate text between multiple languages.
- Auto-detect source language.
- Copy translated text to clipboard.
- Listen to the translation using **Text-to-Speech** (with support for many languages).
- Switch between **Light & Dark themes**.

---

## 🚀 Features
✅ Translate text between 100+ languages (powered by `googletrans`)  
✅ Auto-detect source language  
✅ Copy translated output  
✅ Speak translated text aloud using browser’s **SpeechSynthesis API**  
✅ Dark Mode / Light Mode toggle  
✅ Beautiful Glassmorphism UI  

---

## 📂 Project Structure
language_translator/
│── main.py # Flask backend
│── requirements.txt # Python dependencies
│
├── templates/
│ └── index.html # Frontend (HTML + Jinja2)
│
├── static/
│ └── style.css # Custom CSS (Glassmorphism + Dark Mode)
│
└── README.md # Project documentation

---

## 🛠️ Installation

1. Clone this repository or download the code:
   ```bash
   git clone https://github.com/yourusername/language-translator.git
   cd language-translator
   Install dependencies:
    pip install -r requirements.txt

2. Run the Flask app:
   ```bash
   python main.py
   ```
3. Open your web browser and navigate to `http://127.0.0.1:5000/` to access the app.

