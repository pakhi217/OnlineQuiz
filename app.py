import streamlit as st

st.set_page_config(page_title="QuizNest — Online Quiz Platform", page_icon="🧠", layout="wide")

home = st.Page("home_page.py", title="Home", icon="🏠", default=True, url_path="home")
quiz = st.Page("pages/1_quiz.py", title="Quiz", icon="📝", url_path="quiz")
results = st.Page("pages/2_results.py", title="Results", icon="📊", url_path="results")
leaderboard = st.Page("pages/3_leaderboard.py", title="Leaderboard", icon="🏆", url_path="leaderboard")
history = st.Page("pages/4_history.py", title="History", icon="📜", url_path="history")
admin = st.Page("pages/5_admin.py", title="Admin", icon="🛠️", url_path="admin")

pg = st.navigation([home, quiz, results, leaderboard, history, admin])
pg.run()
