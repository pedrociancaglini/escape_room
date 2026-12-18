"""Room 2 - The Toy Factory."""
import math

import pygame

from .. import config as C
from .. import ui
from ..i18n import tr
from ..puzzles import OrdersPuzzle, PianoPuzzle, PipesPuzzle, SymbolLock
from .room_base import FLOOR_Y, INV_TOP, BaseRoom, Hotspot


def draw_teddy(surf, x, y, s=1.0):
    brown = (150, 95, 55)
    for dx in (-14, 14):
        pygame.draw.circle(surf, brown, (int(x + dx * s), int(y - 30 * s)), int(9 * s))
    pygame.draw.circle(surf, brown, (int(x), int(y - 18 * s)), int(17 * s))
    pygame.draw.ellipse(surf, brown, (x - 20 * s, y - 6 * s, 40 * s, 40 * s))
    pygame.draw.circle(surf, (40, 25, 20), (int(x), int(y - 14 * s)), max(2, int(3 * s)))


def draw_train(surf, x, y, color=C.RED):
    pygame.draw.rect(surf, color, (x - 40, y - 26, 55, 26))
    pygame.draw.rect(surf, ui.darken(color, 40), (x + 5, y - 46, 26, 46))
    pygame.draw.rect(surf, (60, 60, 70), (x - 30, y - 40, 12, 16))
    for wx in (-28, -6, 18):
        pygame.draw.circle(surf, (40, 40, 45), (x + wx, y + 2), 9)


