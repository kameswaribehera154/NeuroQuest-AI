import streamlit as st

st.set_page_config(page_title="NeuroQuest-AI", page_icon="🧠", layout="wide")

st.markdown("""
<style>
.stApp {
    background-image: linear-gradient(rgba(16,0,43,0.82), rgba(60,9,108,0.82)), url("https://temanmobil.com/wp-content/uploads/2026/07/first_image-8.jpg");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    color: white;
}
h1 { text-align: center; font-size: 52px !important; text-shadow: 0 0 20px #ff00ff, 0 0 40px #4361ee; }
h2, h3, p, label { color: white !important; text-shadow: 1px 1px 5px black; }
.stButton > button {
    background: linear-gradient(90deg, #ff006e, #7209b7, #4361ee);
    color: white; border-radius: 20px; border: 2px solid white;
    padding: 12px 30px; font-weight: bold; font-size: 18px !important;
    box-shadow: 0 0 20px #ff006e;
}
.stButton > button:hover { background: #4cc9f0; color: #10002b; transform: scale(1.05); }
div[data-testid="stSidebar"] { background: linear-gradient(180deg, #10002b, #3c096c); }
</style>
""", unsafe_allow_html=True)

st.title("🧠 NeuroQuest-AI ✨")
st.markdown("<h3 style='text-align:center;'>🎮 Train Your Brain With Fun Games! 🚀</h3>", unsafe_allow_html=True)

st.image("https://temanmobil.com/wp-content/uploads/2026/07/first_image-8.jpg", caption="🧠 Memory Brain - Train Your Brain!")

c1, c2, c3 = st.columns(3)
with c1:
    st.image("https://temanmobil.com/wp-content/uploads/2026/07/first_image-8.jpg", caption="🧠 Memory")
with c2:
    st.image("https://images.unsplash.com/photo-1596496181848-3091d4878b24?w=500&q=80", caption="🔢 Numbers")
with c3:
    st.image("https://images.unsplash.com/photo-1606092195730-5d7b9af1efc5?w=500&q=80", caption="🧩 Puzzle")

game = st.sidebar.selectbox("🎯 Choose Your Game", ["🧠 Memory Challenge", "🔢 Number Pattern", "🧩 Puzzle Challenge"])

if game == "🧠 Memory Challenge":
    st.image("https://temanmobil.com/wp-content/uploads/2026/07/first_image-8.jpg")
    st.header("🧠 Memory Challenge ✨")
    memories = ["7391", "58204", "91736", "482917", "603824"]
    if "mem_index" not in st.session_state:
        st.session_state.mem_index = 0
        st.session_state.mem_score = 0
        st.session_state.mem_correct = False
    num = memories[st.session_state.mem_index]
    st.write(f"⭐ Score: {st.session_state.mem_score}")
    st.write(f"Remember this number: **{' '.join(list(num))}**")
    answer = st.text_input("Enter the number", key=f"mem_{st.session_state.mem_index}")
    if st.button("Check Answer ✅"):
        if answer.replace(" ", "").strip() == num:
            st.success("Correct! 🎉 Amazing!")
            if not st.session_state.mem_correct:
                st.session_state.mem_score += 1
            st.session_state.mem_correct = True
        else:
            st.error("Try Again! 💪")
    if st.session_state.mem_correct:
        if st.button("Next Memory ➡️"):
            st.session_state.mem_index = (st.session_state.mem_index + 1) % len(memories)
            st.session_state.mem_correct = False
            st.rerun()

elif game == "🔢 Number Pattern":
    st.image("https://images.unsplash.com/photo-1596496181848-3091d4878b24?w=800&q=80")
    st.header("🔢 Number Pattern ✨")
    patterns = [("2, 4, 6, 8, ?", 10), ("5, 10, 15, 20, ?", 25), ("3, 6, 9, 12, ?", 15), ("1, 4, 9, 16, ?", 25), ("2, 4, 8, 16, ?", 32)]
    if "pat_index" not in st.session_state:
        st.session_state.pat_index = 0
        st.session_state.pat_score = 0
        st.session_state.pat_correct = False
    q, correct_ans = patterns[st.session_state.pat_index]
    st.write(f"⭐ Score: {st.session_state.pat_score}")
    st.write(f"Find next: {q}")
    answer = st.number_input("Your answer", step=1, key=f"pat_{st.session_state.pat_index}")
    if st.button("Check Answer ✅"):
        if answer == correct_ans:
            st.success("Correct! 🎉")
            if not st.session_state.pat_correct:
                st.session_state.pat_score += 1
            st.session_state.pat_correct = True
        else:
            st.error("Try Again! 💪")
    if st.session_state.pat_correct:
        if st.button("Next Pattern ➡️"):
            st.session_state.pat_index = (st.session_state.pat_index + 1) % len(patterns)
            st.session_state.pat_correct = False
            st.rerun()

elif game == "🧩 Puzzle Challenge":
    st.image("https://images.unsplash.com/photo-1606092195730-5d7b9af1efc5?w=800&q=80")
    st.header("🧩 Puzzle Challenge ✨")
    puzzles = [("What has keys but cannot open locks?", "keyboard"), ("What has a face and two hands but no arms?", "clock"), ("What gets wetter the more it dries?", "towel"), ("What has a neck but no head?", "bottle"), ("What runs but never walks?", "water")]
    if "puzzle_index" not in st.session_state:
        st.session_state.puzzle_index = 0
        st.session_state.score = 0
        st.session_state.correct = False
    q, ans = puzzles[st.session_state.puzzle_index]
    st.write(f"⭐ Score: {st.session_state.score}")
    st.write(q)
    user_ans = st.text_input("Your answer", key=f"ans_{st.session_state.puzzle_index}").lower().strip()
    if st.button("Check Puzzle ✅"):
        if user_ans == ans:
            st.success("Correct! 🎉")
            if not st.session_state.correct:
                st.session_state.score += 1
            st.session_state.correct = True
        else:
            st.error("Try Again! 💪")
    if st.session_state.correct:
        if st.button("Next Puzzle ➡️"):
            st.session_state.puzzle_index = (st.session_state.puzzle_index + 1) % len(puzzles)
            st.session_state.correct = False
            st.rerun()
