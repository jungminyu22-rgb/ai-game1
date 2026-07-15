import streamlit as st

st.set_page_config(page_title="영단어 게임", page_icon="📚", layout="centered")

QUESTIONS = [
    {"word": "friendly", "meaning": "친절한", "options": ["friendly", "lazy", "noisy", "angry"], "answer": "friendly"},
    {"word": "important", "meaning": "중요한", "options": ["important", "tiny", "cheap", "slow"], "answer": "important"},
    {"word": "difficult", "meaning": "어려운", "options": ["easy", "difficult", "clean", "safe"], "answer": "difficult"},
    {"word": "discover", "meaning": "발견하다", "options": ["discover", "ignore", "borrow", "drop"], "answer": "discover"},
    {"word": "suddenly", "meaning": "갑자기", "options": ["slowly", "suddenly", "carefully", "softly"], "answer": "suddenly"},
    {"word": "practice", "meaning": "연습하다", "options": ["practice", "waste", "argue", "borrow"], "answer": "practice"},
    {"word": "comfortable", "meaning": "편안한", "options": ["comfortable", "dangerous", "narrow", "crowded"], "answer": "comfortable"},
    {"word": "neighbor", "meaning": "이웃", "options": ["neighbor", "guest", "stranger", "teacher"], "answer": "neighbor"},
    {"word": "improve", "meaning": "향상시키다", "options": ["improve", "damage", "delay", "avoid"], "answer": "improve"},
    {"word": "promise", "meaning": "약속하다", "options": ["promise", "pretend", "refuse", "apologize"], "answer": "promise"},
]

if "questions" not in st.session_state:
    st.session_state.questions = QUESTIONS.copy()
    st.session_state.index = 0
    st.session_state.score = 0
    st.session_state.done = False
    st.session_state.feedback = ""
    st.session_state.feedback_type = ""

if st.button("🔄 다시 시작"):
    st.session_state.questions = QUESTIONS.copy()
    st.session_state.index = 0
    st.session_state.score = 0
    st.session_state.done = False
    st.session_state.feedback = ""
    st.session_state.feedback_type = ""

st.title("📚 영단어 맞히기 게임")
st.write("뜻을 보고 알맞은 영어 단어를 골라 보세요!")

if st.session_state.done:
    st.success(f"게임 끝! 점수는 {st.session_state.score}점입니다.")
    st.write("다시 시작 버튼을 눌러 한 번 더 도전해 보세요.")
else:
    current = st.session_state.questions[st.session_state.index]
    progress = (st.session_state.index + 1) / len(st.session_state.questions)
    st.progress(progress)
    st.caption(f"문제 {st.session_state.index + 1}/{len(st.session_state.questions)}")
    st.subheader(f"뜻: {current['meaning']}")

    for option in current["options"]:
        if st.button(option, use_container_width=True):
            if option == current["answer"]:
                st.session_state.score += 1
                st.session_state.feedback = f"정답입니다! '{current['word']}' 는 '{current['meaning']}' 뜻이에요."
                st.session_state.feedback_type = "success"
            else:
                st.session_state.feedback = f"아쉽습니다. 정답은 '{current['answer']}' 입니다."
                st.session_state.feedback_type = "error"

            if st.session_state.index + 1 >= len(st.session_state.questions):
                st.session_state.done = True
            else:
                st.session_state.index += 1

    if st.session_state.feedback:
        if st.session_state.feedback_type == "success":
            st.success(st.session_state.feedback)
        else:
            st.error(st.session_state.feedback)

    st.metric("현재 점수", st.session_state.score)
