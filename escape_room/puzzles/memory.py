"""Room 3 - The Letter Box: a memory game, find all the matching pairs."""
import random

import pygame

from .. import config as C
from .. import ui
from ..i18n import tr
from .base import PuzzleScene

SYMBOLS = ["star", "bell", "tree", "snowflake", "gift", "cane", "cookie", "ornament"]
CARD, GAP = 116, 14
GRID = pygame.Rect(800 - 2 * (CARD + GAP), 250, 4 * (CARD + GAP), 4 * (CARD + GAP))


class MemoryPuzzle(PuzzleScene):
    pid = "memory"
    reward = "key"

    def __init__(self, game):
        super().__init__(game)
        self.cards = SYMBOLS * 2
        random.shuffle(self.cards)
        self.matched = set(range(16)) if self.solved else set()
        self.open = []
        self.hide_t = 0.0
        self.tries = 0

    def card_rect(self, i):
        r, c = divmod(i, 4)
        return pygame.Rect(GRID.left + c * (CARD + GAP), GRID.top + r * (CARD + GAP), CARD, CARD)

    def gm_solve(self):
        self.matched = set(range(16))
        super().gm_solve()

    def handle_puzzle_event(self, e):
        if self.solved or self.hide_t > 0 or not (e.type == pygame.MOUSEBUTTONDOWN and e.button == 1):
            return
        for i in range(16):
            if self.card_rect(i).collidepoint(e.pos) and i not in self.matched and i not in self.open:
                self.open.append(i)
                self.game.sounds.play("click")
                if len(self.open) == 2:
                    self.tries += 1
                    a, b = self.open
                    if self.cards[a] == self.cards[b]:
                        self.matched.update(self.open)
                        self.open = []
                        self.game.sounds.play("correct")
                        if len(self.matched) == 16:
                            self.complete(0.8)
                    else:
                        self.hide_t = 1.0
                return

    def update_puzzle(self, dt):
        if self.hide_t > 0:
            self.hide_t -= dt
            if self.hide_t <= 0:
                self.open = []

    def draw_puzzle(self, surf):
        for i in range(16):
            r = self.card_rect(i)
            face_up = i in self.matched or i in self.open
            pygame.draw.rect(surf, (0, 0, 0), r.move(0, 5), border_radius=12)
            if face_up:
                pygame.draw.rect(surf, (250, 244, 228), r, border_radius=12)
                pygame.draw.rect(surf, C.GREEN if i in self.matched else C.GOLD, r, 4, border_radius=12)
                ui.symbol(surf, self.cards[i], r.center, 84)
            else:
                pygame.draw.rect(surf, C.DARK_RED, r, border_radius=12)
                pygame.draw.rect(surf, C.GOLD, r.inflate(-14, -14), 2, border_radius=8)
                ui.star(surf, r.center, 22, (200, 150, 50))
        ui.text(surf, tr("memory.pairs", n=len(self.matched) // 2, total=8), (130, 420), 34, C.GOLD, bold=True)
        ui.text(surf, tr("memory.tries", n=self.tries), (130, 475), 30, C.CREAM)
