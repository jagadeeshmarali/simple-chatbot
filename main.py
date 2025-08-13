import streamlit as st
from langchain_ollama import ChatOllama
from config import load_config


def main():
    config = load_config()
    
    if "messages" not in st.session_state:
        st.session_state.messages = []

    model = ChatOllama(model=config.model.name)
    st.title("Simple Chatbot")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("What is up?"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            response = model.invoke(prompt)
            st.markdown(response.content)
        
        st.session_state.messages.append({"role": "assistant", "content": response.content})


if __name__ == "__main__":
    main()
