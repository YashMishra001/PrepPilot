import streamlit as st
from gemini_helper import get_response

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Explain Concepts",
    page_icon="📖",
    layout="wide"
)

# ---------- CUSTOM CSS ----------
st.markdown("""
<style>
.main-header{
    text-align:center;
    padding:20px;
    border-radius:20px;
    background:linear-gradient(135deg,#2563eb,#7c3aed);
    color:white;
    margin-bottom:25px;
}

.main-header h1{
    margin:0;
    font-size:2.5rem;
}

.main-header p{
    margin-top:8px;
    opacity:0.9;
}

.input-card{
    background:rgba(255,255,255,0.05);
    padding:25px;
    border-radius:20px;
    border:1px solid rgba(255,255,255,0.1);
    margin-bottom:20px;
}

.response-card{
    background:rgba(255,255,255,0.06);
    padding:25px;
    border-radius:20px;
    border-left:5px solid #3b82f6;
    margin-top:20px;
}

.stButton > button{
    width:100%;
    background:linear-gradient(135deg,#2563eb,#7c3aed);
    color:white;
    border:none;
    border-radius:12px;
    height:50px;
    font-size:18px;
    font-weight:600;
}

.stButton > button:hover{
    transform:translateY(-2px);
    transition:0.3s;
}

.feature-box{
    background:rgba(37,99,235,0.1);
    border-radius:15px;
    padding:15px;
    text-align:center;
}
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.markdown("""
<div class="main-header">
    <h1>📖 Explain Concepts</h1>
    <p>Learn any topic with AI-powered explanations tailored to your level</p>
</div>
""", unsafe_allow_html=True)

# ---------- FEATURES ----------
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-box">
        🎯 Easy to Understand
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-box">
        📚 Real-Life Examples
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-box">
        🧠 AI-Powered Learning
    </div>
    """, unsafe_allow_html=True)

st.write("")

# ---------- INPUT SECTION ----------
st.markdown('<div class="input-card">', unsafe_allow_html=True)

topic = st.text_input(
    "📌 Enter Topic",
    placeholder="Example: Machine Learning, Photosynthesis, Blockchain..."
)

level = st.selectbox(
    "🎓 Select Difficulty Level",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)

st.markdown('</div>', unsafe_allow_html=True)

# ---------- BUTTON ----------
if st.button("🚀 Explain Now"):

    if not topic:
        st.warning("Please enter a topic.")
    else:

        prompt = f"""
        Explain {topic}
        for a {level} student.

        Use:
        - Simple language
        - Examples
        - Key points
        """

        with st.spinner("🤖 AI is preparing your explanation..."):
            response = get_response(prompt)

        st.markdown("""
        <div class="response-card">
            <h3>📘 Explanation</h3>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(response)