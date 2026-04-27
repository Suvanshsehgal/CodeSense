import streamlit as st


def sidebar():
    st.sidebar.markdown(
        """
<div style="
    padding: 16px 0 12px 0;
    border-bottom: 1px solid #30363d;
    margin-bottom: 16px;
">
    <div style="
        font-family: 'JetBrains Mono', monospace;
        font-size: 16px;
        font-weight: 600;
        color: #e6edf3;
        display: flex;
        align-items: center;
        gap: 8px;
    ">
        <span>⚙️</span>
        <span>Settings</span>
    </div>
</div>
""",
        unsafe_allow_html=True,
    )

    st.sidebar.markdown(
        """
<div style="
    font-family: 'JetBrains Mono', monospace;
    font-size: 10px;
    color: #8b949e;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-bottom: 8px;
">Input Source</div>
""",
        unsafe_allow_html=True,
    )

    option = st.sidebar.radio(
        "Input Type", ["ZIP Upload", "GitHub Link"], label_visibility="collapsed"
    )
    return option


def render_readme_generator():
    """Render README generator section in sidebar"""
    st.sidebar.markdown(
        """
<div style="
    font-family: 'JetBrains Mono', monospace;
    font-size: 10px;
    color: #8b949e;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin: 24px 0 8px 0;
    padding-top: 16px;
    border-top: 1px solid #30363d;
">Tools</div>
""",
        unsafe_allow_html=True,
    )

    if st.sidebar.button(
        "📝 Generate README", use_container_width=True, key="generate_readme_btn"
    ):
        return True
    return False
