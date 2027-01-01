
import streamlit as st

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="For Anamika ❤️",
    page_icon="🌸",
    layout="centered"
)


# ==========================================
# SESSION STATE
# ==========================================

if "quote_index" not in st.session_state:
    st.session_state.quote_index = -1

if "reason_index" not in st.session_state:
    st.session_state.reason_index = -1

if "letter_open" not in st.session_state:
    st.session_state.letter_open = False

if "surprise_open" not in st.session_state:
    st.session_state.surprise_open = False


# ==========================================
# ROMANTIC QUOTES
# ==========================================

quotes = [
    "You make ordinary moments feel extraordinary. ❤️",

    "If happiness had a face, I think it would look a little like yours.",

    "Some people make the world beautiful just by being in it. You're one of them.",

    "I don't need a thousand reasons to smile. Sometimes, just thinking of you is enough.",

    "In a world full of temporary things, I hope you know how special you are.",

    "If I could pause one moment, it would be one where you're smiling.",

    "You are a beautiful reminder that the little things matter the most.",

    "My favourite notification will always be your name."
]


# ==========================================
# SPECIAL REMINDERS
# ==========================================

reasons = [
    "Your smile can make a difficult day feel lighter. 🌸",

    "There's something special about the way you make people feel.",

    "You deserve all the happiness this world has to offer.",

    "Even the smallest things about you can make someone's day.",

    "You are one of a kind. Never forget that. ❤️",

    "I hope you always see the beauty in yourself that I see in you."
]


# ==========================================
# CUSTOM CSS
# ==========================================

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
    font-family: Georgia, serif;
    color: #b34f75;
    font-size: 45px;
}

