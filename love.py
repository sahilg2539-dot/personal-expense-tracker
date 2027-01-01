
import streamlit as st

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="A Little Something for Anamika ❤️",
    page_icon="🌸",
    layout="centered"
)


# =====================================
# SESSION STATE
# =====================================

if "quote_index" not in st.session_state:
    st.session_state.quote_index = -1

if "reason_index" not in st.session_state:
    st.session_state.reason_index = -1

if "letter_open" not in st.session_state:
    st.session_state.letter_open = False


# =====================================
# ROMANTIC QUOTES
# =====================================

quotes = [
    "You make ordinary moments feel extraordinary. ❤️",

    "If happiness had a face, I think it would look a little like yours.",

    "Some people make the world beautiful just by being in it. You're one of them.",

    "I don't need a thousand reasons to smile. Sometimes, just thinking of you is enough.",

    "In a world full of temporary things, I hope you know how special you are.",

    "If I could pause one moment, it would be one where you're smiling.",

    "You are a beautiful reminder that the little things matter the most."
]


# =====================================
# SPECIAL REMINDERS
# =====================================

reasons = [
    "Your smile can make a difficult day feel lighter. 🌸",

    "There's something special about the way you make people feel.",

    "You deserve all the happiness this world has to offer.",

    "Even the smallest things about you can make someone's day.",

    "You are one of a kind. Never forget that. ❤️"
]


# =====================================
# CUSTOM CSS
# =====================================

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

.main-title {
    text-align: center;
    font-size: 45px;
    font-family: Georgia, serif;
    color: #b34f75;
    margin-top: 25px;
}

.subtitle {
    text-align: center;
    font-size: 17px;
    color: #95677b;
    margin-bottom: 30px;
}

.section-title {
    color: #b34f75;
    font-family: Georgia, serif;
    font-size: 26px;
    margin-top: 35px;
}

.stButton > button {
    background-color: #e88eae;
    color: white;
    border-radius: 30px;
    border: none;
    padding: 12px 20px;
    font-size: 16px;
    width: 100%;
    transition: 0.3s;
}

.stButton > button:hover {
    background-color: #d66e96;
    color: white;
    border: none;
}

