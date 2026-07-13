"""
AI Service

Demo-quality learning content for SpellCoach AI.
Production will replace static content with schema-validated AI responses.
"""

import random


MEANINGS = {
    "because": "You use this word to explain why something happened.",
    "friend": "Someone you like, trust, and enjoy spending time with.",
    "school": "A place where children go to learn with teachers and classmates.",
    "people": "More than one person — a group of humans.",
    "beautiful": "Very pretty or lovely to look at.",
    "different": "Not the same as something else.",
    "important": "Something that really matters and should not be forgotten.",
    "remember": "To keep something in your mind so you do not forget it.",
    "sentence": "A group of words that makes complete sense.",
    "surprise": "Something unexpected that makes you feel excited or amazed.",
    "adventure": "An exciting journey or experience with new things to discover.",
    "enormous": "Extremely big — much bigger than usual.",
    "favourite": "The one you like the best out of all the choices.",
    "knowledge": "What you know and have learned about the world.",
    "question": "Something you ask when you want to find out an answer.",
    "extraordinary": "Very unusual, special, or amazing.",
    "bountiful": "Large in amount and full of good things.",
    "expressive": "Showing thoughts or feelings clearly.",
    "pitching": "Throwing a ball towards someone in a game.",
    "foul play": "Unfair or dishonest behaviour in sport or life.",
}

EXAMPLE_SENTENCES = {
    "because": "I wore a jacket because it was cold outside.",
    "friend": "My friend helped me carry my library books.",
    "school": "We learned about planets at school today.",
    "people": "Many people gathered for the school concert.",
    "beautiful": "The garden looked beautiful after the rain.",
    "different": "Each butterfly had a different pattern on its wings.",
    "important": "It is important to drink water on hot days.",
    "remember": "I remember the first time I rode my bike.",
    "sentence": "Every sentence should start with a capital letter.",
    "surprise": "The birthday cake was a wonderful surprise.",
    "adventure": "Our hike through the forest felt like a real adventure.",
    "enormous": "The elephant was enormous compared to the birds.",
    "favourite": "Pizza is my favourite food on Friday nights.",
    "knowledge": "Reading books builds your knowledge every day.",
    "question": "She raised her hand to ask a thoughtful question.",
}

MEMORY_TIPS = {
    "because": "Big Elephants Can Always Understand Small Elephants — think B-E-C-A-U-S-E!",
    "friend": "A friend is there until the end — fri-END.",
    "school": "School is cool — say 'sch' at the start like 'school bus'.",
    "people": "Peo-ple — remember 'eo' in the middle like 'hero'.",
    "beautiful": "Be a YOU tiful speller — be-au-ti-ful in three beats.",
    "different": "Break it up: dif-fer-ent — three clear chunks.",
    "important": "Im-port-ant — the 'ant' at the end is tiny but important!",
    "remember": "Re-member — you member it again in your mind.",
    "sentence": "Sense in a sentence — it should make sense!",
    "surprise": "Sur-prise — imagine a prize that surprises you!",
    "adventure": "Ad-ven-ture — say it like an exciting journey.",
    "enormous": "E-nor-mous — the 'mous' sounds like 'mouse' but enormous!",
    "favourite": "Fav-our-ite — Australians love the 'ou' in favourite.",
    "knowledge": "Know-ledge — you know the ledge you climb with learning.",
    "question": "Ques-tion — the 'tion' sounds like 'shun'.",
}

HINTS = {
    "because": "You say this word when you explain why something happened.",
    "friend": "Someone kind you trust and play with.",
    "school": "A place where teachers help you learn every day.",
    "people": "The plural of person — think of a crowd.",
    "beautiful": "Means very pretty — it has four syllables.",
    "different": "Means not the same — it ends with 'ent'.",
    "important": "Something that really matters a lot.",
    "remember": "What you do so you do not forget.",
    "sentence": "A full thought made of words with a full stop.",
    "surprise": "Something unexpected that delights you.",
    "adventure": "An exciting journey full of discovery.",
    "enormous": "Another word for extremely huge.",
    "favourite": "The one you like more than all the others.",
    "knowledge": "All the things you have learned over time.",
    "question": "What you ask when you need an answer.",
}

ENCOURAGEMENTS = [
    "Great effort! Keep going — you're learning every time.",
    "Nice try! Spelling champions always keep practising.",
    "You're doing brilliantly — one more careful try.",
    "I love your persistence! Let's figure this one out together.",
    "Every great speller started exactly where you are now.",
    "Stay curious — you're closer than you think!",
    "Wonderful focus! Take your time and trust yourself.",
    "You should feel proud — practising makes progress.",
]

COMPLETION_MESSAGES = [
    "What an amazing practice session! You should feel really proud.",
    "You worked hard today — your spelling muscles are getting stronger!",
    "Fantastic job finishing your list. High five!",
    "Super effort from start to finish. You're a spelling star!",
]


def _lookup_word(word, dictionary, fallback_template):
    return dictionary.get(word.lower(), fallback_template.format(word=word))


def get_meaning(word):
    return _lookup_word(
        word,
        MEANINGS,
        "A useful word to learn — ask a grown-up what '{word}' means in a sentence.",
    )


def get_example_sentence(word):
    return _lookup_word(
        word,
        EXAMPLE_SENTENCES,
        f"Can you make your own sentence using the word '{word}'?",
    )


def get_memory_tip(word):
    return _lookup_word(
        word,
        MEMORY_TIPS,
        f"Break '{word}' into small chunks and say each part aloud.",
    )


def get_hint(word):
    return _lookup_word(
        word,
        HINTS,
        f"Think about when you might use the word '{word}' in a sentence.",
    )


def get_encouragement():
    return random.choice(ENCOURAGEMENTS)


def get_completion_message():
    return random.choice(COMPLETION_MESSAGES)


def get_parent_weekly_narrative(
    weekly_score,
    total_words,
    mastered_words,
    struggled_words,
    week_details,
):
    mastered_text = (
        ", ".join(mastered_words[:3])
        if mastered_words
        else "still building confidence"
    )
    struggled_text = (
        ", ".join(struggled_words[:3])
        if struggled_words
        else "none flagged"
    )

    if weekly_score == total_words:
        tone = "a perfect week"
    elif weekly_score >= total_words * 0.8:
        tone = "strong progress"
    elif weekly_score > 0:
        tone = "steady practice"
    else:
        tone = "a fresh start"

    return (
        f"For **{week_details}**, your child showed **{tone}** with "
        f"**{weekly_score} of {total_words}** words spelled correctly. "
        f"Words mastered on first try include **{mastered_text}**. "
        f"Focus areas for next time: **{struggled_text}**."
    )