.subtitle {
    text-align: center;
    color: #95677b;
    font-size: 17px;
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

.heart {
    position: fixed;
    bottom: -50px;
    font-size: 30px;
    animation: floatHeart 7s linear infinite;
    pointer-events: none;
    z-index: 9999;
}

@keyframes floatHeart {
    0% {
        transform: translateY(0) rotate(0deg);
        opacity: 0;
    }

    20% {
        opacity: 1;
    }

    100% {
        transform: translateY(-100vh) rotate(360deg);
        opacity: 0;
    }
}

.heart:nth-child(1) {
    left: 10%;
    animation-delay: 0s;
}

.heart:nth-child(2) {
    left: 30%;
    animation-delay: 2s;
}

.heart:nth-child(3) {
    left: 50%;
    animation-delay: 1s;
}

.heart:nth-child(4) {
    left: 70%;
    animation-delay: 3s;
}

.heart:nth-child(5) {
    left: 90%;
    animation-delay: 1.5s;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.html("""
<div style="text-align:center; padding:25px 0;">

    <div style="font-size:50px;">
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
        font-size:18px;
    ">
        A little corner of the internet made just for you.
    </p>

    <p style="color:#b34f75;font-size:20px;">
        ✨ Made with love ✨
    </p>

</div>
""")


# ==========================================
# WELCOME SECTION
# ==========================================

st.html("""
<div style="
    background:white;
    border:1px solid #f5c8d8;
    padding:35px 25px;
    border-radius:25px;
    text-align:center;
    box-shadow:0 8px 25px rgba(190,100,130,0.10);
    margin:15px 0 30px;
">

    <div style="font-size:45px;">
        🌷 🌸 🌷
    </div>

    <h2 style="
        color:#b34f75;
        font-family:Georgia,serif;
    ">
        Welcome, Beautiful!
    </h2>

    <p style="
        color:#80566a;
        font-size:17px;
        line-height:1.8;
    ">
        Sometimes words are not enough to express
        how special someone is.
    </p>

    <p style="
        color:#80566a;
        font-size:17px;
        line-height:1.8;
    ">
        So I decided to create this little place
        just for you.
    </p>

    <div style="font-size:35px;">
        💕
    </div>

</div>
""")


# ==========================================
# SECTION 1: ROMANTIC QUOTES
# ==========================================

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


# ==========================================
# SECTION 2: SPECIAL REMINDERS
# ==========================================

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
            line-height:1.7;
        ">
            {reasons[st.session_state.reason_index]}
        </p>

        <div style="font-size:30px;">🌷</div>

    </div>
    """)


# ==========================================
# SECTION 3: LOVE LETTER
# ==========================================

st.markdown("## 💝 Something from my heart")

if st.button("Open this letter, Anamika 💌"):

    st.session_state.letter_open = not st.session_state.letter_open


if st.session_state.letter_open:

    st.html("""
    <div style="
        background:linear-gradient(145deg,#fffafd,#ffeaf2);
        border:1px solid #f2bfd1;
        padding:35px 25px;
        border-radius:25px;
        text-align:center;
        margin:20px 0;
        box-shadow:0 10px 30px rgba(190,100,130,0.12);
    ">

        <div style="font-size:45px;">💌</div>

        <h2 style="
            color:#b34f75;
            font-family:Georgia,serif;
            font-size:30px;
        ">
            To My Anamika ❤️
        </h2>

        <p style="
            color:#ad5276;
            font-size:21px;
            font-family:Georgia,serif;
            font-style:italic;
            line-height:1.9;
        ">
            My love, I don't think you realise how
            much happiness you bring into my life.
            Sometimes I find myself smiling for no
            reason, and then I realise that somehow,
            you're the reason behind that smile.
        </p>

        <p style="color:#80566a;font-size:17px;line-height:2;">
            I love the little things about you.
            The way you talk, the way you smile,
            your silly moments, your moods, and
            even those little things you probably
            don't notice about yourself.
            I wish I could capture every beautiful
            moment with you and keep it forever.
        </p>

        <p style="color:#80566a;font-size:17px;line-height:2;">
            I know neither of us is perfect.
            We might have misunderstandings,
            difficult days and moments when
            things aren't easy. But I want you
            to know that I don't expect perfection
            from you. I just want us to understand
            each other, grow together and keep
            choosing each other.
        </p>

        <p style="
            color:#ad5276;
            font-size:22px;
            font-family:Georgia,serif;
            font-style:italic;
            line-height:1.9;
        ">
            If I had to choose again, among
            millions of people, I'd still hope
            to find you.
        </p>

        <p style="color:#80566a;font-size:17px;line-height:2;">
            I want to be there for your happiest
            moments, but also on the days when
            you don't feel like smiling.
            I want to listen to your endless
            stories, celebrate your little victories,
            support your dreams and remind you
            how beautiful life can be.
        </p>

        <p style="color:#80566a;font-size:17px;line-height:2;">
            And someday, when we look back at
            all our memories, I hope we smile
            knowing that we built something
            beautiful together.
        </p>

        <div style="border-top:1px solid #efbfd0;margin:25px 0;"></div>

        <h2 style="
            color:#b34f75;
            font-family:Georgia,serif;
        ">
            I love you, Anamika. ❤️
        </h2>

        <p style="
            color:#ad5276;
            font-size:20px;
            font-family:Georgia,serif;
            font-style:italic;
        ">
            Not just for who you are today,
            but for every little version of you
            that I'll get to know tomorrow.
        </p>

        <div style="font-size:40px;margin:20px;">
            🌷 💗 🦋 🌸
        </div>

        <h3 style="color:#b34f75;">
            Yours, always. ❤️
        </h3>

    </div>
    """)


# ==========================================
# SECTION 4: FINAL SECRET SURPRISE
# ==========================================

st.markdown("## 💗 One last question...")

st.html("""
<div style="text-align:center;padding:10px;">

    <h2 style="
        color:#b34f75;
        font-family:Georgia,serif;
    ">
        Anamika, before you go...
    </h2>

    <p style="color:#95677b;font-size:17px;">
        I have one tiny question for you. 🌸
    </p>

</div>
""")

if st.button("Click if you love me ❤️", key="final_surprise"):

    st.session_state.surprise_open = True


if st.session_state.surprise_open:

    st.balloons()

    st.html("""
    <style>

    @keyframes floatHeart {

        0% {
            transform:translateY(0) rotate(0deg);
            opacity:0;
        }

        20% {
            opacity:1;
        }

        100% {
            transform:translateY(-100vh) rotate(360deg);
            opacity:0;
        }

    }

    .floating-heart {
        position:fixed;
        bottom:-40px;
        font-size:30px;
        animation:floatHeart 7s linear infinite;
        pointer-events:none;
        z-index:9999;
    }

    .floating-heart:nth-child(1) {
        left:10%;
        animation-delay:0s;
    }

    .floating-heart:nth-child(2) {
        left:30%;
        animation-delay:2s;
    }

    .floating-heart:nth-child(3) {
        left:50%;
        animation-delay:1s;
    }

    .floating-heart:nth-child(4) {
        left:70%;
        animation-delay:3s;
    }

    .floating-heart:nth-child(5) {
        left:90%;
        animation-delay:1.5s;
    }

    </style>

    <div>
        <span class="floating-heart">❤️</span>
        <span class="floating-heart">💗</span>
        <span class="floating-heart">💕</span>
        <span class="floating-heart">💖</span>
        <span class="floating-heart">🌸</span>
    </div>

    <div style="
        background:linear-gradient(135deg,#fff0f5,#ffffff);
        border:1px solid #f2bfd1;
        padding:40px 20px;
        border-radius:25px;
        text-align:center;
        margin:25px 0;
        box-shadow:0 10px 35px rgba(190,100,130,0.15);
    ">

        <div style="font-size:55px;">
            💖
        </div>

        <h1 style="
            color:#c04f78;
            font-family:Georgia,serif;
        ">
            I KNEW IT! 🥹
        </h1>

        <h2 style="
            color:#b34f75;
            font-family:Georgia,serif;
        ">
            I love you, Anamika!
        </h2>

        <p style="
            color:#80566a;
            font-size:19px;
            line-height:1.9;
        ">
            If I could make one wish right now,
            it would be to see you smile
            a little more every day.
        </p>

        <p style="
            color:#ad5276;
            font-family:Georgia,serif;
            font-size:22px;
            font-style:italic;
            line-height:1.8;
        ">
            No matter how many beautiful
            things I create, you will
            always be my favourite one.
        </p>

        <div style="font-size:40px;">
            🌷 ❤️ 🦋 💗 🌸
        </div>

        <h2 style="color:#b34f75;">
            Forever my favourite person. ❤️
        </h2>

        <p style="color:#95677b;">
            This little website ends here,
            but my love for you doesn't.
        </p>

    </div>
    """)


# ==========================================
# FOOTER
# ==========================================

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
