"""The Wreath of Lights: a 'lights out' style puzzle on a ring of 8 bulbs."""
import math

import pygame

from .. import config as C
from .. import ui
from .base import PuzzleScene

N = 8
START_PRESSES = (0, 3, 5)  # applied to an all-lit wreath to scramble it
CENTER = (800, 500)
RING_R = 215
BULB_R = 40
BULB_COLORS = [C.RED, C.GOLD, C.GREEN, C.BLUE] * 2


class LightsPuzzle(PuzzleScene):
    pid = "wreath"
    title = "The Wreath of Lights"
    instructions = ("Clicking a bulb flips it AND its two neighbours (on turns off, off turns on). "
                    "Light up all 8 bulbs to wake the wreath!")
    hints = [
        "Clicking the same bulb twice undoes it, and the order of clicks doesn't matter.",
        "Only 3 clicks are needed. Press Reset and think before you click!",
        "Reset, then click the bulbs at 12 o'clock, at about half past 4, and at about half past 7.",
    ]
    reward = "green"
    reward_text = "The wreath glows brightly and a GREEN ornament rolls out from behind the bow!"

    def __init__(self, game):
        super().__init__(game)
        self.btn_reset = ui.Button((1230, 640, 250, 74), "Reset", 32, (70, 80, 110))
        self.reset()
        if self.solved:
            self.on = [True] * N
            self.btn_reset.visible = False

    def on_solved(self):
        self.on = [True] * N
        self.btn_reset.visible = False

    def reset(self):
        self.on = [True] * N
        for p in START_PRESSES:
            self._toggle(p)
        self.moves = 0

    def _toggle(self, i):
        for j in (i - 1, i, i + 1):
            self.on[j % N] = not self.on[j % N]

    @staticmethod
    def bulb_pos(i):
        a = math.radians(-90 + i * 360 / N)
        return (CENTER[0] + RING_R * math.cos(a), CENTER[1] + RING_R * math.sin(a))

    def handle_puzzle_event(self, e):
        if self.solved:
            return
        if self.btn_reset.clicked(e):
            self.game.sounds.play("click")
            self.reset()
            return
        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            for i in range(N):
                x, y = self.bulb_pos(i)
                if (e.pos[0] - x) ** 2 + (e.pos[1] - y) ** 2 <= (BULB_R + 10) ** 2:
                    self._toggle(i)
                    self.moves += 1
                    self.game.sounds.play(f"simon{i % 4}")
                    if all(self.on):
                        self.btn_reset.visible = False
                        self.complete(1.2)
                    return

    def draw_puzzle(self, surf):
        # leafy ring
        for k in range(60):
            a = k * 2 * math.pi / 60
            wob = 18 * math.sin(k * 2.3)
            r = RING_R + wob
            col = (20, 100, 50) if k % 2 else (30, 125, 60)
            pygame.draw.circle(surf, col, (int(CENTER[0] + r * math.cos(a)), int(CENTER[1] + r * math.sin(a))), 34)
        for k in range(14):
            a = k * 2 * math.pi / 14 + 0.2
            r = RING_R + (30 if k % 2 else -30)
            pygame.draw.circle(surf, (190, 20, 35), (int(CENTER[0] + r * math.cos(a)), int(CENTER[1] + r * math.sin(a))), 8)
        all_on = all(self.on)
        if all_on:
            ui.glow(surf, CENTER, 150, C.GOLD, 140)
            ui.star(surf, CENTER, 75, C.GOLD, C.WHITE)
        else:
            ui.star(surf, CENTER, 75, (90, 80, 50), (130, 115, 70))
        for i in range(N):
            x, y = self.bulb_pos(i)
            col = BULB_COLORS[i]
            # socket pointing to the centre
            a = math.radians(-90 + i * 360 / N)
            sx, sy = x - math.cos(a) * BULB_R * 0.9, y - math.sin(a) * BULB_R * 0.9
            pygame.draw.circle(surf, (90, 90, 100), (int(sx), int(sy)), 14)
            if self.on[i]:
                pulse = 1.0 + 0.08 * math.sin(self.t * 4 + i) if all_on else 1.0
                ui.glow(surf, (x, y), BULB_R * 2.4 * pulse, col, 170)
                pygame.draw.circle(surf, ui.lighten(col, 40), (int(x), int(y)), BULB_R)
                pygame.draw.circle(surf, C.WHITE, (int(x - 12), int(y - 12)), 9)
            else:
                pygame.draw.circle(surf, (50, 52, 62), (int(x), int(y)), BULB_R)
                pygame.draw.circle(surf, (85, 88, 100), (int(x - 12), int(y - 12)), 7)
            pygame.draw.circle(surf, (20, 20, 30), (int(x), int(y)), BULB_R, 3)
        ui.text(surf, f"Lit: {sum(self.on)} / {N}", (1230, 420), 40, C.GOLD, bold=True)
        ui.text(surf, f"Clicks: {self.moves}", (1230, 480), 34, C.CREAM)
        self.btn_reset.draw(surf)
