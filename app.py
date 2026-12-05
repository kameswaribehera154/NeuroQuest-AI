import streamlit as st
import random

st.set_page_config(page_title="NeuroQuest-AI", page_icon="🧠")
st.title("🧠 NeuroQuest-AI")
st.write("Train your brain with fun games!")

game = st.sidebar.selectbox("Choose Your Game", ["Memory Challenge", "Number Pattern", "Puzzle Challenge"])

if game == "Memory Challenge":
    st.header("🧠 Memory Challenge")
    st.write("Remember this number: 7 3 9 1")
    answer = st.text_input("Enter the number you remember")
    if st.button("Check Answer"):
        if answer == "7391":
            st.success("Correct! Amazing memory! 🎉")
        else:
            st.error("Good try! Practice again.")

elif game == "Number Pattern":
    st.header("🔢 Number Pattern")
    st.write("Find the next number: 2, 4, 6, 8, ?")
    answer = st.number_input("Your answer", step=1)
    if st.button("Check Answer"):
        if answer == 10:
            st.success("Correct Answer! 🎉")
        else:
            st.error("Try Again!")

elif game == "Puzzle Challenge":
    st.header("🧩 Puzzle Challenge")

    puzzles = [
        ("What has keys but cannot open locks?", "keyboard"),
        ("What has a face and two hands but no arms or legs?", "clock"),
        ("What gets wetter the more it dries?", "towel"),
        ("What has a neck but no head?", "bottle"),
        ("What runs but never walks?", "water"),
        ("What has words but never speaks?", "book"),
        ("What can you catch but never throw?", "cold"),
        ("I speak without a mouth and hear without ears. What am I?", "echo"),
        ("The more you take, the more you leave behind. What am I?", "footsteps"),
        ("What has many needles but never sews?", "christmas tree"),
    ]

    if "puzzle_index" not in st.session_state:
        st.session_state.puzzle_index = 0
        st.session_state.score = 0
        st.session_state.correct = False

    q, ans = puzzles[st.session_state.puzzle_index]
    st.write(f"**Score: {st.session_state.score}**")
    st.write(f"**Puzzle {st.session_state.puzzle_index + 1} / {len(puzzles)}**")
    st.write(q)

    user_ans = st.text_input("Your answer", key=f"ans_{st.session_state.puzzle_index}").lower().strip()

    if st.button("Check Puzzle"):
        if user_ans == ans:
            st.success("Correct Answer! 🎉")
            if not st.session_state.correct:
                st.session_state.score += 1
            st.session_state.correct = True
        else:
            st.error("Try Again!")

    if st.session_state.correct:
        if st.button("Next Puzzle ➡️"):
            st.session_state.puzzle_index += 1
            if st.session_state.puzzle_index >= len(puzzles):
                st.balloons()
                st.write("All puzzles finished! Starting again!")
                st.session_state.puzzle_index = 0
                st.session_state.score = 0
            st.session_state.correct = False
            st.rerun()
