"""Pop-up screens drawn on top of the game: pause menu and 'time is up'."""
import pygame

from .. import config as C
from .. import ui
from ..scene import Scene


class PauseScene(Scene):
    is_overlay = True

    def __init__(self, game):
        super().__init__(game)
        cx = C.WIDTH // 2
        self.btn_resume = ui.Button((cx - 220, 380, 440, 80), "Resume", 38, C.GREEN)
        self.btn_title = ui.Button((cx - 220, 485, 440, 70), "Save & exit to title", 30, (70, 80, 110))
        self.btn_quit = ui.Button((cx - 220, 575, 440, 70), "Save & quit game", 30, C.DARK_RED)

    def handle_event(self, e):
        if self.btn_resume.clicked(e) or (e.type == pygame.KEYDOWN and e.key in (pygame.K_ESCAPE, pygame.K_F2)):
            self.game.pop()
        elif self.btn_title.clicked(e):
            self.game.go_to_title()
        elif self.btn_quit.clicked(e):
            self.game.quit()

    def draw(self, surf):
        ui.dim(surf, 170)
        box = pygame.Rect(0, 0, 620, 500)
        box.center = (C.WIDTH // 2, 470)
        ui.panel(surf, box, alpha=240)
        ui.text(surf, "Paused", (C.WIDTH // 2, box.top + 40), 64, C.GOLD, "midtop", bold=True, serif=True)
        ui.text(surf, "The clock is stopped.", (C.WIDTH // 2, box.top + 125), 28, C.CREAM, "midtop")
        for b in (self.btn_resume, self.btn_title, self.btn_quit):
            b.draw(surf)


class TimeUpScene(Scene):
    is_overlay = True

    def __init__(self, game):
        super().__init__(game)
        self.t = 0.0
        self.btn = ui.Button((C.WIDTH // 2 - 220, 640, 440, 84), "Keep going!", 40, C.GREEN)

    def on_enter(self):
        self.game.sounds.play("dong")

    def handle_event(self, e):
        if self.t > 1.0 and (self.btn.clicked(e) or (e.type == pygame.KEYDOWN and e.key == pygame.K_RETURN)):
            self.game.pop()

    def update(self, dt):
        self.t += dt

    def draw(self, surf):
        ui.dim(surf, 190)
        box = pygame.Rect(0, 0, 1000, 600)
        box.center = (C.WIDTH // 2, 480)
        ui.panel(surf, box, (60, 10, 20), 240)
        ui.text(surf, "DONG!  DONG!  DONG!", (C.WIDTH // 2, box.top + 40), 70, C.GOLD, "midtop", bold=True, serif=True)
        ui.paragraph(surf, "The clock has struck midnight!\n\nSanta peeks through the keyhole: \"Ho ho ho... "
                     "I'll wait a little longer for you. But please hurry!\"\n\n"
                     "The timer now counts your overtime.",
                     (box.left + 80, box.top + 150, box.width - 160, 300), 34, C.CREAM, "center", serif=True)
        self.btn.draw(surf)
