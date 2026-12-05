import streamlit as st
import random

st.set_page_config(page_title="NeuroQuest-AI", page_icon="🧠")
st.title("🧠 NeuroQuest-AI")
st.write("Train your brain with fun games!")

game = st.sidebar.selectbox("Choose Your Game", ["Memory Challenge", "Number Pattern", "Puzzle Challenge"])

# --- MEMORY GAME ---
if game == "Memory Challenge":
    st.header("🧠 Memory Challenge")

    memories = ["7391", "58204", "91736", "482917", "603824", "175938", "294817", "836152", "591473", "204869"]

    if "mem_index" not in st.session_state:
        st.session_state.mem_index = 0
        st.session_state.mem_score = 0
        st.session_state.mem_correct = False

    num = memories[st.session_state.mem_index]
    # Gap tho chupistu, kani answer lo gap lekunda check chestham
    display_num = " ".join(list(num))
    st.write(f"**Score: {st.session_state.mem_score}**")
    st.write(f"**Level {st.session_state.mem_index + 1} / {len(memories)}**")
    st.write(f"Remember this number: **{display_num}**")

    answer = st.text_input("Enter the number you remember", key=f"mem_{st.session_state.mem_index}")
    # Gap unna kuda correct avvali ani spaces teesesam
    clean_ans = answer.replace(" ", "").strip()

    if st.button("Check Answer"):
        if clean_ans == num:
            st.success("Correct! Amazing memory! 🎉")
            if not st.session_state.mem_correct:
                st.session_state.mem_score += 1
            st.session_state.mem_correct = True
        else:
            st.error("Good try! Practice again.")

    if st.session_state.mem_correct:
        if st.button("Next Memory ➡️"):
            st.session_state.mem_index += 1
            if st.session_state.mem_index >= len(memories):
                st.balloons()
                st.write("All levels finished! Starting again!")
                st.session_state.mem_index = 0
                st.session_state.mem_score = 0
            st.session_state.mem_correct = False
            st.rerun()

# --- NUMBER PATTERN GAME ---
elif game == "Number Pattern":
    st.header("🔢 Number Pattern")

    patterns = [
        ("Find the next number: 2, 4, 6, 8, ?", 10),
        ("Find the next number: 5, 10, 15, 20, ?", 25),
        ("Find the next number: 3, 6, 9, 12, ?", 15),
        ("Find the next number: 1, 4, 9, 16, ?", 25),
        ("Find the next number: 2, 4, 8, 16, ?", 32),
        ("Find the next number: 10, 9, 8, 7, ?", 6),
        ("Find the next number: 1, 2, 4, 7, 11, ?", 16),
        ("Find the next number: 100, 90, 80, 70, ?", 60),
        ("Find the next number: 1, 1, 2, 3, 5, 8, ?", 13),
        ("Find the next number: 7, 14, 21, 28, ?", 35),
    ]

    if "pat_index" not in st.session_state:
        st.session_state.pat_index = 0
        st.session_state.pat_score = 0
        st.session_state.pat_correct = False

    q, correct_ans = patterns[st.session_state.pat_index]
    st.write(f"**Score: {st.session_state.pat_score}**")
    st.write(f"**Question {st.session_state.pat_index + 1} / {len(patterns)}**")
    st.write(q)

    answer = st.number_input("Your answer", step=1, key=f"pat_{st.session_state.pat_index}")

    if st.button("Check Answer"):
        if answer == correct_ans:
            st.success("Correct Answer! 🎉")
            if not st.session_state.pat_correct:
                st.session_state.pat_score += 1
            st.session_state.pat_correct = True
        else:
            st.error("Try Again!")

    if st.session_state.pat_correct:
        if st.button("Next Pattern ➡️"):
            st.session_state.pat_index += 1
            if st.session_state.pat_index >= len(patterns):
                st.balloons()
                st.write("All patterns finished! Starting again!")
                st.session_state.pat_index = 0
                st.session_state.pat_score = 0
            st.session_state.pat_correct = False
            st.rerun()

# --- PUZZLE GAME ---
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
