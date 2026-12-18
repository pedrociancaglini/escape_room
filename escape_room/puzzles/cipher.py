"""Santa's Letter: a secret message in a Caesar cipher, with a decoder wheel."""
import math

import pygame

from .. import config as C
from .. import i18n, ui
from ..i18n import tr
from .base import PuzzleScene

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
WHEEL = (1205, 450)
R_OUT, R_IN = 212, 148


def encode(s, shift):
    return "".join(ALPHABET[(ALPHABET.index(ch) + shift) % 26] if ch in ALPHABET else ch for ch in s)


def cipher_lines():
    return [encode(line, C.CIPHER_SHIFT) for line in i18n.plain_letter_lines()]


def guessed_colors(answer):
    """Turn 'Green, gold and red...' into ['green', 'gold', 'red', ...] (any language)."""
    lookup = {w: key for key, words in i18n.COLOR_WORDS.items() for w in words}
    return [lookup[w] for w in ui.answer_words(answer) if w in lookup]


class CipherPuzzle(PuzzleScene):
    pid = "letter"
    reward = "order"

    def __init__(self, game):
        super().__init__(game)
        self.shift = 0
        self.shown = 0.0
        self.btn_left = ui.Button((WHEEL[0] - 190, 680, 90, 70), "<", 44, C.BLUE)
        self.btn_right = ui.Button((WHEEL[0] + 100, 680, 90, 70), ">", 44, C.BLUE)
        self.input = ui.TextInput((80, 690, 525, 72), max_len=40, placeholder=tr("letter.placeholder"), size=34)
        self.btn = ui.Button((620, 690, 205, 72), tr("puzzle.check"), 30, C.RED)
        self.lines = cipher_lines()
        if self.solved:
            self.input.value = ", ".join(i18n.color_name(c).lower() for c in C.CODE_ORDER)
            self.input.enabled = False
            self.btn.visible = False

    def check(self):
        if not self.input.value.strip():
            return
        guess = guessed_colors(self.input.value)
        if guess == C.CODE_ORDER:
            self.input.enabled = False
            self.btn.visible = False
            self.game.sounds.play("correct")
            self.complete(0.8)
        elif sorted(guess) == sorted(C.CODE_ORDER):
            self.fail(tr("letter.order_wrong"))
        else:
            self.fail(tr("letter.wrong"))

    def hint_list(self):
        return [h.format(plain=" ".join(i18n.plain_letter_lines())) for h in self.hints]

    def handle_puzzle_event(self, e):
        if self.btn_left.clicked(e):
            self.shift -= 1
            self.game.sounds.play("click")
        elif self.btn_right.clicked(e):
            self.shift += 1
            self.game.sounds.play("click")
        elif self.btn.clicked(e) or self.input.handle_event(e) == "submit":
            self.check()

    def update_puzzle(self, dt):
        self.input.update(dt)
        self.shown += (self.shift - self.shown) * min(1.0, dt * 10)

    def draw_letter(self, surf):
        paper = pygame.Rect(80, 238, 745, 405)
        pygame.draw.rect(surf, (0, 0, 0), paper.move(6, 8), border_radius=8)
        pygame.draw.rect(surf, (248, 236, 205), paper, border_radius=8)
        pygame.draw.rect(surf, (170, 130, 80), paper, 3, border_radius=8)
        ink = (70, 40, 25)
        x, y = paper.left + 35, paper.top + 20
        ui.text(surf, tr("letter.dear"), (x, y), 28, ink, serif=True, shadow=False)
        ui.text(surf, tr("letter.intro"), (x, y + 42), 23, ink,
                serif=True, shadow=False)
        y += 88
        for line in self.lines:
            ui.text(surf, line, (paper.centerx, y), 38, C.DARK_RED, "midtop", bold=True, mono=True, shadow=False)
            y += 46
        ui.text(surf, tr("letter.sign"), (paper.right - 35, y - 4), 26, ink, "topright", serif=True, shadow=False)
        ui.paragraph(surf, tr("letter.ps"),
                     (x, paper.bottom - 60, paper.width - 70, 60), 22, (120, 40, 40), serif=True, shadow=False)

    def draw_wheel(self, surf):
        cx, cy = WHEEL
        step = 360 / 26
        pygame.draw.circle(surf, (245, 230, 195), WHEEL, R_OUT + 20)
        pygame.draw.circle(surf, (150, 110, 60), WHEEL, R_OUT + 20, 4)
        pygame.draw.circle(surf, (170, 40, 45), WHEEL, R_IN + 32)
        pygame.draw.circle(surf, (110, 20, 30), WHEEL, R_IN + 32, 3)
        pygame.draw.circle(surf, (245, 230, 195), WHEEL, R_IN - 38)
        # window at the top showing the matching pair
        win = pygame.Rect(0, 0, 54, R_OUT - R_IN + 80)
        win.midtop = (cx, cy - R_OUT - 22)
        pygame.draw.rect(surf, C.GOLD, win, 4, border_radius=10)
        for i, ch in enumerate(ALPHABET):
            a = math.radians(-90 + i * step)
            ui.text(surf, ch, (cx + R_OUT * math.cos(a), cy + R_OUT * math.sin(a)), 28, (60, 30, 20),
                    "center", bold=True, shadow=False)
        for j, ch in enumerate(ALPHABET):
            a = math.radians(-90 + (j + self.shown) * step)
            ui.text(surf, ch, (cx + R_IN * math.cos(a), cy + R_IN * math.sin(a)), 28, C.WHITE,
                    "center", bold=True, shadow=False)
        ui.text(surf, tr("letter.code"), (cx, cy - 32), 24, (60, 30, 20), "center", bold=True, shadow=False)
        ui.text(surf, tr("letter.outer"), (cx, cy - 6), 18, (60, 30, 20), "center", shadow=False)
        ui.text(surf, tr("letter.real"), (cx, cy + 22), 24, (170, 40, 45), "center", bold=True, shadow=False)
        ui.text(surf, tr("letter.inner"), (cx, cy + 46), 18, (170, 40, 45), "center", shadow=False)
        ui.text(surf, tr("letter.turned", n=self.shift % 26), (cx, 715), 32, C.GOLD, "center", bold=True)
        self.btn_left.draw(surf)
        self.btn_right.draw(surf)

    def draw_puzzle(self, surf):
        self.draw_letter(surf)
        self.draw_wheel(surf)
        ui.text(surf, tr("letter.ask"), (82, 652), 24, C.CREAM)
        self.input.draw(surf, self.shake_offset())
        self.btn.draw(surf)
