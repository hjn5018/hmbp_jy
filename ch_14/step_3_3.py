import streamlit as st
from step_1_2 import upload_image
from step_1_3 import clear_session, init_session
from step_3_1 import generate_feedback
from step_3_2 import init_page, reset_quiz, set_quiz

def show_quiz():
    zipped = zip(
        range(len(st.session_state["quiz"])),
        st.session_state["quiz"],
        st.session_state["answ"],
        st.session_state["audio"],
    )
    for idx, quiz, answ, audio in zipped:
        key_input, key_feedback = f"input_{idx}", f"feedback_{idx}"
        init_session({key_input: "", key_feedback: ""})

        with st.form(f"form_question_{idx}", border=True):
            st.success(f"### {quiz}")
            st.audio(audio)
            col_user_input, col_submit = st.columns([8, 2])
            with col_user_input:
                user_input = st.text_input(
                    key_input,
                    value=st.session_state[key_input],
                    key=key_input,
                    label_visibility="collapsed",
                )
            with col_submit:
                submitted = st.form_submit_button("정답 제출",
                                                  use_container_width=True)
            if user_input and submitted:
                with st.spinner():
                    feedback = generate_feedback(user_input, answ)
                    st.session_state[key_feedback] = feedback
            if st.session_state[key_feedback]:
                with st.expander("해설 보기", expanded=True):
                    st.markdown(st.session_state[key_feedback])

if __name__ == "__main__":
    init_page()
    if img := upload_image(on_change=clear_session):
        set_quiz(img)
        show_quiz()
        reset_quiz()