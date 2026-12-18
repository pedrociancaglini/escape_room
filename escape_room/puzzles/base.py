"""Shared layout and behaviour for every puzzle screen.

A puzzle subclass sets the class attributes (title, hints, reward...) and
implements handle_puzzle_event / update_puzzle / draw_puzzle, calling
self.complete() when the players crack it.
"""
import math

import pygame

from .. import config as C
from .. import ui
from ..i18n import tr
from ..scene import Scene

HINT_BOX = pygame.Rect(310, C.HEIGHT - 106, C.WIDTH - 620, 92)


class PuzzleScene(Scene):
    pid = ""        # also the prefix of this puzzle's texts in i18n.py
    reward = None
    timer_running = True

    @property
    def title(self):
        return tr(f"{self.pid}.title")

    @property
    def instructions(self):
        return tr(f"{self.pid}.instructions")

    @property
    def hints(self):
        return tr(f"{self.pid}.hints")

    @property
    def reward_text(self):
        return tr(f"{self.pid}.reward")

    def __init__(self, game):
        super().__init__(game)
        self.t = 0.0
        mins = C.HINT_PENALTY_SECONDS / 60
        penalty = f"-{mins:g} min" if mins >= 1 else f"-{C.HINT_PENALTY_SECONDS}s"
        self.btn_back = ui.Button((30, C.HEIGHT - 100, 250, 74), tr("puzzle.back"), 32, (70, 80, 110))
        self.btn_hint = ui.Button((C.WIDTH - 280, C.HEIGHT - 100, 250, 74), tr("puzzle.hint", p=penalty), 30, C.GREEN)
        self.overlay_t = None
        self.pending_complete = None
        self.msg = ""
        self.msg_color = C.WHITE
        self.msg_t = 0.0
        self.shake_t = 0.0
        self.hint_view = None

    # ------------------------------------------------------------ helpers
    @property
    def solved(self):
        return self.game.state.is_solved(self.pid)

    @property
    def busy(self):
        """True while the 'solved' animation / pop-up is running."""
        return self.pending_complete is not None or self.overlay_t is not None

    def hint_key(self):
        return self.pid

    def hint_list(self):
        return self.hints

    def say(self, msg, color=C.WHITE, seconds=3.0):
        self.msg, self.msg_color, self.msg_t = msg, color, seconds

    def fail(self, msg=None):
        self.game.sounds.play("fail")
        self.shake_t = 0.45
        self.say(msg or tr("puzzle.fail"), (255, 120, 120))

    def complete(self, delay=0.0):
        if not self.busy:
            self.pending_complete = delay

    def gm_solve(self):
        """Game-master emergency button (Ctrl+Shift+S)."""
        if not self.solved:
            self.complete()

    def shake_offset(self):
        if self.shake_t <= 0:
            return 0
        return int(math.sin(self.shake_t * 60) * 16 * (self.shake_t / 0.45))

    def close(self):
        self.game.sounds.play("click")
        self.game.pop()

    def reveal_hint(self):
        if self.solved:
            self.say(tr("puzzle.already"), C.GOLD)
            return
        hints, key = self.hint_list(), self.hint_key()
        if self.game.state.hints.get(key, 0) >= len(hints):
            self.say(tr("puzzle.nomore"), C.GOLD)
            return
        self.game.state.reveal_hint(key)
        self.hint_view = None
        self.game.sounds.play("hint")

    # ------------------------------------------------------------ to override
    def handle_puzzle_event(self, e):
        pass

    def update_puzzle(self, dt):
        pass

    def draw_puzzle(self, surf):
        pass

    def on_solved(self):
        """Called once when the reward pop-up appears."""

    # ------------------------------------------------------------ scene API
    def handle_event(self, e):
        if self.overlay_t is not None:
            if self.overlay_t > 0.8 and (
                    (e.type == pygame.MOUSEBUTTONDOWN and e.button == 1) or
                    (e.type == pygame.KEYDOWN and e.key in (pygame.K_RETURN, pygame.K_SPACE,
                                                            pygame.K_ESCAPE, pygame.K_KP_ENTER))):
                self.close()
            return
        if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
            self.close()
            return
        if self.btn_back.clicked(e):
            self.close()
            return
        if self.btn_hint.clicked(e):
            self.reveal_hint()
            return
        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1 and HINT_BOX.collidepoint(e.pos):
            n = self.game.state.hints.get(self.hint_key(), 0)
            if n > 1:
                cur = n - 1 if self.hint_view is None else self.hint_view
                self.hint_view = (cur + 1) % n
            return
        if self.pending_complete is None:
            self.handle_puzzle_event(e)

    def update(self, dt):
        self.t += dt
        if self.msg_t > 0:
            self.msg_t -= dt
        if self.shake_t > 0:
            self.shake_t = max(0.0, self.shake_t - dt)
        if self.overlay_t is not None:
            self.overlay_t += dt
        if self.pending_complete is not None:
            self.pending_complete -= dt
            if self.pending_complete <= 0:
                self.pending_complete = None
                self.game.state.mark_solved(self.pid, self.reward)
                self.game.sounds.play("success")
                self.overlay_t = 0.0
                self.on_solved()
        self.update_puzzle(dt)

    def draw(self, surf):
        ui.night_sky(surf, self.t)
        self.game.snow.draw(surf)
        ui.text(surf, self.title, (C.WIDTH // 2, 78), 56, C.GOLD, "midtop", bold=True, serif=True)
        if self.solved and self.overlay_t is None:
            ui.check_badge(surf, (C.WIDTH // 2 + ui.font(56, True, True).size(self.title)[0] // 2 + 40, 115), 20)
        ui.paragraph(surf, self.instructions, (200, 152, C.WIDTH - 400, 90), 27, C.CREAM, align="center")
        self.draw_puzzle(surf)
        self.draw_hint_box(surf)
        self.btn_back.draw(surf)
        self.btn_hint.draw(surf)
        if self.msg_t > 0:
            r = ui.font(34, True).size(self.msg)
            box = pygame.Rect(0, 0, r[0] + 50, r[1] + 16)
            box.center = (C.WIDTH // 2 + self.shake_offset(), HINT_BOX.top - 40)
            ui.panel(surf, box, (10, 10, 25), 220, None, 14)
            ui.text(surf, self.msg, box.center, 34, self.msg_color, "center", bold=True)
        if self.overlay_t is not None:
            self.draw_overlay(surf)

    def draw_hint_box(self, surf):
        hints = self.hint_list()
        n = self.game.state.hints.get(self.hint_key(), 0)
        ui.panel(surf, HINT_BOX, alpha=175, border=(90, 110, 160), radius=16, width=2)
        if n == 0:
            ui.text(surf, tr("puzzle.stuck", n=len(hints)), HINT_BOX.center, 26, (170, 180, 210), "center")
            return
        i = n - 1 if self.hint_view is None else self.hint_view
        label = tr("puzzle.hint_line", i=i + 1, n=len(hints), text=hints[i])
        f = ui.font(25)
        lines = ui.wrap(label, f, HINT_BOX.width - 40)
        top = HINT_BOX.centery - len(lines) * f.get_linesize() // 2
        ui.paragraph(surf, label, (HINT_BOX.left + 20, top, HINT_BOX.width - 40, 90), 25, C.GOLD, align="center")
        if n > 1:
            ui.text(surf, tr("puzzle.other_hints"), (HINT_BOX.right - 10, HINT_BOX.bottom - 4), 16,
                    (140, 150, 180), "bottomright", shadow=False)

    def draw_overlay(self, surf):
        a = min(1.0, self.overlay_t / 0.4)
        ui.dim(surf, 175 * a)
        box = pygame.Rect(0, 0, 920, 540)
        box.center = (C.WIDTH // 2, C.HEIGHT // 2 + 20)
        ui.panel(surf, box, (18, 45, 30), 245, C.GOLD, 28, 4)
        ui.text(surf, tr("puzzle.solved"), (box.centerx, box.top + 25), 72, C.GOLD, "midtop", bold=True, serif=True)
        cy = box.top + 235
        ui.glow(surf, (box.centerx, cy), 150, C.GOLD, 80)
        if self.reward:
            bob = math.sin(self.overlay_t * 3) * 6
            ui.item(surf, self.reward, (box.centerx, int(cy + bob)), 150)
        ui.paragraph(surf, self.reward_text, (box.left + 60, box.top + 340, box.width - 120, 130), 30,
                     C.CREAM, align="center")
        if self.overlay_t > 0.8:
            ui.text(surf, tr("puzzle.back_room"), (box.centerx, box.bottom - 30), 24, (190, 210, 200), "center")
