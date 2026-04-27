import streamlit as st
import os

st.set_page_config(
    page_title="RepoLens",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# GLOBAL STYLES
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@300;400;500;600&family=IBM+Plex+Sans:wght@300;400;500;600&display=swap');

:root {
    --bg:          #0a0c10;
    --bg-1:        #10141c;
    --bg-2:        #161b27;
    --bg-3:        #1c2333;
    --border:      #252d3d;
    --border-soft: #1c2333;
    --text:        #cdd9f5;
    --text-dim:    #6e7fa3;
    --text-muted:  #3a4560;
    --accent:      #4f8ef7;
    --accent-dim:  #1a2d54;
    --green:       #3ddc84;
    --green-dim:   #0d2e1e;
    --amber:       #f0b429;
    --red:         #f47067;
    --purple:      #a78bfa;
    --cyan:        #38bdf8;
    --mono:        'IBM Plex Mono', monospace;
    --sans:        'IBM Plex Sans', sans-serif;
}

html, body, [class*="css"] {
    font-family: var(--sans) !important;
    background: var(--bg) !important;
    color: var(--text) !important;
}

#MainMenu, footer, header, .stDeployButton,
[data-testid="stDecoration"] { display: none !important; }

.main .block-container {
    padding: 0 !important;
    max-width: 100% !important;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: var(--bg-1) !important;
    border-right: 1px solid var(--border) !important;
}
[data-testid="stSidebar"] * { color: var(--text) !important; }
[data-testid="stSidebar"] .stRadio label {
    font-family: var(--mono) !important;
    font-size: 12px !important;
    color: var(--text-dim) !important;
}
[data-testid="stSidebar"] .stRadio label:hover { color: var(--text) !important; }

/* ── Buttons ── */
.stButton > button {
    background: var(--bg-2) !important;
    border: 1px solid var(--border) !important;
    color: var(--text-dim) !important;
    font-family: var(--mono) !important;
    font-size: 12px !important;
    border-radius: 5px !important;
    padding: 6px 14px !important;
    transition: all 0.12s !important;
    box-shadow: none !important;
}
.stButton > button:hover {
    background: var(--bg-3) !important;
    border-color: var(--accent) !important;
    color: var(--text) !important;
}

button[kind="primary"] {
    background: var(--accent) !important;
    border: none !important;
    color: #fff !important;
    font-family: var(--mono) !important;
    font-weight: 600 !important;
    font-size: 12px !important;
    letter-spacing: 0.03em !important;
    box-shadow: 0 2px 16px rgba(79,142,247,0.25) !important;
}
button[kind="primary"]:hover {
    background: #6ba3f8 !important;
    box-shadow: 0 4px 20px rgba(79,142,247,0.35) !important;
    transform: translateY(-1px) !important;
}

/* ── Inputs ── */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
    background: var(--bg-2) !important;
    border: 1px solid var(--border) !important;
    color: var(--text) !important;
    font-family: var(--mono) !important;
    font-size: 13px !important;
    border-radius: 5px !important;
    padding: 8px 12px !important;
}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(79,142,247,0.12) !important;
    outline: none !important;
}

/* ── Number input ── */
.stNumberInput > div > div > input {
    background: var(--bg-2) !important;
    border: 1px solid var(--amber) !important;
    color: var(--amber) !important;
    font-family: var(--mono) !important;
    font-size: 18px !important;
    font-weight: 600 !important;
    border-radius: 5px !important;
    padding: 12px 16px !important;
    text-align: center !important;
    box-shadow: 0 0 0 3px rgba(240,180,41,0.08) !important;
}
.stNumberInput > div > div > input:focus {
    border-color: var(--amber) !important;
    box-shadow: 0 0 0 4px rgba(240,180,41,0.15) !important;
}
.stNumberInput button {
    background: var(--bg-3) !important;
    border: 1px solid var(--border) !important;
    color: var(--amber) !important;
    font-size: 16px !important;
    font-weight: 700 !important;
    border-radius: 4px !important;
}
.stNumberInput label {
    color: var(--amber) !important;
    font-family: var(--mono) !important;
    font-size: 11px !important;
    font-weight: 500 !important;
    letter-spacing: 0.06em !important;
    text-transform: uppercase !important;
}