.footer {
    text-align: center;
    color: #bd7894;
    font-size: 14px;
    margin-top: 40px;
    padding-bottom: 20px;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# HEADER
# =====================================

st.html("""
<div style="text-align:center; padding:25px 0 10px;">

    <div style="font-size:45px;">
        🌸 🌷 🌸
    </div>

    <h1 style="
        color:#b34f75;
        font-family:Georgia,serif;
        font-size:45px;
    ">
        Hey, Anamika ❤️
    </h1>

    <p style="
        color:#95677b;
        font-size:17px;
    ">
        A little corner of the internet made just for you 🌸
    </p>

</div>
""")


# =====================================
# WELCOME CARD
# =====================================

st.html("""
<div style="
    background:white;
    border:1px solid #f5c8d8;
    padding:35px 25px;
    border-radius:22px;
    text-align:center;
    box-shadow:0 8px 25px rgba(190,100,130,0.10);
    margin:15px 0 25px;
">

    <div style="font-size:45px;">
        🌷 🌸 🌷
    </div>

    <h2 style="color:#b34f75; font-family:Georgia,serif;">
        Welcome, Beautiful!
    </h2>

    <p style="color:#80566a; font-size:17px;">
        Sometimes words are not enough to express
        how special someone is.
    </p>

    <p style="color:#80566a; font-size:17px;">
        So I decided to create this little place
        just for you.
    </p>

    <div style="font-size:30px;">
        💕
    </div>

</div>
""")


# =====================================
# SECTION 1: ROMANTIC QUOTES
# =====================================

st.markdown("## 💌 A little message for you")

if st.button("Reveal a beautiful message ❤️"):

    st.session_state.quote_index += 1

    if st.session_state.quote_index >= len(quotes):
        st.session_state.quote_index = 0


if st.session_state.quote_index >= 0:

    st.html(f"""
    <div style="
        background:white;
        border:1px solid #f5c8d8;
        padding:30px 20px;
        border-radius:22px;
        text-align:center;
        margin:20px 0;
    ">

        <div style="font-size:35px;">💗</div>

        <p style="
            color:#ad5276;
            font-family:Georgia,serif;
            font-size:23px;
            font-style:italic;
            line-height:1.7;
        ">
            {quotes[st.session_state.quote_index]}
        </p>

        <div style="font-size:25px;">🌸</div>

    </div>
    """)


# =====================================
# SECTION 2: SPECIAL REMINDERS
# =====================================

st.markdown("## 🌹 A few little reminders")

if st.button("Tell me something special ✨"):

    st.session_state.reason_index += 1

    if st.session_state.reason_index >= len(reasons):
        st.session_state.reason_index = 0


if st.session_state.reason_index >= 0:

    st.html(f"""
    <div style="
        background:white;
        border:1px solid #f5c8d8;
        padding:30px 20px;
        border-radius:22px;
        text-align:center;
        margin:20px 0;
    ">

        <h3 style="color:#b34f75;">
            Just so you know...
        </h3>

        <p style="
            color:#ad5276;
            font-family:Georgia,serif;
            font-size:22px;
            font-style:italic;
            line-height:1.6;
        ">
            {reasons[st.session_state.reason_index]}
        </p>

        <div style="font-size:30px;">🌷</div>

    </div>
    """)


# =====================================
# SECTION 3: SPECIAL LOVE LETTER
# =====================================

st.markdown("## 💝 One last surprise")

if st.button("Open your little letter 💌"):

    st.session_state.letter_open = not st.session_state.letter_open


if st.session_state.letter_open:

    st.html("""
    <div style="
        background:white;
        border:1px solid #f5c8d8;
        padding:35px 25px;
        border-radius:22px;
        text-align:center;
        margin:20px 0;
        box-shadow:0 8px 25px rgba(190,100,130,0.12);
    ">

        <div style="font-size:45px;">💌</div>

        <h2 style="
            color:#b34f75;
            font-family:Georgia,serif;
        ">
            Dear Anamika ❤️
        </h2>

        <p style="
            color:#ad5276;
            font-family:Georgia,serif;
            font-size:21px;
            font-style:italic;
            line-height:1.8;
        ">
            I don't know where to begin, because sometimes
            words simply aren't enough to describe how
            special someone is.
        </p>

        <p style="color:#80566a; font-size:17px; line-height:1.8;">
            Your presence brings a kind of happiness
            that's difficult to explain. Even the smallest
            things about you can make an ordinary day
            feel beautiful.
        </p>

        <p style="color:#80566a; font-size:17px; line-height:1.8;">
            I hope you never doubt how wonderful you are.
            I hope you always find reasons to smile,
            courage when things get difficult, and
            happiness in the little moments.
        </p>

        <p style="
            color:#ad5276;
            font-family:Georgia,serif;
            font-size:21px;
            font-style:italic;
            line-height:1.8;
        ">
            You are someone worth writing beautiful words
            for, even on days when there are no words
            to describe you.
        </p>

        <h3 style="color:#b34f75;">
            Keep smiling, Anamika 🌷
        </h3>

        <p style="color:#80566a; font-size:17px;">
            The world looks a little more beautiful
            with your smile in it.
        </p>

        <div style="font-size:35px;">
            🌷 💗 🌷
        </div>

        <p style="color:#ad5276; font-style:italic;">
            With a little love, just for you.
        </p>

    </div>
    """)


# =====================================
# FOOTER
# =====================================

st.html("""
<div style="
    text-align:center;
    color:#bd7894;
    font-size:15px;
    padding:35px 0;
">

    Made with a little bit of code
    and a lot of love ❤️

    <br><br>

    Just for Anamika 🌸

</div>
""")
