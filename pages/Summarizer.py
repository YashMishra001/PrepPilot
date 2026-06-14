import streamlit as st
from gemini_helper import get_response

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Notes Summarizer",
    page_icon="📝",
    layout="wide"
)

# ---------- CUSTOM CSS ----------
st.markdown("""
<style>

.main-header{
    text-align:center;
    padding:25px;
    border-radius:20px;
    background:linear-gradient(135deg,#0ea5e9,#2563eb);
    color:white;
    margin-bottom:25px;
}

.main-header h1{
    margin:0;
    font-size:2.7rem;
}

.main-header p{
    margin-top:10px;
    opacity:0.9;
}

.feature-card{
    background:rgba(255,255,255,0.06);
    padding:15px;
    border-radius:15px;
    text-align:center;
    border:1px solid rgba(255,255,255,0.08);
}

.editor-card{
    background:rgba(255,255,255,0.05);
    padding:25px;
    border-radius:20px;
    margin-top:20px;
    border:1px solid rgba(255,255,255,0.08);
}

.response-card{
    background:rgba(14,165,233,0.08);
    border-left:5px solid #0ea5e9;
    padding:25px;
    border-radius:20px;
    margin-top:25px;
}

.stTextArea textarea{
    border-radius:15px !important;
    font-size:16px !important;
}

.stButton > button{
    width:100%;
    height:55px;
    border:none;
    border-radius:15px;
    background:linear-gradient(135deg,#0ea5e9,#2563eb);
    color:white;
    font-size:18px;
    font-weight:600;
}

.stButton > button:hover{
    transform:translateY(-2px);
    transition:0.3s;
}

</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.markdown("""
<div class="main-header">
    <h1>📝 Notes Summarizer</h1>
    <p>Turn lengthy notes into concise and organized study material</p>
</div>
""", unsafe_allow_html=True)

# ---------- FEATURES ----------
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        📄 Short Summary
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        📌 Key Points
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        📚 Important Definitions
    </div>
    """, unsafe_allow_html=True)

# ---------- INPUT SECTION ----------
st.markdown('<div class="editor-card">', unsafe_allow_html=True)

notes = st.text_area(
    "📋 Paste Your Notes",
    placeholder="Paste lecture notes, textbook content, articles, or study material here...",
    height=320
)

st.markdown('</div>', unsafe_allow_html=True)

# ---------- BUTTON ----------
if st.button("🚀 Generate Summary"):

    if not notes.strip():
        st.warning("Please paste some notes first.")
    else:

        prompt = f"""
        Summarize these notes:

        {notes}

        Create:
        - Short Summary
        - Key Points
        - Important Definitions
        """

        with st.spinner("🤖 Analyzing and summarizing notes..."):
            result = get_response(prompt)

        st.markdown("""
        <div class="response-card">
            <h3>📄 Summary Results</h3>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(result)