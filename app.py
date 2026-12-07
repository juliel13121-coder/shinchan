import streamlit as st
import random
import os

st.set_page_config(
    page_title="小新的聊天室",
    page_icon="🖍️",
    layout="centered"
)

# Cute animated design
st.markdown("""
<style>
.stApp {
    background: #fff0f5;
}

h1 {
    color: #ed6590;
    text-align: center;
}

.subtitle {
    text-align: center;
    color: #ad6681;
    font-size: 17px;
}

.pop {
    animation: popIn 0.65s cubic-bezier(.2,1.6,.4,1);
    text-align: center;
    font-size: 26px;
    background: #ffffff;
    border: 3px solid #ff9dbb;
    border-radius: 25px;
    padding: 22px;
    margin: 12px 0;
    box-shadow: 0 5px 15px #f5c4d5;
}

@keyframes popIn {
    0% {
        transform: scale(0) rotate(-12deg);
        opacity: 0;
    }
    70% {
        transform: scale(1.15) rotate(4deg);
    }
    100% {
        transform: scale(1) rotate(0);
        opacity: 1;
    }
}

.speech {
    background: #ffe0eb;
    color: #853e5a;
    border-radius: 20px;
    padding: 18px;
    text-align: center;
    font-size: 20px;
    margin: 10px;
    animation: popIn 0.5s ease-out;
}

div[data-testid="stChatMessage"] {
    background: white;
    border-radius: 18px;
    border: 1px solid #ffd1e0;
}
</style>
""", unsafe_allow_html=True)

st.title("🖍️ 野原新之助的聊天室")
st.markdown(
    '<p class="subtitle">嘿嘿！我是小新！今天想聊什么呀？</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="pop">😆 しんちゃん登场！！<br>你好呀！！</div>',
    unsafe_allow_html=True
)

# Different personalities and responses
responses = {
    "sad": [
        ("🥺", "诶？不要难过啦！给你一个大大的拥抱！"),
        ("❤️", "今天不开心也没关系哦，明天再重新开始！"),
        ("🤗", "我会陪着你的！你不是一个人！"),
        ("🌷", "你已经很努力啦！要好好照顾自己哦！")
    ],
    "happy": [
        ("😆", "哇哈哈哈哈！开心最重要啦！"),
        ("🎉", "这么开心的事情，一定要告诉我！"),
        ("🥳", "今天我们一起跳屁屁舞吧！"),
        ("✨", "嘿嘿！希望你每天都这么开心！")
    ],
    "tired": [
        ("😴", "累了就休息一下嘛！"),
        ("🐼", "今天也辛苦啦！不要太勉强自己哦！"),
        ("💗", "先照顾好自己，其他事情慢慢来！")
    ],
    "love": [
        ("😘", "哎呀！你这个人真有意思！"),
        ("❤️", "嘿嘿！我们是好朋友！"),
        ("🥰", "友情万岁！！")
    ],
    "default": [
        ("😏", "嘿嘿嘿，你继续说，我在听！"),
        ("😮", "真的假的？！快告诉我更多！"),
        ("😂", "哈哈哈哈！你好有趣！"),
        ("🤔", "嗯……让我这个天才小新想一想！"),
        ("😆", "来跳屁屁舞吧！！"),
        ("🐶", "小白也想听你说话！")
    ]
}

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display conversation
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Chat input
user_input = st.chat_input("💬 跟小新说点什么吧...")

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    text = user_input.lower()

    if any(w in text for w in [
        "sad", "难过", "伤心", "哭", "不开心"
    ]):
        category = "sad"

    elif any(w in text for w in [
        "happy", "开心", "高兴", "快乐"
    ]):
        category = "happy"

    elif any(w in text for w in [
        "tired", "累", "疲惫", "困"
    ]):
        category = "tired"

    elif any(w in text for w in [
        "love", "喜欢", "爱你", "朋友"
    ]):
        category = "love"

    else:
        category = "default"

    face, reply = random.choice(responses[category])

    st.session_state.messages.append({
        "role": "assistant",
        "content": face + " " + reply
    })

    st.rerun()

# Footer
st.markdown("---")
st.markdown(
    '<p style="text-align:center;color:#d47799;">'
    '🌸 いつもありがとう！小新和你在一起！ 🌸'
    '</p>',
    unsafe_allow_html=True
)
