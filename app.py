import streamlit as st
import random

st.set_page_config(
    page_title="小新的聊天室",
    page_icon="🖍️"
)

st.title("🖍️ 野原新之助的聊天室")
st.caption("嘿嘿！我是小新！今天想聊什么呀？")

# 小新的 responses
responses = {
    "sad": [
        "诶？你不开心吗？不要难过啦！",
        "虽然今天不开心，但是明天也许会有好事发生哦！",
        "嘿嘿！给你一个大大的拥抱！"
    ],
    "happy": [
        "哇！那我们一起开心起来吧！",
        "哈哈哈哈！开心最重要啦！",
        "今天也要保持好心情哦！"
    ],
    "tired": [
        "累了就休息一下嘛！",
        "不要总是勉强自己哦！",
        "好好照顾自己才是最重要的！"
    ],
    "default": [
        "诶？真的吗？快告诉我更多！",
        "嘿嘿，我在听哦！",
        "你说的话我都听见啦！",
        "那我们继续聊天吧！"
    ]
}

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("跟小新说点什么吧...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    text = user_input.lower()

    if any(word in text for word in ["sad", "难过", "伤心", "哭"]):
        category = "sad"
    elif any(word in text for word in ["happy", "开心", "高兴", "快乐"]):
        category = "happy"
    elif any(word in text for word in ["tired", "累", "疲惫"]):
        category = "tired"
    else:
        category = "default"

    reply = random.choice(responses[category])

    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })

    st.rerun()
