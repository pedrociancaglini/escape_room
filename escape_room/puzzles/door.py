"""The Workshop Door: the final 4-digit keypad."""
import pygame

from .. import config as C
from .. import ui
from .base import PuzzleScene

KEYS = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "C", "0", "OK"]
DISPLAY = pygame.Rect(600, 245, 400, 100)
DIGIT_KEYS = {getattr(pygame, f"K_{d}"): str(d) for d in range(10)}
DIGIT_KEYS.update({getattr(pygame, f"K_KP{d}"): str(d) for d in range(10)})


class DoorScene(PuzzleScene):
    pid = "door"
    title = "The Workshop Door"
    instructions = "A heavy wooden door with a 4-digit keypad. Santa's sleigh is waiting on the other side!"
    hints = [
        "Every ornament you find has one digit painted on it. You need all four!",
        "Santa's letter (hidden inside the pile of presents) tells you the order of the colours.",
        f"The code is {C.DOOR_CODE}.",
    ]

    def __init__(self, game):
        super().__init__(game)
        self.code = ""
        self.check_t = None
        self.open_t = None
        self.buttons = []
        for i, k in enumerate(KEYS):
            r, c = divmod(i, 3)
            color = {"C": (150, 60, 40), "OK": C.GREEN}.get(k, (60, 70, 100))
            self.buttons.append((ui.Button((632 + c * 118, 370 + r * 96, 100, 82), k, 40, color), k))

    def press(self, k):
        if self.check_t is not None or self.open_t is not None:
            return
        self.game.sounds.play("click")
        if k == "C":
            self.code = ""
        elif k == "OK":
            if self.code:
                self.check_t = 0.3
        elif len(self.code) < 4:
            self.code += k
            if len(self.code) == 4:
                self.check_t = 0.45

    def submit(self):
        if self.code == C.DOOR_CODE:
            self.game.sounds.play("unlock")
            self.game.state.mark_solved(self.pid)
            self.open_t = 0.0
        else:
            self.fail("WRONG CODE! The lock buzzes angrily.")
            self.code = ""

    def gm_solve(self):
        self.code = C.DOOR_CODE
        self.submit()

    def handle_puzzle_event(self, e):
        for b, k in self.buttons:
            if b.clicked(e):
                self.press(k)
                return
        if e.type == pygame.KEYDOWN:
            if e.key in DIGIT_KEYS:
                self.press(DIGIT_KEYS[e.key])
            elif e.key == pygame.K_BACKSPACE:
                self.code = self.code[:-1]
            elif e.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                self.press("OK")

    def update_puzzle(self, dt):
        if self.check_t is not None:
            self.check_t -= dt
            if self.check_t <= 0:
                self.check_t = None
                self.submit()
        if self.open_t is not None:
            self.open_t += dt
            if self.open_t > 2.2:
                self.game.win()

    def draw_door(self, surf):
        door = pygame.Rect(140, 255, 300, 470)
        pygame.draw.rect(surf, (60, 35, 20), door.inflate(30, 30), border_radius=10)
        opening = 0.0 if self.open_t is None else min(1.0, self.open_t / 1.5)
        if opening > 0:
            # warm light from outside as the door swings open
            pygame.draw.rect(surf, (255, 230, 160), door)
            ui.glow(surf, door.center, 260, (255, 220, 140), int(150 * opening))
        w = int(door.width * (1 - 0.85 * opening))
        d = pygame.Rect(door.left, door.top, max(10, w), door.height)
        pygame.draw.rect(surf, (115, 68, 36), d)
        if w > 80:
            for r in (pygame.Rect(d.left + 25, d.top + 25, d.width - 50, 190),
                      pygame.Rect(d.left + 25, d.top + 245, d.width - 50, 190)):
                pygame.draw.rect(surf, (95, 55, 28), r, 6, border_radius=6)
            pygame.draw.circle(surf, C.GOLD, (d.right - 35, d.centery), 14)
        pygame.draw.rect(surf, (45, 25, 15), d, 4)

    def draw_clues(self, surf):
        box = pygame.Rect(1110, 245, 400, 470)
        ui.panel(surf, box, alpha=200, radius=18)
        ui.text(surf, "Your clues", (box.centerx, box.top + 15), 34, C.GOLD, "midtop", bold=True)
        for i, key in enumerate(C.ORNAMENT_ORDER):
            cx = box.left + 100 + (i % 2) * 200
            cy = box.top + 130 + (i // 2) * 140
            if self.game.state.has(key):
                ui.item(surf, key, (cx, cy), 100)
            else:
                pygame.draw.circle(surf, (90, 95, 120), (cx, cy), 50, 3)
                ui.text(surf, "?", (cx, cy), 50, (110, 115, 140), "center", bold=True)
        ui.text(surf, "Santa's order:", (box.centerx, box.top + 345), 26, C.CREAM, "midtop")
        if self.game.state.has("order"):
            ui.item(surf, "order", (box.centerx, box.top + 420), 80)
        else:
            ui.text(surf, "? ? ? ?", (box.centerx, box.top + 420), 40, (110, 115, 140), "center", bold=True)

    def draw_puzzle(self, surf):
        self.draw_door(surf)
        pygame.draw.rect(surf, (40, 45, 60), (600, 225, 400, 525), border_radius=20)
        pygame.draw.rect(surf, (120, 125, 145), (600, 225, 400, 525), 4, border_radius=20)
        disp = DISPLAY.inflate(-40, -20).move(self.shake_offset(), 0)
        pygame.draw.rect(surf, (10, 25, 15), disp, border_radius=10)
        if self.open_t is not None:
            ui.text(surf, "OPEN", disp.center, 60, (90, 255, 120), "center", bold=True, mono=True)
        else:
            for i in range(4):
                ch = self.code[i] if i < len(self.code) else "_"
                ui.text(surf, ch, (disp.left + 45 + i * 75, disp.centery), 60, (90, 255, 120), "center",
                        bold=True, mono=True)
        light = (60, 230, 90) if self.open_t is not None else (220, 40, 40)
        pygame.draw.circle(surf, light, (DISPLAY.right - 6, DISPLAY.top - 2), 10)
        for b, _ in self.buttons:
            b.draw(surf)
        self.draw_clues(surf)
