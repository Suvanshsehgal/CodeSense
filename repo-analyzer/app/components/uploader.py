import streamlit as st

def uploader(input_type):
    if input_type == "ZIP Upload":
        st.markdown("""
<div style="
    background: #161b22;
    border: 1px solid #30363d;
    border-radius: 8px;
    padding: 16px;
    margin-bottom: 16px;
">
    <div style="
        font-family: 'JetBrains Mono', monospace;
        font-size: 11px;
        font-weight: 600;
        color: #8b949e;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        margin-bottom: 12px;
    ">📦 Upload Repository ZIP</div>
</div>
""", unsafe_allow_html=True)
        file = st.file_uploader("Upload ZIP", type=["zip"], label_visibility="collapsed")
        return {"type": "zip", "file": file, "token": None}

    elif input_type == "GitHub Link":
        st.markdown("""
<div style="
    background: #161b22;
    border: 1px solid #30363d;
    border-radius: 8px;
    padding: 16px;
    margin-bottom: 16px;
">
    <div style="
        font-family: 'JetBrains Mono', monospace;
        font-size: 11px;
        font-weight: 600;
        color: #8b949e;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        margin-bottom: 12px;
    ">🔗 GitHub Repository</div>
</div>
""", unsafe_allow_html=True)
        
        url = st.text_input(
            "GitHub URL",
            placeholder="https://github.com/username/repository",
            help="Enter the full GitHub repository URL",
            label_visibility="collapsed"
        )
        
        if url:
            st.markdown('<div style="height:12px"></div>', unsafe_allow_html=True)
            
            # Private repo toggle
            is_private = st.checkbox("🔒 Private Repository (requires token)", value=False)
            
            token = None
            if is_private:
                st.markdown("""
<div style="
    background: #0c2030;
    border: 1px solid #1f4a6e;
    border-radius: 6px;
    padding: 12px;
    margin: 8px 0;
    font-size: 11px;
    color: #79c0ff;
    font-family: 'Inter', sans-serif;
">
    ℹ️ Generate a Personal Access Token from GitHub Settings → Developer Settings → Personal Access Tokens
</div>
""", unsafe_allow_html=True)
                token = st.text_input(
                    "GitHub Token",
                    type="password",
                    placeholder="ghp_xxxxxxxxxxxxxxxxxxxx",
                    help="Your GitHub Personal Access Token",
                    label_visibility="collapsed"
                )
            
            return {"type": "github", "url": url, "token": token, "is_private": is_private}
        
        return None