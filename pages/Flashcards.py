import streamlit as st
import json
import re
from gemini_helper import get_response

# -----------------------------------
# Page Config
# -----------------------------------
st.set_page_config(
    page_title="AI Flashcards",
    page_icon="🧠",
    layout="wide"
)

# -----------------------------------
# Modern CSS
# -----------------------------------
st.markdown("""
<style>

.main-title{
    text-align:center;
    font-size:3.8rem;
    font-weight:800;
    background:linear-gradient(90deg,#60a5fa,#a855f7);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
    margin-bottom:0;
}

.subtitle{
    text-align:center;
    color:#94a3b8;
    font-size:18px;
    margin-bottom:30px;
}

.hero{
    background:linear-gradient(
        135deg,
        rgba(96,165,250,.15),
        rgba(168,85,247,.15)
    );
    border:1px solid rgba(255,255,255,.08);
    border-radius:25px;
    padding:30px;
    margin-bottom:30px;
    text-align:center;
}

.hero h3{
    margin-bottom:10px;
}

.hero p{
    color:#cbd5e1;
}

.flashcard{
    background:rgba(255,255,255,0.08);
    backdrop-filter:blur(25px);
    border:1px solid rgba(255,255,255,0.15);
    border-radius:30px;
    padding:60px;
    min-height:320px;
    display:flex;
    justify-content:center;
    align-items:center;
    text-align:center;
    box-shadow:
        0 20px 40px rgba(0,0,0,.25),
        inset 0 1px 0 rgba(255,255,255,.08);
}

.question{
    font-size:32px;
    font-weight:700;
    line-height:1.5;
}

.answer-card{
    background:rgba(96,165,250,.08);
    border:1px solid rgba(96,165,250,.25);
    border-radius:20px;
    padding:20px;
    margin-top:20px;
}

.counter{
    background:rgba(255,255,255,.05);
    border-radius:15px;
    padding:12px;
    text-align:center;
    font-size:18px;
    margin-bottom:15px;
}

.stats{
    background:rgba(255,255,255,.05);
    border-radius:18px;
    padding:20px;
    text-align:center;
    border:1px solid rgba(255,255,255,.08);
    margin-bottom:20px;
}

.stats-number{
    font-size:30px;
    font-weight:700;
    color:#60a5fa;
}

.stats-label{
    color:#94a3b8;
    font-size:14px;
}

.input-box{
    background:rgba(255,255,255,.05);
    padding:25px;
    border-radius:20px;
    border:1px solid rgba(255,255,255,.08);
    margin-bottom:20px;
}

.stButton button{
    width:100%;
    height:52px;
    border-radius:14px;
    border:none;
    font-size:16px;
    font-weight:700;
    transition:0.3s;
}

.stButton button:hover{
    transform:translateY(-2px);
}

.completion-box{
    background:linear-gradient(
        135deg,
        rgba(34,197,94,.15),
        rgba(16,185,129,.15)
    );
    border:1px solid rgba(34,197,94,.25);
    border-radius:25px;
    padding:30px;
    text-align:center;
    margin-top:25px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------------
# Helper Function
# -----------------------------------
def clean_html(text):
    return re.sub(r'<[^>]+>', '', str(text))

# -----------------------------------
# Header
# -----------------------------------
st.markdown(
    "<h1 class='main-title'>🧠 AI Flashcards</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p class='subtitle'>Learn Faster with Smart AI Generated Flashcards</p>",
    unsafe_allow_html=True
)

st.markdown("""
<div class="hero">
    <h3>🚀 Interactive AI Study Cards</h3>
    <p>
        Enter any topic and instantly generate flashcards designed
        to improve memory retention, understanding, and exam preparation.
    </p>
</div>
""", unsafe_allow_html=True)

# -----------------------------------
# Topic Input
# -----------------------------------
st.markdown('<div class="input-box">', unsafe_allow_html=True)

topic = st.text_input(
    "📚 Enter Topic",
    placeholder="Example: Artificial Intelligence, Python, Photosynthesis..."
)

st.markdown('</div>', unsafe_allow_html=True)

# -----------------------------------
# Generate Flashcards
# -----------------------------------
if st.button("🚀 Generate Flashcards"):

    if not topic.strip():
        st.warning("Please enter a topic.")
        st.stop()

    with st.spinner("🧠 Generating flashcards..."):

        prompt = f"""
        You are an expert teacher.

        Create 10 educational flashcards on:
        {topic}

        Rules:
        - Return ONLY valid JSON
        - No markdown code blocks
        - No HTML tags
        - Questions should test understanding
        - Answers should be concise and useful

        Format:

        [
          {{
            "question":"...",
            "answer":"..."
          }}
        ]
        """

        try:

            result = get_response(prompt)

            result = result.replace("```json", "")
            result = result.replace("```", "")
            result = result.strip()

            cards = json.loads(result)

            st.session_state.cards = cards
            st.session_state.current = 0
            st.session_state.show_answer = False

            st.rerun()

        except Exception as e:
            st.error("Failed to generate flashcards.")
            st.code(str(e))

# -----------------------------------
# Flashcard Display
# -----------------------------------
if "cards" in st.session_state:

    cards = st.session_state.cards
    current = st.session_state.current

    total = len(cards)
    card = cards[current]

    progress = (current + 1) / total

    # Progress Bar
    st.progress(progress)

    # Stats Row
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="stats">
            <div class="stats-number">{current + 1}</div>
            <div class="stats-label">Current Card</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="stats">
            <div class="stats-number">{total}</div>
            <div class="stats-label">Total Cards</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="stats">
            <div class="stats-number">{int(progress*100)}%</div>
            <div class="stats-label">Completed</div>
        </div>
        """, unsafe_allow_html=True)

    # Card Counter
    st.markdown(
        f"""
        <div class="counter">
            📖 Card {current + 1} of {total}
        </div>
        """,
        unsafe_allow_html=True
    )

    # Question Card
    st.markdown(
        f"""
        <div class="flashcard">
            <div class="question">
                {card['question']}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    # Reveal Answer
    if not st.session_state.show_answer:

        if st.button("👁 Reveal Answer"):
            st.session_state.show_answer = True
            st.rerun()

    else:

        answer = clean_html(card["answer"])

        st.markdown("""
        <div class="answer-card">
            <h3>💡 Answer</h3>
        </div>
        """, unsafe_allow_html=True)

        with st.container(border=True):
            st.markdown(answer)

    st.write("")

    # Navigation Buttons
    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("⬅ Previous"):
            if current > 0:
                st.session_state.current -= 1
                st.session_state.show_answer = False
                st.rerun()

    with col2:
        if st.button("🔄 Restart"):
            st.session_state.current = 0
            st.session_state.show_answer = False
            st.rerun()

    with col3:
        if st.button("Next ➡"):
            if current < total - 1:
                st.session_state.current += 1
                st.session_state.show_answer = False
                st.rerun()

    # Completion Message
    if current == total - 1:

        st.markdown("""
        <div class="completion-box">
            <h2>🎉 Well Done!</h2>
            <p>
                You've completed all flashcards for this topic.
                Review them again or generate a new set to strengthen
                your learning and retention.
            </p>
        </div>
        """, unsafe_allow_html=True)