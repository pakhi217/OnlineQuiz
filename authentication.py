import re
import streamlit as st
from database import QuizDatabase


NAME_PATTERN = re.compile(r"^[A-Za-z][A-Za-z .'-]{1,29}$")


def is_valid_name(name: str) -> bool:
    if not name:
        return False
    return bool(NAME_PATTERN.match(name.strip()))


def login_user(db: QuizDatabase, name: str) -> bool:
    name = name.strip()
    if not is_valid_name(name):
        return False
    user_id = db.get_or_create_user(name)
    st.session_state["user_id"] = user_id
    st.session_state["user_name"] = name
    return True


def logout_user():
    for key in ("user_id", "user_name", "quiz_state"):
        st.session_state.pop(key, None)


def is_logged_in() -> bool:
    return "user_id" in st.session_state and "user_name" in st.session_state


def require_login():
    if not is_logged_in():
        st.warning("Please log in from the Home page first to continue. 👈")
        st.stop()
