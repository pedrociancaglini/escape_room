"""Pop-up screens drawn on top of the game: pause menu and 'time is up'."""
import pygame

from .. import config as C
from .. import ui
from ..i18n import tr
from ..scene import Scene


class PauseScene(Scene):
    is_overlay = True

    def __init__(self, game):
        super().__init__(game)
        cx = C.WIDTH // 2
        self.btn_resume = ui.Button((cx - 220, 380, 440, 80), tr("pause.resume"), 38, C.GREEN)
        self.btn_title = ui.Button((cx - 220, 485, 440, 70), tr("pause.to_title"), 30, (70, 80, 110))
        self.btn_quit = ui.Button((cx - 220, 575, 440, 70), tr("pause.quit"), 30, C.DARK_RED)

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
        ui.text(surf, tr("pause.title"), (C.WIDTH // 2, box.top + 40), 64, C.GOLD, "midtop", bold=True, serif=True)
        ui.text(surf, tr("pause.sub"), (C.WIDTH // 2, box.top + 125), 28, C.CREAM, "midtop")
        for b in (self.btn_resume, self.btn_title, self.btn_quit):
            b.draw(surf)


class TimeUpScene(Scene):
    is_overlay = True

    def __init__(self, game):
        super().__init__(game)
        self.t = 0.0
        self.btn = ui.Button((C.WIDTH // 2 - 220, 640, 440, 84), tr("timeup.btn"), 40, C.GREEN)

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
        ui.text(surf, tr("timeup.title"), (C.WIDTH // 2, box.top + 40), 70, C.GOLD, "midtop", bold=True, serif=True)
        ui.paragraph(surf, tr("timeup.text"),
                     (box.left + 80, box.top + 150, box.width - 160, 300), 34, C.CREAM, "center", serif=True)
        self.btn.draw(surf)


class RewardScene(Scene):
    """'Solved!' pop-up for things found directly in a room (not in a puzzle screen)."""
    is_overlay = True

    def __init__(self, game, item_id, message):
        super().__init__(game)
        self.t = 0.0
        self.item_id = item_id
        self.message = message

    def handle_event(self, e):
        if self.t > 0.8 and ((e.type == pygame.MOUSEBUTTONDOWN and e.button == 1) or
                             (e.type == pygame.KEYDOWN and e.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_ESCAPE))):
            self.game.pop()

    def update(self, dt):
        self.t += dt

    def draw(self, surf):
        box = ui.reward_popup(surf, self.t, self.item_id, self.message, tr("puzzle.solved"))
        if self.t > 0.8:
            ui.text(surf, tr("reward.close"), (box.centerx, box.bottom - 30), 24, (190, 210, 200), "center")


class RoomTransition(Scene):
    """Between rooms: the door swings open and the story continues."""
    show_hud = False

    def __init__(self, game):
        super().__init__(game)
        self.t = 0.0
        self.room = game.state.room
        self.btn = ui.Button((C.WIDTH // 2 - 220, 770, 440, 84), tr("transition.enter"), 38, C.RED)

    def on_enter(self):
        self.game.sounds.play("unlock")

    def handle_event(self, e):
        if self.t > 1.0 and (self.btn.clicked(e) or (e.type == pygame.KEYDOWN and e.key == pygame.K_RETURN)):
            self.game.sounds.play("click")
            self.game.start_room()

    def update(self, dt):
        self.t += dt

    def draw(self, surf):
        ui.night_sky(surf, self.t)
        self.game.snow.draw(surf)
        n = len(C.ROOM_PUZZLES)
        ui.text(surf, tr("transition.room", n=self.room + 1, total=n), (C.WIDTH // 2, 60), 34, (200, 220, 255), "midtop")
        ui.text(surf, tr(f"room{self.room}.name"), (C.WIDTH // 2, 105), 72, C.GOLD, "midtop", bold=True, serif=True)
        # progress dots
        for i in range(n):
            col = C.GOLD if i <= self.room else (70, 80, 110)
            ui.star(surf, (C.WIDTH // 2 + (i - (n - 1) / 2) * 70, 225), 24, col)
        box = pygame.Rect(200, 280, C.WIDTH - 400, 450)
        ui.panel(surf, box, alpha=215)
        ui.paragraph(surf, tr(f"room{self.room}.intro"), box.inflate(-90, -70), 36, C.CREAM, serif=True)
        if self.t > 1.0:
            self.btn.draw(surf)
