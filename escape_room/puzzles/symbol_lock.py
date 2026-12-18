"""Room 2 exit - a lock with four coloured symbol dials."""
import pygame

from .. import config as C
from .. import ui
from ..i18n import tr
from .base import PuzzleScene

DIAL_ORDER = ["tok_gold", "tok_red", "tok_blue", "tok_green"]   # left to right on the lock
DIAL_X = [380, 610, 840, 1070]
BOX_Y, BOX_H = 330, 150


class SymbolLock(PuzzleScene):
    pid = "exit2"

    def __init__(self, game):
        super().__init__(game)
        n = len(C.LOCK_SYMBOLS)
        self.values = [(C.LOCK_SYMBOLS.index(C.TOKENS[t][1]) + 3 + i) % n for i, t in enumerate(DIAL_ORDER)]
        self.ups = [ui.Button((x - 60, BOX_Y - 80, 120, 64), "▲", 32, (60, 70, 110)) for x in DIAL_X]
        self.downs = [ui.Button((x - 60, BOX_Y + BOX_H + 16, 120, 64), "▼", 32, (60, 70, 110)) for x in DIAL_X]
        self.btn = ui.Button((1250, 365, 260, 90), tr("lock.open"), 36, C.GREEN)
        self.open_t = None

    def correct(self):
        return all(C.LOCK_SYMBOLS[v] == C.TOKENS[t][1] for v, t in zip(self.values, DIAL_ORDER))

    def gm_solve(self):
        self.values = [C.LOCK_SYMBOLS.index(C.TOKENS[t][1]) for t in DIAL_ORDER]
        self.try_open()

    def try_open(self):
        if self.correct():
            self.game.sounds.play("unlock")
            self.game.state.mark_solved(self.pid)
            self.open_t = 0.0
            self.msg_t = 0.0
        else:
            self.fail(tr("lock.wrong"))

    def handle_puzzle_event(self, e):
        if self.open_t is not None:
            return
        n = len(C.LOCK_SYMBOLS)
        for i in range(len(DIAL_X)):
            if self.ups[i].clicked(e):
                self.values[i] = (self.values[i] - 1) % n
                self.game.sounds.play("click")
            elif self.downs[i].clicked(e):
                self.values[i] = (self.values[i] + 1) % n
                self.game.sounds.play("click")
        if self.btn.clicked(e):
            self.try_open()

    def update_puzzle(self, dt):
        if self.open_t is not None:
            self.open_t += dt
            if self.open_t > 2.0:
                self.game.next_room()

    def draw_puzzle(self, surf):
        plate = pygame.Rect(DIAL_X[0] - 120, BOX_Y - 110, DIAL_X[-1] - DIAL_X[0] + 240, BOX_H + 230)
        pygame.draw.rect(surf, (70, 80, 100), plate, border_radius=24)
        pygame.draw.rect(surf, (150, 160, 180), plate, 4, border_radius=24)
        dx = self.shake_offset()
        for i, (x, tok) in enumerate(zip(DIAL_X, DIAL_ORDER)):
            color = C.TOKENS[tok][0]
            box = pygame.Rect(0, 0, 170, BOX_H)
            box.midtop = (x + dx, BOX_Y)
            pygame.draw.rect(surf, (245, 240, 225), box, border_radius=16)
            pygame.draw.rect(surf, color, box, 9, border_radius=16)
            ui.symbol(surf, C.LOCK_SYMBOLS[self.values[i]], box.center, 110)
            self.ups[i].draw(surf)
            self.downs[i].draw(surf)
        light = (60, 230, 90) if self.open_t is not None else (220, 40, 40)
        pygame.draw.circle(surf, light, (plate.right - 30, plate.top + 30), 12)
        if self.open_t is None:
            self.btn.draw(surf)
        else:
            ui.text(surf, tr("lock.opened"), (1380, 410), 40, (90, 255, 120), "center", bold=True)
        # tokens found so far
        ui.text(surf, tr("lock.tokens"), (380, 690), 28, C.CREAM, "midright")
        for i, tok in enumerate(["tok_red", "tok_green", "tok_blue", "tok_gold"]):
            center = (460 + i * 110, 690)
            if self.game.state.has(tok):
                ui.item(surf, tok, center, 90)
            else:
                ui.item_placeholder(surf, tok, center, 90)
