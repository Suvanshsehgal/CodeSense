"""
file_explorer.py — VS Code-style file tree with icons, collapse/expand,
                   file-type badges, and smooth active-state highlighting.
"""

from __future__ import annotations
import os
import streamlit as st

# --------------------------------------------------------------------------- #
# File-type icon map                                                            #
# --------------------------------------------------------------------------- #

_EXT_ICONS: dict[str, str] = {
    ".py":    "🐍",
    ".js":    "🟨",
    ".ts":    "🔷",
    ".tsx":   "⚛️",
    ".jsx":   "⚛️",
    ".java":  "☕",
    ".cpp":   "⚙️",
    ".c":     "⚙️",
    ".h":     "📋",
    ".go":    "🐹",
    ".rs":    "🦀",
    ".rb":    "💎",
    ".php":   "🐘",
    ".cs":    "🔵",
    ".html":  "🌐",
    ".css":   "🎨",
    ".scss":  "🎨",
    ".json":  "📦",
    ".yaml":  "📄",
    ".yml":   "📄",
    ".md":    "📝",
    ".txt":   "📄",
    ".sh":    "💻",
    ".env":   "🔐",
    ".sql":   "🗄️",
    ".toml":  "⚙️",
    ".xml":   "📋",
    ".kt":    "🟣",
    ".swift": "🍎",
    ".r":     "📊",
    ".ipynb": "📓",
}

_SUPPORTED_EXTENSIONS = set(_EXT_ICONS.keys())

# Folders to skip entirely
_SKIP_DIRS = {
    "__pycache__", ".git", ".github", "node_modules", ".venv", "venv",
    "env", ".env", "dist", "build", ".idea", ".vscode", ".mypy_cache",
    ".pytest_cache", "eggs", "*.egg-info",
}

# --------------------------------------------------------------------------- #
# CSS — injected once per session                                               #
# --------------------------------------------------------------------------- #

_EXPLORER_CSS = """
<style>
/* ── Explorer container ──────────────────────────────────────────────── */
.explorer-root {
    background: #1e1e1e;
    border-right: 1px solid #3c3c3c;
    padding: 0;
    font-family: 'Cascadia Code', 'Fira Code', 'Consolas', monospace;
    font-size: 13px;
    user-select: none;
    min-height: 80vh;
}

/* ── Section header ──────────────────────────────────────────────────── */
.explorer-header {
    background: #252526;
    color: #bbbbbb;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    padding: 8px 12px 8px 16px;
    border-bottom: 1px solid #3c3c3c;
    display: flex;
    align-items: center;
    gap: 6px;
}

/* ── Tree rows ───────────────────────────────────────────────────────── */
.tree-folder, .tree-file {
    display: flex;
    align-items: center;
    padding: 2px 0;
    cursor: pointer;
    border-radius: 3px;
    margin: 1px 4px;
    transition: background 0.08s;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    color: #cccccc;
}
.tree-folder:hover, .tree-file:hover {
    background: #2a2d2e;
}
.tree-file.active {
    background: #094771 !important;
    color: #ffffff;
}
.tree-folder { color: #e8c07d; font-weight: 500; }
.tree-file   { color: #cccccc; }

/* ── Icons ───────────────────────────────────────────────────────────── */
.icon { margin-right: 5px; font-size: 13px; }

/* ── Indent guides ───────────────────────────────────────────────────── */
.indent-guide {
    display: inline-block;
    width: 16px;
    border-left: 1px solid #3c3c3c;
    height: 20px;
    margin-right: 0;
    flex-shrink: 0;
}

/* ── Streamlit button overrides (make buttons look like tree rows) ─── */
div[data-testid="stVerticalBlock"] .stButton > button {
    background: transparent !important;
    border: none !important;
    padding: 2px 8px !important;
    text-align: left !important;
    width: 100% !important;
    color: #cccccc !important;
    font-family: 'Cascadia Code', 'Fira Code', Consolas, monospace !important;
    font-size: 12px !important;
    border-radius: 3px !important;
    white-space: nowrap !important;
    overflow: hidden !important;
    text-overflow: ellipsis !important;
    line-height: 1.5 !important;
    box-shadow: none !important;
    transition: background 0.08s !important;
}
div[data-testid="stVerticalBlock"] .stButton > button:hover {
    background: #2a2d2e !important;
    color: #ffffff !important;
}
</style>
"""


