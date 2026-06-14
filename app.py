import streamlit as st

st.set_page_config(
    page_title="AI Study Buddy",
    page_icon="🎓",
    layout="wide"
)

# Modern CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #111827 100%);
}

.main-title {
    text-align: center;
    font-size: 4rem;
    font-weight: 700;
    color: white;
    margin-bottom: 0;
}

.subtitle {
    text-align: center;
    color: #cbd5e1;
    font-size: 1.2rem;
    margin-bottom: 2rem;
}

.hero-card {
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 24px;
    padding: 25px;
    text-align: center;
    margin-bottom: 30px;
}

.hero-card h3 {
    color: white;
    margin-bottom: 10px;
}

.hero-card p {
    color: #cbd5e1;
}

.feature-card {
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 20px;
    padding: 25px;
    margin-bottom: 20px;
    color: white;
    text-align: center;
    transition: 0.3s ease;
}

.feature-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 12px 30px rgba(59,130,246,0.35);
}

.feature-icon {
    font-size: 2rem;
    margin-bottom: 10px;
}

.feature-title {
    font-size: 1.2rem;
    font-weight: 600;
}

.feature-desc {
    color: #cbd5e1;
    font-size: 0.95rem;
}

.success-box {
    background: rgba(16,185,129,0.15);
    border-left: 5px solid #10b981;
    border-radius: 15px;
    padding: 18px;
    color: white;
    text-align: center;
    font-size: 1rem;
    margin-top: 25px;
}

img {
    border-radius: 24px !important;
    box-shadow: 0 20px 40px rgba(0,0,0,0.4);
}

section[data-testid="stSidebar"] {
    background: #0f172a;
}

footer {visibility:hidden;}
#MainMenu {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown(
    "<h1 class='main-title'>🎓 AI Study Buddy</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p class='subtitle'>Learn Faster with Gemini AI</p>",
    unsafe_allow_html=True
)

# Hero Section
st.markdown("""
<div class="hero-card">
    <h3>🚀 Your Personal AI Learning Assistant</h3>
    <p>
        Explain concepts, summarize notes, generate quizzes,
        and create flashcards instantly using AI.
    </p>
</div>
""", unsafe_allow_html=True)

# Features
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📖</div>
        <div class="feature-title">Explain Difficult Topics</div>
        <div class="feature-desc">
            Get simple and detailed explanations for complex concepts.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📝</div>
        <div class="feature-title">Summarize Notes</div>
        <div class="feature-desc">
            Convert lengthy notes into concise study material.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">❓</div>
        <div class="feature-title">Generate Quizzes</div>
        <div class="feature-desc">
            Test your knowledge with AI-generated questions.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🧠</div>
        <div class="feature-title">Create Flashcards</div>
        <div class="feature-desc">
            Learn and revise quickly using smart flashcards.
        </div>
    </div>
    """, unsafe_allow_html=True)

# Banner Image
st.image(
    "https://images.unsplash.com/photo-1522202176988-66273c2fd55f",
    use_container_width=True
)

# Footer Message
st.markdown("""
<div class="success-box">
    ✅ Select a feature from the sidebar to start learning smarter.
</div>
""", unsafe_allow_html=True)