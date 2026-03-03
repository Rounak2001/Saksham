# 🙏 Saksham — ISKCON Devotee App

A spiritual practice tracker for ISKCON devotees. Track your daily Sadhna, access sacred books, lectures, and chat with an AI spiritual guide.

---

## ✨ Features

- 📿 Daily Sadhna report tracking (chanting rounds, reading, hearing, seva)
- 📊 Dashboard with statistics & Excel export
- 📅 Sadhna calendar view
- 📚 Sacred books (Bhagavad Gita, Srimad Bhagavatam, Chaitanya Charitamrita)
- 🎵 Audio, 🎬 Video & 🖼️ Deity Gallery
- 🧑‍🏫 Lecture series by level & week
- 🤖 AI Spiritual Assistant (powered by Groq / LLaMA 3.1)
- 📅 Vaishnava Calendar with ISKCON events
- 👥 Team management for facilitators

---

## 🖥️ Prerequisites

Make sure you have **Python 3.10+** installed.

- Download Python: https://www.python.org/downloads/
- ⚠️ **Windows users**: During installation, check ✅ **"Add Python to PATH"**

---

## 🚀 Quick Start

### 🪟 Windows

Open **Command Prompt** or **PowerShell** in the project folder:

```bat
:: 1. Create virtual environment
python -m venv venv

:: 2. Activate it
venv\Scripts\activate

:: 3. Install dependencies
pip install -r requirements.txt

:: 4. Run the server
python run.py
```

### 🐧 Linux / 🍎 macOS

Open a **Terminal** in the project folder:

```bash
# 1. Create virtual environment
python3 -m venv venv

# 2. Activate it
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the server
python run.py
```

---

## 🌐 Open the App

Once the server starts, open your browser and go to:

```
http://localhost:8080
```

---

## ⚙️ Configuration (`.env` file)

The `.env` file in the project root stores all secrets. Edit it before running:

```env
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///./saksham.db
GROQ_API_KEY=your-groq-api-key-here
```

- **SECRET_KEY**: Any random long string (used for secure sessions)
- **GROQ_API_KEY**: Get a free key at https://console.groq.com

> ⚠️ Never share or commit the `.env` file publicly.

---

## 📁 Project Structure

```
Saksham/
├── app/
│   ├── routers/        # URL routes (auth, sadhna, content, AI, etc.)
│   ├── services/       # Business logic (hashing, Excel export, Groq AI)
│   ├── data/           # Static data (Vaishnava calendar events)
│   ├── config.py       # Settings loader
│   ├── database.py     # SQLAlchemy DB setup
│   ├── models.py       # Database models (User, SadhnaRecord, etc.)
│   └── main.py         # FastAPI app factory
├── templates/          # HTML pages (Jinja2)
├── static/css/         # Stylesheets
├── .env                # Secrets (not committed to Git)
├── requirements.txt    # Python dependencies
├── run.py              # Server entry point ← start here
└── saksham.db          # SQLite database (auto-created)
```

---

## 🛑 Stopping the Server

Press `Ctrl + C` in the terminal to stop the server.

---

## 🔧 Troubleshooting

| Problem | Fix |
|---|---|
| `python` not found | Install Python and add to PATH |
| `venv\Scripts\activate` fails on Windows | Run `Set-ExecutionPolicy RemoteSigned` in PowerShell |
| Port 8080 already in use | Change port in `run.py`: `port=8081` |
| AI chat not working | Check your `GROQ_API_KEY` in `.env` |
| Module not found errors | Make sure venv is activated and `pip install -r requirements.txt` was run |

---

## 📞 Support

Hare Krishna! 🙏 For any issues, contact the app administrator.
