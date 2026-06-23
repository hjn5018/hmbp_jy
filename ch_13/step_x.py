import ollama
import streamlit as st

from step_2_1 import chat_message_user, init_session_state


def chat_message_llm_stream(role: str, model: str, messages: list) -> dict:
    with st.chat_message(role):
        with st.spinner("대화를 생성하는 중입니다..."):
            stream = ollama.chat(model=model, messages=messages, stream=True)

            def stream_parser(stream):
                for chunk in stream:
                    yield chunk["message"]["content"]

            content = st.write_stream(stream_parser(stream))
            return dict(role="assistant", content=content)


if __name__ == "__main__":
    st.set_page_config(layout="wide")
    st.title("🤖 만들면서 배우는 챗봇")

    init_session_state(dict(msgs=[], running=False))
    msgs: list = st.session_state["msgs"]
    running: bool = st.session_state["running"]

    if "prompt" in st.session_state and st.session_state["prompt"] is not None:
        running = True
    else:
        running = False

    for row in msgs:
        with st.chat_message(row["role"]):
            st.markdown(row["content"])

    if prompt := st.chat_input("대화를 입력하세요!", disabled=running, key="prompt"):
        msg_user = chat_message_user(prompt)
        msgs.append(msg_user)

        msg_llm = chat_message_llm_stream("assistant", "gemma2:9b", msgs)
        msgs.append(msg_llm)

        st.rerun()
