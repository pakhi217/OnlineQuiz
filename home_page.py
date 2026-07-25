import streamlit as st
from database import QuizDatabase
from quiz_engine import QuestionBank
from authentication import login_user, logout_user, is_logged_in
from utils import load_css, render_icon_metric, render_sidebar

load_css()
render_sidebar()

db = QuizDatabase()
bank = QuestionBank()

CATEGORY_ICONS = {
    "Python": "🐍",
    "General Knowledge": "🌍",
    "Science": "🔬",
    "Aptitude": "🧮",
}


st.markdown("""
<div class="hero-wrap">
    <div class="hero-content">
        <span class="hero-eyebrow">✨ Modern Quiz Experience</span>
        <div class="hero-title">Test your knowledge.<br>Track your growth.</div>
        <div class="hero-sub">
            Pick a category, choose your difficulty, and race the clock across
            Python, General Knowledge, Science, and Aptitude. Every attempt is
            saved to your personal history and the global leaderboard.
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

stats = db.get_stats_summary()
c1, c2, c3 = st.columns(3)
with c1:
    render_icon_metric("👥", "Players", str(stats["total_users"]))
with c2:
    render_icon_metric("📝", "Quizzes Taken", str(stats["total_attempts"]))
with c3:
    render_icon_metric("📊", "Avg Score", f'{stats["avg_percentage"]}%')

st.write("")

if not is_logged_in():
    lcol1, lcol2, lcol3 = st.columns([1, 1.4, 1])
    with lcol2:
        st.markdown("#### 👋 Enter your name to begin")
        with st.form("login_form", clear_on_submit=False):
            name = st.text_input("Your name", placeholder="e.g. Pakhi Saxena", label_visibility="collapsed")
            submitted = st.form_submit_button("Continue →", use_container_width=True)
        if submitted:
            if login_user(db, name):
                st.rerun()
            else:
                st.error("Please enter a valid name (letters only, 2-30 characters).")
    st.stop()

st.markdown("#### 🎯 Choose a category")
categories = bank.categories()

if "setup_category" not in st.session_state:
    st.session_state["setup_category"] = categories[0] if categories else None

cat_cols = st.columns(len(categories)) if categories else []
for col, cat in zip(cat_cols, categories):
    with col:
        count = sum(bank.count(cat, d) for d in bank.difficulties(cat))
        selected = st.session_state["setup_category"] == cat
        if st.button(
            f"{CATEGORY_ICONS.get(cat, '📚')}  {cat}",
            key=f"cat_btn_{cat}",
            use_container_width=True,
            type="primary" if selected else "secondary",
            help=f"{count} questions available",
        ):
            st.session_state["setup_category"] = cat
            st.rerun()

category = st.session_state["setup_category"]
st.write("")

st.markdown("##### ⚡ Difficulty")
difficulties = bank.difficulties(category)
if "setup_difficulty" not in st.session_state or st.session_state["setup_difficulty"] not in difficulties:
    st.session_state["setup_difficulty"] = difficulties[0] if difficulties else None

diff_cols = st.columns(4)
DIFF_ICONS = {"Easy": "🟢", "Medium": "🟡", "Hard": "🔴"}
for col, diff in zip(diff_cols[:len(difficulties)], difficulties):
    with col:
        selected = st.session_state["setup_difficulty"] == diff
        if st.button(
            f"{DIFF_ICONS.get(diff, '')} {diff}", key=f"diff_btn_{diff}", use_container_width=True,
            type="primary" if selected else "secondary",
        ):
            st.session_state["setup_difficulty"] = diff
            st.rerun()
with diff_cols[-1]:
    num_q = st.selectbox("Questions", [5, 10, 15], index=0, key="setup_numq", label_visibility="collapsed")

difficulty = st.session_state["setup_difficulty"]
available = bank.count(category, difficulty)
st.write("")
st.caption(f"📋 {available} questions available in **{category} → {difficulty}**. You'll be asked {min(num_q, available)}.")

if st.button("🚀 Start Quiz", use_container_width=False, type="primary"):
    if available == 0:
        st.error("No questions available for this combination yet. Try another category/difficulty.")
    else:
        questions = bank.get_questions(category, difficulty)
        st.session_state["pending_quiz_setup"] = {
            "category": category, "difficulty": difficulty,
            "questions": questions, "num_questions": min(num_q, available),
        }
        st.session_state.pop("quiz_state", None)
        st.switch_page("pages/1_quiz.py")
