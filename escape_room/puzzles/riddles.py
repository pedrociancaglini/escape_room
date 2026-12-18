"""Stockings by the Fireplace: three Christmas riddles, one per stocking."""
import pygame

from .. import config as C
from .. import ui
from .base import PuzzleScene

# (riddle, accepted answers after ui.normalize(), hints)
RIDDLES = [
    ("I'm tall when I'm young and short when I'm old. On Christmas Eve I glow with a tiny flame. What am I?",
     {"candle", "candles"},
     ["Something on the dinner table that slowly melts while it burns...", "It starts with C and has 6 letters."]),
    ("What do you call a snowman in July?",
     {"puddle", "puddleofwater", "water", "slush"},
     ["What happens to snow when it gets hot?", "It's what you jump into with rubber boots: P _ _ _ _ _"]),
    ("What do elves learn at school?",
     {"elfabet", "elfabet", "elphabet", "alphabet", "elfalphabet", "alfabet"},
     ["It's a pun! What is the very first thing every child learns at school?", "The ELF-A-BET (like the alphabet, but for elves)!"]),
]
STOCKING_X = [560, 800, 1040]
STOCKING_COLORS = [C.RED, C.GREEN, C.RED]


def draw_stocking(surf, x, y, color, filled, highlight=False):
    if highlight:
        ui.glow(surf, (x + 10, y + 70), 110, C.GOLD, 90)
    if filled:
        ui.candy_cane(surf, (x + 12, y - 10), 70)
        ui.gift(surf, (x - 38, y - 30, 40, 36), C.BLUE, C.GOLD, bow=False)
    body = [(x - 34, y + 30), (x + 34, y + 30), (x + 34, y + 110), (x + 72, y + 128), (x + 72, y + 158),
            (x + 20, y + 158), (x - 34, y + 128)]
    pygame.draw.polygon(surf, color, body)
    pygame.draw.polygon(surf, ui.darken(color, 60), body, 3)
    pygame.draw.rect(surf, C.SNOW, (x - 42, y, 84, 34), border_radius=10)
    pygame.draw.rect(surf, (190, 200, 215), (x - 42, y, 84, 34), 2, border_radius=10)


class RiddlePuzzle(PuzzleScene):
    pid = "fireplace"
    title = "Stockings by the Fireplace"
    instructions = "Each stocking has a riddle pinned to it. Answer all three riddles to fill the stockings!"
    reward = "blue"
    reward_text = "Something heavy drops into the last stocking: a BLUE ornament with a number on it!"

    def __init__(self, game):
        super().__init__(game)
        self.input = ui.TextInput((520, 650, 420, 80), max_len=22, placeholder="Your answer...", size=40)
        self.btn = ui.Button((960, 650, 190, 80), "Check", 34, C.RED)
        if self.solved:
            self.input.enabled = False
            self.btn.visible = False

    @property
    def index(self):
        if self.solved:
            return len(RIDDLES)
        return self.game.state.progress.get(self.pid, 0)

    def hint_key(self):
        return f"{self.pid}{min(self.index, len(RIDDLES) - 1)}"

    def hint_list(self):
        return RIDDLES[min(self.index, len(RIDDLES) - 1)][2]

    def check(self):
        guess = ui.normalize(self.input.value)
        if not guess:
            return
        if guess in RIDDLES[self.index][1]:
            self.input.clear()
            nxt = self.index + 1
            self.game.state.progress[self.pid] = nxt
            self.hint_view = None
            if nxt == len(RIDDLES):
                self.input.enabled = False
                self.btn.visible = False
                self.complete(0.8)
            else:
                self.game.sounds.play("correct")
                self.say("Correct! On to the next stocking...", C.GOLD)
                self.game.state.save()
        else:
            self.fail(f"\"{self.input.value.strip()}\" doesn't fit... try again!")
            self.input.clear()

    def handle_puzzle_event(self, e):
        if self.btn.clicked(e) or self.input.handle_event(e) == "submit":
            self.check()

    def update_puzzle(self, dt):
        self.input.update(dt)

    def draw_puzzle(self, surf):
        idx = self.index
        pygame.draw.rect(surf, (120, 75, 40), (380, 238, 840, 22), border_radius=6)
        for i, x in enumerate(STOCKING_X):
            draw_stocking(surf, x, 262, STOCKING_COLORS[i], i < idx, i == idx)
            if i < idx:
                ui.check_badge(surf, (x + 60, 290), 18)
        box = pygame.Rect(260, 440, 1080, 185)
        ui.panel(surf, box, (60, 40, 25), 210, C.GOLD, 20, 3)
        if idx < len(RIDDLES):
            ui.text(surf, f"Riddle {idx + 1} of {len(RIDDLES)}", (box.left + 24, box.top + 10), 24, C.GOLD, bold=True)
            ui.paragraph(surf, RIDDLES[idx][0], (box.left + 50, box.top + 48, box.width - 100, 130), 38,
                         C.CREAM, align="center", serif=True)
        else:
            ui.text(surf, "All the stockings are full!", box.center, 46, C.GOLD, "center", bold=True, serif=True)
        if not self.solved:
            self.input.draw(surf, self.shake_offset())
            self.btn.draw(surf)
