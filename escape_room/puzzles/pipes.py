"""Room 2 - The Candy Machine: rotate the pipe pieces so the candy flows to the jar."""
import random

import pygame

from .. import config as C
from .. import ui
from ..i18n import tr
from .base import PuzzleScene

COLS, ROWS, CELL = 6, 4, 112
BOARD = pygame.Rect(800 - COLS * CELL // 2, 262, COLS * CELL, ROWS * CELL)
DR = [(-1, 0), (0, 1), (1, 0), (0, -1)]          # N E S W
START, END = (1, 0), (2, 5)                       # enters START from the West, leaves END to the East
PATH = [(1, 0), (1, 1), (0, 1), (0, 2), (0, 3), (1, 3), (2, 3), (2, 2), (3, 2), (3, 3), (3, 4), (2, 4), (2, 5)]
BASE = {"straight": {0, 2}, "corner": {0, 1}}
CANDY = (245, 110, 170)


def direction(a, b):
    return DR.index((b[0] - a[0], b[1] - a[1]))


class PipesPuzzle(PuzzleScene):
    pid = "pipes"
    reward = "tok_red"

    def __init__(self, game):
        super().__init__(game)
        rnd = random.Random()
        self.tiles = {}
        needed = {}
        for i, cell in enumerate(PATH):
            d_in = 3 if i == 0 else direction(cell, PATH[i - 1])
            d_out = 1 if i == len(PATH) - 1 else direction(cell, PATH[i + 1])
            needed[cell] = {d_in, d_out}
        for r in range(ROWS):
            for c in range(COLS):
                if (r, c) in needed:
                    conns = needed[(r, c)]
                    kind = "straight" if abs(min(conns) - max(conns)) == 2 else "corner"
                    good = [k for k in range(4) if self._conns(kind, k) == conns]
                    bad = [k for k in range(4) if k not in good]
                    self.tiles[(r, c)] = [kind, good[0] if self.solved else rnd.choice(bad)]
                else:
                    self.tiles[(r, c)] = [rnd.choice(["straight", "corner", "corner"]), rnd.randrange(4)]
        self.moves = 0
        self.filled = self.flow()

    @staticmethod
    def _conns(kind, rot):
        return {(d + rot) % 4 for d in BASE[kind]}

    def conns(self, cell):
        kind, rot = self.tiles[cell]
        return self._conns(kind, rot)

    def flow(self):
        """Cells reached by candy from the machine. Returns the set of filled cells."""
        if 3 not in self.conns(START):
            return set()
        seen, todo = {START}, [START]
        while todo:
            cell = todo.pop()
            for d in self.conns(cell):
                nr, nc = cell[0] + DR[d][0], cell[1] + DR[d][1]
                nxt = (nr, nc)
                if nxt in self.tiles and nxt not in seen and (d + 2) % 4 in self.conns(nxt):
                    seen.add(nxt)
                    todo.append(nxt)
        return seen

    def done(self):
        return END in self.filled and 1 in self.conns(END)

    def gm_solve(self):
        for i, cell in enumerate(PATH):
            d_in = 3 if i == 0 else direction(cell, PATH[i - 1])
            d_out = 1 if i == len(PATH) - 1 else direction(cell, PATH[i + 1])
            kind = self.tiles[cell][0]
            self.tiles[cell][1] = next(k for k in range(4) if self._conns(kind, k) == {d_in, d_out})
        self.filled = self.flow()
        super().gm_solve()

    def handle_puzzle_event(self, e):
        if self.solved or not (e.type == pygame.MOUSEBUTTONDOWN and e.button == 1 and BOARD.collidepoint(e.pos)):
            return
        cell = ((e.pos[1] - BOARD.top) // CELL, (e.pos[0] - BOARD.left) // CELL)
        self.tiles[cell][1] = (self.tiles[cell][1] + 1) % 4
        self.moves += 1
        self.game.sounds.play("click")
        self.filled = self.flow()
        if self.done():
            self.complete(1.2)

    def draw_puzzle(self, surf):
        # machine on the left, jar on the right
        y_in = BOARD.top + START[0] * CELL + CELL // 2
        y_out = BOARD.top + END[0] * CELL + CELL // 2
        machine = pygame.Rect(BOARD.left - 210, y_in - 90, 160, 180)
        pygame.draw.rect(surf, C.RED, machine, border_radius=18)
        for k in range(4):
            pygame.draw.rect(surf, C.WHITE, (machine.left + 18 + k * 36, machine.top + 10, 16, machine.height - 20), border_radius=6)
        pygame.draw.rect(surf, ui.darken(C.RED, 60), machine, 4, border_radius=18)
        pygame.draw.circle(surf, (200, 230, 255), (machine.centerx, machine.top - 10), 55)
        for k, col in enumerate((C.RED, C.GREEN, C.GOLD, C.BLUE, CANDY, C.WHITE)):
            pygame.draw.circle(surf, col, (machine.centerx - 30 + (k % 3) * 30, machine.top - 25 + (k // 3) * 28), 11)
        pygame.draw.rect(surf, (150, 150, 165), (machine.right, y_in - 17, BOARD.left - machine.right, 34))
        pygame.draw.rect(surf, CANDY, (machine.right, y_in - 11, BOARD.left - machine.right, 22))
        jar = pygame.Rect(BOARD.right + 50, y_out - 70, 140, 160)
        pygame.draw.rect(surf, (150, 150, 165), (BOARD.right, y_out - 17, 50, 34))
        if self.done():
            pygame.draw.rect(surf, CANDY, (BOARD.right, y_out - 11, 50, 22))
            pygame.draw.rect(surf, CANDY, jar.inflate(-16, -60).move(0, 22), border_radius=12)
        pygame.draw.rect(surf, (200, 230, 255), jar, 5, border_radius=20)
        pygame.draw.rect(surf, (90, 60, 40), (jar.left + 10, jar.top - 18, jar.width - 20, 22), border_radius=6)

        frame = BOARD.inflate(20, 20)
        pygame.draw.rect(surf, (60, 70, 90), frame, border_radius=12)
        pygame.draw.rect(surf, C.GOLD, frame, 3, border_radius=12)
        for (r, c), (kind, rot) in self.tiles.items():
            cell = pygame.Rect(BOARD.left + c * CELL, BOARD.top + r * CELL, CELL, CELL)
            pygame.draw.rect(surf, (32, 38, 55), cell.inflate(-4, -4), border_radius=8)
            col = CANDY if (r, c) in self.filled else (150, 150, 165)
            cx, cy = cell.center
            for d in self._conns(kind, rot):
                ex, ey = cx + DR[d][1] * CELL // 2, cy + DR[d][0] * CELL // 2
                pygame.draw.line(surf, (90, 90, 105), (cx, cy), (ex, ey), 40)
                pygame.draw.line(surf, col, (cx, cy), (ex, ey), 26)
            pygame.draw.circle(surf, (90, 90, 105), (cx, cy), 21)
            pygame.draw.circle(surf, col, (cx, cy), 14)
        ui.text(surf, tr("pipes.moves", n=self.moves), (130, 700), 30, C.CREAM)
