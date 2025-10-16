# 🤖 GenAI Chatbot using Hugging Face Zephyr and Streamlit

This project is a conversational AI chatbot built with **Hugging Face's Zephyr-7B** model and a **Streamlit-based user interface**. It allows users to log in, chat with the model, and export conversations to PDF.

---

## 🚀 Features

- User authentication (`users.json`)
- Real-time chatbot interaction using Zephyr (via Hugging Face Inference API)
- Persistent chat history per user
- Export chat history as PDF
- Simple and clean UI with Streamlit

---

## 🛠️ Technologies Used

- Python 3.10+
- [Streamlit](https://streamlit.io/)
- [Hugging Face Transformers](https://huggingface.co/)
- `dotenv` for API key management
- `fpdf` for PDF export

---
## 🔐 Setup Instructions

1. **Clone the repository**  
   ```bash
   git clone https://github.com/yourusername/genai-chatbot.git
   cd genai-chatbot

---

# 🎮 PRAVRDDHI – A Gamified Learning Platform (Dyslexia Level 1)

This repository now also contains a web-based learning module titled **"PRAVRDDHI – A Gamified Learning Platform for Children with Autism, Dyslexia, and ADHD"**. The initial implementation focuses on the **Dyslexia Module (Level 1)** with three sequential games.

## 📁 Project Structure

```
app.py                  # Flask backend (SQLite, APIs, pages)
requirements.txt        # Python dependencies
database.db             # SQLite database (auto-created on first run)
templates/              # Jinja2 HTML templates (pages and games)
static/css/styles.css   # Styles (bright, kid-friendly)
static/js/tts.js        # Web Speech API helper
static/js/common.js     # Shared helpers (player, session, API calls)
static/images/          # Placeholder for icons/images
```

## 🧩 Dyslexia Level 1 – Games

1) Letter-Sound Match – Match letters with their pronunciation (TTS)
2) Odd One Out – Identify the letter/word that doesn’t fit
3) Word Builder – Form a word from scrambled letters

Pages flow: Home → Modules → Dyslexia Level 1 → Game 1 → Game 2 → Game 3 → Summary

## ⚙️ Backend APIs

- POST `/submit_result` → { player_name, game_name, score, time_taken, mistakes, session_id? }
- GET `/get_progress?player_name=NAME` → cumulative performance + stars
- POST `/reset_progress` → { player_name }

## 🚀 Run Locally

Requires Python 3.10+.

Option A: System Python

```bash
pip3 install -r requirements.txt
python3 app.py
# App runs at http://localhost:5000
```

Option B: Virtual Environment (if available)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

If `venv` creation fails due to missing ensurepip, install your OS’s venv package (e.g., `sudo apt install python3-venv`) and retry.

## 📝 Notes

- The database file `database.db` is created automatically at first run.
- Text-to-Speech uses the Web Speech API; use a Chromium-based browser for best support.
- A session is started when opening `Dyslexia Level 1`, and all three games post results with the same session ID.
- Placeholder analytics (pandas/matplotlib) functions are included in `app.py` for future integration.

## 🌟 UI/UX

- Bright colors (sky blue, yellow, green), rounded edges, large buttons
- CSS animations for transitions and rewards
- Motivational messages: “Good Job!”, “Try Again!”, “Level Completed!”

