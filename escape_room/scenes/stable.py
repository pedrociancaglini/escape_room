"""Room 3 - The Reindeer Stable."""
import math
import random

import pygame

from .. import config as C
from .. import ui
from ..i18n import tr
from ..puzzles import JugsPuzzle, MemoryPuzzle, ReindeerPuzzle, SleighPanel
from ..puzzles.reindeer import SCARVES
from .room_base import FLOOR_Y, INV_TOP, BaseRoom, Hotspot


def reindeer_head(surf, x, y, scarf):
    brown, dark = (140, 90, 50), (90, 55, 30)
    for side in (-1, 1):
        pts = [(x + side * 18, y - 30), (x + side * 30, y - 70), (x + side * 50, y - 90)]
        pygame.draw.lines(surf, dark, False, pts, 6)
        pygame.draw.line(surf, dark, (x + side * 27, y - 60), (x + side * 10, y - 82), 5)
        pygame.draw.line(surf, dark, (x + side * 38, y - 80), (x + side * 56, y - 72), 5)
    pygame.draw.ellipse(surf, brown, (x - 30, y - 40, 60, 75))
    for side in (-1, 1):
        pygame.draw.ellipse(surf, brown, (x + side * 30 - 12, y - 34, 24, 14))
    pygame.draw.circle(surf, (20, 20, 20), (x - 12, y - 10), 5)
    pygame.draw.circle(surf, (20, 20, 20), (x + 12, y - 10), 5)
    pygame.draw.circle(surf, (40, 25, 20), (x, y + 22), 10)
    pygame.draw.rect(surf, scarf, (x - 32, y + 32, 64, 14), border_radius=6)


