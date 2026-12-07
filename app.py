import streamlit as st
import random
import os

st.set_page_config(
    page_title="小新的欢乐世界",
    page_icon="🖍️",
    layout="wide"
)

# Background and animations
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #fff0f5, #ffe1ec, #fff8e8);
}

h1 {
    color: #ed6090;
    text-align: center;
    font-size: 42px;
}

.subtitle {
    text-align: center;
    color: #bd6484;
    font-size: 19px;
}

.character {
    text-align: center;
    font-size: 110px;
    animation: pop 0.8s cubic-bezier(.2,1.5,.4,1);
}

@keyframes pop {
    0% {transform: scale(0) translateY(100px); opacity: 0;}
    70% {transform: scale(1.2) translateY(-10px);}
    100% {transform: scale(1) translateY(0); opacity: 1;}
}

.phrase {
    text-align: center;
    color: #d94e80;
    font-size: 28px;
    font-weight: bold;
    background: white;
    border: 3px solid #ffb1ca;
    border-radius: 25px;
    padding: 25px;
    margin: 15px auto;
    animation: pop 0.6s ease-out;
    box-shadow: 0 6px 18px #f5c5d5;
}

.decoration {
    text-align: center;
    font-size: 25px;
    animation: float 3s ease-in-out infinite;
}

@keyframes float {
    0%, 100% {transform: translateY(0);}
    50% {transform: translateY(-15px);}
}

.stButton > button {
    background: #ff9fbe;
    color: white;
    border: none;
    border-radius: 25px;
    padding: 12px;
    font-weight: bold;
    width: 100%;
}

.stButton > button:hover {
    background: #ed6594;
    color: white;
    transform: scale(1.04);
}
</style>
""", unsafe_allow_html=True)

# Words and expressions
scenes = {
    "登场": [
        ("😎", "嘿嘿嘿！本天才小新登场！"),
        ("😆", "大家好！我是野原新之助！"),
        ("🤩", "注意！超级小新来啦！")
    ],
    "跳舞": [
        ("💃", "屁屁舞！屁屁舞！"),
        ("🤣", "看我的绝招！"),
        ("🕺", "动感光波——啵啵啵！")
    ],
    "搞怪": [
        ("😏", "你在看我吗？"),
        ("😜", "嘿嘿嘿，你抓不到我！"),
        ("😂", "哈哈哈哈！好好玩！"),
        ("😝", "大象～大象～")
    ],
    "治愈": [
        ("🥰", "今天也要开心一点哦！"),
        ("❤️", "给你一个大大的拥抱！"),
        ("🌷", "不开心也没关系，明天再试试！"),
        ("🐼", "你已经很棒啦！")
    ],
    "惊喜": [
        ("🎉", "Surprise！小新送你一个惊喜！"),
        ("✨", "今天也会有好事发生！"),
        ("🐶", "小白！快过来！"),
        ("🥳", "今天是快乐的一天！")
    ]
}

if "face" not in st.session_state:
    st.session_state.face = "😎"
    st.session_state.phrase = "嘿嘿！欢迎来到小新的世界！"
    st.session_state.scene = "登场"

st.markdown(
    "<h1>🖍️ 野原新之助的欢乐世界</h1>",
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">嘿嘿！欢迎来到我的地盘！</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="decoration">🌸 ⭐ 🌈 💗 ⭐ 🌸</div>',
    unsafe_allow_html=True
)

# Character pop-out
if os.path.exists("shinchan.png"):
    st.image("shinchan.png", width=300)
else:
    st.markdown(
        f'<div class="character">{st.session_state.face}</div>',
        unsafe_allow_html=True
    )

st.markdown(
    f'<div class="phrase">「{st.session_state.phrase}」</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="decoration">✨ 🧸 ✨</div>',
    unsafe_allow_html=True
)

st.write("### 🎀 点击按钮，让小新做不同的事情！")

buttons = [
    ("😎 小新登场", "登场"),
    ("💃 屁屁舞", "跳舞"),
    ("😂 搞怪表情", "搞怪"),
    ("❤️ 治愈时刻", "治愈"),
    ("🎁 神秘惊喜", "惊喜")
]

cols = st.columns(2)

for i, (label, category) in enumerate(buttons):
    with cols[i % 2]:
        if st.button(label, key=category):
            st.session_state.face, st.session_state.phrase = random.choice(
                scenes[category]
            )
            st.session_state.scene = category
            st.rerun()

st.markdown("---")

st.markdown(
    '<p style="text-align:center;color:#d66b91;">'
    '🌷 小新和小白祝你每天开心！ 🌷'
    '</p>',
    unsafe_allow_html=True
)

