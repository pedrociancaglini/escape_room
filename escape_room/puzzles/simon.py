"""The Twinkling Tree: a colour-memory game (watch the ornaments, repeat the pattern)."""
import random

import pygame

from .. import config as C
from .. import ui
from .base import PuzzleScene

ROUNDS = [3, 4, 5, 6]
COLORS = [C.RED, C.GREEN, C.GOLD, C.BLUE]
POSITIONS = [(700, 420), (900, 420), (610, 605), (990, 605)]
RADIUS = 72
KEYS = {pygame.K_1: 0, pygame.K_2: 1, pygame.K_3: 2, pygame.K_4: 3,
        pygame.K_KP1: 0, pygame.K_KP2: 1, pygame.K_KP3: 2, pygame.K_KP4: 3}


class SimonPuzzle(PuzzleScene):
    pid = "tree"
    title = "The Twinkling Tree"
    instructions = ("The ornaments twinkle in a secret pattern. Watch closely, then click them in the "
                    "same order. Get through all 4 rounds to make the star shine!")
    hints = [
        "Give each person one colour to watch, and say the colours out loud as they flash.",
        "You can also press the keys 1 to 4 (the numbers under the ornaments).",
        "A mistake costs nothing: the same pattern is simply shown again. Take your time!",
    ]
    reward = "red"
    reward_text = "The star blazes to life and a RED ornament drops from the branches. There's a number painted on it!"

    def __init__(self, game):
        super().__init__(game)
        rnd = random.Random()
        self.sequence = []
        while len(self.sequence) < ROUNDS[-1]:
            c = rnd.randrange(4)
            if len(self.sequence) >= 2 and self.sequence[-1] == c == self.sequence[-2]:
                continue
            self.sequence.append(c)
        self.round = 0
        self.mode = "done" if self.solved else "idle"
        self.timer = 0.0
        self.show_index = 0
        self.lit = -1
        self.lit_t = 0.0
        self.pos = 0
        self.btn = ui.Button((1180, 440, 320, 80), "Start", 36, C.RED)

    def on_solved(self):
        self.mode = "done"
        self.btn.visible = False

    def length(self):
        return ROUNDS[self.round]

    def flash(self, i, dur):
        self.lit, self.lit_t = i, dur
        self.game.sounds.play(f"simon{i}")

    def begin_show(self, delay):
        self.mode, self.timer, self.show_index, self.pos = "wait", delay, 0, 0

    def handle_puzzle_event(self, e):
        if self.btn.clicked(e):
            self.begin_show(0.4)
            return
        if self.mode != "input":
            return
        idx = None
        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            for i, (x, y) in enumerate(POSITIONS):
                if (e.pos[0] - x) ** 2 + (e.pos[1] - y) ** 2 <= RADIUS ** 2:
                    idx = i
        elif e.type == pygame.KEYDOWN and e.key in KEYS:
            idx = KEYS[e.key]
        if idx is None:
            return
        self.flash(idx, 0.3)
        if idx == self.sequence[self.pos]:
            self.pos += 1
            if self.pos == self.length():
                self.round += 1
                if self.round == len(ROUNDS):
                    self.mode = "done"
                    self.complete(1.2)
                else:
                    self.say(f"Well done! Round {self.round + 1} coming up...", C.GOLD, 2.0)
                    self.begin_show(1.5)
        else:
            self.fail("Oops! Wrong ornament. Watch the pattern again...")
            self.begin_show(1.8)

    def update_puzzle(self, dt):
        if self.lit_t > 0:
            self.lit_t -= dt
            if self.lit_t <= 0:
                self.lit = -1
        if self.mode == "wait":
            self.timer -= dt
            if self.timer <= 0:
                self.mode, self.timer = "show", 0.0
        elif self.mode == "show":
            self.timer -= dt
            if self.timer <= 0:
                if self.show_index < self.length():
                    self.flash(self.sequence[self.show_index], 0.5)
                    self.show_index += 1
                    self.timer = 0.75
                else:
                    self.mode, self.pos = "input", 0
        self.btn.visible = self.mode in ("idle", "input")
        self.btn.label = "Start" if self.mode == "idle" else "Show again"

    def draw_puzzle(self, surf):
        done = self.mode == "done"
        for top, bottom, half in ((285, 480, 170), (350, 625, 285), (455, 770, 400)):
            pygame.draw.polygon(surf, (22, 95, 50), [(800, top), (800 - half, bottom), (800 + half, bottom)])
            pygame.draw.polygon(surf, (12, 60, 30), [(800, top), (800 - half, bottom), (800 + half, bottom)], 4)
        if done:
            ui.glow(surf, (800, 285), 160, C.GOLD, 160)
            ui.star(surf, (800, 285), 50, C.GOLD, C.WHITE)
        else:
            ui.star(surf, (800, 285), 50, (110, 95, 50), (150, 130, 70))
        for i, (p, col) in enumerate(zip(POSITIONS, COLORS)):
            lit = i == self.lit or done
            if lit:
                ui.glow(surf, p, RADIUS * 2.2, col, 170)
            ui.ornament(surf, p, RADIUS, col, lit=lit)
            ui.text(surf, str(i + 1), (p[0], p[1] + RADIUS + 22), 26, (210, 220, 240), "center")

        status = {
            "idle": "Gather round the screen and press Start when everyone is watching!",
            "wait": "Get ready...",
            "show": "Watch carefully...",
            "input": f"Your turn!\n{self.pos} of {self.length() if self.mode != 'done' else 0} clicked",
            "done": "The star is shining!",
        }[self.mode]
        ui.text(surf, f"Round {min(self.round + 1, len(ROUNDS))} of {len(ROUNDS)}", (110, 360), 40, C.GOLD, bold=True)
        for i in range(len(ROUNDS)):
            col = C.GOLD if i < self.round or done else (70, 80, 110)
            ui.star(surf, (130 + i * 60, 440), 22, col)
        ui.paragraph(surf, status, (100, 490, 400, 220), 36, C.CREAM)
        self.btn.draw(surf)
