"""Per-word practice progress within a session."""


class WordProgress:
    def __init__(
        self,
        word,
        attempts=0,
        hints_used=0,
        answered_correctly=False,
        first_correct_attempt=None,
    ):
        self.word = word
        self.attempts = attempts
        self.hints_used = hints_used
        self.answered_correctly = answered_correctly
        self.first_correct_attempt = first_correct_attempt

    def to_dict(self):
        return {
            "word": self.word,
            "attempts": self.attempts,
            "hints_used": self.hints_used,
            "answered_correctly": self.answered_correctly,
            "first_correct_attempt": self.first_correct_attempt,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            word=data["word"],
            attempts=data.get("attempts", 0),
            hints_used=data.get("hints_used", 0),
            answered_correctly=data.get("answered_correctly", False),
            first_correct_attempt=data.get("first_correct_attempt"),
        )
