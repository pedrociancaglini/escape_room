"""Shared behaviour for every room: clickable hotspots, hidden objects, pocket and tooltips.

A room subclass provides:
  room_index      0, 1, 2...
  build_background()  -> Surface with the static artwork
  make_hotspots()     -> list of Hotspot
  draw_live(surf, state)  animated / state-dependent artwork
  pocket              list of (item_id, centre_x, size) slots shown at the bottom
Optional hidden objects (things to find by clicking directly in the room):
  hidden_id, hidden_spots [(x, y)...], hidden_reward, draw_hidden_item(surf, pos)
"""
import math

import pygame

from .. import config as C
from .. import ui
from ..i18n import tr
from ..scene import Scene

FLOOR_Y = 600
INV_TOP = 790
HIDDEN_RADIUS = 24


class Hotspot:
    def __init__(self, pid, rect, label, scene_cls, visible=None):
        self.pid = pid
        self.rect = pygame.Rect(rect)
        self.label_key = label
        self.scene_cls = scene_cls
        self.visible = visible or (lambda state: True)


class BaseRoom(Scene):
    timer_running = True
    room_index = 0
    pocket = []
    hidden_id = None
    hidden_spots = []
    hidden_reward = None

    def __init__(self, game):
        super().__init__(game)
        self.t = 0.0
        self.hover = None
        seen = f"seen_room{self.room_index}"
        self.toast_t = 0.0 if game.state.progress.get(seen) else 10.0
        game.state.progress[seen] = True
        self.bg = self.build_background()
        self.hotspots = self.make_hotspots()

    # ------------------------------------------------------------ to override
    def build_background(self):
        return pygame.Surface((C.WIDTH, C.HEIGHT))

    def make_hotspots(self):
        return []

    def draw_live(self, surf, state):
        pass

    def draw_hidden_item(self, surf, pos):
        ui.candy_cane(surf, pos, 30)

    @property
    def toast_text(self):
        return tr(f"room{self.room_index}.toast")

    # ------------------------------------------------------------ hidden objects
    def found(self):
        return self.game.state.progress.get(f"found_{self.hidden_id}", [])

    def try_find(self, pos):
        if not self.hidden_id or self.game.state.is_solved(self.hidden_id):
            return False
        found = self.found()
        for i, (x, y) in enumerate(self.hidden_spots):
            if i not in found and (pos[0] - x) ** 2 + (pos[1] - y) ** 2 <= HIDDEN_RADIUS ** 2:
                found = found + [i]
                self.game.state.progress[f"found_{self.hidden_id}"] = found
                if len(found) == len(self.hidden_spots):
                    self.game.state.mark_solved(self.hidden_id, self.hidden_reward)
                    self.game.sounds.play("success")
                    from .overlays import RewardScene
                    self.game.push(RewardScene(self.game, self.hidden_reward, tr(f"{self.hidden_id}.reward")))
                else:
                    self.game.sounds.play("correct")
                    self.game.state.save()
                return True
        return False

    # ------------------------------------------------------------ input
    def hit(self, pos):
        for hs in self.hotspots:
            if hs.visible(self.game.state) and hs.rect.collidepoint(pos):
                return hs
        return None

    def handle_event(self, e):
        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            if self.try_find(e.pos):
                return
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

    def twinkle(self, i, speed=3.0):
        return 0.5 + 0.5 * math.sin(self.t * speed + i * 1.9)

    # ------------------------------------------------------------ drawing
    def draw(self, surf):
        st = self.game.state
        surf.blit(self.bg, (0, 0))
        self.draw_live(surf, st)
        if self.hidden_id and not st.is_solved(self.hidden_id):
            found = self.found()
            for i, pos in enumerate(self.hidden_spots):
                if i not in found:
                    self.draw_hidden_item(surf, pos)
        for hs in self.hotspots:
            if hs.visible(st) and st.is_solved(hs.pid):
                ui.check_badge(surf, (hs.rect.right - 14, hs.rect.top + 14), 16)
        if self.hover:
            self.draw_hover(surf, self.hover, st)
        self.draw_inventory(surf, st)
        if self.toast_t > 0:
            f = ui.font(32, True)
            box = pygame.Rect(0, 0, max(900, f.size(self.toast_text)[0] + 60), 70)
            box.center = (C.WIDTH // 2, 120)
            ui.panel(surf, box, alpha=int(230 * min(1, self.toast_t)), radius=18)
            ui.text(surf, self.toast_text, box.center, 32, C.CREAM, "center", bold=True)

    def draw_inventory(self, surf, st):
        pygame.draw.rect(surf, (30, 18, 12), (0, INV_TOP, C.WIDTH, C.HEIGHT - INV_TOP))
        pygame.draw.line(surf, C.GOLD, (0, INV_TOP), (C.WIDTH, INV_TOP), 3)
        ui.text(surf, tr("room.pocket"), (25, INV_TOP + 55), 28, C.GOLD, "midleft", bold=True)
        for item, x, size in self.pocket:
            center = (x, INV_TOP + 55)
            if st.has(item):
                ui.item(surf, item, center, size)
            else:
                ui.item_placeholder(surf, item, center, size)
        self.draw_pocket_extra(surf, st)
        ui.text(surf, tr("room.investigate"), (C.WIDTH - 25, INV_TOP + 38), 24, C.CREAM, "midright")
        ui.text(surf, tr("room.keys"), (C.WIDTH - 25, INV_TOP + 76), 20, (170, 150, 130), "midright")

    def draw_pocket_extra(self, surf, st):
        pass

    def draw_hover(self, surf, hs, st):
        pulse = 0.5 + 0.5 * math.sin(self.t * 6)
        overlay = pygame.Surface(hs.rect.size, pygame.SRCALPHA)
        pygame.draw.rect(overlay, (255, 230, 150, int(25 + 25 * pulse)), overlay.get_rect(), border_radius=16)
        surf.blit(overlay, hs.rect.topleft)
        pygame.draw.rect(surf, C.GOLD, hs.rect, 3, border_radius=16)
        if st.is_solved(hs.pid):
            status, col = tr("room.solved"), (120, 240, 140)
        else:
            status, col = tr("room.inspect"), (210, 220, 240)
        label = tr(hs.label_key)
        f1, f2 = ui.font(30, True), ui.font(22)
        w = max(f1.size(label)[0], f2.size(status)[0]) + 40
        tip = pygame.Rect(0, 0, w, 78)
        tip.midbottom = (hs.rect.centerx, hs.rect.top - 8)
        if tip.top < C.HUD_H + 5:
            tip.midtop = (hs.rect.centerx, hs.rect.bottom + 8)
        tip.clamp_ip(pygame.Rect(5, 0, C.WIDTH - 10, C.HEIGHT))
        ui.panel(surf, tip, alpha=235, radius=14)
        ui.text(surf, label, (tip.centerx, tip.top + 8), 30, C.GOLD, "midtop", bold=True)
        ui.text(surf, status, (tip.centerx, tip.bottom - 8), 22, col, "midbottom")
