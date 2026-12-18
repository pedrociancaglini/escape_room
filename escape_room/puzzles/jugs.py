"""Room 3 - The Water Trough: measure exactly 4 litres with a 5 L and a 3 L jug."""
import pygame

from .. import config as C
from .. import ui
from ..i18n import tr
from .base import PuzzleScene

CAP = [5, 3]
GOAL = 4
JUG_X = [560, 1040]
BOTTOM = 560
UNIT = 52      # pixels per litre
WIDTH = [170, 140]
WATER = (80, 160, 240)


class JugsPuzzle(PuzzleScene):
    pid = "jugs"
    reward = "bucket"

    def __init__(self, game):
        super().__init__(game)
        self.level = [GOAL, 0] if self.solved else [0, 0]
        self.moves = 0
        self.fill = [ui.Button((x - 100, 590, 200, 62), tr("jugs.fill"), 28, C.BLUE) for x in JUG_X]
        self.empty = [ui.Button((x - 100, 662, 200, 62), tr("jugs.empty"), 28, (90, 95, 115)) for x in JUG_X]
        self.pour_r = ui.Button((700, 330, 200, 66), tr("jugs.pour_right"), 28, C.GREEN)
        self.pour_l = ui.Button((700, 420, 200, 66), tr("jugs.pour_left"), 28, C.GREEN)
        self.shown = list(self.level)

    def act(self, kind, i=0):
        a, b = self.level
        if kind == "fill":
            self.level[i] = CAP[i]
        elif kind == "empty":
            self.level[i] = 0
        elif kind == "pour":   # from jug i into the other one
            j = 1 - i
            amount = min(self.level[i], CAP[j] - self.level[j])
            self.level[i] -= amount
            self.level[j] += amount
        if self.level != [a, b]:
            self.moves += 1
            self.game.sounds.play("click")
        if self.level[0] == GOAL:
            self.complete(1.0)

    def handle_puzzle_event(self, e):
        if self.solved:
            return
        for i in range(2):
            if self.fill[i].clicked(e):
                self.act("fill", i)
            elif self.empty[i].clicked(e):
                self.act("empty", i)
        if self.pour_r.clicked(e):
            self.act("pour", 0)
        elif self.pour_l.clicked(e):
            self.act("pour", 1)

    def update_puzzle(self, dt):
        for i in range(2):
            self.shown[i] += (self.level[i] - self.shown[i]) * min(1.0, dt * 6)

    def draw_puzzle(self, surf):
        goal = pygame.Rect(1220, 290, 330, 150)
        ui.panel(surf, goal, alpha=200, radius=16)
        ui.paragraph(surf, tr("jugs.goal", n=GOAL), goal.inflate(-30, -30), 30, C.GOLD, "center", bold=True)
        for i, x in enumerate(JUG_X):
            h = CAP[i] * UNIT
            jug = pygame.Rect(0, 0, WIDTH[i], h)
            jug.midbottom = (x, BOTTOM)
            water = jug.copy()
            water.height = int(self.shown[i] * UNIT)
            water.bottom = jug.bottom
            pygame.draw.rect(surf, (40, 50, 75), jug, border_bottom_left_radius=18, border_bottom_right_radius=18)
            if water.height > 0:
                pygame.draw.rect(surf, WATER, water, border_bottom_left_radius=18, border_bottom_right_radius=18)
            for k in range(1, CAP[i]):
                y = jug.bottom - k * UNIT
                pygame.draw.line(surf, (200, 210, 230), (jug.left, y), (jug.left + 25, y), 2)
                ui.text(surf, str(k), (jug.left - 10, y), 20, (200, 210, 230), "midright")
            pygame.draw.rect(surf, (220, 230, 245), jug, 5, border_bottom_left_radius=18, border_bottom_right_radius=18)
            pygame.draw.arc(surf, (220, 230, 245), (jug.right - 20, jug.top + 20, 60, h * 0.6), -1.4, 1.4, 6)
            ui.text(surf, tr("jugs.name", n=CAP[i]), (x, jug.top - 40), 28, C.CREAM, "center", bold=True)
            ui.text(surf, f"{self.level[i]} L", (x, jug.centery), 44, C.WHITE, "center", bold=True)
            self.fill[i].draw(surf)
            self.empty[i].draw(surf)
        self.pour_r.draw(surf)
        self.pour_l.draw(surf)
        ui.text(surf, tr("jugs.moves", n=self.moves), (1300, 700), 28, C.CREAM)
