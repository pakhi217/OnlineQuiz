import os
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px

ASSETS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")


def load_css():
    css_path = os.path.join(ASSETS_DIR, "styles.css")
    if os.path.exists(css_path):
        with open(css_path, "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def format_time(seconds: int) -> str:
    seconds = max(0, int(seconds))
    m, s = divmod(seconds, 60)
    return f"{m:02d}:{s:02d}"


def performance_message(percentage: float) -> tuple:
    if percentage >= 90:
        return "Outstanding! You're a quiz master.", "🏆", "grade-excellent"
    if percentage >= 75:
        return "Great job! Strong performance.", "🌟", "grade-great"
    if percentage >= 50:
        return "Good effort! Room to grow.", "👍", "grade-good"
    if percentage >= 25:
        return "Keep practicing, you'll improve!", "💪", "grade-fair"
    return "Don't give up — try again!", "🌱", "grade-low"


def donut_chart(correct: int, incorrect: int):
    fig = go.Figure(data=[go.Pie(
        labels=["Correct", "Incorrect"],
        values=[correct, incorrect],
        hole=0.65,
        marker=dict(colors=["#6C63FF", "#2A2D3E"]),
        textinfo="label+percent",
        textfont=dict(color="#E8E8F0", size=13),
    )])
    fig.update_layout(
        showlegend=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=10, b=10, l=10, r=10),
        height=280,
        annotations=[dict(text=f"{correct}/{correct+incorrect}", x=0.5, y=0.5,
                           font=dict(size=22, color="#F4F4FA"), showarrow=False)],
    )
    return fig


def category_bar_chart(history_rows):
    from collections import defaultdict
    sums = defaultdict(list)
    for r in history_rows:
        sums[r["category"]].append(r["percentage"])
    categories = list(sums.keys())
    avgs = [round(sum(v) / len(v), 1) for v in sums.values()]

    fig = go.Figure(data=[go.Bar(
        x=categories, y=avgs,
        marker=dict(color="#6C63FF", line=dict(color="#8F7FFF", width=1)),
        text=[f"{a}%" for a in avgs], textposition="outside",
    )])
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#C9CAD9"),
        yaxis=dict(title="Avg %", range=[0, 105], gridcolor="rgba(255,255,255,0.08)"),
        xaxis=dict(title=""),
        margin=dict(t=20, b=10, l=10, r=10),
        height=300,
    )
    return fig


def score_history_line(history_rows):
    rows = list(reversed(history_rows))
    x = list(range(1, len(rows) + 1))
    y = [r["percentage"] for r in rows]

    fig = go.Figure(data=[go.Scatter(
        x=x, y=y, mode="lines+markers",
        line=dict(color="#6C63FF", width=3),
        marker=dict(size=8, color="#8F7FFF"),
        fill="tozeroy", fillcolor="rgba(108,99,255,0.12)",
    )])
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#C9CAD9"),
        yaxis=dict(title="Score %", range=[0, 105], gridcolor="rgba(255,255,255,0.08)"),
        xaxis=dict(title="Attempt #", gridcolor="rgba(255,255,255,0.05)"),
        margin=dict(t=20, b=10, l=10, r=10),
        height=300,
    )
    return fig


def render_sidebar():
    import streamlit as st
    from authentication import is_logged_in, logout_user

    with st.sidebar:
        st.markdown("""
        <div style="display:flex; align-items:center; gap:10px; margin-bottom:4px;">
            <div style="font-size:26px;">🧠</div>
            <div style="font-family:'Space Grotesk',sans-serif; font-weight:700; font-size:19px;">QuizNest</div>
        </div>
        <div style="color:var(--text-muted); font-size:12.5px; margin-bottom:14px;">
            Premium quiz experience
        </div>
        """, unsafe_allow_html=True)

        if is_logged_in():
            st.markdown(f"""
            <div class="glass-card" style="padding:12px 16px; margin-bottom:12px;">
                <div style="font-size:11px; color:var(--text-muted); text-transform:uppercase; letter-spacing:0.06em;">Signed in as</div>
                <div style="font-weight:700; font-size:15px;">{st.session_state['user_name']}</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button("🚪 Log out", use_container_width=True):
                logout_user()
                st.rerun()
        else:
            st.caption("Sign in from Home to start playing.")
        st.markdown("---")


def render_icon_metric(icon: str, label: str, value: str):
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-icon">{icon}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-label">{label}</div>
        </div>
    """, unsafe_allow_html=True)
