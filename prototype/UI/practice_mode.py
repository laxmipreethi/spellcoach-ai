import streamlit as st

from UI.components import (
    render_completion_screen,
    render_feedback_learn,
    render_feedback_success,
    render_hint_bubble,
    render_mode_header,
    render_progress_header,
)
from services.ai_service import get_completion_message
from services.feedback_service import get_correct_feedback, get_incorrect_feedback
from services.hint_service import get_hint_for_level
from services.progress_analytics import get_mastered_words, get_struggled_words
from services.progress_service import (
    complete_session,
    load_weekly_progress,
    record_attempt,
    record_hint,
    reset_session,
)
from services.speech_service import speak_word


def _hint_level_key(selected_list_key, practice_index):
    return f"hint_level_{selected_list_key}_{practice_index}"


def _feedback_key(selected_list_key, practice_index):
    return f"feedback_{selected_list_key}_{practice_index}"


def _get_hint_level(selected_list_key, practice_index):
    return st.session_state.get(
        _hint_level_key(selected_list_key, practice_index),
        0,
    )


def _set_hint_level(selected_list_key, practice_index, level):
    st.session_state[_hint_level_key(selected_list_key, practice_index)] = level


def _clear_feedback(selected_list_key, practice_index):
    key = _feedback_key(selected_list_key, practice_index)
    if key in st.session_state:
        del st.session_state[key]


def render_practice_mode(
    selected_term_name,
    selected_week_name,
    selected_list_key,
    words,
):
    render_mode_header(
        "✏️",
        "Practice Mode",
        selected_term_name,
        selected_week_name,
    )

    if "practice_index" not in st.session_state:
        st.session_state.practice_index = 0

    if "score" not in st.session_state:
        st.session_state.score = 0

    if "answered_correctly" not in st.session_state:
        st.session_state.answered_correctly = False

    if "practice_complete" not in st.session_state:
        st.session_state.practice_complete = False

    if st.session_state.practice_complete:
        progress = load_weekly_progress(selected_term_name, selected_week_name)
        session = progress.latest_completed_session() if progress else None
        mastered_words = get_mastered_words(session) if session else []
        struggled_words = get_struggled_words(session) if session else []

        render_completion_screen(
            st.session_state.score,
            len(words),
            get_completion_message(),
            mastered_words,
            struggled_words,
        )

        action_column, back_column = st.columns(2)
        with action_column:
            if st.button("Practice again", use_container_width=True, type="primary"):
                reset_session(
                    selected_term_name,
                    selected_week_name,
                    words,
                )
                st.session_state.practice_index = 0
                st.session_state.score = 0
                st.session_state.answered_correctly = False
                st.session_state.practice_complete = False
                st.rerun()

        with back_column:
            if st.button("Back to word list", use_container_width=True):
                st.session_state.practice_complete = False
                st.session_state.practice_index = 0
                st.session_state.score = 0
                st.session_state.answered_correctly = False
                st.rerun()

        return

    correct_word = words[st.session_state.practice_index]
    current_number = st.session_state.practice_index + 1

    with st.container(border=True):
        render_progress_header(
            current_number,
            len(words),
            st.session_state.score,
        )

        progress = current_number / len(words)
        st.progress(progress)

        st.caption("Listen, then type the spelling.")

        if st.button("Hear the word", use_container_width=True):
            speak_word(f"Please spell the word, {correct_word}")

        user_answer = st.text_input(
            "Your spelling",
            placeholder="Type here…",
            key=(
                f"answer_{selected_list_key}_"
                f"{st.session_state.practice_index}"
            ),
            label_visibility="collapsed",
        )

        feedback = st.session_state.get(
            _feedback_key(selected_list_key, st.session_state.practice_index)
        )
        if feedback:
            if feedback["type"] == "success":
                render_feedback_success(feedback)
            else:
                render_feedback_learn(feedback)

        hint_level = _get_hint_level(
            selected_list_key,
            st.session_state.practice_index,
        )
        if hint_level > 0:
            render_hint_bubble(get_hint_for_level(correct_word, hint_level))

        action_column, hint_column = st.columns(2)
        with action_column:
            if st.button("Check spelling", use_container_width=True, type="primary"):
                if not user_answer.strip():
                    st.session_state[
                        _feedback_key(
                            selected_list_key,
                            st.session_state.practice_index,
                        )
                    ] = {
                        "type": "learn",
                        "title": "Give it a go",
                        "emoji": "✏️",
                        "message": (
                            "Type your best guess — every try helps you learn."
                        ),
                        "tip": "Press Hear the word if you would like to listen again.",
                    }
                else:
                    is_correct = (
                        user_answer.strip().lower() == correct_word.lower()
                    )
                    record_attempt(
                        selected_term_name,
                        selected_week_name,
                        correct_word,
                        is_correct,
                        words,
                    )

                    if is_correct:
                        if not st.session_state.answered_correctly:
                            st.session_state.score += 1
                            st.session_state.answered_correctly = True

                        st.session_state[
                            _feedback_key(
                                selected_list_key,
                                st.session_state.practice_index,
                            )
                        ] = get_correct_feedback(correct_word)
                    else:
                        st.session_state[
                            _feedback_key(
                                selected_list_key,
                                st.session_state.practice_index,
                            )
                        ] = get_incorrect_feedback(correct_word, user_answer)

                st.rerun()

        with hint_column:
            if st.button("Show hint", use_container_width=True):
                next_level = min(hint_level + 1, 3)
                _set_hint_level(
                    selected_list_key,
                    st.session_state.practice_index,
                    next_level,
                )
                record_hint(
                    selected_term_name,
                    selected_week_name,
                    correct_word,
                    words,
                )
                st.rerun()

    if st.button(
        "Next word",
        use_container_width=True,
        disabled=not st.session_state.answered_correctly,
    ):
        _clear_feedback(selected_list_key, st.session_state.practice_index)
        _set_hint_level(selected_list_key, st.session_state.practice_index, 0)

        if st.session_state.practice_index == len(words) - 1:
            complete_session(
                selected_term_name,
                selected_week_name,
            )
            st.session_state.practice_complete = True
        else:
            st.session_state.practice_index += 1
            st.session_state.answered_correctly = False

        st.rerun()

    if not st.session_state.answered_correctly:
        st.caption("Spell the word correctly to unlock the next one.")
