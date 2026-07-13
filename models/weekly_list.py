"""
Weekly List Model

This file contains the WeeklyList class.

A WeeklyList represents one teacher's weekly spelling list.
It is the core business object used throughout SpellCoach AI.
"""


class WeeklyList:
    def __init__(self, term_details, week_details, words):
        self.term_details = term_details
        self.week_details = week_details
        self.words = words