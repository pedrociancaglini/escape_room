"""Room 2 - The Music Box: read the sheet music and play the tune on the piano."""
import pygame

from .. import config as C
from .. import ui
from ..i18n import tr
from .base import PuzzleScene

NOTES = ["C4", "D4", "E4", "F4", "G4", "A4", "B4", "C5"]
MELODY = [2, 2, 2, 2, 2, 2, 2, 4, 0, 1, 2]          # Jingle Bells: E E E, E E E, E G C D E
KEYBOARD = [pygame.K_a, pygame.K_s, pygame.K_d, pygame.K_f, pygame.K_g, pygame.K_h, pygame.K_j, pygame.K_k]
KEY_LABELS = "ASDFGHJK"
KEY_W, KEY_H = 100, 215
KEYS_LEFT, KEYS_TOP = 800 - 4 * KEY_W, 515
STAFF_LEFT, STAFF_RIGHT, STAFF_BOTTOM, GAP = 380, 1290, 410, 22   # E4 sits on the bottom line


def note_y(i, bottom=STAFF_BOTTOM, gap=GAP):
    """Vertical position of note index i (C4=0) on a treble staff."""
    return bottom - (i - 2) * gap / 2


def draw_staff(surf, left, right, bottom, gap):
    for k in range(5):
        y = bottom - k * gap
        pygame.draw.line(surf, (60, 50, 40), (left, y), (right, y), 2)


def draw_note(surf, x, i, color, bottom=STAFF_BOTTOM, gap=GAP):
    y = note_y(i, bottom, gap)
    if i == 0:  # C4 needs a ledger line
        pygame.draw.line(surf, (60, 50, 40), (x - gap, y), (x + gap, y), 2)
    head = pygame.Rect(0, 0, int(gap * 1.4), int(gap * 0.95))
    head.center = (x, y)
    pygame.draw.ellipse(surf, color, head)
    pygame.draw.line(surf, color, (head.right - 2, y), (head.right - 2, y - gap * 3.2), 3)


class PianoPuzzle(PuzzleScene):
    pid = "piano"
    reward = "tok_green"

    def __init__(self, game):
        super().__init__(game)
        self.pos = len(MELODY) if self.solved else 0
        self.pressed = -1
        self.pressed_t = 0.0

    def key_rect(self, i):
        return pygame.Rect(KEYS_LEFT + i * KEY_W, KEYS_TOP, KEY_W, KEY_H)

    def play(self, i):
        self.pressed, self.pressed_t = i, 0.25
        self.game.sounds.play(f"piano_{NOTES[i]}")
        if self.solved or self.busy:
            return
        if i == MELODY[self.pos]:
            self.pos += 1
            if self.pos == len(MELODY):
                self.complete(1.0)
        else:
            self.pos = 0
            self.fail(tr("piano.wrong"))

    def handle_puzzle_event(self, e):
        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            for i in range(len(NOTES)):
                if self.key_rect(i).collidepoint(e.pos):
                    self.play(i)
                    return
        elif e.type == pygame.KEYDOWN and e.key in KEYBOARD:
            self.play(KEYBOARD.index(e.key))

    def update_puzzle(self, dt):
        if self.pressed_t > 0:
            self.pressed_t -= dt
            if self.pressed_t <= 0:
                self.pressed = -1

    def draw_puzzle(self, surf):
        names = tr("piano.names")
        # note guide (legend)
        guide = pygame.Rect(40, 250, 300, 220)
        pygame.draw.rect(surf, (250, 240, 215), guide, border_radius=10)
        pygame.draw.rect(surf, (150, 120, 80), guide, 3, border_radius=10)
        ui.text(surf, tr("piano.guide"), (guide.centerx, guide.top + 8), 22, (90, 60, 40), "midtop", bold=True, shadow=False)
        g_bottom, g_gap = guide.top + 150, 14
        draw_staff(surf, guide.left + 15, guide.right - 15, g_bottom, g_gap)
        for k, i in enumerate(range(5)):
            x = guide.left + 45 + k * 52
            draw_note(surf, x, i, (40, 30, 30), g_bottom, g_gap)
            ui.text(surf, names[i], (x, guide.bottom - 24), 22, C.DARK_RED, "center", bold=True, shadow=False)

        # the sheet music
        sheet = pygame.Rect(STAFF_LEFT - 30, 250, STAFF_RIGHT - STAFF_LEFT + 60, 220)
        pygame.draw.rect(surf, (250, 240, 215), sheet, border_radius=10)
        pygame.draw.rect(surf, (150, 120, 80), sheet, 3, border_radius=10)
        ui.text(surf, tr("piano.song"), (sheet.left + 20, sheet.top + 8), 22, (90, 60, 40), bold=True, shadow=False)
        draw_staff(surf, STAFF_LEFT, STAFF_RIGHT, STAFF_BOTTOM, GAP)
        step = (STAFF_RIGHT - STAFF_LEFT - 60) / (len(MELODY) - 1)
        for k, i in enumerate(MELODY):
            x = int(STAFF_LEFT + 30 + k * step)
            if k < self.pos:
                col = (200, 140, 20)
            elif k == self.pos and not self.solved:
                col = C.RED
            else:
                col = (40, 30, 30)
            draw_note(surf, x, i, col)
        ui.text(surf, tr("piano.progress", n=self.pos, total=len(MELODY)), (STAFF_RIGHT + 25, sheet.bottom - 10),
                22, (90, 60, 40), "bottomright", shadow=False)

        # the piano
        body = pygame.Rect(KEYS_LEFT - 30, KEYS_TOP - 30, KEY_W * len(NOTES) + 60, KEY_H + 50)
        pygame.draw.rect(surf, (70, 35, 20), body, border_radius=14)
        for i in range(len(NOTES)):
            r = self.key_rect(i).inflate(-4, 0)
            down = i == self.pressed
            pygame.draw.rect(surf, (255, 225, 140) if down else (250, 250, 245), r, border_bottom_left_radius=8,
                             border_bottom_right_radius=8)
            pygame.draw.rect(surf, (60, 60, 60), r, 2, border_bottom_left_radius=8, border_bottom_right_radius=8)
            ui.text(surf, names[i], (r.centerx, r.bottom - 52), 30, (40, 40, 60), "center", bold=True, shadow=False)
            ui.text(surf, KEY_LABELS[i], (r.centerx, r.bottom - 18), 18, (150, 150, 160), "center", shadow=False)
        for i in (0, 1, 3, 4, 5):  # black keys (decoration)
            x = KEYS_LEFT + (i + 1) * KEY_W
            pygame.draw.rect(surf, (25, 25, 30), (x - 22, KEYS_TOP, 44, 120), border_bottom_left_radius=5,
                             border_bottom_right_radius=5)