class StableRoom(BaseRoom):
    room_index = 2
    pocket = [("horseshoe", 280, 76), ("bucket", 420, 76), ("key", 560, 76)]

    def make_hotspots(self):
        return [
            Hotspot("sleigh", (955, 300, 620, 380), "room2.sleigh", SleighPanel),
            Hotspot("jugs", (575, 425, 330, 200), "room2.jugs", JugsPuzzle),
            Hotspot("memory", (590, 130, 260, 285), "room2.memory", MemoryPuzzle),
            Hotspot("reindeer", (45, 120, 515, 480), "room2.reindeer", ReindeerPuzzle),
        ]

    def build_background(self):
        bg = pygame.Surface((C.WIDTH, C.HEIGHT))
        bg.fill((96, 62, 38))
        for x in range(0, C.WIDTH, 50):
            pygame.draw.line(bg, (78, 50, 30), (x, 60), (x, FLOOR_Y), 3)
        pygame.draw.rect(bg, (70, 45, 28), (0, 60, C.WIDTH, 30))
        for x in (300, 900, 1500):
            pygame.draw.rect(bg, (70, 45, 28), (x, 60, 26, FLOOR_Y - 60))
        # straw floor
        pygame.draw.rect(bg, (180, 148, 75), (0, FLOOR_Y, C.WIDTH, INV_TOP - FLOOR_Y))
        rnd = random.Random(3)
        for _ in range(500):
            x, y = rnd.randrange(C.WIDTH), rnd.randrange(FLOOR_Y, INV_TOP)
            a = rnd.uniform(-0.6, 0.6)
            pygame.draw.line(bg, rnd.choice([(210, 180, 100), (150, 120, 55)]), (x, y),
                             (x + 18 * math.cos(a), y + 18 * math.sin(a)), 2)
        # harness hanging on the wall
        pygame.draw.rect(bg, (60, 40, 25), (90, 140, 420, 14), border_radius=6)
        for k in range(5):
            x = 130 + k * 85
            pygame.draw.line(bg, (110, 60, 30), (x, 154), (x, 230), 8)
            pygame.draw.circle(bg, C.GOLD, (x, 238), 11)
            pygame.draw.circle(bg, (160, 120, 30), (x, 238), 11, 2)
        # stalls with reindeer
        for k, (x, who) in enumerate(((175, "comet"), (420, "cupid"))):
            reindeer_head(bg, x, 360, SCARVES[who])
            stall = pygame.Rect(x - 110, 410, 220, 190)
            pygame.draw.rect(bg, (130, 85, 50), stall)
            pygame.draw.rect(bg, (90, 55, 30), stall, 6)
            pygame.draw.line(bg, (90, 55, 30), stall.topleft, stall.bottomright, 8)
            pygame.draw.line(bg, (90, 55, 30), stall.topright, stall.bottomleft, 8)
            plate = pygame.Rect(x - 60, 420, 120, 30)
            pygame.draw.rect(bg, (230, 215, 170), plate, border_radius=4)
            ui.text(bg, tr("reindeer.names")[who], plate.center, 20, (70, 40, 20), "center", bold=True, shadow=False)
        # letter box cabinet (memory)
        cab = pygame.Rect(600, 140, 240, 260)
        pygame.draw.rect(bg, (120, 30, 35), cab, border_radius=8)
        pygame.draw.rect(bg, (80, 15, 20), cab, 4, border_radius=8)
        for r in range(4):
            for c in range(4):
                d = pygame.Rect(cab.left + 14 + c * 55, cab.top + 40 + r * 54, 46, 46)
                pygame.draw.rect(bg, (90, 20, 25), d, border_radius=4)
                pygame.draw.circle(bg, C.GOLD, (d.right - 8, d.centery), 3)
        ui.text(bg, tr("room2.letters"), (cab.centerx, cab.top + 20), 20, C.GOLD, "center", bold=True)
        ui.envelope(bg, (cab.left + 70, cab.top + 92, 40, 26))
        # tap and trough
        pygame.draw.rect(bg, (150, 150, 160), (720, 420, 50, 18), border_radius=5)
        pygame.draw.rect(bg, (150, 150, 160), (752, 420, 16, 34))
        trough = pygame.Rect(610, 520, 260, 80)
        pygame.draw.rect(bg, (110, 75, 45), trough, border_radius=6)
        pygame.draw.rect(bg, (70, 120, 180), trough.inflate(-24, -40).move(0, -10))
        pygame.draw.rect(bg, (80, 50, 30), trough, 4, border_radius=6)
        # big barn doors at the back
        barn = pygame.Rect(980, 110, 580, 490)
        pygame.draw.rect(bg, (120, 30, 30), barn)
        for half in (pygame.Rect(barn.left, barn.top, barn.width // 2, barn.height),
                     pygame.Rect(barn.centerx, barn.top, barn.width // 2, barn.height)):
            pygame.draw.rect(bg, (235, 225, 205), half, 8)
            pygame.draw.line(bg, (235, 225, 205), half.topleft, half.bottomright, 8)
            pygame.draw.line(bg, (235, 225, 205), half.topright, half.bottomleft, 8)
        return bg

    def draw_sleigh(self, surf, x, y, st):
        body = [(x - 10, y - 40), (x + 50, y - 40), (x + 80, y + 40), (x + 360, y + 40), (x + 400, y - 10),
                (x + 450, y - 10), (x + 440, y + 150), (x + 40, y + 150), (x - 20, y + 80)]
        sack = pygame.Rect(x + 60, y - 70, 170, 130)
        pygame.draw.ellipse(surf, (140, 100, 60), sack)
        ui.gift(surf, (x + 90, y - 95, 50, 45), C.GREEN, C.RED)
        ui.gift(surf, (x + 150, y - 85, 60, 40), C.BLUE, C.GOLD)
        pygame.draw.polygon(surf, C.RED, body)
        pygame.draw.polygon(surf, (120, 15, 25), body, 5)
        pygame.draw.lines(surf, C.GOLD, False, [(x + 30, y + 60), (x + 400, y + 60)], 4)
        pygame.draw.circle(surf, C.GOLD, (int(x + 450), int(y - 30)), 22, 6)
        pygame.draw.circle(surf, C.GOLD, (int(x + 5), int(y - 50)), 16, 5)
        pygame.draw.lines(surf, C.GOLD, False, [(x - 40, y + 190), (x + 470, y + 190), (x + 520, y + 150)], 8)
        for px in (x + 60, x + 380):
            pygame.draw.line(surf, C.GOLD, (px, y + 150), (px, y + 190), 6)
        # control panel with three levers
        panel = pygame.Rect(x + 250, y + 80, 150, 55)
        pygame.draw.rect(surf, (40, 40, 50), panel, border_radius=8)
        for k, key in enumerate(C.SLEIGH_LEVERS):
            col = C.STABLE_ITEMS[key][0]
            lx = panel.left + 30 + k * 45
            pygame.draw.line(surf, (180, 180, 190), (lx, panel.bottom - 10), (lx, panel.top + 8), 4)
            pygame.draw.circle(surf, col, (lx, panel.top + 8), 8)

    def draw_live(self, surf, st):
        # lantern
        flick = 0.85 + 0.15 * math.sin(self.t * 7)
        ui.glow(surf, (900, 160), int(90 * flick), (255, 200, 90), 120)
        pygame.draw.line(surf, (40, 30, 20), (900, 90), (900, 135), 3)
        pygame.draw.rect(surf, (255, 210, 100), (885, 135, 30, 40), border_radius=6)
        pygame.draw.rect(surf, (60, 40, 20), (885, 135, 30, 40), 3, border_radius=6)
        if st.has("bucket"):
            ui.bucket(surf, (840, 590), 60, C.GREEN)
        else:
            ui.bucket(surf, (640, 600), 50, (120, 120, 130))
            ui.bucket(surf, (840, 596), 60, (120, 120, 130))
        bob = 6 * math.sin(self.t * 2) if st.is_solved("sleigh") else 0
        self.draw_sleigh(surf, 1030, 420 + bob, st)
