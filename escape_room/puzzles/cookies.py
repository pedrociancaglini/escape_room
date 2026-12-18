"""Plate of Cookies: picture maths (with an order-of-operations trap)."""
import pygame

from .. import config as C
from .. import ui
from .base import PuzzleScene

# candy cane = 4, bell = 2, cookie = 1  ->  cookie + cane x bell = 1 + 8 = 9
ROWS = [
    (["cane", "+", "cane", "+", "cane"], "12"),
    (["cane", "+", "bell", "+", "bell"], "8"),
    (["bell", "+", "cookie", "+", "cookie"], "4"),
    (["cookie", "+", "cane", "×", "bell"], "?"),
]
ANSWER = "9"
ROW_Y = [280, 375, 470, 578]
ICON = 76


class CookiePuzzle(PuzzleScene):
    pid = "cookies"
    title = "The Plate of Cookies"
    instructions = ("A note under the cookies says: \"Only clever elves may have the treat inside the jar!\" "
                    "Work out what each picture is worth and solve the last line.")
    hints = [
        "Start with the first line: three candy canes make 12, so one candy cane is worth...?",
        "Candy cane = 4, bell = 2, cookie = 1. Now look carefully at the last line's signs!",
        "Multiplication comes before addition: 1 + (4 × 2) = 9.",
    ]
    reward = "gold"
    reward_text = "The cookie jar pops open! Hidden under the cookies is a GOLD ornament with a number on it."

    def __init__(self, game):
        super().__init__(game)
        self.input = ui.TextInput((690, 655, 200, 80), max_len=3, placeholder="?", size=44)
        self.btn = ui.Button((910, 655, 190, 80), "Check", 34, C.RED)
        if self.solved:
            self.input.value = ANSWER
            self.input.enabled = False
            self.btn.visible = False

    def check(self):
        guess = self.input.value.strip()
        if not guess:
            return
        if guess == ANSWER:
            self.game.sounds.play("correct")
            self.input.enabled = False
            self.btn.visible = False
            self.complete(0.8)
        elif guess == "10":
            self.fail("So close! But maths has rules about which sign goes first...")
            self.input.clear()
        else:
            self.fail(f"{guess}? Not quite... try again!")
            self.input.clear()

    def handle_puzzle_event(self, e):
        if self.btn.clicked(e) or self.input.handle_event(e) == "submit":
            self.check()

    def update_puzzle(self, dt):
        self.input.update(dt)

    def draw_icon(self, surf, kind, center):
        if kind == "cane":
            ui.candy_cane(surf, center, ICON - 6)
        elif kind == "bell":
            ui.bell(surf, center, ICON)
        else:
            ui.cookie(surf, center, ICON - 8)

    def draw_puzzle(self, surf):
        final = pygame.Rect(370, ROW_Y[3] - 55, 860, 110)
        ui.panel(surf, final, (60, 40, 20), 170, C.GOLD, 18, 2)
        for (tokens, result), y in zip(ROWS, ROW_Y):
            widths = [110 if t in ("cane", "bell", "cookie") else 60 for t in tokens] + [60, 110]
            x = 800 - sum(widths) // 2
            for tok, w in zip(tokens + ["=", result], widths):
                cx = x + w // 2
                if tok in ("cane", "bell", "cookie"):
                    self.draw_icon(surf, tok, (cx, y))
                elif tok == "?":
                    ui.text(surf, "?", (cx, y), 64, C.GOLD, "center", bold=True)
                else:
                    ui.text(surf, tok, (cx, y), 56, C.WHITE, "center", bold=True)
                x += w
        ui.text(surf, "Answer:", (670, 695), 34, C.CREAM, "midright")
        self.input.draw(surf, self.shake_offset())
        self.btn.draw(surf)
