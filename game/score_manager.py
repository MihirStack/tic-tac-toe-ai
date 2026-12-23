"""Fault-tolerant JSON scoreboard and recent match history."""

from datetime import datetime
import json
from pathlib import Path


class ScoreManager:
    """Load, update, and persist match statistics in a JSON file."""

    SCORE_KEYS = ("human_wins", "ai_wins", "draws")
    RESULT_KEYS = {"human": "human_wins", "ai": "ai_wins", "draw": "draws"}
    HISTORY_LIMIT = 20

    def __init__(self, path="data/scores.json"):
        self.path = Path(path)
        self.data = self._empty_data()
        self.load()

    @staticmethod
    def _empty_data():
        return {"human_wins": 0, "ai_wins": 0, "draws": 0, "history": []}

    @property
    def total_games(self):
        return sum(self.data[key] for key in self.SCORE_KEYS)

    def load(self):
        """Load valid values; missing, malformed, or unreadable files start empty."""
        try:
            loaded = json.loads(self.path.read_text(encoding="utf-8"))
            if not isinstance(loaded, dict):
                raise ValueError("Scoreboard JSON must contain an object")
            counts = {}
            for key in self.SCORE_KEYS:
                value = loaded.get(key, 0)
                if isinstance(value, bool) or not isinstance(value, int) or value < 0:
                    raise ValueError(f"Scoreboard field {key} must be a non-negative integer")
                counts[key] = value
            history = loaded.get("history", [])
            if not isinstance(history, list):
                raise ValueError("Scoreboard history must be a list")
            valid_history = [
                item for item in history
                if isinstance(item, dict)
                and item.get("result") in self.RESULT_KEYS
                and isinstance(item.get("difficulty"), str)
                and isinstance(item.get("moves"), int)
                and not isinstance(item.get("moves"), bool)
                and 0 <= item["moves"] <= 9
                and isinstance(item.get("date"), str)
            ]
            self.data = {**counts, "history": valid_history[:self.HISTORY_LIMIT]}
        except (OSError, ValueError, TypeError):
            self.data = self._empty_data()

    def record(self, result, difficulty="UNBEATABLE", moves=0):
        """Record a completed match and persist the updated scoreboard."""
        if result not in self.RESULT_KEYS:
            raise ValueError("Result must be human, ai, or draw")
        if not isinstance(moves, int) or isinstance(moves, bool) or not 0 <= moves <= 9:
            raise ValueError("Moves must be an integer between 0 and 9")

        self.data[self.RESULT_KEYS[result]] += 1
        self.data["history"].insert(0, {
            "result": result,
            "difficulty": difficulty,
            "moves": moves,
            "date": datetime.now().isoformat(timespec="seconds"),
        })
        self.data["history"] = self.data["history"][:self.HISTORY_LIMIT]
        self.save()

    def save(self):
        """Create the data directory if needed and write readable JSON."""
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(self.data, indent=2), encoding="utf-8")

    def reset(self):
        """Clear all totals and recent history, then persist the empty state."""
        self.data = self._empty_data()
        self.save()
