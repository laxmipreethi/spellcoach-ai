"""Progressive hint levels — deterministic levels 1–2, AI at level 3."""

from services.ai_service import get_hint


def get_hint_for_level(word, level):
    clean_word = word.strip()
    letters = list(clean_word)
    vowels = [char for char in letters if char.lower() in "aeiou"]

    if level <= 1:
        return {
            "level": 1,
            "title": "Letter count",
            "emoji": "🔢",
            "text": f"This word has {len(clean_word.replace(' ', ''))} letters.",
        }

    if level == 2:
        first = clean_word[0]
        last = clean_word[-1]
        vowel_hint = ""
        if vowels:
            vowel_hint = f" It uses the vowel “{vowels[0].lower()}”."
        return {
            "level": 2,
            "title": "First and last",
            "emoji": "🔤",
            "text": (
                f"It starts with “{first}” and ends with “{last}”.{vowel_hint}"
            ),
        }

    return {
        "level": 3,
        "title": "Memory clue",
        "emoji": "💡",
        "text": get_hint(clean_word),
    }
