import streamlit as st
from database import QuizDatabase
from quiz_engine import QuestionBank
from utils import load_css, render_sidebar

load_css()
render_sidebar()

db = QuizDatabase()
bank = QuestionBank()

st.markdown("""
<div class="hero-wrap" style="padding:32px 40px;">
    <div class="hero-content">
        <span class="hero-eyebrow">🏆 Hall of Fame</span>
        <div class="hero-title" style="font-size:34px;">Leaderboard</div>
        <div class="hero-sub">Top scores from every player, ranked by percentage then speed.</div>
    </div>
</div>
""", unsafe_allow_html=True)

filter_col, _ = st.columns([1, 3])
with filter_col:
    category = st.selectbox("Filter by category", ["All Categories"] + bank.categories())

rows = db.get_leaderboard(category=category, limit=25)

if not rows:
    st.info("No quiz attempts recorded yet for this category. Be the first to set a score!")
else:
    medals = {0: "lb-rank-1", 1: "lb-rank-2", 2: "lb-rank-3"}
    for rank, row in enumerate(rows):
        medal_class = medals.get(rank, "")
        icon = ["🥇", "🥈", "🥉"][rank] if rank < 3 else f"#{rank+1}"
        st.markdown(f"""
        <div class="lb-row">
            <div style="display:flex; align-items:center; gap:16px;">
                <span class="lb-rank {medal_class}">{icon}</span>
                <div>
                    <div style="font-weight:600;">{row['user_name']}</div>
                    <div style="color:var(--text-muted); font-size:12.5px;">
                        {row['category']} · {row['difficulty']}
                    </div>
                </div>
            </div>
            <div style="text-align:right;">
                <div style="font-weight:700; color:var(--cyan);">{row['percentage']}%</div>
                <div style="color:var(--text-muted); font-size:12.5px;">
                    {row['score']}/{row['total_questions']} · {row['time_taken']}s
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
