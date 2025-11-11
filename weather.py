%%writefile app.py
import streamlit as st
import datetime

st.set_page_config(page_title="Simple AI Chatbot", page_icon="🤖")

st.title("💬 Simple AI Chatbot")
st.write("A basic rule-based chatbot built with Streamlit and Python.")

def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hi there! How can I help you today?"
    elif "your name" in user_input:
        return "I'm your simple AI chatbot!"
    elif "time" in user_input:
        return f"The current time is {datetime.datetime.now().strftime('%H:%M:%S')}."
    elif "date" in user_input:
        return f"Today's date is {datetime.date.today()}."
    elif "weather" in user_input:
        return "I can’t check real weather yet, but I hope it's nice where you are!"
    elif "bye" in user_input or "exit" in user_input:
        return "Goodbye 👋 Have a great day!"
    else:
        return "I'm not sure about that yet. I'm still learning!"

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if user_input := st.chat_input("Type your message here..."):
    st.session_state.messages.append({"role": "user", "content": user_input})
    reply = chatbot_response(user_input)
    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)

