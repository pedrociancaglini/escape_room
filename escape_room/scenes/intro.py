"""The story, typed out letter by letter."""
import pygame

from .. import config as C
from .. import ui
from ..scene import Scene
from .title import draw_winter_landscape

STORY = (
    "The elves finished wrapping the very last present and went home to sleep... "
    "but they accidentally LOCKED YOU INSIDE Santa's Workshop!\n\n"
    "Santa's sleigh leaves at MIDNIGHT, and it is parked right behind the workshop door. "
    "If the door isn't open in time, the presents can't be loaded and Christmas will be ruined!\n\n"
    "Search the workshop, solve the puzzles, collect the clues and unlock the door "
    "before the clock strikes twelve. Work together: every brain counts!"
)


class IntroScene(Scene):
    show_hud = False

    def __init__(self, game):
        super().__init__(game)
        self.t = 0.0
        self.chars = 0.0
        self.btn = ui.Button((C.WIDTH // 2 - 220, 760, 440, 84), "Start the clock!", 40, C.RED)
        self.btn.visible = False

    @property
    def done(self):
        return self.chars >= len(STORY)

    def handle_event(self, e):
        if self.btn.clicked(e):
            self.game.sounds.play("success")
            self.game.start_room()
            return
        if e.type == pygame.MOUSEBUTTONDOWN or (e.type == pygame.KEYDOWN and e.key in (pygame.K_SPACE, pygame.K_RETURN)):
            if not self.done:
                self.chars = len(STORY)
            elif e.type == pygame.KEYDOWN:
                self.game.sounds.play("success")
                self.game.start_room()

    def update(self, dt):
        self.t += dt
        if not self.done:
            self.chars = min(len(STORY), self.chars + dt * 55)
        self.btn.visible = self.done

    def draw(self, surf):
        draw_winter_landscape(surf, self.t, self.game.snow)
        ui.text(surf, "Christmas Eve, 11:00 PM", (C.WIDTH // 2, 50), 64, C.GOLD, "midtop", bold=True, serif=True)
        box = pygame.Rect(200, 150, C.WIDTH - 400, 580)
        ui.panel(surf, box, alpha=215)
        ui.paragraph(surf, STORY[: int(self.chars)], box.inflate(-90, -70), 36, C.CREAM, serif=True)
        self.btn.draw(surf)
        if not self.done:
            ui.text(surf, "(click to skip)", (C.WIDTH // 2, 800), 24, (190, 200, 230), "center")
