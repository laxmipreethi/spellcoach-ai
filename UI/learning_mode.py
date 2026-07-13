import streamlit as st

from UI.components import (
    render_mode_header,
    render_word_grid,
    render_word_hero,
)
from services.ai_service import (
    get_example_sentence,
    get_meaning,
    get_memory_tip,
)
from services.speech_service import speak_word


def render_learning_mode(
    selected_term_name,
    selected_week_name,
    words,
):
    render_mode_header(
        "📖",
        "Learning Mode",
        selected_term_name,
        selected_week_name,
    )

    st.caption("Your words this week")

    selected_word = st.selectbox(
        "Choose a word to explore",
        words,
        label_visibility="collapsed",
    )

    render_word_grid(words, selected_word)

    with st.container(border=True):
        render_word_hero(selected_word, learning=True)

        if st.button("🔊 Hear this word", use_container_width=True, type="primary"):
            speak_word(selected_word)

    meaning_column, tip_column = st.columns(2)

    with meaning_column:
        with st.container(border=True):
            st.markdown("#### 💬 What it means")
            st.write(get_meaning(selected_word))
            st.caption(get_example_sentence(selected_word))

    with tip_column:
        with st.container(border=True):
            st.markdown("#### 🧠 Memory trick")
            st.write(get_memory_tip(selected_word))
            st.caption("Say the trick out loud — it helps stick in your brain!")

    st.info(
        "Ready to test yourself? Switch to **Practice Mode** when you're set!"
    )
