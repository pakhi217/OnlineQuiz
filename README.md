# 🧠 QuizNest — Premium Online Quiz Platform

A polished, production-styled quiz platform built entirely with **Python and Streamlit**,
featuring a dark glassmorphism UI, per-question countdown timers, live leaderboards,
personal analytics, and a full admin content-management panel.

> Inspired by the visual language of Notion, Linear, and Stripe — designed to look like a
> real product, not a class assignment.

---

## ✨ Features

- **Gradient hero landing page** with animated aurora glow and glass stat cards
- **Name-based login** (no passwords needed for players)
- **4 categories** — Python, General Knowledge, Science, Aptitude — across **3 difficulty
  levels** (Easy / Medium / Hard), backed by a **120-question** bank in `questions.json`
- **Randomized questions and shuffled answer options** every attempt
- **One question per screen** with a progress bar and a live per-question countdown timer
- **Previous / Next navigation** with a confirmation guard before skipping an unanswered
  question, plus a question-jump strip
- **Auto-submit** when a question's timer runs out
- **Instant scoring**: score, percentage, correct/incorrect counts, time taken, and a
  performance message tailored to the result
- **Full answer review** after submission, question-by-question, with explanations
- **Leaderboard** (filterable by category, medal styling for top 3)
- **Personal quiz history** with a score-trend line chart and category performance bar chart
- **Restart quiz** in one click
- **Admin panel**: add / edit / delete questions, add categories, view all users, view the
  leaderboard, and export all results to CSV
- **Data visualization** via Plotly: correct-vs-incorrect donut chart, category bar chart,
  score-history line chart
- **Fully responsive** dark, glassmorphism UI with gradient buttons and hover animations

---

## 🗂️ Project Structure

```
OnlineQuiz/
├── app.py                     # Router: st.navigation + st.Page definitions, page_config
├── home_page.py                # Landing page, login, category/difficulty picker
├── pages/
│   ├── 1_quiz.py                # Quiz-taking flow (timer, navigation, auto-submit)
│   ├── 2_results.py             # Score, charts, performance message, answer review
│   ├── 3_leaderboard.py         # Global leaderboard
│   ├── 4_history.py             # Per-user history + charts
│   └── 5_admin.py               # Admin CRUD, users, export
├── database.py                 # SQLite layer (users, quiz_history)
├── quiz_engine.py               # QuestionBank + QuizSession (OOP quiz logic)
├── authentication.py             # Name-based login/session helpers
├── utils.py                      # CSS loader, shared sidebar, formatting, chart builders
├── questions.json                 # 120-question bank (4 categories × 3 difficulties)
├── gen_questions.py                # One-off script that generated questions.json
├── assets/
│   └── styles.css                  # Custom dark glassmorphism theme
├── .streamlit/
│   └── config.toml                  # Native dark theme (applies to every built-in widget)
├── requirements.txt
└── README.md
```

> **Why `app.py` is just a router:** Streamlit's `st.navigation()` API (the current
> recommended way to build multipage apps) requires page titles/icons to be declared
> explicitly rather than parsed from filenames. This is what gives every page a clean
> title in the sidebar — no more a raw `app` entry — and lets page files use plain
> ASCII names instead of emoji-prefixed filenames (which can get mangled by some
> zip/unzip tools on Windows).

---

## 🚀 Installation & Running Locally

1. **Clone or copy the project**
   ```bash
   cd OnlineQuiz
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate        # macOS / Linux
   source venv/Scripts/activate    # Windows (Git Bash)
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app**
   ```bash
   streamlit run app.py
   ```

5. Open the URL Streamlit prints (usually `http://localhost:8501`).

The SQLite database (`quiz_platform.db`) is created automatically on first run in the
project directory — no manual setup required.

---

## 🔐 Admin Access

Navigate to the **Admin** page from the sidebar. The default password is:

```
admin123
```

To change it, set an environment variable before launching:

```bash
export QUIZNEST_ADMIN_PASSWORD="your-new-password"   # macOS/Linux
set QUIZNEST_ADMIN_PASSWORD=your-new-password         # Windows
streamlit run app.py
```

---

## 🎨 Design Notes

- **Palette**: deep indigo/navy base (`#0A0D1A`), violet primary (`#6C63FF`), cyan accent
  (`#00D9C0`), coral for incorrect states (`#FF6584`).
- **Typography**: `Space Grotesk` for display headings, `Inter` for body/UI text.
- **Signature element**: an animated conic-gradient "aurora" glow behind glass hero cards,
  paired with glassmorphism cards that lift and glow on hover.
- All styling lives in `assets/styles.css` and is injected once per page via
  `utils.load_css()`.

---

## 🧩 Tech Stack

- **Python 3.10+**
- **Streamlit** — UI framework and multipage routing
- **SQLite** (via the standard `sqlite3` module) — persistence
- **Plotly** — interactive charts
- **Pandas** — tabular data handling (history, admin tables, CSV export)
- **streamlit-autorefresh** — drives the live per-question countdown timer

---

## 📌 Notes for Extending

- Add more questions any time by editing `questions.json` directly, or through the Admin
  panel (no restart needed — it's read fresh on every quiz start).
- Add a new category from **Admin → Categories**, then populate it with questions from
  **Admin → Add Question**.
- Difficulty-based timers are configured in `quiz_engine.py`
  (`DEFAULT_TIME_PER_QUESTION`).
