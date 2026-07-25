import os
import pandas as pd
import streamlit as st
from database import QuizDatabase
from quiz_engine import QuestionBank
from utils import load_css, render_sidebar

load_css()
render_sidebar()

ADMIN_PASSWORD = os.environ.get("QUIZNEST_ADMIN_PASSWORD", "admin123")

db = QuizDatabase()
bank = QuestionBank()

st.markdown("""
<div class="hero-wrap" style="padding:32px 40px;">
    <div class="hero-content">
        <span class="hero-eyebrow">🛠️ Restricted Area</span>
        <div class="hero-title" style="font-size:34px;">Admin Panel</div>
        <div class="hero-sub">Manage questions, categories, users, and export platform data.</div>
    </div>
</div>
""", unsafe_allow_html=True)

if not st.session_state.get("is_admin"):
    lc1, lc2, lc3 = st.columns([1, 1.3, 1])
    with lc2:
        with st.form("admin_login"):
            st.markdown("##### 🔒 Enter admin password")
            pwd = st.text_input("Admin password", type="password", label_visibility="collapsed")
            ok = st.form_submit_button("Unlock →", use_container_width=True)
        if ok:
            if pwd == ADMIN_PASSWORD:
                st.session_state["is_admin"] = True
                st.rerun()
            else:
                st.error("Incorrect password.")
        st.caption("Default password is `admin123` unless overridden via the QUIZNEST_ADMIN_PASSWORD environment variable.")
    st.stop()

tab_questions, tab_add, tab_categories, tab_users, tab_export = st.tabs(
    ["📚 Manage Questions", "➕ Add Question", "🗂️ Categories", "👥 Users & Leaderboard", "⬇️ Export"]
)

with tab_questions:
    categories = bank.categories()
    fc1, fc2 = st.columns(2)
    with fc1:
        f_cat = st.selectbox("Category", categories, key="admin_filter_cat")
    with fc2:
        f_diff = st.selectbox("Difficulty", bank.difficulties(f_cat), key="admin_filter_diff")

    questions = bank.get_questions(f_cat, f_diff)
    st.caption(f"{len(questions)} question(s) in {f_cat} → {f_diff}")

    for q in questions:
        with st.expander(f"{q['question'][:80]}"):
            with st.form(f"edit_{q['id']}"):
                new_text = st.text_area("Question", value=q["question"], key=f"{q['id']}_text")
                new_opts = [st.text_input(f"Option {i+1}", value=opt, key=f"{q['id']}_opt{i}")
                            for i, opt in enumerate(q["options"])]
                new_answer = st.selectbox(
                    "Correct answer", options=list(range(len(new_opts))),
                    format_func=lambda i, opts=new_opts: opts[i], index=q["answer_index"], key=f"{q['id']}_ans"
                )
                new_expl = st.text_area("Explanation", value=q.get("explanation", ""), key=f"{q['id']}_expl")
                save_col, del_col = st.columns(2)
                with save_col:
                    save = st.form_submit_button("💾 Save changes", use_container_width=True)
                with del_col:
                    delete = st.form_submit_button("🗑️ Delete question", use_container_width=True)
            if save:
                bank.update_question(
                    f_cat, f_diff, q["id"],
                    question=new_text, options=new_opts, answer_index=new_answer, explanation=new_expl,
                )
                st.success("Question updated.")
                st.rerun()
            if delete:
                bank.delete_question(f_cat, f_diff, q["id"])
                st.warning("Question deleted.")
                st.rerun()

with tab_add:
    categories = bank.categories()
    with st.form("add_question_form", clear_on_submit=True):
        a_cat = st.selectbox("Category", categories, key="add_cat")
        a_diff = st.selectbox("Difficulty", ["Easy", "Medium", "Hard"], key="add_diff")
        a_text = st.text_area("Question text", key="add_q_text")
        a_opts = [st.text_input(f"Option {i+1}", key=f"add_q_opt{i}") for i in range(4)]
        a_answer = st.selectbox("Correct option number", [1, 2, 3, 4], key="add_q_answer") - 1
        a_expl = st.text_area("Explanation (optional)", key="add_q_expl")
        add_submit = st.form_submit_button("➕ Add question", use_container_width=False)
    if add_submit:
        if not a_text.strip() or any(not o.strip() for o in a_opts):
            st.error("Please fill in the question text and all four options.")
        else:
            bank.add_question(a_cat, a_diff, a_text.strip(), [o.strip() for o in a_opts], a_answer, a_expl.strip())
            st.success("Question added successfully.")

with tab_categories:
    st.write("Existing categories:", ", ".join(bank.categories()))
    with st.form("add_category_form", clear_on_submit=True):
        new_cat_name = st.text_input("New category name", key="add_cat_name")
        add_cat_submit = st.form_submit_button("➕ Add category")
    if add_cat_submit:
        if not new_cat_name.strip():
            st.error("Category name cannot be empty.")
        elif new_cat_name.strip() in bank.categories():
            st.warning("That category already exists.")
        else:
            bank.add_category(new_cat_name.strip())
            st.success(f"Category '{new_cat_name.strip()}' added.")
            st.rerun()

with tab_users:
    st.markdown("###### Registered Users")
    users = db.get_all_users()
    if users:
        udf = pd.DataFrame(users)
        udf["avg_percentage"] = udf["avg_percentage"].round(1)
        udf.columns = ["ID", "Name", "Joined", "Quizzes Taken", "Avg %"]
        st.dataframe(udf, use_container_width=True, hide_index=True)

        st.markdown("###### 🗑️ Delete a User")
        st.caption("This also permanently deletes that user's quiz history and leaderboard entries.")
        user_options = {f"{u['name']} (ID {u['id']})": u["id"] for u in users}
        del_col1, del_col2 = st.columns([2, 1])
        with del_col1:
            selected_label = st.selectbox("Select user", list(user_options.keys()), key="del_user_select")
        with del_col2:
            st.write("")
            st.write("")
            request_delete = st.button("🗑️ Delete user", key="request_delete_user")

        if request_delete:
            st.session_state["confirm_delete_user_id"] = user_options[selected_label]
            st.session_state["confirm_delete_user_name"] = selected_label.split(" (ID")[0]

        if st.session_state.get("confirm_delete_user_id") is not None:
            uname = st.session_state["confirm_delete_user_name"]
            st.warning(f"Are you sure you want to permanently delete **{uname}** and all their quiz history?")
            conf_col, canc_col = st.columns(2)
            with conf_col:
                if st.button("Yes, delete permanently", key="confirm_delete_user_btn", use_container_width=True):
                    db.delete_user(st.session_state["confirm_delete_user_id"])
                    st.session_state["confirm_delete_user_id"] = None
                    st.success(f"Deleted {uname}.")
                    st.rerun()
            with canc_col:
                if st.button("Cancel", key="cancel_delete_user_btn", use_container_width=True):
                    st.session_state["confirm_delete_user_id"] = None
                    st.rerun()
    else:
        st.info("No users yet.")

    st.markdown("###### Global Leaderboard (Top 25)")
    lb = db.get_leaderboard(limit=25)
    if lb:
        st.dataframe(pd.DataFrame(lb), use_container_width=True, hide_index=True)
    else:
        st.info("No quiz attempts recorded yet.")

with tab_export:
    all_history = db.get_all_history()
    if not all_history:
        st.info("No quiz history to export yet.")
    else:
        df = pd.DataFrame(all_history)
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            "⬇️ Download all quiz results as CSV",
            data=csv,
            file_name="quiznest_results_export.csv",
            mime="text/csv",
        )
        st.dataframe(df, use_container_width=True, hide_index=True)