class FactoryRoom(BaseRoom):
    room_index = 1
    pocket = [("tok_red", 265, 76), ("tok_green", 365, 76), ("tok_blue", 465, 76), ("tok_gold", 565, 76)]
    hidden_id = "candies"
    hidden_spots = [(1005, 226), (752, 342), (1562, 645), (300, 750), (1236, 108)]
    hidden_reward = "tok_gold"

    def make_hotspots(self):
        return [
            Hotspot("exit2", (1295, 115, 300, 500), "room1.exit", SymbolLock),
            Hotspot("pipes", (60, 120, 320, 485), "room1.pipes", PipesPuzzle),
            Hotspot("orders", (425, 115, 360, 255), "room1.orders", OrdersPuzzle),
            Hotspot("piano", (815, 315, 330, 290), "room1.piano", PianoPuzzle),
        ]

    def draw_hidden_item(self, surf, pos):
        ui.candy_cane(surf, pos, 28)

    def build_background(self):
        bg = pygame.Surface((C.WIDTH, C.HEIGHT))
        bg.fill((42, 70, 95))
        for y in range(70, FLOOR_Y, 60):
            pygame.draw.line(bg, (36, 60, 82), (0, y), (C.WIDTH, y), 2)
            for x in range((y // 60 % 2) * 60, C.WIDTH, 120):
                pygame.draw.line(bg, (36, 60, 82), (x, y), (x, y + 60), 2)
        # ceiling pipes
        pygame.draw.rect(bg, (120, 125, 140), (0, 66, C.WIDTH, 22))
        pygame.draw.rect(bg, (90, 95, 110), (0, 84, C.WIDTH, 4))
        for x in range(40, C.WIDTH, 200):
            pygame.draw.rect(bg, (90, 95, 110), (x, 62, 14, 30))
        # floor
        pygame.draw.rect(bg, (88, 92, 108), (0, FLOOR_Y, C.WIDTH, INV_TOP - FLOOR_Y))
        for x in range(0, C.WIDTH, 100):
            pygame.draw.line(bg, (72, 76, 92), (x, FLOOR_Y), (x - 60, INV_TOP), 2)
        pygame.draw.rect(bg, (40, 45, 60), (0, FLOOR_Y - 4, C.WIDTH, 8))
        # candy machine
        globe = (220, 240)
        pygame.draw.circle(bg, (190, 220, 245), globe, 95)
        for k in range(26):
            a = k * 2.4
            r = 20 + (k * 13) % 65
            col = [C.RED, C.GREEN, C.GOLD, C.BLUE, (245, 110, 170), C.WHITE][k % 6]
            pygame.draw.circle(bg, col, (int(globe[0] + r * math.cos(a)), int(globe[1] + 30 + r * 0.5 * math.sin(a))), 11)
        pygame.draw.circle(bg, (240, 250, 255), (globe[0] - 40, globe[1] - 45), 16)
        pygame.draw.circle(bg, (120, 140, 160), globe, 95, 4)
        body = pygame.Rect(90, 330, 260, 270)
        pygame.draw.rect(bg, C.RED, body, border_radius=16)
        for k in range(5):
            pygame.draw.rect(bg, C.WHITE, (body.left + 18 + k * 50, body.top + 12, 22, body.height - 24), border_radius=8)
        pygame.draw.rect(bg, ui.darken(C.RED, 60), body, 4, border_radius=16)
        pygame.draw.rect(bg, (60, 60, 70), (body.centerx - 40, body.top + 120, 80, 60), border_radius=10)
        pygame.draw.rect(bg, (150, 150, 165), (body.right - 10, 450, 60, 26))
        # order board
        board = pygame.Rect(440, 130, 330, 230)
        pygame.draw.rect(bg, (120, 75, 40), board.inflate(20, 20), border_radius=6)
        pygame.draw.rect(bg, (30, 60, 45), board)
        ui.text(bg, tr("room1.board"), (board.centerx, board.top + 14), 30, (230, 235, 225), "midtop", bold=True, shadow=False)
        for k, w in enumerate((220, 180, 240, 150)):
            pygame.draw.line(bg, (200, 210, 200), (board.left + 30, board.top + 75 + k * 36),
                             (board.left + 30 + w, board.top + 75 + k * 36), 3)
        # shelves with toys
        for y in (240, 120):
            pygame.draw.rect(bg, (120, 75, 40), (830, y, 330, 12))
        draw_teddy(bg, 870, 230)
        draw_train(bg, 960, 238)
        pygame.draw.circle(bg, C.BLUE, (1080, 218), 20)
        pygame.draw.line(bg, C.WHITE, (1062, 210), (1098, 226), 4)
        ui.gift(bg, (850, 80, 50, 40), C.GREEN, C.RED)
        draw_teddy(bg, 960, 110, 0.8)
        ui.gift(bg, (1050, 74, 60, 46), (150, 60, 170), C.GOLD)
        # piano
        piano = pygame.Rect(830, 370, 300, 232)
        pygame.draw.rect(bg, (70, 35, 20), piano, border_radius=8)
        pygame.draw.rect(bg, (50, 25, 15), piano, 4, border_radius=8)
        keys = pygame.Rect(845, 460, 270, 40)
        pygame.draw.rect(bg, (250, 250, 245), keys)
        for k in range(1, 15):
            x = keys.left + k * 18
            pygame.draw.line(bg, (120, 120, 120), (x, keys.top), (x, keys.bottom), 1)
            if k % 7 not in (3, 0):
                pygame.draw.rect(bg, (20, 20, 25), (x - 5, keys.top, 10, 24))
        pygame.draw.rect(bg, (250, 240, 215), (930, 330, 100, 45))
        for k in range(4):
            pygame.draw.line(bg, (90, 70, 50), (938, 340 + k * 8), (1022, 340 + k * 8), 1)
        # exit door with symbol lock
        pygame.draw.rect(bg, (60, 65, 80), (1305, 170, 230, 435))
        door = pygame.Rect(1320, 185, 200, 420)
        pygame.draw.rect(bg, (100, 110, 130), door)
        for y in range(205, 600, 40):
            for x in (1335, 1505):
                pygame.draw.circle(bg, (140, 150, 170), (x, y), 4)
        lock = pygame.Rect(1345, 330, 150, 110)
        pygame.draw.rect(bg, (50, 55, 70), lock, border_radius=10)
        for k, tok in enumerate(("tok_gold", "tok_red", "tok_blue", "tok_green")):
            pygame.draw.rect(bg, C.TOKENS[tok][0], (lock.left + 12 + k * 33, lock.top + 30, 26, 50), border_radius=5)
        sign = pygame.Rect(1335, 122, 170, 40)
        pygame.draw.rect(bg, (60, 35, 20), sign, border_radius=6)
        pygame.draw.rect(bg, C.GOLD, sign, 2, border_radius=6)
        ui.text(bg, tr("room1.sign"), sign.center, 22, C.GOLD, "center", bold=True)
        # conveyor belt frame
        pygame.draw.rect(bg, (50, 52, 62), (380, 650, 860, 46), border_radius=22)
        for x in range(405, 1230, 50):
            pygame.draw.circle(bg, (100, 100, 115), (x, 673), 14)
        for x in (420, 1200):
            pygame.draw.rect(bg, (70, 72, 85), (x - 10, 690, 20, 60))
        return bg

    def draw_live(self, surf, st):
        # toys riding the conveyor belt
        pygame.draw.rect(surf, (30, 32, 40), (395, 640, 830, 14), border_radius=6)
        clip = surf.get_clip()
        surf.set_clip(pygame.Rect(395, 560, 830, 100))
        offset = (self.t * 60) % 220
        for k in range(5):
            x = 300 + k * 220 + offset
            kind = k % 3
            if kind == 0:
                ui.gift(surf, (x - 30, 595, 60, 46), [C.RED, C.GREEN, C.BLUE][k % 3], C.GOLD)
            elif kind == 1:
                draw_teddy(surf, x, 618)
            else:
                draw_train(surf, x, 638, C.BLUE)
        surf.set_clip(clip)
        # machine lamp
        on = st.is_solved("pipes")
        ui.glow(surf, (220, 360), 30, C.GREEN if on else C.RED, 150)
        pygame.draw.circle(surf, C.GREEN if on else C.RED, (220, 360), 9)
        light = (60, 230, 90) if st.is_solved("exit2") else (220, 40, 40)
        pygame.draw.circle(surf, light, (1420, 455), 8)

    def draw_pocket_extra(self, surf, st):
        n = len(self.found()) if not st.is_solved(self.hidden_id) else len(self.hidden_spots)
        ui.candy_cane(surf, (700, INV_TOP + 55), 50)
        ui.text(surf, tr("room1.canes", n=n, total=len(self.hidden_spots)), (735, INV_TOP + 55), 28, C.CREAM, "midleft", bold=True)
