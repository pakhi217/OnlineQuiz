import streamlit as st
from database import QuizDatabase
from authentication import require_login
from utils import load_css, performance_message, donut_chart, render_icon_metric, format_time, render_sidebar

load_css()
render_sidebar()
require_login()

db = QuizDatabase()

if "quiz_state" not in st.session_state or not st.session_state["quiz_state"].get("submitted"):
    st.warning("No completed quiz to show results for. Start a new quiz from Home. 👈")
    st.stop()

state = st.session_state["quiz_state"]
session = state["session"]
time_taken = st.session_state.get("quiz_time_taken", 0)

correct, incorrect, score, percentage = session.score()
headline, emoji, css_class = performance_message(percentage)

if not state.get("saved"):
    db.save_quiz_result(
        user_id=st.session_state["user_id"],
        user_name=st.session_state["user_name"],
        category=session.category,
        difficulty=session.difficulty,
        score=score,
        total_questions=session.total(),
        correct=correct,
        incorrect=incorrect,
        percentage=percentage,
        time_taken=time_taken,
    )
    state["saved"] = True

st.markdown(f"""
<div class="hero-wrap" style="padding:36px 40px;">
    <div class="hero-content">
        <span class="hero-eyebrow">Quiz Complete</span>
        <div class="grade-headline {css_class}">{emoji} {headline}</div>
        <div class="hero-sub">{session.category} · {session.difficulty} difficulty</div>
    </div>
</div>
""", unsafe_allow_html=True)

m1, m2, m3, m4, m5 = st.columns(5)
with m1:
    render_icon_metric("🏆", "Score", f"{score}/{session.total()}")
with m2:
    render_icon_metric("📈", "Percentage", f"{percentage}%")
with m3:
    render_icon_metric("✅", "Correct", str(correct))
with m4:
    render_icon_metric("❌", "Incorrect", str(incorrect))
with m5:
    render_icon_metric("⏱", "Time Taken", format_time(time_taken))

st.write("")
chart_col, action_col = st.columns([1, 1.4])
with chart_col:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("###### Correct vs Incorrect")
    st.plotly_chart(donut_chart(correct, incorrect), use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)

with action_col:
    st.markdown('<div class="glass-card" style="height:100%;">', unsafe_allow_html=True)
    st.markdown("###### What's next?")
    st.write("Review your answers below, check the leaderboard to see how you rank, or jump straight into another attempt.")
    b1, b2, b3 = st.columns(3)
    with b1:
        if st.button("🔁 Restart Quiz", use_container_width=True):
            setup = {
                "category": session.category, "difficulty": session.difficulty,
                "questions": [
                    {"id": q.id, "question": q.question, "options": q.options,
                     "answer_index": q.answer_index, "explanation": q.explanation}
                    for q in session.questions
                ],
                "num_questions": session.total(),
            }
            st.session_state["pending_quiz_setup"] = setup
            st.session_state.pop("quiz_state", None)
            st.switch_page("pages/1_quiz.py")
    with b2:
        if st.button("🏆 Leaderboard", use_container_width=True):
            st.switch_page("pages/3_leaderboard.py")
    with b3:
        if st.button("🏠 Home", use_container_width=True):
            st.session_state.pop("quiz_state", None)
            st.switch_page("home_page.py")
    st.markdown('</div>', unsafe_allow_html=True)

st.write("")
st.markdown("### 🔍 Review Your Answers")
for i, q in enumerate(session.questions):
    user_choice = session.answers.get(i)
    is_correct = q.is_correct(user_choice)
    css = "review-correct" if is_correct else "review-incorrect"
    user_answer_text = q.options[user_choice] if user_choice is not None else "No answer"
    correct_answer_text = q.options[q.answer_index]

    st.markdown(f"""
    <div class="review-item {css}">
        <b>Q{i+1}. {q.question}</b><br>
        <span style="color:{'var(--cyan)' if is_correct else 'var(--coral)'};">
            Your answer: {user_answer_text}
        </span><br>
        {'' if is_correct else f'<span style="color:var(--cyan);">Correct answer: {correct_answer_text}</span><br>'}
        <span style="color:var(--text-muted); font-size:13px;">{q.explanation}</span>
    </div>
    """, unsafe_allow_html=True)
