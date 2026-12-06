import streamlit as st
import ollama

st.set_page_config(page_title="My ChatGPT", page_icon="🤖", layout="wide")

with st.sidebar:
    st.title("⚙️ Settings")
    st.write("Model: Qwen 2.5 - 14B")
    st.write("Built with Ollama + Streamlit")
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

st.title("🤖 My ChatGPT")
st.caption("Your personal AI assistant powered by Qwen 14B")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Ask anything...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = ollama.chat(
                model="qwen2.5:14b",
                messages=st.session_state.messages,
            )
            reply = response['message']['content']
            st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})