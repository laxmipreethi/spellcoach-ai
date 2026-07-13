"""Weekly practice progress and session models."""

from models.word_progress import WordProgress


class PracticeSession:
    def __init__(
        self,
        session_id,
        started_at,
        completed_at=None,
        completed=False,
        word_results=None,
    ):
        self.session_id = session_id
        self.started_at = started_at
        self.completed_at = completed_at
        self.completed = completed
        self.word_results = word_results or {}

    def to_dict(self):
        return {
            "session_id": self.session_id,
            "started_at": self.started_at,
            "completed_at": self.completed_at,
            "completed": self.completed,
            "word_results": {
                word: progress.to_dict()
                for word, progress in self.word_results.items()
            },
        }

    @classmethod
    def from_dict(cls, data):
        word_results = {
            word: WordProgress.from_dict(progress_data)
            for word, progress_data in data.get("word_results", {}).items()
        }
        return cls(
            session_id=data["session_id"],
            started_at=data["started_at"],
            completed_at=data.get("completed_at"),
            completed=data.get("completed", False),
            word_results=word_results,
        )


class WeeklyProgress:
    SCHEMA_VERSION = 1

    def __init__(
        self,
        term_details,
        week_details,
        total_words,
        sessions=None,
    ):
        self.term_details = term_details
        self.week_details = week_details
        self.total_words = total_words
        self.sessions = sessions or []

    def latest_session(self):
        if not self.sessions:
            return None
        return self.sessions[-1]

    def latest_completed_session(self):
        completed_sessions = [
            session for session in self.sessions if session.completed
        ]
        if not completed_sessions:
            return None
        return completed_sessions[-1]

    def to_dict(self):
        return {
            "schema_version": self.SCHEMA_VERSION,
            "term_details": self.term_details,
            "week_details": self.week_details,
            "total_words": self.total_words,
            "sessions": [session.to_dict() for session in self.sessions],
        }

    @classmethod
    def from_dict(cls, data):
        sessions = [
            PracticeSession.from_dict(session_data)
            for session_data in data.get("sessions", [])
        ]
        return cls(
            term_details=data["term_details"],
            week_details=data["week_details"],
            total_words=data["total_words"],
            sessions=sessions,
        )