/* ── Selectbox ── */
.stSelectbox > div > div {
    background: var(--bg-2) !important;
    border: 1px solid var(--border) !important;
    color: var(--text) !important;
    border-radius: 5px !important;
}

/* ── Expander ── */
.streamlit-expanderHeader {
    background: var(--bg-1) !important;
    border: 1px solid var(--border) !important;
    border-radius: 5px !important;
    color: var(--text-dim) !important;
    font-family: var(--mono) !important;
    font-size: 12px !important;
}
.streamlit-expanderContent {
    background: var(--bg-1) !important;
    border: 1px solid var(--border) !important;
    border-top: none !important;
}

/* ── Toggle ── */
.stToggle > label { color: var(--text-dim) !important; font-size: 13px !important; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 5px; height: 5px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--border); border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: var(--text-muted); }

/* ── Alerts ── */
.stSuccess { background: var(--green-dim) !important; border-color: var(--green) !important; border-radius: 5px !important; }
.stError   { background: #2a1212 !important; border-color: var(--red) !important; border-radius: 5px !important; }
.stInfo    { background: var(--accent-dim) !important; border-color: var(--accent) !important; border-radius: 5px !important; }

/* ── Chat bubbles ── */
.chat-user {
    background: linear-gradient(135deg, var(--accent) 0%, #3a6fd8 100%);
    border-radius: 10px 10px 3px 10px;
    padding: 10px 14px;
    margin: 6px 0 4px auto;
    max-width: 82%;
    font-size: 13px;
    color: #fff;
    line-height: 1.6;
    display: block;
}

.chat-bot-wrapper {
    background: var(--bg-2);
    border: 1px solid var(--border);
    border-left: 2px solid var(--cyan);
    border-radius: 3px 10px 10px 10px;
    padding: 14px 16px;
    margin: 4px 0 8px 0;
    max-width: 90%;
    font-size: 13px;
    color: var(--text);
    line-height: 1.7;
}
.chat-bot-wrapper h2 {
    font-family: var(--mono);
    font-size: 14px;
    font-weight: 600;
    color: var(--cyan);
    margin: 14px 0 8px 0;
    padding-bottom: 5px;
    border-bottom: 1px solid var(--border-soft);
}
.chat-bot-wrapper h2:first-child { margin-top: 0; }
.chat-bot-wrapper h3 {
    font-family: var(--mono);
    font-size: 13px;
    font-weight: 600;
    color: var(--accent);
    margin: 10px 0 6px 0;
}
.chat-bot-wrapper p { margin: 6px 0; line-height: 1.7; }
.chat-bot-wrapper ul, .chat-bot-wrapper ol { margin: 6px 0; padding-left: 22px; }
.chat-bot-wrapper li { margin: 3px 0; line-height: 1.6; }
.chat-bot-wrapper strong { color: var(--amber); font-weight: 600; }
.chat-bot-wrapper code {
    font-family: var(--mono);
    background: var(--bg-3);
    padding: 2px 6px;
    border-radius: 3px;
    font-size: 12px;
    color: var(--cyan);
    border: 1px solid var(--border-soft);
}
.chat-bot-wrapper pre {
    background: var(--bg-3);
    border: 1px solid var(--border);
    border-radius: 5px;
    padding: 12px;
    margin: 8px 0;
    overflow-x: auto;
}
.chat-bot-wrapper pre code {
    background: transparent;
    padding: 0;
    border: none;
    color: var(--text);
    font-size: 12px;
}

/* ── Insight cards ── */
.insight-card {
    background: var(--bg-2);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 12px 14px;
    margin-bottom: 8px;
    font-size: 13px;
}
.insight-card h4 {
    color: var(--text-muted);
    margin: 0 0 8px 0;
    font-size: 10px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    font-family: var(--mono);
}
.insight-card p { margin: 0; color: var(--text-dim); font-size: 12px; line-height: 1.6; }

.complexity-badge {
    display: inline-block;
    padding: 1px 8px;
    border-radius: 8px;
    font-size: 10px;
    font-weight: 600;
    letter-spacing: 0.04em;
    font-family: var(--mono);
}
.complexity-low    { background: var(--green-dim); color: var(--green); border: 1px solid #1a4728; }
.complexity-medium { background: var(--accent-dim); color: #79c0ff; border: 1px solid #1f3a6e; }
.complexity-high   { background: #2a1212; color: var(--red); border: 1px solid #4a1a1a; }

/* ── Q&A bubbles ── */
.qa-user {
    background: var(--accent-dim);
    border: 1px solid #1f3a6e;
    border-radius: 6px 6px 2px 6px;
    padding: 7px 11px;
    margin: 5px 0;
    font-size: 12px;
    color: #79c0ff;
    font-family: var(--mono);
}
.qa-bot {
    background: var(--bg-2);
    border: 1px solid var(--border);
    border-left: 2px solid var(--cyan);
    border-radius: 2px 6px 6px 6px;
    padding: 10px 12px;
    margin: 3px 0 8px 0;
    font-size: 12px;
    color: var(--text);
    line-height: 1.65;
}
.qa-bot code { font-family: var(--mono); background: var(--bg-3); padding: 2px 5px; border-radius: 3px; font-size: 11px; color: var(--cyan); }
.qa-bot strong { color: var(--amber); font-weight: 600; }
.qa-bot ul, .qa-bot ol { margin: 5px 0; padding-left: 18px; }
.qa-bot li { margin: 2px 0; }

/* ── File tag ── */
.file-tag {
    display: inline-block;
    background: var(--bg-2);
    border: 1px solid var(--border);
    border-radius: 4px;
    padding: 2px 7px;
    margin: 2px 2px;
    font-family: var(--mono);
    font-size: 11px;
    color: var(--text-dim);
}

/* ── Divider ── */
.vsc-divider { height: 1px; background: var(--border-soft); margin: 10px 0; }

/* ── Step badge ── */
.step-badge {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 20px; height: 20px;
    border-radius: 50%;
    background: var(--accent);
    color: #fff;
    font-size: 10px;
    font-weight: 700;
    margin-right: 8px;
    flex-shrink: 0;
}

[data-testid="column"] > div:first-child { padding: 0 4px !important; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# IMPORTS
# ─────────────────────────────────────────────
from app.components.sidebar import sidebar, render_readme_generator
from app.components.uploader import uploader
from app.components.code_viewer import display_code
from app.components.file_explorer import render_file_explorer

from backend.ingestion.router import handle_input
from backend.processing.loader import process_repo, load_repo_files
from backend.embeddings.embedder import Embedder
from backend.vectorstore.vectordb import VectorDB
from backend.analysis.importance import get_importance_lines, get_importance_stats
from backend.rag.pipeline import RAGPipeline
from backend.readme.generator import ReadmeGenerator


# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────

def _step_html(n: int, label: str) -> str:
    return f"""
<div style="display:flex;align-items:center;padding:5px 0;
    font-family:var(--mono);font-size:12px;color:var(--text-dim)">
    <span class="step-badge">{n}</span>{label}
</div>"""


def _empty_state(icon: str, title: str, subtitle: str) -> None:
    st.markdown(f"""
<div style="text-align:center;padding:80px 40px;color:var(--text-muted)">
    <div style="font-size:44px;margin-bottom:16px;opacity:0.4">{icon}</div>
    <div style="font-family:var(--mono);font-size:15px;color:var(--text-dim);margin-bottom:6px">{title}</div>
    <div style="font-size:12px">{subtitle}</div>
</div>""", unsafe_allow_html=True)


def _complexity_label(pct_critical: float, pct_high: float) -> tuple[str, str]:
    score = pct_critical * 2 + pct_high
    if score > 30:   return "High",   "complexity-high"
    if score > 15:   return "Medium", "complexity-medium"
    return "Low", "complexity-low"


def _section_header(icon: str, label: str) -> None:
    st.markdown(f"""
<div style="background:var(--bg-1);border-bottom:1px solid var(--border);
    padding:7px 12px;font-family:var(--mono);font-size:10px;font-weight:600;
    color:var(--text-muted);text-transform:uppercase;letter-spacing:0.1em;margin-bottom:8px">
    {icon}&nbsp;&nbsp;{label}
</div>""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# CHAT MODE
# ─────────────────────────────────────────────

def _render_chat_mode() -> None:
    st.markdown("""
<div style="background:var(--bg-1);border:1px solid var(--border);border-radius:8px;
    padding:20px;margin:20px auto;max-width:1100px">
    <div style="padding:10px 0 14px;border-bottom:1px solid var(--border-soft);
        margin-bottom:16px;display:flex;align-items:center;gap:10px">
        <span style="font-size:18px">◈</span>
        <span style="font-family:var(--mono);font-size:14px;font-weight:600;color:var(--text)">
            Chat with Repository
        </span>
        <span style="background:var(--green-dim);color:var(--green);font-size:10px;
            padding:2px 10px;border-radius:8px;border:1px solid #1a4728;
            font-family:var(--mono);font-weight:600;margin-left:4px">
            RAG · Groq
        </span>
    </div>
</div>""", unsafe_allow_html=True)

    # Chat history
    with st.container():
        if not st.session_state.chat_history:
            _empty_state("◈", "Start a conversation", "Ask anything about the codebase…")
        else:
            for idx, msg in enumerate(st.session_state.chat_history):
                if msg["role"] == "user":
                    st.markdown(
                        f'<div class="chat-user">↑ &nbsp;{msg["content"]}</div>',
                        unsafe_allow_html=True,
                    )
                else:
                    edit_key = f"edit_mode_{idx}"
                    if edit_key not in st.session_state:
                        st.session_state[edit_key] = False

                    if st.session_state[edit_key]:
                        with st.container():
                            edited = st.text_area(
                                "Edit response",
                                value=msg["content"],
                                height=180,
                                key=f"edit_text_{idx}",
                                label_visibility="collapsed",
                            )
                            c1, c2 = st.columns(2)
                            if c1.button("Save", key=f"save_{idx}", use_container_width=True):
                                st.session_state.chat_history[idx]["content"] = edited
                                st.session_state[edit_key] = False
                                st.rerun()
                            if c2.button("Cancel", key=f"cancel_{idx}", use_container_width=True):
                                st.session_state[edit_key] = False
                                st.rerun()
                    else:
                        with st.container():
                            st.markdown('<div class="chat-bot-wrapper">', unsafe_allow_html=True)
                            st.markdown(msg["content"])
                            if st.button("✎ Edit", key=f"edit_btn_{idx}"):
                                st.session_state[edit_key] = True
                                st.rerun()
                            st.markdown("</div>", unsafe_allow_html=True)

    # Input row
    st.markdown('<div style="height:12px"></div>', unsafe_allow_html=True)
    col_input, col_send, col_clear = st.columns([6, 1, 1])

    with col_input:
        query = st.text_input(
            "query",
            placeholder="Ask about the codebase…",
            label_visibility="collapsed",
            key="chat_input",
        )
    with col_send:
        send = st.button("Send ↵", use_container_width=True, type="primary")
    with col_clear:
        if st.session_state.chat_history:
            if st.button("⌫ Clear", use_container_width=True):
                st.session_state.chat_history = []
                st.rerun()

    if send and query and query.strip():
        st.session_state.chat_history.append({"role": "user", "content": query.strip()})
        with st.spinner("Thinking…"):
            try:
                rag = RAGPipeline()
                answer, _ = rag.ask(query.strip(), st.session_state.chat_history)
                if not answer or not isinstance(answer, str):
                    answer = "Error: Invalid response format."
            except Exception as e:
                answer = f"⚠️ Error: {e}"
        st.session_state.chat_history.append({"role": "assistant", "content": answer})
        st.rerun()


# ─────────────────────────────────────────────
# INSIGHTS PANEL
# ─────────────────────────────────────────────

def _render_insights_panel(file_path: str, code: str, lines: list) -> None:
    try:
        from backend.rag.pipeline import RAGPipeline
        _rag_ok = True
    except ImportError:
        _rag_ok = False

    stats     = get_importance_stats(lines)
    file_name = os.path.basename(file_path)
    file_size = os.path.getsize(file_path) if os.path.exists(file_path) else 0
    size_str  = f"{file_size / 1024:.1f} KB" if file_size > 1024 else f"{file_size} B"
    complexity, badge_cls = _complexity_label(stats["pct"]["CRITICAL"], stats["pct"]["HIGH"])

    # File info
    st.markdown(f"""
<div class="insight-card">
    <h4>File</h4>
    <div style="font-family:var(--mono);font-size:12px;color:var(--text);
        font-weight:500;margin-bottom:6px">{file_name}</div>
    <div style="font-size:11px;color:var(--text-dim);display:flex;gap:8px;
        align-items:center;flex-wrap:wrap">
        <span>{size_str}</span>
        <span style="color:var(--border)">·</span>
        <span>{stats['total']} lines</span>
        <span style="color:var(--border)">·</span>
        <span class="complexity-badge {badge_cls}">{complexity}</span>
    </div>
</div>""", unsafe_allow_html=True)

    # Distribution bars
    bars = [
        ("CRITICAL", stats["pct"]["CRITICAL"], "#f47067"),
        ("HIGH",     stats["pct"]["HIGH"],     "#38bdf8"),
        ("MEDIUM",   stats["pct"]["MEDIUM"],   "#4f8ef7"),
        ("LOW",      stats["pct"]["LOW"],      "#3a4560"),
    ]
    bars_html = '<div class="insight-card"><h4>Distribution</h4>'
    for label, pct, color in bars:
        count = stats["counts"][label]
        bars_html += f"""
<div style="display:flex;align-items:center;gap:8px;margin:5px 0">
    <span style="width:50px;font-size:10px;color:var(--text-muted);font-family:var(--mono)">{label}</span>
    <div style="flex:1;background:var(--bg-3);border-radius:2px;height:4px">
        <div style="width:{pct}%;background:{color};height:4px;border-radius:2px"></div>
    </div>
    <span style="width:26px;font-size:10px;color:var(--text-dim);text-align:right;font-family:var(--mono)">{count}</span>
</div>"""
    bars_html += "</div>"
    st.markdown(bars_html, unsafe_allow_html=True)

    if not _rag_ok:
        st.markdown('<div class="insight-card"><p>RAG pipeline not available.</p></div>', unsafe_allow_html=True)
        return

    # Analysis buttons
    st.markdown('<div style="font-family:var(--mono);font-size:10px;font-weight:600;color:var(--text-muted);text-transform:uppercase;letter-spacing:0.1em;margin:10px 0 6px">AI Analysis</div>', unsafe_allow_html=True)
    col_a, col_b = st.columns(2)
    explain_clicked   = col_a.button("Explain", use_container_width=True, key="btn_explain")
    summarise_clicked = col_b.button("Summarise", use_container_width=True, key="btn_summarise")

    # Line number input
    st.markdown('<div style="height:6px"></div>', unsafe_allow_html=True)
    line_number = st.number_input(
        "Line to explain",
        min_value=1,
        max_value=max(len(lines), 1),
        value=1,
        step=1,
        key="line_number_input",
    )
    explain_line_clicked = st.button("⟶ Explain Line", use_container_width=True, key="btn_explain_line")

    # Build query
    query = None
    if explain_clicked:
        query = (
            f"Explain the purpose and architecture of {file_name}. "
            "What does this file do and what are the key functions/classes?"
        )
    elif summarise_clicked:
        query = (
            f"Summarise the core logic flow of {file_name} step by step, "
            "focusing on the most important parts."
        )
    elif explain_line_clicked:
        line_idx = int(line_number) - 1
        if 0 <= line_idx < len(lines):
            selected_line = lines[line_idx]["line"]
            ctx_start = max(0, line_idx - 5)
            ctx_end   = min(len(lines), line_idx + 6)
            context   = "\n".join(
                f"{lines[i]['lineno']}: {lines[i]['line']}"
                for i in range(ctx_start, ctx_end)
            )
            query = (
                f"Explain line {line_number} of {file_name}:\n\n"
                f"Line: {selected_line}\n\nContext:\n{context}\n\n"
                "What does this line do and how does it fit the surrounding code?"
            )

    if query:
        with st.spinner("Thinking…"):
            try:
                answer, _ = RAGPipeline().ask(query)
            except Exception as e:
                answer = f"⚠️ {e}"
        st.session_state["_insight_history"].append({"q": query, "a": answer})

    # Q&A history
    history = st.session_state.get("_insight_history", [])
    if history:
        st.markdown('<div class="vsc-divider"></div>', unsafe_allow_html=True)
        for item in reversed(history[-3:]):
            short_q = item["q"][:65] + "…" if len(item["q"]) > 65 else item["q"]
            st.markdown(f'<div class="qa-user">{short_q}</div>', unsafe_allow_html=True)
            with st.container():
                st.markdown(f'<div class="qa-bot">', unsafe_allow_html=True)
                st.markdown(item["a"])
                st.markdown("</div>", unsafe_allow_html=True)
        if st.button("Clear Q&A", key="clear_qa", use_container_width=True):
            st.session_state["_insight_history"] = []
            st.rerun()

    # Custom question
    st.markdown('<div class="vsc-divider"></div>', unsafe_allow_html=True)
    custom_q = st.text_input(
        "Custom question",
        placeholder="Ask about this file…",
        key="custom_insight_q",
        label_visibility="collapsed",
    )
    if st.button("Ask ↵", use_container_width=True, key="btn_ask_custom") and custom_q.strip():
        with st.spinner("Thinking…"):
            try:
                answer, _ = RAGPipeline().ask(custom_q)
            except Exception as e:
                answer = f"⚠️ {e}"
        st.session_state["_insight_history"].append({"q": custom_q, "a": answer})
        st.rerun()


# ─────────────────────────────────────────────
# LEARNING MODE
# ─────────────────────────────────────────────

def _render_learning_mode() -> None:
    repo_path = st.session_state.get("repo_path", "")
    col_explorer, col_viewer, col_insights = st.columns([1.7, 4.1, 2.2])

    with col_explorer:
        _section_header("◫", "Explorer")
        render_file_explorer(repo_path)

    with col_viewer:
        selected_file = st.session_state.get("selected_file", "")
        if not selected_file:
            _empty_state("◫", "Select a file to begin", "Code appears here with importance highlighting")
        else:
            cache_key = f"_lines_{selected_file}"
            if cache_key not in st.session_state:
                try:
                    with open(selected_file, "r", encoding="utf-8", errors="replace") as f:
                        code = f.read()
                    with st.spinner("Analysing…"):
                        lines = get_importance_lines(
                            code,
                            file_path=selected_file,
                            use_llm=st.session_state.get("use_llm_importance", False),
                        )
                    st.session_state[cache_key] = (code, lines)
                except OSError as e:
                    st.error(f"Cannot read file: {e}")
                    return
            else:
                code, lines = st.session_state[cache_key]

            file_name = os.path.basename(selected_file)
            display_code(lines, file_name=file_name, show_minimap=True, show_stats=True)

    with col_insights:
        _section_header("⚡", "Insights")
        selected_file = st.session_state.get("selected_file", "")
        if not selected_file:
            st.markdown("""
<div class="insight-card" style="margin-top:16px">
    <h4>How to use</h4>
    <p style="line-height:1.9">
        1 · Select a file in the explorer<br>
        2 · Review colour-coded importance<br>
        3 · Click <b style="color:var(--text)">Explain</b> or <b style="color:var(--text)">Summarise</b><br>
        4 · Enter a line number for line-level analysis<br>
        5 · Ask custom questions below
    </p>
</div>""", unsafe_allow_html=True)
        else:
            cache_key = f"_lines_{selected_file}"
            if cache_key in st.session_state:
                code, lines = st.session_state[cache_key]
                _render_insights_panel(selected_file, code, lines)
            else:
                st.info("Loading…")

    st.markdown('<div style="height:20px"></div>', unsafe_allow_html=True)
    with st.expander("⚙ Viewer Settings", expanded=False):
        st.session_state["use_llm_importance"] = st.toggle(
            "Use LLM for deeper importance analysis (slower, cached per file)",
            value=st.session_state.get("use_llm_importance", False),
        )
        st.markdown('<div style="height:6px"></div>', unsafe_allow_html=True)
        if st.button("Clear analysis cache", key="clear_cache"):
            keys_to_del = [k for k in st.session_state if k.startswith("_lines_")]
            for k in keys_to_del:
                del st.session_state[k]
            st.success(f"Cleared {len(keys_to_del)} cached file analyses.")
            st.rerun()


# ─────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────
_defaults = {
    "repo_processed":     False,
    "vectordb_ready":     False,
    "chat_history":       [],
    "repo_path":          None,
    "selected_file":      None,
    "selected_line":      0,
    "use_llm_importance": False,
    "_insight_history":   [],
    "start_processing":   False,
}
for key, val in _defaults.items():
    if key not in st.session_state:
        st.session_state[key] = val


# ─────────────────────────────────────────────
# TOP BAR
# ─────────────────────────────────────────────
st.markdown("""
<div style="background:var(--bg-1);border-bottom:1px solid var(--border);
    padding:10px 24px;display:flex;align-items:center;gap:14px;
    position:sticky;top:0;z-index:999">
    <span style="font-family:var(--mono);font-size:18px;color:var(--accent)">◈</span>
    <span style="font-family:var(--mono);font-size:14px;font-weight:500;
        color:var(--text);letter-spacing:0.02em">RepoLens</span>
    <span style="background:var(--accent);color:#fff;font-size:10px;font-weight:600;
        padding:1px 8px;border-radius:8px;letter-spacing:0.06em;
        font-family:var(--mono)">v2.0</span>
    <div style="flex:1"></div>
    <span style="font-family:var(--mono);font-size:11px;color:var(--text-muted)">
        Groq · LlamaIndex · Streamlit
    </span>
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────
input_type = sidebar()

st.sidebar.markdown("""
<div style="font-family:var(--mono);font-size:10px;color:var(--text-muted);
    text-transform:uppercase;letter-spacing:0.1em;padding:12px 0 6px;
    border-top:1px solid var(--border-soft);margin-top:8px">Mode</div>
""", unsafe_allow_html=True)

mode = st.sidebar.radio(
    label="mode_select",
    options=["◈  Chat Mode", "◫  Learning Mode"],
    label_visibility="collapsed",
)
mode = "Chat Mode" if "Chat" in mode else "Learning Mode"

if st.session_state.repo_processed:
    repo_name = os.path.basename(str(st.session_state.repo_path).rstrip("/\\"))
    st.sidebar.markdown(f"""
<div style="background:var(--green-dim);border:1px solid #1a4728;border-radius:5px;
    padding:8px 12px;margin-top:14px;font-family:var(--mono);font-size:11px">
    <div style="color:var(--green);font-weight:600;margin-bottom:3px">● LOADED</div>
    <div style="color:var(--text-dim);overflow:hidden;text-overflow:ellipsis;
        white-space:nowrap" title="{repo_name}">{repo_name}</div>
</div>""", unsafe_allow_html=True)
else:
    st.sidebar.markdown("""
<div style="background:var(--bg-2);border:1px solid var(--border);border-radius:5px;
    padding:8px 12px;margin-top:14px;font-family:var(--mono);font-size:11px;
    color:var(--text-muted)">● NO REPO LOADED</div>""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# README GENERATOR
# ─────────────────────────────────────────────
if st.session_state.repo_processed:
    if render_readme_generator():
        with st.spinner("Generating README…"):
            try:
                generator = ReadmeGenerator()
                readme_content = generator.generate_readme(st.session_state.repo_path)
                success, result = generator.save_readme(st.session_state.repo_path, readme_content)
                if success:
                    st.sidebar.success(f"README saved: {os.path.basename(result)}")
                    with st.sidebar.expander("Preview README", expanded=False):
                        st.markdown(readme_content[:500] + "…" if len(readme_content) > 500 else readme_content)
                else:
                    st.sidebar.error(f"Error: {result}")
            except Exception as e:
                st.sidebar.error(f"Error generating README: {e}")


# ─────────────────────────────────────────────
# INPUT
# ─────────────────────────────────────────────
repo_input = uploader(input_type)

should_show_process_btn = False
if repo_input:
    if input_type == "ZIP Upload" and repo_input.get("file"):
        should_show_process_btn = True
    elif input_type == "GitHub Link" and repo_input.get("url"):
        if repo_input.get("is_private"):
            should_show_process_btn = bool(repo_input.get("token", "").strip())
        else:
            should_show_process_btn = True

if should_show_process_btn and not st.session_state.repo_processed:
    st.markdown('<div style="height:16px"></div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("⟶ Start Processing Repository", use_container_width=True, type="primary"):
            st.session_state["start_processing"] = True
            st.rerun()


# ─────────────────────────────────────────────
# PROCESS REPO
# ─────────────────────────────────────────────
if repo_input and not st.session_state.repo_processed and st.session_state.get("start_processing", False):

    st.markdown("""
<div style="background:var(--accent-dim);border:1px solid #1f3a6e;border-radius:6px;
    padding:14px 18px;margin:12px 0;font-family:var(--mono);font-size:12px;color:#79c0ff">
    ⟶ &nbsp;Initialising repository pipeline…
</div>""", unsafe_allow_html=True)

    with st.spinner(""):
        st.markdown(_step_html(1, "Cloning / locating repository…"), unsafe_allow_html=True)
        repo_path = handle_input(input_type, repo_input)

    if not repo_path:
        st.error("Could not process repository. Check the URL or path.")
        st.stop()

    st.session_state.repo_path = repo_path
    st.markdown(_step_html(2, "Discovering files…"), unsafe_allow_html=True)
    files = load_repo_files(repo_path)

    with st.expander(f"{len(files)} files discovered", expanded=False):
        tags_html = "".join(
            f'<span class="file-tag">{os.path.basename(f["path"])}</span>'
            for f in files[:60]
        )
        if len(files) > 60:
            tags_html += f'<span class="file-tag" style="color:var(--text-muted)">+{len(files)-60} more</span>'
        st.markdown(tags_html, unsafe_allow_html=True)

    with st.spinner(""):
        st.markdown(_step_html(3, "Chunking source files…"), unsafe_allow_html=True)
        chunks = process_repo(repo_path)

    with st.spinner(""):
        st.markdown(_step_html(4, "Generating embeddings…"), unsafe_allow_html=True)
        embedder   = Embedder()
        texts      = [c["chunk"] for c in chunks]
        metadatas  = [{"file": c["file"]} for c in chunks]
        embeddings = embedder.embed(texts)

    with st.spinner(""):
        st.markdown(_step_html(5, "Indexing into vector store…"), unsafe_allow_html=True)
        vectordb = VectorDB()
        vectordb.add_embeddings(embeddings, texts, metadatas)

    st.session_state.repo_processed = True
    st.session_state.vectordb_ready = True

    st.markdown(f"""
<div style="background:var(--green-dim);border:1px solid #1a4728;border-radius:6px;
    padding:14px 18px;margin:12px 0;display:flex;align-items:center;gap:12px">
    <span style="font-size:18px">✓</span>
    <div>
        <div style="font-family:var(--mono);font-size:13px;font-weight:600;color:var(--green)">
            Repository ready
        </div>
        <div style="font-size:11px;color:var(--text-dim);margin-top:2px">
            {len(chunks)} chunks indexed · {len(files)} files
        </div>
    </div>
</div>""", unsafe_allow_html=True)
    st.rerun()


# ─────────────────────────────────────────────
# RENDER MODES
# ─────────────────────────────────────────────
if mode == "Chat Mode":
    if not st.session_state.vectordb_ready:
        _empty_state("◈", "No repository loaded", "Upload or clone a repo using the sidebar to start chatting.")
    else:
        _render_chat_mode()

elif mode == "Learning Mode":
    if not st.session_state.repo_processed:
        _empty_state("◫", "No repository loaded", "Upload or clone a repo to explore it in Learning Mode.")
    else:
        _render_learning_mode()