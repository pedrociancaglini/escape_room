"""Pile of Presents: a classic 3x3 sliding puzzle."""
import random

import pygame

from .. import config as C
from .. import ui
from .base import PuzzleScene

TILE = 150
BOARD = pygame.Rect(575, 250, TILE * 3, TILE * 3)
GOAL = [1, 2, 3, 4, 5, 6, 7, 8, 0]
SHUFFLE_MOVES = 30
TILE_COLORS = [C.RED, C.GREEN, C.BLUE, (150, 60, 170), (220, 110, 30), (30, 150, 150), (200, 50, 110), (90, 110, 40)]
RIBBONS = [C.GOLD, C.WHITE, C.GOLD, C.WHITE, C.WHITE, C.GOLD, C.WHITE, C.GOLD]


def neighbours(i):
    r, c = divmod(i, 3)
    out = []
    if r > 0: out.append(i - 3)
    if r < 2: out.append(i + 3)
    if c > 0: out.append(i - 1)
    if c < 2: out.append(i + 1)
    return out


class SliderPuzzle(PuzzleScene):
    pid = "presents"
    title = "The Pile of Presents"
    instructions = ("The presents are in a jumble! Slide them into order from 1 to 8, with the gap in the "
                    "bottom-right corner. Click a present next to the gap, or use the arrow keys.")
    hints = [
        "Solve the top row (1, 2, 3) first. After that, never touch it again!",
        "Next, put 4 and 7 into the left column together, as a pair.",
        "Finally, rotate the last three presents (5, 6, 8) around the gap until they click into place.",
    ]
    reward = "letter"
    reward_text = "Inside the last present you find a sealed LETTER from Santa! It's waiting for you on the table."

    def __init__(self, game):
        super().__init__(game)
        self.btn_shuffle = ui.Button((140, 620, 290, 74), "Shuffle again", 30, (70, 80, 110))
        self.anim = {}
        if self.solved:
            self.board = GOAL[:]
            self.btn_shuffle.visible = False
            self.moves = 0
        else:
            self.shuffle()

    def on_solved(self):
        self.board = GOAL[:]
        self.btn_shuffle.visible = False

    def shuffle(self):
        rnd = random.Random()
        b = GOAL[:]
        while b == GOAL:
            prev = None
            for _ in range(SHUFFLE_MOVES):
                gap = b.index(0)
                options = [n for n in neighbours(gap) if n != prev]
                n = rnd.choice(options)
                b[gap], b[n] = b[n], b[gap]
                prev = gap
        self.board = b
        self.moves = 0
        self.anim = {}

    @staticmethod
    def cell_rect(i):
        r, c = divmod(i, 3)
        return pygame.Rect(BOARD.left + c * TILE, BOARD.top + r * TILE, TILE, TILE)

    def slide(self, i):
        gap = self.board.index(0)
        if i not in neighbours(gap):
            return
        tile = self.board[i]
        self.anim[tile] = (self.cell_rect(i).topleft, 0.12)
        self.board[gap], self.board[i] = tile, 0
        self.moves += 1
        self.game.sounds.play("click")
        if self.board == GOAL:
            self.btn_shuffle.visible = False
            self.complete(1.0)

    def handle_puzzle_event(self, e):
        if self.solved:
            return
        if self.btn_shuffle.clicked(e):
            self.shuffle()
            return
        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1 and BOARD.collidepoint(e.pos):
            c = (e.pos[0] - BOARD.left) // TILE
            r = (e.pos[1] - BOARD.top) // TILE
            self.slide(r * 3 + c)
        elif e.type == pygame.KEYDOWN:
            gap = self.board.index(0)
            gr, gc = divmod(gap, 3)
            target = {pygame.K_LEFT: (gr, gc + 1), pygame.K_RIGHT: (gr, gc - 1),
                      pygame.K_UP: (gr + 1, gc), pygame.K_DOWN: (gr - 1, gc)}.get(e.key)
            if target and 0 <= target[0] < 3 and 0 <= target[1] < 3:
                self.slide(target[0] * 3 + target[1])

    def update_puzzle(self, dt):
        for k in list(self.anim):
            pos, t = self.anim[k]
            t -= dt
            if t <= 0:
                del self.anim[k]
            else:
                self.anim[k] = (pos, t)

    def draw_tile(self, surf, n, rect, small=False):
        inner = rect.inflate(-10, -10) if not small else rect.inflate(-4, -4)
        ui.gift(surf, inner, TILE_COLORS[n - 1], RIBBONS[n - 1], bow=False)
        r = inner.width // 4
        pygame.draw.circle(surf, C.WHITE, inner.center, r)
        pygame.draw.circle(surf, (40, 40, 60), inner.center, r, 3 if not small else 1)
        ui.text(surf, str(n), inner.center, int(r * 1.5), (30, 30, 50), "center", bold=True, shadow=False)

    def draw_puzzle(self, surf):
        frame = BOARD.inflate(24, 24)
        pygame.draw.rect(surf, (90, 55, 30), frame, border_radius=14)
        pygame.draw.rect(surf, (35, 22, 15), BOARD)
        pygame.draw.rect(surf, C.GOLD, frame, 3, border_radius=14)
        for i, n in enumerate(self.board):
            if n == 0:
                continue
            rect = self.cell_rect(i)
            if n in self.anim:
                (fx, fy), t = self.anim[n]
                k = t / 0.12
                rect = rect.move(int((fx - rect.x) * k), int((fy - rect.y) * k))
            self.draw_tile(surf, n, rect)
        # goal preview
        ui.text(surf, "Goal", (1290, 270), 34, C.GOLD, "midtop", bold=True)
        for i, n in enumerate(GOAL):
            r, c = divmod(i, 3)
            cell = pygame.Rect(1200 + c * 60, 320 + r * 60, 60, 60)
            if n:
                self.draw_tile(surf, n, cell, small=True)
            else:
                pygame.draw.rect(surf, (35, 22, 15), cell.inflate(-4, -4))
        ui.text(surf, f"Moves: {self.moves}", (285, 420), 40, C.CREAM, "center", bold=True)
        self.btn_shuffle.draw(surf)
