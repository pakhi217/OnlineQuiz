import streamlit as st
import pandas as pd
from database import QuizDatabase
from authentication import require_login
from utils import load_css, score_history_line, category_bar_chart, render_icon_metric, render_sidebar

load_css()
render_sidebar()
require_login()

db = QuizDatabase()
history = db.get_user_history(st.session_state["user_id"])

st.markdown(f"""
<div class="hero-wrap" style="padding:32px 40px;">
    <div class="hero-content">
        <span class="hero-eyebrow">📜 Your Journey</span>
        <div class="hero-title" style="font-size:34px;">Quiz History</div>
        <div class="hero-sub">Every attempt by <b>{st.session_state['user_name']}</b>, tracked over time.</div>
    </div>
</div>
""", unsafe_allow_html=True)

if not history:
    st.info("You haven't taken any quizzes yet. Head to Home to get started!")
    st.stop()

avg_pct = round(sum(r["percentage"] for r in history) / len(history), 1)
best_pct = max(r["percentage"] for r in history)
m1, m2, m3 = st.columns(3)
with m1:
    render_icon_metric("📝", "Attempts", str(len(history)))
with m2:
    render_icon_metric("📊", "Average Score", f"{avg_pct}%")
with m3:
    render_icon_metric("🌟", "Best Score", f"{best_pct}%")

st.write("")
c1, c2 = st.columns(2)
with c1:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("###### Score Trend")
    st.plotly_chart(score_history_line(history), use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)
with c2:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("###### Category Performance")
    st.plotly_chart(category_bar_chart(history), use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)

st.write("")
st.markdown("### 📋 Attempt Log")
df = pd.DataFrame(history)[[
    "category", "difficulty", "score", "total_questions", "percentage", "time_taken", "played_at"
]]
df.columns = ["Category", "Difficulty", "Score", "Total", "Percentage", "Time (s)", "Played At"]
st.dataframe(df, use_container_width=True, hide_index=True)
