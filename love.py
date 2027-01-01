
import streamlit as st
import random

st.set_page_config(
    page_title="A Little Something for Anamika ❤️",
    page_icon="🌸",
    layout="centered"
)

# SESSION STATE
if "quote_index" not in st.session_state:
    st.session_state.quote_index = -1

if "reason_index" not in st.session_state:
    st.session_state.reason_index = -1

if "letter_open" not in st.session_state:
    st.session_state.letter_open = False


# ROMANTIC QUOTES
quotes = [
    "You make ordinary moments feel extraordinary. ❤️",
    "If happiness had a face, I think it would look a little like yours.",
    "Some people make the world beautiful just by being in it. You're one of them.",
    "I don't need a thousand reasons to smile. Sometimes, just thinking of you is enough.",
    "In a world full of temporary things, I hope you know how special you are.",
    "If I could pause one moment, it would be one where you're smiling.",
    "You are a beautiful reminder that the little things matter the most."
]

# REASONS
reasons = [
    "Your smile can make a difficult day feel lighter. 🌸",
    "There's something special about the way you make people feel.",
    "You deserve all the happiness this world has to offer.",
    "Even the smallest things about you can make someone's day.",
    "You are one of a kind. Never forget that. ❤️"
]


# CUSTOM DESIGN
st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #fff0f5,
        #ffe4ec,
        #fff7fa
    );
}

h1, h2, h3 {
    color: #b34f75 !important;
}

p {
    color: #80566a;
}

.main-title {
    text-align: center;
    font-size: 42px;
    font-family: Georgia, serif;
    color: #b34f75;
    margin-top: 20px;
}

.subtitle {
    text-align: center;
    font-size: 17px;
    color: #95677b;
}

.love-card {
    background: rgba(255,255,255,0.85);
    border: 1px solid #f5c8d8;
    padding: 30px;
    border-radius: 20px;
    text-align: center;
    margin: 20px 0;
    box-shadow: 0 8px 25px rgba(190,100,130,0.10);
}

.quote {
    font-family: Georgia, serif;
    font-size: 23px;
    color: #ad5276;
    font-style: italic;
}

.footer {
    text-align: center;
    color: #bd7894;
    font-size: 14px;
    margin-top: 40px;
}

.stButton > button {
    background-color: #e88eae;
    color: white;
    border-radius: 30px;
    border: none;
    padding: 10px 25px;
    font-size: 16px;
}

.stButton > button:hover {
    background-color: #d66e96;
    color: white;
    border: none;
}

</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown(
    '<div class="main-title">Hey, Anamika ❤️</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">A little corner of the internet made just for you 🌸</div>',
    unsafe_allow_html=True
)

st.write("")

st.markdown("""
<div class="love-card">
    <div style="font-size:45px;">🌷 🌸 🌷</div>
    <h2>Welcome, Beautiful!</h2>
    <p>
        Sometimes words are not enough to express
        how special someone is.
    </p>
    <p>
        So I decided to create this little place
        just for you.
    </p>
    <div style="font-size:30px;">💕</div>
</div>
""", unsafe_allow_html=True)


# SECTION 1: QUOTES
st.markdown("## 💌 A little message for you")

if st.button("Reveal a beautiful message ❤️"):

    st.session_state.quote_index += 1

    if st.session_state.quote_index >= len(quotes):
        st.session_state.quote_index = 0

if st.session_state.quote_index >= 0:

    st.markdown(
        f"""
        <div class="love-card">
            <div style="font-size:30px;">💗</div>
            <div class="quote">
                {quotes[st.session_state.quote_index]}
            </div>
            <div style="margin-top:15px;">🌸</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# SECTION 2: REASONS
st.markdown("## 🌹 A few little reminders")

if st.button("Tell me something special ✨"):

    st.session_state.reason_index += 1

    if st.session_state.reason_index >= len(reasons):
        st.session_state.reason_index = 0

if st.session_state.reason_index >= 0:

    st.markdown(
        f"""
        <div class="love-card">
            <h3>Just so you know...</h3>
            <div class="quote">
                {reasons[st.session_state.reason_index]}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# SECTION 3: SPECIAL LETTER
st.markdown("## 💝 One last surprise")

if st.button("Open your little letter 💌"):

    st.session_state.letter_open = not st.session_state.letter_open

if st.session_state.letter_open:

    st.markdown("""
    <div class="love-card">
        <div style="font-size:40px;">💌</div>

        <h2>Dear Anamika,</h2>

        <p class="quote">
        I don't know if these words can ever
        express everything, but I wanted to
        remind you of something.
        </p>

        <p>
        You are special, you are appreciated,
        and you deserve to feel loved every
        single day.
        </p>

        <p>
        I hope life gives you countless reasons
        to smile, beautiful memories to cherish,
        and dreams that come true.
        </p>

        <h3>Keep smiling, beautiful. ❤️</h3>

        <div style="font-size:30px;">🌷 💗 🌷</div>
    </div>
    """, unsafe_allow_html=True)


# FOOTER
st.markdown("""
<div class="footer">
    Made with a little bit of code and a lot of love ❤️
    <br><br>
    Just for Anamika 🌸
</div>
""", unsafe_allow_html=True)
