"""Game progress, with save/load so a crash never ruins the evening."""
import json
from dataclasses import asdict, dataclass, field, fields

from . import config as C


@dataclass
class GameState:
    time_left: float = field(default_factory=lambda: C.GAME_MINUTES * 60.0)
    elapsed: float = 0.0
    solved: list = field(default_factory=list)
    inventory: list = field(default_factory=list)
    hints: dict = field(default_factory=dict)       # hint key -> hints revealed
    hints_used: int = 0
    progress: dict = field(default_factory=dict)    # partial puzzle progress
    time_up_shown: bool = False
    room: int = 0
    finished: bool = False

    # ------------------------------------------------------------ queries
    def is_solved(self, pid):
        return pid in self.solved

    def has(self, item):
        return item in self.inventory

    @property
    def room_puzzles(self):
        return C.ROOM_PUZZLES[min(self.room, len(C.ROOM_PUZZLES) - 1)]

    @property
    def puzzles_solved(self):
        return sum(1 for p in self.room_puzzles if p in self.solved)

    # ------------------------------------------------------------ changes
    def mark_solved(self, pid, reward=None):
        if pid not in self.solved:
            self.solved.append(pid)
        if reward and reward not in self.inventory:
            self.inventory.append(reward)
        self.save()

    def reveal_hint(self, key):
        self.hints[key] = self.hints.get(key, 0) + 1
        self.hints_used += 1
        self.time_left -= C.HINT_PENALTY_SECONDS
        self.save()
        return self.hints[key]

    # ------------------------------------------------------------ persistence
    def save(self):
        try:
            C.SAVE_FILE.write_text(json.dumps(asdict(self), indent=2), encoding="utf-8")
        except OSError:
            pass

    @classmethod
    def load(cls):
        try:
            data = json.loads(C.SAVE_FILE.read_text(encoding="utf-8"))
            names = {f.name for f in fields(cls)}
            return cls(**{k: v for k, v in data.items() if k in names})
        except (OSError, ValueError, TypeError):
            return cls()

    @staticmethod
    def has_save():
        return C.SAVE_FILE.exists()

    @staticmethod
    def delete_save():
        try:
            C.SAVE_FILE.unlink()
        except OSError:
            pass
