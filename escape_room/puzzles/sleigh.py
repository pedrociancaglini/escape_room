"""Room 3 exit - the sleigh's launch panel: three levers, then lift off!"""
import math

import pygame

from .. import config as C
from .. import ui
from ..i18n import tr
from .base import PuzzleScene

LEVER_X = [520, 800, 1080]


class SleighPanel(PuzzleScene):
    pid = "sleigh"

    def __init__(self, game):
        super().__init__(game)
        self.values = [0, 0, 0]
        self.ups = [ui.Button((x - 55, 250, 110, 60), "▲", 30, (60, 70, 110)) for x in LEVER_X]
        self.downs = [ui.Button((x - 55, 470, 110, 60), "▼", 30, (60, 70, 110)) for x in LEVER_X]
        self.btn = ui.Button((C.WIDTH // 2 - 200, 638, 400, 84), tr("sleigh.launch"), 40, C.RED)
        self.launch_t = None

    def unlocked(self, i):
        return self.game.state.has(C.SLEIGH_LEVERS[i])

    def gm_solve(self):
        self.values = [C.STABLE_ITEMS[k][1] for k in C.SLEIGH_LEVERS]
        for k in C.SLEIGH_LEVERS:
            if k not in self.game.state.inventory:
                self.game.state.inventory.append(k)
        self.launch()

    def launch(self):
        if not all(self.unlocked(i) for i in range(3)):
            self.fail(tr("sleigh.locked"))
        elif self.values == [C.STABLE_ITEMS[k][1] for k in C.SLEIGH_LEVERS]:
            self.game.sounds.play("unlock")
            self.game.state.mark_solved(self.pid)
            self.launch_t = 0.0
            self.msg_t = 0.0
        else:
            self.fail(tr("sleigh.wrong"))

    def handle_puzzle_event(self, e):
        if self.launch_t is not None:
            return
        for i in range(3):
            if not self.unlocked(i):
                continue
            if self.ups[i].clicked(e):
                self.values[i] = (self.values[i] + 1) % 10
                self.game.sounds.play("click")
            elif self.downs[i].clicked(e):
                self.values[i] = (self.values[i] - 1) % 10
                self.game.sounds.play("click")
        if self.btn.clicked(e):
            self.launch()

    def update_puzzle(self, dt):
        if self.launch_t is not None:
            self.launch_t += dt
            if self.launch_t > 2.5:
                self.game.next_room()

    def draw_puzzle(self, surf):
        panel = pygame.Rect(330, 230, 940, 395)
        pygame.draw.rect(surf, (120, 20, 30), panel, border_radius=30)
        pygame.draw.rect(surf, C.GOLD, panel, 5, border_radius=30)
        dx = self.shake_offset()
        for i, x in enumerate(LEVER_X):
            key = C.SLEIGH_LEVERS[i]
            color = C.STABLE_ITEMS[key][0]
            disp = pygame.Rect(0, 0, 150, 140)
            disp.midtop = (x + dx, 320)
            pygame.draw.rect(surf, (20, 20, 30), disp, border_radius=14)
            pygame.draw.rect(surf, color, disp, 7, border_radius=14)
            if self.unlocked(i):
                ui.text(surf, str(self.values[i]), disp.center, 96, C.WHITE, "center", bold=True)
                self.ups[i].draw(surf)
                self.downs[i].draw(surf)
            else:
                ui.text(surf, "?", disp.center, 80, (90, 90, 110), "center", bold=True)
                ui.text(surf, tr("sleigh.missing"), (x, 290), 20, (220, 180, 180), "center")
            center = (x, 578)
            if self.unlocked(i):
                ui.item(surf, key, center, 70)
            else:
                ui.item_placeholder(surf, key, center, 70)
        if self.launch_t is None:
            self.btn.draw(surf)
        else:
            k = min(1.0, self.launch_t / 1.5)
            ui.glow(surf, (800, 700), int(200 + 200 * k), C.GOLD, 160)
            ui.text(surf, tr("sleigh.liftoff"), (800 + math.sin(self.launch_t * 40) * 4, 710), 64, C.GOLD,
                    "center", bold=True, serif=True)
