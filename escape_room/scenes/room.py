"""Santa's Workshop: the main room. Click objects to open their puzzles."""
import math

import pygame

from .. import config as C
from .. import ui
from ..puzzles import (CipherPuzzle, CookiePuzzle, DoorScene, LightsPuzzle, RiddlePuzzle,
                       SimonPuzzle, SliderPuzzle)
from ..scene import Scene

FLOOR_Y = 600
INV_TOP = 790
WINDOW = pygame.Rect(560, 105, 300, 215)
TREE_X = 265
STOCKING_X = (588, 710, 832)
WREATH = (1090, 235)


class Hotspot:
    def __init__(self, pid, rect, label, scene_cls, visible=None):
        self.pid = pid
        self.rect = pygame.Rect(rect)
        self.label = label
        self.scene_cls = scene_cls
        self.visible = visible or (lambda state: True)


class RoomScene(Scene):
    timer_running = True

    def __init__(self, game):
        super().__init__(game)
        self.t = 0.0
        self.hover = None
        self.toast_t = 10.0 if game.state.elapsed < 3 else 0.0
        self.garland = []
        self.bg = self._build_background()
        self.hotspots = [
            Hotspot("presents", (115, 585, 375, 130), "Pile of Presents", SliderPuzzle),
            Hotspot("cookies", (970, 500, 155, 75), "Plate of Cookies", CookiePuzzle),
            Hotspot("letter", (1135, 505, 115, 75), "Santa's Letter", CipherPuzzle, lambda s: s.has("letter")),
            Hotspot("door", (1295, 115, 300, 500), "The Workshop Door", DoorScene),
            Hotspot("fireplace", (505, 340, 410, 270), "Stockings by the Fireplace", RiddlePuzzle),
            Hotspot("wreath", (990, 130, 200, 210), "Wreath of Lights", LightsPuzzle),
            Hotspot("tree", (95, 75, 340, 510), "The Twinkling Tree", SimonPuzzle),
        ]

    # ================================================================= input
    def hit(self, pos):
        for hs in self.hotspots:
            if hs.visible(self.game.state) and hs.rect.collidepoint(pos):
                return hs
        return None

    def handle_event(self, e):
        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            hs = self.hit(e.pos)
            if hs:
                self.game.sounds.play("click")
                self.toast_t = 0
                self.game.push(hs.scene_cls(self.game))
        elif e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
            from .overlays import PauseScene
            self.game.push(PauseScene(self.game))

    def update(self, dt):
        self.t += dt
        if self.toast_t > 0:
            self.toast_t -= dt
        self.hover = self.hit(pygame.mouse.get_pos())

    # ============================================================ background
    def _build_background(self):
        bg = pygame.Surface((C.WIDTH, C.HEIGHT))
        # wallpaper
        bg.fill((105, 28, 36))
        for x in range(0, C.WIDTH, 80):
            pygame.draw.rect(bg, (96, 24, 32), (x, 0, 40, FLOOR_Y))
        for y in range(110, 470, 90):
            for x in range(40 + (y // 90 % 2) * 40, C.WIDTH, 80):
                ui.star(bg, (x, y), 7, (130, 45, 50))
        # wainscot
        pygame.draw.rect(bg, (85, 48, 30), (0, 470, C.WIDTH, FLOOR_Y - 470))
        for x in range(20, C.WIDTH, 120):
            pygame.draw.rect(bg, (72, 40, 24), (x, 488, 90, 95), 3, border_radius=4)
        pygame.draw.rect(bg, (130, 80, 45), (0, 462, C.WIDTH, 12))
        # floor
        pygame.draw.rect(bg, (122, 78, 46), (0, FLOOR_Y, C.WIDTH, INV_TOP - FLOOR_Y))
        for i, y in enumerate(range(FLOOR_Y, INV_TOP, 32)):
            pygame.draw.line(bg, (95, 58, 32), (0, y), (C.WIDTH, y), 2)
            for x in range((i % 2) * 110, C.WIDTH, 220):
                pygame.draw.line(bg, (95, 58, 32), (x, y), (x, y + 32), 2)
        pygame.draw.rect(bg, (60, 35, 20), (0, FLOOR_Y - 4, C.WIDTH, 8))
        # rug
        rug = pygame.Rect(470, 640, 560, 130)
        pygame.draw.ellipse(bg, (150, 25, 35), rug)
        pygame.draw.ellipse(bg, C.GOLD, rug, 5)
        pygame.draw.ellipse(bg, (120, 20, 30), rug.inflate(-90, -40), 3)
        self._draw_window(bg)
        self._draw_fireplace(bg)
        self._draw_tree(bg)
        self._draw_door(bg)
        self._draw_table(bg)
        # garland across the top of the wall
        pts = []
        for seg in range(4):
            x0 = seg * 400
            for k in range(41):
                x = x0 + k * 10
                pts.append((x, 70 + 34 * math.sin(math.pi * k / 40)))
        pygame.draw.lines(bg, (20, 90, 45), False, pts, 9)
        pygame.draw.lines(bg, (35, 120, 60), False, pts, 3)
        self.garland = pts[5::14]
        # inventory bar
        pygame.draw.rect(bg, (30, 18, 12), (0, INV_TOP, C.WIDTH, C.HEIGHT - INV_TOP))
        pygame.draw.line(bg, C.GOLD, (0, INV_TOP), (C.WIDTH, INV_TOP), 3)
        return bg

    def _draw_window(self, bg):
        inner = WINDOW.inflate(-20, -20)
        bg.blit(ui.gradient(inner.size, (8, 12, 35), (40, 55, 100)), inner.topleft)
        for i in range(18):
            x = inner.left + (i * 53) % inner.width
            y = inner.top + (i * 37) % (inner.height - 60)
            pygame.draw.circle(bg, (230, 230, 250), (x, y), 1 + i % 2)
        pygame.draw.circle(bg, (250, 245, 210), (inner.right - 55, inner.top + 45), 26)
        pygame.draw.circle(bg, (20, 30, 62), (inner.right - 45, inner.top + 38), 22)
        bg.set_clip(inner)
        pygame.draw.ellipse(bg, (220, 230, 248), (inner.left - 40, inner.bottom - 45, 200, 90))
        pygame.draw.ellipse(bg, (235, 240, 252), (inner.left + 110, inner.bottom - 35, 220, 80))
        bg.set_clip(None)
        pygame.draw.rect(bg, (230, 220, 200), WINDOW, 10)
        pygame.draw.line(bg, (230, 220, 200), (WINDOW.centerx, WINDOW.top), (WINDOW.centerx, WINDOW.bottom), 8)
        pygame.draw.line(bg, (230, 220, 200), (WINDOW.left, WINDOW.centery), (WINDOW.right, WINDOW.centery), 8)
        pygame.draw.rect(bg, (200, 190, 170), (WINDOW.left - 15, WINDOW.bottom - 2, WINDOW.width + 30, 14))
        pygame.draw.ellipse(bg, C.SNOW, (WINDOW.left - 5, WINDOW.bottom - 10, WINDOW.width + 10, 16))

    def _draw_fireplace(self, bg):
        body = pygame.Rect(535, 375, 350, 228)
        pygame.draw.rect(bg, (150, 62, 45), body)
        for row, y in enumerate(range(body.top, body.bottom, 22)):
            pygame.draw.line(bg, (110, 45, 32), (body.left, y), (body.right, y), 2)
            for x in range(body.left + (row % 2) * 25, body.right, 50):
                pygame.draw.line(bg, (110, 45, 32), (x, y), (x, y + 22), 2)
        opening = pygame.Rect(605, 455, 210, 148)
        pygame.draw.rect(bg, (25, 14, 12), opening, border_top_left_radius=60, border_top_right_radius=60)
        pygame.draw.rect(bg, (70, 30, 22), opening, 5, border_top_left_radius=60, border_top_right_radius=60)
        pygame.draw.rect(bg, (125, 78, 44), (505, 345, 410, 32), border_radius=4)
        pygame.draw.rect(bg, (155, 100, 58), (505, 345, 410, 8), border_radius=4)
        pygame.draw.rect(bg, (120, 120, 128), (515, 598, 390, 14), border_radius=3)
        # logs
        pygame.draw.rect(bg, (90, 55, 30), (630, 578, 160, 20), border_radius=8)
        pygame.draw.rect(bg, (75, 45, 25), (650, 566, 120, 18), border_radius=8)

    def _draw_tree(self, bg):
        pygame.draw.rect(bg, (90, 55, 30), (TREE_X - 22, 550, 44, 50))
        for top, bottom, half in ((95, 255, 85), (175, 365, 125), (265, 465, 165), (355, 560, 200)):
            pygame.draw.polygon(bg, (25, 105, 55), [(TREE_X, top), (TREE_X - half, bottom), (TREE_X + half, bottom)])
            pygame.draw.polygon(bg, (15, 70, 35), [(TREE_X, top), (TREE_X - half, bottom), (TREE_X + half, bottom)], 3)
        for x, y, col in ((240, 230, C.RED), (295, 300, C.GOLD), (225, 345, C.BLUE), (180, 440, C.GOLD),
                          (320, 420, C.RED), (260, 500, C.BLUE), (150, 530, C.RED), (380, 525, C.GOLD),
                          (285, 205, C.BLUE)):
            ui.ornament(bg, (x, y), 13, col)

    def _draw_door(self, bg):
        pygame.draw.rect(bg, (65, 38, 22), (1305, 170, 230, 435))
        door = pygame.Rect(1320, 185, 200, 420)
        pygame.draw.rect(bg, (112, 66, 35), door)
        for r in (pygame.Rect(1340, 205, 160, 170), pygame.Rect(1340, 405, 160, 180)):
            pygame.draw.rect(bg, (92, 52, 26), r, 6, border_radius=6)
        pygame.draw.circle(bg, C.GOLD, (1500, 400), 11)
        pygame.draw.circle(bg, (160, 120, 30), (1500, 400), 11, 2)
        sign = pygame.Rect(1335, 122, 170, 40)
        pygame.draw.rect(bg, (60, 35, 20), sign, border_radius=6)
        pygame.draw.rect(bg, C.GOLD, sign, 2, border_radius=6)
        ui.text(bg, "SLEIGH BAY", sign.center, 22, C.GOLD, "center", bold=True)
        pad = pygame.Rect(1546, 345, 40, 72)
        pygame.draw.rect(bg, (70, 75, 90), pad, border_radius=5)
        for i in range(9):
            pygame.draw.rect(bg, (150, 155, 170), (pad.left + 6 + (i % 3) * 10, pad.top + 30 + (i // 3) * 11, 7, 7))

    def _draw_table(self, bg):
        for x in (968, 1225):
            pygame.draw.rect(bg, (95, 58, 32), (x, 600, 18, 105))
        pygame.draw.rect(bg, (125, 80, 45), (950, 568, 310, 18), border_radius=4)
        pygame.draw.rect(bg, (180, 30, 40), (945, 575, 320, 42), border_bottom_left_radius=10,
                         border_bottom_right_radius=10)
        for x in range(955, 1260, 30):
            pygame.draw.circle(bg, C.WHITE, (x, 614), 5)

    # ============================================================ live parts
    def _twinkle(self, i, speed=3.0):
        return 0.5 + 0.5 * math.sin(self.t * speed + i * 1.9)

    def draw_tree_live(self, surf, solved):
        colors = [C.RED, C.GOLD, C.BLUE, C.GREEN, C.WHITE]
        i = 0
        for y, half in ((210, 45), (300, 80), (395, 115), (490, 150)):
            for k in range(5):
                x = TREE_X - half + k * half / 2
                b = self._twinkle(i)
                col = ui.lerp_color((40, 40, 40), colors[i % 5], 0.35 + 0.65 * b)
                pygame.draw.circle(surf, col, (int(x), int(y + abs(k - 2) * -6)), 5)
                i += 1
        if solved:
            ui.glow(surf, (TREE_X, 90), 80, C.GOLD, 150)
            ui.star(surf, (TREE_X, 90), 32, C.GOLD, C.WHITE)
        else:
            ui.star(surf, (TREE_X, 90), 32, (150, 128, 60), (110, 90, 40))

    def draw_fire(self, surf):
        ui.glow(surf, (710, 560), 120, (255, 140, 40), 70)
        for k in range(6):
            x = 640 + k * 28
            h = 55 + 22 * math.sin(self.t * 9 + k * 1.7) + 10 * math.sin(self.t * 13 + k)
            pygame.draw.polygon(surf, (235, 110, 30), [(x - 20, 572), (x + 20, 572), (x + 4, 572 - h)])
            pygame.draw.polygon(surf, (255, 210, 70), [(x - 10, 572), (x + 10, 572), (x + 2, 572 - h * 0.55)])

    def draw_stockings(self, surf, filled):
        for i, x in enumerate(STOCKING_X):
            if i < filled:
                ui.candy_cane(surf, (x + 6, 372), 34)
            col = C.RED if i != 1 else C.GREEN
            y = 377
            body = [(x - 17, y + 14), (x + 17, y + 14), (x + 17, y + 56), (x + 36, y + 64), (x + 36, y + 78),
                    (x + 8, y + 78), (x - 17, y + 64)]
            pygame.draw.polygon(surf, col, body)
            pygame.draw.polygon(surf, ui.darken(col, 60), body, 2)
            pygame.draw.rect(surf, C.SNOW, (x - 21, y, 42, 17), border_radius=6)

    def draw_wreath(self, surf, solved):
        cx, cy = WREATH
        for k in range(28):
            a = k * 2 * math.pi / 28
            r = 70 + 6 * math.sin(k * 2.1)
            pygame.draw.circle(surf, (25, 110, 55) if k % 2 else (18, 90, 45),
                               (int(cx + r * math.cos(a)), int(cy + r * math.sin(a))), 20)
        for i in range(8):
            a = math.radians(-90 + i * 45)
            x, y = cx + 70 * math.cos(a), cy + 70 * math.sin(a)
            col = [C.RED, C.GOLD, C.GREEN, C.BLUE][i % 4]
            on = solved or i == 4
            if on:
                b = self._twinkle(i, 4) if solved else 1
                ui.glow(surf, (x, y), 26, col, int(120 + 80 * b))
                pygame.draw.circle(surf, ui.lighten(col, 40), (int(x), int(y)), 8)
            else:
                pygame.draw.circle(surf, (55, 55, 65), (int(x), int(y)), 8)
        # bow
        pygame.draw.polygon(surf, C.RED, [(cx, cy + 70), (cx - 34, cy + 52), (cx - 34, cy + 88)])
        pygame.draw.polygon(surf, C.RED, [(cx, cy + 70), (cx + 34, cy + 52), (cx + 34, cy + 88)])
        pygame.draw.polygon(surf, C.DARK_RED, [(cx - 6, cy + 74), (cx - 20, cy + 112), (cx - 4, cy + 106)])
        pygame.draw.polygon(surf, C.DARK_RED, [(cx + 6, cy + 74), (cx + 20, cy + 112), (cx + 4, cy + 106)])
        pygame.draw.circle(surf, C.DARK_RED, (cx, cy + 70), 9)

    def draw_table_items(self, surf, state):
        pygame.draw.ellipse(surf, (230, 230, 238), (975, 545, 145, 32))
        pygame.draw.ellipse(surf, (190, 190, 200), (975, 545, 145, 32), 2)
        if state.is_solved("cookies"):
            for x, y in ((1010, 560), (1030, 556), (1070, 562), (1085, 557), (1050, 560)):
                pygame.draw.circle(surf, (190, 140, 80), (x, y), 3)
        else:
            for x, y in ((1015, 553), (1075, 553), (1045, 540)):
                ui.cookie(surf, (x, y), 40)
        if state.has("letter"):
            ui.envelope(surf, (1150, 530, 90, 42), opened=state.is_solved("letter"))

    def draw_presents(self, surf, solved):
        ui.gift(surf, (130, 620, 110, 85), C.RED, C.GOLD)
        ui.gift(surf, (250, 640, 85, 65), C.BLUE, C.WHITE)
        if solved:
            box = pygame.Rect(345, 610, 120, 95)
            pygame.draw.rect(surf, C.GREEN, box, border_radius=6)
            pygame.draw.rect(surf, C.RED, (box.centerx - 8, box.top, 16, box.height))
            pygame.draw.rect(surf, ui.darken(C.GREEN, 50), box, 3, border_radius=6)
            lid = pygame.Rect(400, 585, 120, 22)
            pygame.draw.rect(surf, ui.darken(C.GREEN, 15), lid, border_radius=5)
            pygame.draw.rect(surf, ui.darken(C.GREEN, 60), lid, 3, border_radius=5)
            pygame.draw.polygon(surf, (240, 240, 245), [(355, 612), (390, 590), (410, 612)])
        else:
            ui.gift(surf, (345, 610, 120, 95), C.GREEN, C.RED)
        ui.gift(surf, (210, 590, 70, 50), (150, 60, 170), C.GOLD)

    def draw_inventory(self, surf, state):
        ui.text(surf, "Your pocket:", (25, INV_TOP + 55), 28, C.GOLD, "midleft", bold=True)
        for i, key in enumerate(C.ORNAMENT_ORDER):
            center = (265 + i * 100, INV_TOP + 58)
            if state.has(key):
                ui.item(surf, key, center, 76)
            else:
                pygame.draw.circle(surf, (85, 75, 70), center, 36, 2)
                ui.text(surf, "?", center, 34, (110, 100, 95), "center", bold=True, shadow=False)
        center = (700, INV_TOP + 55)
        if state.has("letter"):
            ui.item(surf, "letter", center, 64)
        else:
            r = pygame.Rect(0, 0, 80, 54)
            r.center = center
            pygame.draw.rect(surf, (85, 75, 70), r, 2, border_radius=6)
            ui.text(surf, "?", center, 34, (110, 100, 95), "center", bold=True, shadow=False)
        note = pygame.Rect(790, INV_TOP + 22, 290, 70)
        if state.has("order"):
            ui.order_note(surf, note)
        else:
            pygame.draw.rect(surf, (85, 75, 70), note, 2, border_radius=6)
            ui.text(surf, "? ? ? ?", note.center, 30, (110, 100, 95), "center", bold=True, shadow=False)
        ui.text(surf, "Click things in the room to investigate", (C.WIDTH - 25, INV_TOP + 38), 24, C.CREAM, "midright")
        ui.text(surf, "Esc menu  ·  F2 pause  ·  F11 fullscreen", (C.WIDTH - 25, INV_TOP + 76), 20,
                (170, 150, 130), "midright")

    def draw(self, surf):
        st = self.game.state
        surf.blit(self.bg, (0, 0))
        # snow outside the window
        surf.set_clip(WINDOW.inflate(-20, -20))
        self.game.snow.draw(surf)
        surf.set_clip(None)
        for i, (x, y) in enumerate(self.garland):
            col = [C.RED, C.GOLD, C.GREEN, C.BLUE][i % 4]
            b = self._twinkle(i, 2.5)
            ui.glow(surf, (x, y + 8), 20, col, int(60 + 100 * b))
            pygame.draw.circle(surf, ui.lerp_color((50, 50, 50), col, 0.4 + 0.6 * b), (int(x), int(y + 8)), 7)
        self.draw_tree_live(surf, st.is_solved("tree"))
        self.draw_fire(surf)
        filled = 3 if st.is_solved("fireplace") else st.progress.get("fireplace", 0)
        self.draw_stockings(surf, filled)
        self.draw_wreath(surf, st.is_solved("wreath"))
        light = (60, 230, 90) if st.is_solved("door") else (220, 40, 40)
        pygame.draw.circle(surf, light, (1566, 360), 6)
        self.draw_table_items(surf, st)
        self.draw_presents(surf, st.is_solved("presents"))

        for hs in self.hotspots:
            if hs.visible(st) and st.is_solved(hs.pid):
                ui.check_badge(surf, (hs.rect.right - 14, hs.rect.top + 14), 16)
        if self.hover:
            self.draw_hover(surf, self.hover, st)
        self.draw_inventory(surf, st)
        if self.toast_t > 0:
            box = pygame.Rect(0, 0, 760, 70)
            box.center = (C.WIDTH // 2, 120)
            ui.panel(surf, box, alpha=int(230 * min(1, self.toast_t)), radius=18)
            ui.text(surf, "Click on things in the room to investigate!", box.center, 32, C.CREAM, "center", bold=True)

    def draw_hover(self, surf, hs, st):
        pulse = 0.5 + 0.5 * math.sin(self.t * 6)
        overlay = pygame.Surface(hs.rect.size, pygame.SRCALPHA)
        pygame.draw.rect(overlay, (255, 230, 150, int(25 + 25 * pulse)), overlay.get_rect(), border_radius=16)
        surf.blit(overlay, hs.rect.topleft)
        pygame.draw.rect(surf, C.GOLD, hs.rect, 3, border_radius=16)
        if st.is_solved(hs.pid):
            status, col = "Solved!", (120, 240, 140)
        else:
            status, col = "Click to inspect", (210, 220, 240)
        f1, f2 = ui.font(30, True), ui.font(22)
        w = max(f1.size(hs.label)[0], f2.size(status)[0]) + 40
        tip = pygame.Rect(0, 0, w, 78)
        tip.midbottom = (hs.rect.centerx, hs.rect.top - 8)
        if tip.top < C.HUD_H + 5:
            tip.midtop = (hs.rect.centerx, hs.rect.bottom + 8)
        tip.clamp_ip(pygame.Rect(5, 0, C.WIDTH - 10, C.HEIGHT))
        ui.panel(surf, tip, alpha=235, radius=14)
        ui.text(surf, hs.label, (tip.centerx, tip.top + 8), 30, C.GOLD, "midtop", bold=True)
        ui.text(surf, status, (tip.centerx, tip.bottom - 8), 22, col, "midbottom")