def _inject_css():
    if not st.session_state.get("_explorer_css_injected"):
        st.markdown(_EXPLORER_CSS, unsafe_allow_html=True)
        st.session_state["_explorer_css_injected"] = True


# --------------------------------------------------------------------------- #
# Tree builder                                                                  #
# --------------------------------------------------------------------------- #

def _build_tree(repo_path: str) -> dict:
    """
    Build a nested dict representing the file tree.
    {"__files__": [...], "subdir": {...}, ...}
    """
    tree: dict = {"__files__": [], "__path__": repo_path}

    for root, dirs, files in os.walk(repo_path):
        # Skip unwanted dirs in-place (modifies dirs so os.walk won't recurse)
        dirs[:] = sorted([d for d in dirs if d not in _SKIP_DIRS and not d.startswith(".")])
        files = sorted(files)

        rel = os.path.relpath(root, repo_path)
        node = tree
        if rel != ".":
            for part in rel.split(os.sep):
                node = node.setdefault(part, {"__files__": [], "__path__": os.path.join(repo_path, rel)})

        for f in files:
            ext = os.path.splitext(f)[1].lower()
            if ext in _SUPPORTED_EXTENSIONS:
                node["__files__"].append({
                    "name": f,
                    "path": os.path.join(root, f),
                    "ext":  ext,
                    "icon": _EXT_ICONS.get(ext, "📄"),
                })

    return tree


def _render_node(node: dict, depth: int = 0, parent_key: str = "root"):
    """Recursively render tree nodes as Streamlit buttons."""
    selected = st.session_state.get("selected_file", "")

    indent = "　" * depth   # em-space for visual indentation

    # ── Sub-directories first ────────────────────────────────────────────────
    for key, child in sorted(node.items()):
        if key.startswith("__"):
            continue
        folder_state_key = f"folder_open_{parent_key}_{key}"
        is_open = st.session_state.get(folder_state_key, depth < 1)

        arrow = "▾" if is_open else "▸"
        label = f"{indent}{arrow} 📂 {key}"

        if st.button(label, key=f"folder_btn_{parent_key}_{key}"):
            st.session_state[folder_state_key] = not is_open
            st.rerun()

        if is_open:
            _render_node(child, depth + 1, parent_key=f"{parent_key}_{key}")

    # ── Files ────────────────────────────────────────────────────────────────
    for f in node.get("__files__", []):
        is_active = f["path"] == selected
        prefix = "→ " if is_active else "   "
        label = f"{indent}{prefix}{f['icon']} {f['name']}"

        if st.button(label, key=f"file_{f['path']}"):
            st.session_state.selected_file = f["path"]
            # Clear any cached analysis when switching files
            st.session_state.pop("_last_analyzed_file", None)
            st.rerun()


# --------------------------------------------------------------------------- #
# Public API                                                                   #
# --------------------------------------------------------------------------- #

def render_file_explorer(repo_path: str) -> None:
    """
    Render the full VS Code-style file explorer.
    Call this inside the left column of Learning Mode.
    """
    _inject_css()

    st.markdown(
        '<div class="explorer-header">📁 &nbsp;EXPLORER</div>',
        unsafe_allow_html=True,
    )

    if not repo_path or not os.path.isdir(repo_path):
        st.warning("No repository loaded.")
        return

    # Cache tree structure so it isn't rebuilt on every widget interaction
    tree_key = f"_file_tree_{repo_path}"
    if tree_key not in st.session_state:
        st.session_state[tree_key] = _build_tree(repo_path)

    tree = st.session_state[tree_key]

    # Show repo name as root label
    repo_name = os.path.basename(repo_path.rstrip("/\\")) or repo_path
    st.markdown(
        f'<div style="padding:6px 12px;color:#e8c07d;font-size:12px;'
        f'font-weight:700;letter-spacing:0.05em;">▾ {repo_name.upper()}</div>',
        unsafe_allow_html=True,
    )

    _render_node(tree)