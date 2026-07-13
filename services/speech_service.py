
"""
Speech Service

This file contains speech-related functionality for SpellCoach AI.

For now, these are placeholder functions.
Later, this service may use the browser speech engine,
Azure Speech Services or another speech provider.
"""

import streamlit.components.v1 as components
import json


def speak_word(word):
    safe_word = json.dumps(word)

    components.html(
        f"""
        <script>
            const word = {safe_word};
            const speech = new SpeechSynthesisUtterance(word);
            window.speechSynthesis.cancel();
            window.speechSynthesis.speak(speech);
        </script>
        """,
        height=0,
    )