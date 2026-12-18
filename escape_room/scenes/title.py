"""Title screen."""
import math

import pygame

from .. import config as C
from .. import ui
from ..scene import Scene
from ..state import GameState


def draw_winter_landscape(surf, t, snow):
    ui.night_sky(surf, t)
    # moon
    ui.glow(surf, (1330, 180), 170, (255, 250, 210), 70)
    pygame.draw.circle(surf, (250, 245, 215), (1330, 180), 80)
    pygame.draw.circle(surf, (225, 220, 190), (1300, 160), 14)
    pygame.draw.circle(surf, (225, 220, 190), (1350, 210), 10)
    # snowy hills
    pygame.draw.ellipse(surf, (200, 215, 240), (-300, 700, 1200, 500))
    pygame.draw.ellipse(surf, (225, 235, 250), (500, 730, 1500, 500))
    # pine trees
    for x, y, s in ((140, 760, 1.0), (260, 790, 0.7), (1380, 780, 1.1), (1500, 800, 0.8), (60, 820, 0.6)):
        for k in range(3):
            top = y - 170 * s + k * 45 * s
            half = (40 + k * 22) * s
            pygame.draw.polygon(surf, (16, 70, 45), [(x, top), (x - half, top + 85 * s), (x + half, top + 85 * s)])
    # little workshop with glowing windows
    house = pygame.Rect(1010, 640, 260, 150)
    pygame.draw.rect(surf, (95, 40, 35), house)
    pygame.draw.polygon(surf, (230, 238, 250), [(990, 645), (1140, 545), (1290, 645)])
    for wx in (1040, 1180):
        flicker = 20 * math.sin(t * 3 + wx)
        pygame.draw.rect(surf, (255, int(200 + flicker), 90), (wx, 680, 50, 45))
        pygame.draw.rect(surf, (60, 30, 20), (wx, 680, 50, 45), 3)
    pygame.draw.rect(surf, (60, 30, 20), (1115, 700, 50, 90))
    snow.draw(surf)


class TitleScene(Scene):
    show_hud = False

    def __init__(self, game):
        super().__init__(game)
        self.t = 0.0
        cx = C.WIDTH // 2
        y = 470
        self.btn_continue = None
        if GameState.has_save():
            self.btn_continue = ui.Button((cx - 210, y, 420, 78), "Continue saved game", 34, C.GREEN)
            y += 100
        self.btn_new = ui.Button((cx - 210, y, 420, 78), "New Game", 38, C.RED)
        self.btn_quit = ui.Button((cx - 210, y + 100, 420, 66), "Quit", 30, (70, 80, 110))

    def handle_event(self, e):
        if self.btn_continue and self.btn_continue.clicked(e):
            self.game.sounds.play("click")
            self.game.continue_game()
        elif self.btn_new.clicked(e):
            self.game.sounds.play("click")
            self.game.new_game()
        elif self.btn_quit.clicked(e) or (e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE):
            self.game.quit()

    def update(self, dt):
        self.t += dt

    def draw(self, surf):
        draw_winter_landscape(surf, self.t, self.game.snow)
        y = 120 + math.sin(self.t * 1.5) * 6
        ui.star(surf, (C.WIDTH // 2, y - 40), 34, C.GOLD)
        ui.text(surf, "Escape from", (C.WIDTH // 2, y), 64, C.CREAM, "midtop", serif=True)
        ui.text(surf, "Santa's Workshop", (C.WIDTH // 2, y + 70), 110, C.GOLD, "midtop", bold=True, serif=True)
        ui.text(surf, "A Christmas Eve escape room", (C.WIDTH // 2, y + 210), 34, (200, 220, 255), "midtop")
        for b in (self.btn_continue, self.btn_new, self.btn_quit):
            if b:
                b.draw(surf)
        ui.text(surf, "F11 fullscreen  ·  F2 pause  ·  F3 mute", (C.WIDTH // 2, C.HEIGHT - 30), 22,
                (40, 50, 80), "center", shadow=False)
