import streamlit as st

st.set_page_config(page_title="NeuroQuest-AI", page_icon="🧠")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #10002b, #240046, #3c096c);
    color: white;
}
h1, h2, h3, p, label {
    color: white !important;
}
.stButton > button {
    background: linear-gradient(90deg, #7209b7, #4361ee);
    color: white;
    border-radius: 12px;
    border: none;
    padding: 10px 25px;
}
.stButton > button:hover {
    background: #4cc9f0;
    color: #10002b;
}
</style>
""", unsafe_allow_html=True)

st.title("🧠 NeuroQuest-AI")
st.write("Train your brain with fun games!")

game = st.sidebar.selectbox("Choose Your Game", ["Memory Challenge", "Number Pattern", "Puzzle Challenge"])

if game == "Memory Challenge":
    st.header("🧠 Memory Challenge")
    memories = ["7391", "58204", "91736", "482917", "603824"]
    if "mem_index" not in st.session_state:
        st.session_state.mem_index = 0
        st.session_state.mem_score = 0
        st.session_state.mem_correct = False
    num = memories[st.session_state.mem_index]
    st.write(f"Score: {st.session_state.mem_score}")
    st.write(f"Remember this number: **{' '.join(list(num))}**")
    answer = st.text_input("Enter the number", key=f"mem_{st.session_state.mem_index}")
    if st.button("Check Answer"):
        if answer.replace(" ", "").strip() == num:
            st.success("Correct! 🎉")
            if not st.session_state.mem_correct:
                st.session_state.mem_score += 1
            st.session_state.mem_correct = True
        else:
            st.error("Try Again!")
    if st.session_state.mem_correct:
        if st.button("Next Memory ➡️"):
            st.session_state.mem_index = (st.session_state.mem_index + 1) % len(memories)
            st.session_state.mem_correct = False
            st.rerun()

elif game == "Number Pattern":
    st.header("🔢 Number Pattern")
    patterns = [("2, 4, 6, 8, ?", 10), ("5, 10, 15, 20, ?", 25), ("3, 6, 9, 12, ?", 15), ("1, 4, 9, 16, ?", 25), ("2, 4, 8, 16, ?", 32)]
    if "pat_index" not in st.session_state:
        st.session_state.pat_index = 0
        st.session_state.pat_score = 0
        st.session_state.pat_correct = False
    q, correct_ans = patterns[st.session_state.pat_index]
    st.write(f"Score: {st.session_state.pat_score}")
    st.write(f"Find next: {q}")
    answer = st.number_input("Your answer", step=1, key=f"pat_{st.session_state.pat_index}")
    if st.button("Check Answer"):
        if answer == correct_ans:
            st.success("Correct! 🎉")
            if not st.session_state.pat_correct:
                st.session_state.pat_score += 1
            st.session_state.pat_correct = True
        else:
            st.error("Try Again!")
    if st.session_state.pat_correct:
        if st.button("Next Pattern ➡️"):
            st.session_state.pat_index = (st.session_state.pat_index + 1) % len(patterns)
            st.session_state.pat_correct = False
            st.rerun()

elif game == "Puzzle Challenge":
    st.header("🧩 Puzzle Challenge")
    puzzles = [("What has keys but cannot open locks?", "keyboard"), ("What has a face and two hands but no arms?", "clock"), ("What gets wetter the more it dries?", "towel"), ("What has a neck but no head?", "bottle"), ("What runs but never walks?", "water")]
    if "puzzle_index" not in st.session_state:
        st.session_state.puzzle_index = 0
        st.session_state.score = 0
        st.session_state.correct = False
    q, ans = puzzles[st.session_state.puzzle_index]
    st.write(f"Score: {st.session_state.score}")
    st.write(q)
    user_ans = st.text_input("Your answer", key=f"ans_{st.session_state.puzzle_index}").lower().strip()
    if st.button("Check Puzzle"):
        if user_ans == ans:
            st.success("Correct! 🎉")
            if not st.session_state.correct:
                st.session_state.score += 1
            st.session_state.correct = True
        else:
            st.error("Try Again!")
    if st.session_state.correct:
        if st.button("Next Puzzle ➡️"):
            st.session_state.puzzle_index = (st.session_state.puzzle_index + 1) % len(puzzles)
            st.session_state.correct = False
            st.rerun()
