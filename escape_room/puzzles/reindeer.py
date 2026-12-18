"""Room 3 - The Reindeer Team: put the reindeer in the right order using the clues."""
import pygame

from .. import config as C
from .. import ui
from ..i18n import tr
from .base import PuzzleScene

REINDEER = ["dasher", "dancer", "comet", "cupid", "blitzen"]
SOLUTION = ["dasher", "comet", "dancer", "cupid", "blitzen"]   # position 1 (front) ... 5 (next to the sleigh)
SCARVES = {"dasher": C.RED, "dancer": (150, 70, 180), "comet": C.BLUE, "cupid": (235, 110, 160), "blitzen": C.GOLD}
SLOT_X = [250, 450, 650, 850, 1050]
SLOT_TOP = 500


def draw_reindeer(surf, center, scarf, size=1.0):
    x, y = center
    s = size
    brown, dark = (140, 90, 50), (90, 55, 30)
    for dx in (-30, -14, 18, 32):
        pygame.draw.line(surf, dark, (x + dx * s, y + 10 * s), (x + dx * s, y + 45 * s), max(3, int(6 * s)))
    pygame.draw.ellipse(surf, brown, (x - 45 * s, y - 15 * s, 90 * s, 40 * s))
    pygame.draw.line(surf, brown, (x - 30 * s, y), (x - 45 * s, y - 35 * s), max(6, int(16 * s)))
    pygame.draw.ellipse(surf, brown, (x - 70 * s, y - 52 * s, 42 * s, 28 * s))
    pygame.draw.circle(surf, (40, 25, 20), (int(x - 70 * s), int(y - 40 * s)), max(3, int(6 * s)))
    pygame.draw.circle(surf, (20, 20, 20), (int(x - 50 * s), int(y - 44 * s)), max(2, int(3 * s)))
    for ax in (-42, -34):
        pygame.draw.lines(surf, dark, False, [(x + ax * s, y - 50 * s), (x + (ax + 4) * s, y - 72 * s),
                                              (x + (ax + 12) * s, y - 80 * s)], max(2, int(4 * s)))
        pygame.draw.line(surf, dark, (x + (ax + 3) * s, y - 63 * s), (x + (ax - 6) * s, y - 70 * s), max(2, int(4 * s)))
    pygame.draw.line(surf, scarf, (x - 42 * s, y - 25 * s), (x - 28 * s, y - 8 * s), max(4, int(10 * s)))
    pygame.draw.circle(surf, (250, 245, 230), (int(x + 42 * s), int(y - 6 * s)), max(3, int(7 * s)))


class ReindeerPuzzle(PuzzleScene):
    pid = "reindeer"
    reward = "horseshoe"

    def __init__(self, game):
        super().__init__(game)
        self.slots = list(SOLUTION) if self.solved else [None] * 5
        self.btn = ui.Button((1230, 330, 280, 80), tr("puzzle.check"), 32, C.RED)
        self.btn.visible = not self.solved

    def slot_rect(self, i):
        return pygame.Rect(SLOT_X[i] - 90, SLOT_TOP, 180, 200)

    def handle_puzzle_event(self, e):
        if self.solved or not (e.type == pygame.MOUSEBUTTONDOWN and e.button == 1):
            return
        for i in range(5):
            if self.slot_rect(i).collidepoint(e.pos):
                options = [None] + REINDEER
                self.slots[i] = options[(options.index(self.slots[i]) + 1) % len(options)]
                self.game.sounds.play("click")
                return
        if self.btn.clicked(e):
            if None in self.slots:
                self.fail(tr("reindeer.incomplete"))
            elif len(set(self.slots)) < 5:
                self.fail(tr("reindeer.duplicate"))
            elif self.slots == SOLUTION:
                self.btn.visible = False
                self.game.sounds.play("correct")
                self.complete(0.8)
            else:
                right = sum(a == b for a, b in zip(self.slots, SOLUTION))
                self.fail(tr("reindeer.wrong", n=right))

    def draw_puzzle(self, surf):
        names = tr("reindeer.names")
        clues = pygame.Rect(120, 245, 1060, 210)
        ui.panel(surf, clues, (60, 40, 25), 210, C.GOLD, 18, 3)
        y = clues.top + 18
        for clue in tr("reindeer.clues"):
            ui.text(surf, "• " + clue, (clues.left + 30, y), 30, C.CREAM, serif=True)
            y += 46
        self.btn.draw(surf)
        # the team
        ui.text(surf, tr("reindeer.front"), (SLOT_X[0] - 95, SLOT_TOP - 30), 24, C.GOLD, bold=True)
        sleigh = pygame.Rect(1180, SLOT_TOP + 70, 300, 120)
        pygame.draw.polygon(surf, C.RED, [(sleigh.left, sleigh.top + 20), (sleigh.right - 40, sleigh.top),
                                          (sleigh.right, sleigh.top - 40), (sleigh.right - 10, sleigh.bottom - 20),
                                          (sleigh.left + 30, sleigh.bottom - 20)])
        pygame.draw.lines(surf, C.GOLD, False, [(sleigh.left - 20, sleigh.bottom), (sleigh.right, sleigh.bottom),
                                                (sleigh.right + 25, sleigh.bottom - 25)], 6)
        pygame.draw.line(surf, (110, 70, 35), (SLOT_X[0], SLOT_TOP + 120), (sleigh.left, SLOT_TOP + 120), 4)
        for i in range(5):
            r = self.slot_rect(i)
            hover = r.collidepoint(pygame.mouse.get_pos()) and not self.solved
            ui.panel(surf, r, (30, 40, 70), 220, C.GOLD if hover else (90, 110, 160), 16, 3)
            ui.text(surf, str(i + 1), (r.centerx, r.top + 8), 30, C.GOLD, "midtop", bold=True)
            who = self.slots[i]
            if who:
                draw_reindeer(surf, (r.centerx + 10, r.top + 120), SCARVES[who], 0.9)
                ui.text(surf, names[who], (r.centerx, r.bottom - 22), 26, C.CREAM, "center", bold=True)
            else:
                ui.text(surf, "?", (r.centerx, r.centery + 10), 60, (90, 110, 160), "center", bold=True)
        ui.text(surf, tr("reindeer.click"), (SLOT_X[2], SLOT_TOP + 215), 22, (180, 190, 220), "midtop")
