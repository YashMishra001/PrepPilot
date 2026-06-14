import streamlit as st
import json
from gemini_helper import get_response

# ----------------------------------
# PAGE CONFIG
# ----------------------------------
st.set_page_config(
    page_title="AI Quiz Generator",
    page_icon="❓",
    layout="wide"
)

# ----------------------------------
# MODERN CSS
# ----------------------------------
st.markdown("""
<style>

.main-title{
    text-align:center;
    font-size:3.8rem;
    font-weight:800;
    background:linear-gradient(90deg,#f59e0b,#ef4444);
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
        rgba(245,158,11,.15),
        rgba(239,68,68,.15)
    );
    border:1px solid rgba(255,255,255,.08);
    border-radius:25px;
    padding:30px;
    text-align:center;
    margin-bottom:30px;
}

.hero h3{
    margin-bottom:10px;
}

.hero p{
    color:#cbd5e1;
}

.input-card{
    background:rgba(255,255,255,.05);
    border:1px solid rgba(255,255,255,.08);
    border-radius:20px;
    padding:25px;
    margin-bottom:25px;
}

.question-card{
    background:rgba(255,255,255,.05);
    border:1px solid rgba(255,255,255,.08);
    border-radius:20px;
    padding:20px;
    margin-bottom:15px;
}

.result-card{
    background:rgba(255,255,255,.05);
    border:1px solid rgba(255,255,255,.08);
    border-radius:25px;
    padding:25px;
    margin-top:20px;
    text-align:center;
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
    color:#f59e0b;
}

.stats-label{
    color:#94a3b8;
    font-size:14px;
}

.stButton button{
    width:100%;
    height:52px;
    border-radius:14px;
    font-weight:700;
}

.stProgress > div > div{
    background:linear-gradient(
        90deg,
        #f59e0b,
        #ef4444
    );
}

.quiz-complete{
    background:linear-gradient(
        135deg,
        rgba(34,197,94,.15),
        rgba(16,185,129,.15)
    );
    border:1px solid rgba(34,197,94,.25);
    border-radius:25px;
    padding:25px;
    text-align:center;
    margin-top:25px;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------------
# SESSION STATE
# ----------------------------------
if "quiz" not in st.session_state:
    st.session_state.quiz = None

if "submitted" not in st.session_state:
    st.session_state.submitted = False

if "score" not in st.session_state:
    st.session_state.score = 0

# ----------------------------------
# HEADER
# ----------------------------------
st.markdown(
    "<h1 class='main-title'>❓ AI Quiz Generator</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p class='subtitle'>Challenge Yourself With AI Generated Quizzes</p>",
    unsafe_allow_html=True
)

st.markdown("""
<div class="hero">
    <h3>🎯 Test Your Knowledge</h3>
    <p>
        Generate customized quizzes on any topic and instantly evaluate
        your understanding with detailed scoring.
    </p>
</div>
""", unsafe_allow_html=True)

# ----------------------------------
# INPUT SECTION
# ----------------------------------
st.markdown('<div class="input-card">', unsafe_allow_html=True)

topic = st.text_input(
    "📚 Enter Topic",
    placeholder="Machine Learning"
)

num_questions = st.slider(
    "📝 Number of Questions",
    5,
    20,
    10
)

st.markdown('</div>', unsafe_allow_html=True)

# ----------------------------------
# GENERATE QUIZ
# ----------------------------------
if st.button("🚀 Generate Quiz"):

    if not topic.strip():
        st.warning("Please enter a topic.")
        st.stop()

    prompt = f"""
    Generate {num_questions} multiple choice questions on {topic}.

    Return ONLY JSON.

    Format:

    [
      {{
        "question":"Question text",
        "options":["Option A","Option B","Option C","Option D"],
        "answer":"Correct Option Text"
      }}
    ]
    """

    try:

        with st.spinner("🤖 Generating quiz..."):

            result = get_response(prompt)

            result = result.replace("```json", "")
            result = result.replace("```", "")
            result = result.strip()

            quiz = json.loads(result)

            st.session_state.quiz = quiz
            st.session_state.submitted = False
            st.session_state.score = 0

            # Clear old answers
            keys_to_delete = [
                key for key in st.session_state.keys()
                if key.startswith("radio_q_")
            ]

            for key in keys_to_delete:
                del st.session_state[key]

            st.rerun()

    except Exception as e:
        st.error("Failed to generate quiz.")
        st.code(str(e))

# ----------------------------------
# DISPLAY QUIZ
# ----------------------------------
if st.session_state.quiz:

    quiz = st.session_state.quiz

    st.markdown("---")

    for i, q in enumerate(quiz):

        st.markdown(
            f"""
            <div class="question-card">
                <h3>Q{i+1}. {q['question']}</h3>
            </div>
            """,
            unsafe_allow_html=True
        )

        selected = st.radio(
            label=f"Choose answer for Question {i+1}",
            options=q["options"],
            key=f"radio_q_{i}",
            disabled=st.session_state.submitted,
            index=None
        )

        # ----------------------------------
        # SHOW RESULTS AFTER SUBMIT
        # ----------------------------------
        if st.session_state.submitted:

            user_answer = st.session_state.get(
                f"radio_q_{i}"
            )

            correct_answer = q["answer"]

            if user_answer == correct_answer:

                st.success(
                    f"✅ Correct: {correct_answer}"
                )

            else:

                st.error(
                    f"❌ Your Answer: {user_answer}"
                )

                st.success(
                    f"✅ Correct Answer: {correct_answer}"
                )

        st.markdown("---")

    # ----------------------------------
    # SUBMIT QUIZ
    # ----------------------------------
    if not st.session_state.submitted:

        if st.button(
            "🎯 Submit Quiz",
            type="primary"
        ):

            score = 0

            for i, q in enumerate(quiz):

                selected_answer = st.session_state.get(
                    f"radio_q_{i}"
                )

                if selected_answer == q["answer"]:
                    score += 1

            st.session_state.score = score
            st.session_state.submitted = True

            st.rerun()

    # ----------------------------------
    # RESULTS
    # ----------------------------------
    if st.session_state.submitted:

        score = st.session_state.score
        total = len(quiz)

        percentage = round(
            (score / total) * 100,
            2
        )

        st.markdown("""
        <div class="result-card">
            <h2>🏆 Quiz Results</h2>
        </div>
        """, unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown(f"""
            <div class="stats">
                <div class="stats-number">{score}</div>
                <div class="stats-label">Correct Answers</div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="stats">
                <div class="stats-number">{total}</div>
                <div class="stats-label">Total Questions</div>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown(f"""
            <div class="stats">
                <div class="stats-number">{percentage}%</div>
                <div class="stats-label">Score</div>
            </div>
            """, unsafe_allow_html=True)

        st.progress(score / total)

        # Performance Message
        if percentage >= 90:
            st.success(
                "🏆 Outstanding! You're a master of this topic."
            )

        elif percentage >= 75:
            st.success(
                "🔥 Great Job! Strong understanding demonstrated."
            )

        elif percentage >= 60:
            st.warning(
                "👍 Good Work! A little more practice will help."
            )

        else:
            st.error(
                "📚 Keep Learning! Review the topic and try again."
            )

        st.markdown("""
        <div class="quiz-complete">
            <h3>🎉 Quiz Completed!</h3>
            <p>
                You've finished the quiz. Review your answers
                and challenge yourself with another topic.
            </p>
        </div>
        """, unsafe_allow_html=True)

        # ----------------------------------
        # RESTART QUIZ
        # ----------------------------------
        if st.button("🔄 Restart Quiz"):

            keys_to_delete = [
                key for key in st.session_state.keys()
                if key.startswith("radio_q_")
            ]

            for key in keys_to_delete:
                del st.session_state[key]

            st.session_state.quiz = None
            st.session_state.score = 0
            st.session_state.submitted = False

            st.rerun()