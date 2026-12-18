"""You escaped! Santa's sleigh flies across the moon."""
import math
import random

import pygame

from .. import config as C
from .. import ui
from ..scene import Scene


def draw_sleigh(surf, x, y, t):
    dark = (15, 18, 40)
    # reins
    pygame.draw.line(surf, dark, (x + 40, y + 5), (x + 330, y - 25), 2)
    # reindeer
    for i in range(3):
        rx = x + 130 + i * 85
        ry = y - 12 - i * 10 + math.sin(t * 8 + i) * 3
        pygame.draw.ellipse(surf, dark, (rx - 28, ry - 10, 56, 22))
        pygame.draw.line(surf, dark, (rx + 22, ry - 4), (rx + 34, ry - 22), 6)
        pygame.draw.ellipse(surf, dark, (rx + 28, ry - 30, 20, 12))
        for dx in (-18, -8, 12, 20):
            k = math.sin(t * 10 + i + dx) * 6
            pygame.draw.line(surf, dark, (rx + dx, ry + 8), (rx + dx + k, ry + 24), 3)
        pygame.draw.lines(surf, dark, False, [(rx + 34, ry - 28), (rx + 30, ry - 42), (rx + 24, ry - 48)], 3)
        pygame.draw.lines(surf, dark, False, [(rx + 38, ry - 28), (rx + 42, ry - 44), (rx + 50, ry - 48)], 3)
        if i == 2:
            pygame.draw.circle(surf, (255, 40, 40), (int(rx + 48), int(ry - 24)), 5)
    # sleigh + santa + sack
    pygame.draw.circle(surf, dark, (x + 10, y - 30), 18)
    pygame.draw.circle(surf, dark, (x + 40, y - 40), 12)
    pygame.draw.polygon(surf, dark, [(x - 50, y - 20), (x + 70, y - 20), (x + 60, y + 15), (x - 40, y + 15)])
    pygame.draw.lines(surf, dark, False, [(x - 60, y + 25), (x + 70, y + 25), (x + 85, y + 12)], 4)


class VictoryScene(Scene):
    show_hud = False

    def __init__(self, game):
        super().__init__(game)
        self.t = 0.0
        self.played = False
        st = game.state
        self.time_left = st.time_left
        self.hints = st.hints_used
        self.elapsed = st.elapsed
        self.btn = ui.Button((C.WIDTH // 2 - 200, 790, 400, 74), "Back to title", 32, (70, 80, 110))
        rnd = random.Random()
        self.confetti = [[rnd.uniform(0, C.WIDTH), rnd.uniform(-C.HEIGHT, 0), rnd.uniform(60, 160),
                          rnd.choice([C.RED, C.GREEN, C.GOLD, C.BLUE, C.WHITE]), rnd.uniform(0, 6)]
                         for _ in range(140)]
        if self.time_left > 15 * 60:
            self.rating = "LEGENDARY! Santa wants to hire you all as Head Elves!"
        elif self.time_left > 0:
            self.rating = "You did it with time to spare. Christmas is saved!"
        else:
            self.rating = "A little late... but Santa waited for you. Christmas is saved!"

    def handle_event(self, e):
        if self.t > 2 and self.btn.clicked(e):
            self.game.go_to_title()

    def update(self, dt):
        self.t += dt
        if not self.played and self.game.sounds.ready("jingle"):
            self.played = True
            self.game.sounds.play("jingle")
        for c in self.confetti:
            c[1] += c[2] * dt
            c[4] += dt * 3
            if c[1] > C.HEIGHT:
                c[1] = -10

    def draw(self, surf):
        ui.night_sky(surf, self.t)
        mx, my = 1180, 300
        ui.glow(surf, (mx, my), 300, (255, 250, 210), 80)
        pygame.draw.circle(surf, (250, 245, 215), (mx, my), 170)
        x = (self.t * 220) % (C.WIDTH + 900) - 450
        y = 330 - 120 * math.sin(math.pi * max(0, min(1, x / C.WIDTH)))
        draw_sleigh(surf, x, y, self.t)
        pygame.draw.ellipse(surf, (220, 230, 248), (-200, 700, 1100, 400))
        pygame.draw.ellipse(surf, (235, 240, 252), (600, 720, 1300, 400))
        for cx, cy, col, _, ph in [(c[0], c[1], c[3], c[2], c[4]) for c in self.confetti]:
            w = int(6 + 4 * math.sin(ph))
            pygame.draw.rect(surf, col, (int(cx), int(cy), max(2, w), 10))
        ui.text(surf, "YOU ESCAPED!", (520, 120), 110, C.GOLD, "midtop", bold=True, serif=True)
        ui.text(surf, "Merry Christmas!", (520, 255), 64, C.CREAM, "midtop", serif=True)
        box = pygame.Rect(120, 380, 800, 300)
        ui.panel(surf, box, alpha=210)
        if self.time_left >= 0:
            t_line = f"Time left on the clock:  {ui.format_time(self.time_left)}"
        else:
            t_line = f"Overtime:  +{ui.format_time(self.time_left)}"
        ui.text(surf, t_line, (box.left + 40, box.top + 35), 38, C.WHITE, bold=True)
        ui.text(surf, f"Total time played:  {ui.format_time(self.elapsed)}", (box.left + 40, box.top + 95), 32, C.CREAM)
        ui.text(surf, f"Hints used:  {self.hints}", (box.left + 40, box.top + 145), 32, C.CREAM)
        ui.paragraph(surf, self.rating, (box.left + 40, box.top + 200, box.width - 80, 60), 28, C.GOLD, bold=True)
        if self.t > 2:
            self.btn.draw(surf)
