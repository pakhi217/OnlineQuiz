import time
import streamlit as st
from streamlit_autorefresh import st_autorefresh

from authentication import require_login
from quiz_engine import QuizSession
from utils import load_css, format_time, render_sidebar

load_css()
render_sidebar()
require_login()

if "quiz_state" not in st.session_state:
    setup = st.session_state.get("pending_quiz_setup")
    if not setup:
        st.warning("No quiz configured yet. Head back to Home to pick a category. 👈")
        st.stop()
    session = QuizSession(
        category=setup["category"], difficulty=setup["difficulty"],
        questions=setup["questions"], num_questions=setup["num_questions"],
    )
    st.session_state["quiz_state"] = {
        "session": session,
        "current_index": 0,
        "quiz_start_time": time.time(),
        "submitted": False,
        "pending_nav": None,
    }

state = st.session_state["quiz_state"]
session: QuizSession = state["session"]

if state["submitted"]:
    st.switch_page("pages/2_results.py")

idx = state["current_index"]
question = session.questions[idx]
total = session.total()

if idx not in session.question_start_times:
    session.question_start_times[idx] = time.time()

elapsed = time.time() - session.question_start_times[idx]
remaining = max(0, session.time_per_question - elapsed)

st_autorefresh(interval=1000, key=f"timer_refresh_{idx}")


def go_to(target_index: int):
    state["current_index"] = target_index
    state["pending_nav"] = None
    st.rerun()


def finish_quiz():
    state["submitted"] = True
    state["pending_nav"] = None
    st.session_state["quiz_time_taken"] = int(time.time() - state["quiz_start_time"])
    st.rerun()


st.markdown(f"#### {session.category} · {session.difficulty}")
st.progress((idx) / total if total else 0, text=f"Question {idx + 1} of {total}")

meta_col, timer_col = st.columns([3, 1])
with meta_col:
    st.markdown(
        f'<div class="quiz-meta-row">'
        f'<span class="pill">Answered {session.answered_count()}/{total}</span>'
        f'</div>', unsafe_allow_html=True
    )
with timer_col:
    timer_class = "pill pill-timer pill-timer-critical" if remaining <= 10 else "pill pill-timer"
    st.markdown(
        f'<div class="{timer_class}" style="float:right;">⏱ {format_time(remaining)}</div>',
        unsafe_allow_html=True
    )

if remaining <= 0:
    if idx < total - 1:
        go_to(idx + 1)
    else:
        finish_quiz()

with st.container(border=True):
    st.markdown(f'<div class="quiz-question">{question.question}</div>', unsafe_allow_html=True)
    st.write("")

    current_answer = session.answers.get(idx)
    choice = st.radio(
        "Choose one answer",
        options=list(range(len(question.options))),
        format_func=lambda i: question.options[i],
        index=current_answer if current_answer is not None else None,
        key=f"radio_q_{idx}",
        label_visibility="collapsed",
    )
    session.answers[idx] = choice

st.write("")

nav_prev, nav_mid, nav_next = st.columns([1, 2, 1])

with nav_prev:
    if idx > 0:
        if st.button("← Previous", use_container_width=True, key="nav_prev_btn"):
            go_to(idx - 1)

with nav_next:
    is_last = idx == total - 1
    label = "Submit Quiz ✅" if is_last else "Next →"
    if st.button(label, use_container_width=True, type="primary", key="nav_next_btn"):
        if is_last:
            if session.is_fully_answered():
                finish_quiz()
            else:
                state["pending_nav"] = "submit"
        else:
            if session.answers[idx] is None:
                state["pending_nav"] = idx + 1
            else:
                go_to(idx + 1)

if state["pending_nav"] is not None:
    st.warning("This question is still unanswered. Are you sure you want to continue?")
    conf_col, canc_col = st.columns(2)
    with conf_col:
        if st.button("Yes, continue anyway", use_container_width=True, key="confirm_skip_btn"):
            if state["pending_nav"] == "submit":
                finish_quiz()
            else:
                go_to(state["pending_nav"])
    with canc_col:
        if st.button("Go back and answer", use_container_width=True, key="cancel_skip_btn"):
            state["pending_nav"] = None
            st.rerun()

st.write("")
st.caption("Jump to a question:")
jump_cols = st.columns(total)
for i, jc in enumerate(jump_cols):
    with jc:
        answered = session.answers.get(i) is not None
        marker = "●" if answered else "○"
        style = "primary" if i == idx else "secondary"
        if st.button(f"{marker} {i+1}", key=f"jump_{i}", use_container_width=True, type=style):
            state["current_index"] = i
            st.rerun()
