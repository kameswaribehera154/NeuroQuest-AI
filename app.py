
import streamlit as st
import random

st.set_page_config(page_title="NeuroQuest", page_icon="🧠")

st.title("🧠 NEUROQUEST")
st.subheader("AI Brain Training Game")

st.write("Welcome! Test your brain with exciting challenges.")

game = st.selectbox(
    "Choose Your Game",
    ["Memory Challenge", "Number Pattern", "Puzzle Challenge"]
)

if game == "Memory Challenge":
    st.header("🔢 Memory Challenge")

    if "numbers" not in st.session_state:
        st.session_state.numbers = random.sample(range(1, 10), 5)

    if st.button("Show Numbers"):
        st.info(str(st.session_state.numbers))

    answer = st.text_input("Enter numbers separated by spaces")

    if st.button("Check Memory"):
        if answer.split() == list(map(str, st.session_state.numbers)):
            st.success("Excellent! Correct Answer!")
        else:
            st.error("Good try! Practice again.")

elif game == "Number Pattern":
    st.header("🔍 Number Pattern")

    st.write("Find the next number: 2, 4, 6, 8, ?")

    answer = st.number_input("Your answer", step=1)

    if st.button("Check Answer"):
        if answer == 10:
            st.success("Correct Answer!")
        else:
            st.error("Try Again!")

elif game == "Puzzle Challenge":
    st.header("🧩 Puzzle Challenge")

    st.write("What has keys but cannot open locks?")

    answer = st.text_input("Your answer")

    if st.button("Check Puzzle"):
        if answer.lower().strip() == "keyboard":
            st.success("Correct Answer!")
        else:
            st.error("Try Again!")

st.divider()
st.write("🚀 Train Your Brain | Powered by NeuroQuest AI")
