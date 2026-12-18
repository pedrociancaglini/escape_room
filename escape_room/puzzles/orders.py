"""Room 2 - The Order Board: a small logic puzzle (which elf made which toy?)."""
import pygame

from .. import config as C
from .. import ui
from ..i18n import tr
from .base import PuzzleScene

ELVES = ["Pip", "Holly", "Jingle", "Tinsel"]
TOYS = ["train", "teddy", "doll", "drum"]
SOLUTION = {"Pip": "drum", "Holly": "train", "Jingle": "teddy", "Tinsel": "doll"}
ROW_Y = [285, 385, 485, 585]


def draw_elf(surf, center):
    x, y = center
    pygame.draw.circle(surf, (250, 215, 180), (x, y + 10), 24)
    pygame.draw.polygon(surf, C.GREEN, [(x - 26, y), (x + 26, y), (x + 34, y - 46)])
    pygame.draw.circle(surf, C.WHITE, (x + 34, y - 46), 7)
    pygame.draw.rect(surf, C.WHITE, (x - 28, y - 6, 56, 10), border_radius=4)
    pygame.draw.circle(surf, (40, 30, 30), (x - 8, y + 8), 3)
    pygame.draw.circle(surf, (40, 30, 30), (x + 8, y + 8), 3)
    pygame.draw.arc(surf, (160, 60, 60), (x - 9, y + 10, 18, 12), 3.4, 6.0, 2)


class OrdersPuzzle(PuzzleScene):
    pid = "orders"
    reward = "tok_blue"

    def __init__(self, game):
        super().__init__(game)
        self.choice = dict(SOLUTION) if self.solved else {e: None for e in ELVES}
        self.buttons = {e: ui.Button((1100, y - 38, 360, 76), "?", 32, (60, 70, 110)) for e, y in zip(ELVES, ROW_Y)}
        self.btn = ui.Button((1100, 665, 360, 76), tr("puzzle.check"), 32, C.RED)
        self.btn.visible = not self.solved

    def handle_puzzle_event(self, e):
        if self.solved:
            return
        for elf, b in self.buttons.items():
            if b.clicked(e):
                cur = self.choice[elf]
                options = [None] + TOYS
                self.choice[elf] = options[(options.index(cur) + 1) % len(options)]
                self.game.sounds.play("click")
                return
        if self.btn.clicked(e):
            if None in self.choice.values():
                self.fail(tr("orders.incomplete"))
            elif self.choice == SOLUTION:
                self.btn.visible = False
                self.game.sounds.play("correct")
                self.complete(0.8)
            else:
                right = sum(self.choice[k] == v for k, v in SOLUTION.items())
                self.fail(tr("orders.wrong", n=right, total=len(ELVES)))

    def draw_puzzle(self, surf):
        board = pygame.Rect(70, 245, 820, 500)
        pygame.draw.rect(surf, (110, 70, 40), board.inflate(24, 24), border_radius=10)
        pygame.draw.rect(surf, (30, 60, 45), board)
        ui.text(surf, tr("orders.board"), (board.centerx, board.top + 18), 36, (235, 240, 230), "midtop",
                bold=True, shadow=False)
        y = board.top + 85
        for clue in tr("orders.clues"):
            y = ui.paragraph(surf, "• " + clue, (board.left + 40, y, board.width - 80, 120), 32,
                             (235, 240, 230), shadow=False) + 22
        ui.paragraph(surf, tr("orders.note"), (board.left + 40, board.bottom - 70, board.width - 80, 60), 24,
                     (180, 200, 185), shadow=False)
        names = tr("orders.toys")
        for elf, y in zip(ELVES, ROW_Y):
            draw_elf(surf, (1052, y))
            ui.text(surf, elf, (1012, y + 8), 34, C.CREAM, "midright", bold=True)
            b = self.buttons[elf]
            toy = self.choice[elf]
            b.label = names[toy] if toy else "?"
            b.draw(surf)
        self.btn.draw(surf)
