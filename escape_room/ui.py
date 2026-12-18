"""Fonts, drawing helpers and small widgets shared by every scene.

All the artwork in the game is drawn with these functions, so there are no
image files to manage.
"""
import math
import random
import unicodedata

import pygame

from . import config as C

_fonts = {}
_grad_cache = {}
_glow_cache = {}
_stars = None


# ====================================================================== text
def font(size, bold=False, serif=False, mono=False):
    key = (size, bold, serif, mono)
    f = _fonts.get(key)
    if f is None:
        if mono:
            names = "consolas,couriernew,dejavusansmono,liberationmono,monospace"
        elif serif:
            names = "georgia,palatinolinotype,bookantiqua,timesnewroman,dejavuserif,serif"
        else:
            names = "segoeui,trebuchetms,verdana,arial,dejavusans,sans"
        f = pygame.font.SysFont(names, size, bold=bold)
        _fonts[key] = f
    return f


def text(surf, msg, pos, size=32, color=C.WHITE, anchor="topleft", bold=False,
         serif=False, mono=False, shadow=True):
    f = font(size, bold, serif, mono)
    img = f.render(str(msg), True, color)
    rect = img.get_rect(**{anchor: (int(pos[0]), int(pos[1]))})
    if shadow:
        sh = f.render(str(msg), True, (0, 0, 0))
        sh.set_alpha(150)
        off = max(2, size // 18)
        surf.blit(sh, rect.move(off, off))
    surf.blit(img, rect)
    return rect


def wrap(msg, f, width):
    lines = []
    for para in msg.split("\n"):
        line = ""
        for word in para.split(" "):
            test = word if not line else line + " " + word
            if f.size(test)[0] <= width or not line:
                line = test
            else:
                lines.append(line)
                line = word
        lines.append(line)
    return lines


def paragraph(surf, msg, rect, size=30, color=C.WHITE, align="left", serif=False,
              bold=False, mono=False, line_gap=1.0, shadow=True):
    """Draw word-wrapped text inside rect. Returns the y below the last line."""
    rect = pygame.Rect(rect)
    f = font(size, bold, serif, mono)
    step = int(f.get_linesize() * line_gap)
    y = rect.top
    for line in wrap(msg, f, rect.width):
        if line:
            if align == "center":
                text(surf, line, (rect.centerx, y), size, color, "midtop", bold, serif, mono, shadow)
            else:
                text(surf, line, (rect.left, y), size, color, "topleft", bold, serif, mono, shadow)
        y += step
    return y


def format_time(seconds):
    s = int(math.ceil(seconds)) if seconds >= 0 else int(-seconds)
    m, s = divmod(s, 60)
    return f"{m:02d}:{s:02d}"


# ===================================================================== colour
def lighten(color, amount=30):
    return tuple(min(255, c + amount) for c in color[:3])


def darken(color, amount=30):
    return tuple(max(0, c - amount) for c in color[:3])


def lerp_color(a, b, t):
    t = max(0.0, min(1.0, t))
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


# ================================================================ backgrounds
def gradient(size, top, bottom):
    key = (size, top, bottom)
    s = _grad_cache.get(key)
    if s is None:
        s = pygame.Surface(size)
        w, h = size
        for y in range(h):
            pygame.draw.line(s, lerp_color(top, bottom, y / max(1, h - 1)), (0, y), (w, y))
        _grad_cache[key] = s
    return s


def night_sky(surf, t):
    global _stars
    surf.blit(gradient((C.WIDTH, C.HEIGHT), C.NIGHT, C.NIGHT2), (0, 0))
    if _stars is None:
        rnd = random.Random(7)
        _stars = [(rnd.randrange(C.WIDTH), rnd.randrange(C.HEIGHT), rnd.uniform(0, 6.28),
                   rnd.choice((1, 1, 2))) for _ in range(170)]
    for x, y, ph, s in _stars:
        b = 140 + int(110 * (0.5 + 0.5 * math.sin(t * 1.7 + ph)))
        pygame.draw.circle(surf, (b, b, min(255, b + 15)), (x, y), s)


def glow(surf, center, radius, color, strength=110):
    radius = max(2, int(radius))
    key = (radius, tuple(color[:3]), strength)
    g = _glow_cache.get(key)
    if g is None:
        g = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
        for r in range(radius, 0, -2):
            a = int(strength * (1 - r / radius) ** 1.6)
            pygame.draw.circle(g, (*color[:3], a), (radius, radius), r)
        _glow_cache[key] = g
    surf.blit(g, (int(center[0]) - radius, int(center[1]) - radius))


def panel(surf, rect, color=C.PANEL, alpha=225, border=C.GOLD, radius=22, width=3):
    rect = pygame.Rect(rect)
    s = pygame.Surface(rect.size, pygame.SRCALPHA)
    pygame.draw.rect(s, (*color[:3], alpha), s.get_rect(), border_radius=radius)
    surf.blit(s, rect.topleft)
    if border:
        pygame.draw.rect(surf, border, rect, width, border_radius=radius)


def dim(surf, alpha=160):
    s = pygame.Surface(surf.get_size(), pygame.SRCALPHA)
    s.fill((0, 0, 0, int(alpha)))
    surf.blit(s, (0, 0))


# ================================================================== artwork
def star_points(center, r_out, r_in=None, points=5, rot=-90):
    r_in = r_out * 0.45 if r_in is None else r_in
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 180 / points)
        pts.append((center[0] + r * math.cos(a), center[1] + r * math.sin(a)))
    return pts


def star(surf, center, r, color=C.GOLD, outline=None):
    pts = star_points(center, r)
    pygame.draw.polygon(surf, color, pts)
    if outline:
        pygame.draw.polygon(surf, outline, pts, 2)


def ornament(surf, center, r, color, digit=None, lit=True):
    x, y, r = int(center[0]), int(center[1]), int(r)
    col = color if lit else lerp_color(color, (40, 40, 52), 0.65)
    cap = pygame.Rect(0, 0, max(6, int(r * 0.45)), max(4, int(r * 0.26)))
    cap.midbottom = (x, y - r + max(3, r // 8))
    hook = max(3, r // 7)
    pygame.draw.circle(surf, (210, 210, 220), (x, cap.top - hook + 1), hook, max(1, r // 22))
    pygame.draw.circle(surf, col, (x, y), r)
    pygame.draw.circle(surf, darken(col, 55), (x, y), r, max(2, r // 14))
    # decorative band
    band = pygame.Rect(x - r, y - r // 7, 2 * r, max(3, r // 4))
    pygame.draw.ellipse(surf, lighten(col, 35) if lit else col, band.inflate(-max(2, r // 10), 0), max(1, r // 18))
    hl = pygame.Surface((max(4, int(r * 0.7)), max(3, int(r * 0.42))), pygame.SRCALPHA)
    pygame.draw.ellipse(hl, (255, 255, 255, 120 if lit else 40), hl.get_rect())
    surf.blit(hl, (x - int(r * 0.62), y - int(r * 0.72)))
    if digit is not None:
        text(surf, str(digit), (x, y + r * 0.04), int(r * 1.15), C.WHITE, "center", bold=True)


def gift(surf, rect, color, ribbon=C.GOLD, bow=True):
    rect = pygame.Rect(rect)
    pygame.draw.rect(surf, color, rect, border_radius=6)
    bw = max(6, rect.width // 8)
    pygame.draw.rect(surf, ribbon, (rect.centerx - bw // 2, rect.top, bw, rect.height))
    pygame.draw.rect(surf, ribbon, (rect.left, rect.centery - bw // 2, rect.width, bw))
    pygame.draw.rect(surf, darken(color, 50), rect, 3, border_radius=6)
    if bow:
        s = max(10, rect.width // 5)
        cx, cy = rect.centerx, rect.top
        pygame.draw.ellipse(surf, ribbon, (cx - s - 2, cy - s // 2 - 2, s, int(s * 0.7)))
        pygame.draw.ellipse(surf, ribbon, (cx + 2, cy - s // 2 - 2, s, int(s * 0.7)))
        pygame.draw.ellipse(surf, darken(ribbon, 40), (cx - s - 2, cy - s // 2 - 2, s, int(s * 0.7)), 2)
        pygame.draw.ellipse(surf, darken(ribbon, 40), (cx + 2, cy - s // 2 - 2, s, int(s * 0.7)), 2)
        pygame.draw.circle(surf, darken(ribbon, 25), (cx, cy - 2), max(4, s // 4))


def cookie(surf, center, size):
    x, y, r = int(center[0]), int(center[1]), int(size) // 2
    pygame.draw.circle(surf, (214, 160, 90), (x, y), r)
    pygame.draw.circle(surf, (160, 105, 50), (x, y), r, max(2, r // 10))
    for dx, dy in ((-0.4, -0.3), (0.3, -0.42), (0.08, 0.08), (-0.32, 0.36), (0.45, 0.25), (-0.05, -0.6)):
        pygame.draw.circle(surf, (80, 45, 25), (int(x + dx * r), int(y + dy * r)), max(2, r // 8))


def candy_cane(surf, center, size):
    x, y = center
    h = size
    w = max(3, int(size / 8))
    hr = size * 0.22
    pts = []
    sx = x + hr
    top = y - h / 2 + hr
    for i in range(int(h - hr) + 1):
        pts.append((sx, y + h / 2 - i))
    for i in range(41):
        a = math.pi * 1.15 * i / 40
        pts.append((x + hr * math.cos(a), top - hr * math.sin(a)))
    dist = 0.0
    prev = pts[0]
    for p in pts:
        dist += math.hypot(p[0] - prev[0], p[1] - prev[1])
        prev = p
        col = C.RED if int(dist / (w * 1.6)) % 2 else C.WHITE
        pygame.draw.circle(surf, col, (int(p[0]), int(p[1])), w)


def bell(surf, center, size):
    x, y, s = center[0], center[1], size
    gold, dark = C.GOLD, (170, 120, 30)
    body = [(x - s * 0.17, y - s * 0.28), (x + s * 0.17, y - s * 0.28), (x + s * 0.27, y + s * 0.12),
            (x + s * 0.42, y + s * 0.3), (x - s * 0.42, y + s * 0.3), (x - s * 0.27, y + s * 0.12)]
    pygame.draw.circle(surf, C.RED, (int(x), int(y + s * 0.36)), int(s * 0.08))
    pygame.draw.circle(surf, gold, (int(x), int(y - s * 0.24)), int(s * 0.19))
    pygame.draw.polygon(surf, gold, body)
    pygame.draw.polygon(surf, dark, body, 2)
    pygame.draw.line(surf, dark, (x - s * 0.4, y + s * 0.3), (x + s * 0.4, y + s * 0.3), 3)
    # bow on top
    pygame.draw.polygon(surf, C.RED, [(x, y - s * 0.43), (x - s * 0.2, y - s * 0.52), (x - s * 0.2, y - s * 0.34)])
    pygame.draw.polygon(surf, C.RED, [(x, y - s * 0.43), (x + s * 0.2, y - s * 0.52), (x + s * 0.2, y - s * 0.34)])
    pygame.draw.circle(surf, C.DARK_RED, (int(x), int(y - s * 0.43)), max(3, int(s * 0.05)))


def envelope(surf, rect, opened=False):
    rect = pygame.Rect(rect)
    paper = (245, 232, 200)
    pygame.draw.rect(surf, paper, rect, border_radius=4)
    pygame.draw.rect(surf, (150, 120, 80), rect, 2, border_radius=4)
    tip = (rect.centerx, rect.top + int(rect.height * 0.55))
    if opened:
        pygame.draw.polygon(surf, (225, 210, 175), [rect.topleft, rect.topright, (rect.centerx, rect.top - rect.height // 2)])
        pygame.draw.polygon(surf, (150, 120, 80), [rect.topleft, rect.topright, (rect.centerx, rect.top - rect.height // 2)], 2)
    else:
        pygame.draw.lines(surf, (150, 120, 80), False, [rect.topleft, tip, rect.topright], 2)
        pygame.draw.circle(surf, C.RED, tip, max(4, rect.height // 6))
        pygame.draw.circle(surf, C.DARK_RED, tip, max(4, rect.height // 6), 2)


def order_note(surf, rect):
    """The decoded order of the ornaments, written on a little note."""
    rect = pygame.Rect(rect)
    pygame.draw.rect(surf, (245, 232, 200), rect, border_radius=6)
    pygame.draw.rect(surf, (150, 120, 80), rect, 2, border_radius=6)
    n = len(C.CODE_ORDER)
    r = max(6, min(rect.height // 3, rect.width // (n * 3)))
    for i, key in enumerate(C.CODE_ORDER):
        cx = rect.left + rect.width * (i + 0.5) / n
        ornament(surf, (cx, rect.centery + r // 4), r, C.ORNAMENTS[key]["color"])


def item(surf, item_id, center, size):
    """Draw an inventory item centred at `center`."""
    if item_id in C.ORNAMENTS:
        o = C.ORNAMENTS[item_id]
        ornament(surf, center, size // 2, o["color"], o["digit"])
    elif item_id == "letter":
        r = pygame.Rect(0, 0, int(size * 1.3), int(size * 0.85))
        r.center = center
        envelope(surf, r)
    elif item_id == "order":
        r = pygame.Rect(0, 0, int(size * 2.2), int(size * 0.8))
        r.center = center
        order_note(surf, r)


def check_badge(surf, center, r=16):
    x, y = center
    pygame.draw.circle(surf, (30, 160, 70), center, r)
    pygame.draw.circle(surf, C.WHITE, center, r, 2)
    pygame.draw.lines(surf, C.WHITE, False, [(x - r * 0.45, y), (x - r * 0.1, y + r * 0.4), (x + r * 0.5, y - r * 0.4)], 4)


# =================================================================== widgets
class Button:
    def __init__(self, rect, label, size=34, color=C.RED, text_color=C.WHITE, enabled=True):
        self.rect = pygame.Rect(rect)
        self.label = label
        self.size = size
        self.color = color
        self.text_color = text_color
        self.enabled = enabled
        self.visible = True

    def hovered(self):
        return self.visible and self.enabled and self.rect.collidepoint(pygame.mouse.get_pos())

    def clicked(self, e):
        return (self.visible and self.enabled and e.type == pygame.MOUSEBUTTONDOWN
                and e.button == 1 and self.rect.collidepoint(e.pos))

    def draw(self, surf):
        if not self.visible:
            return
        base = self.color if self.enabled else (75, 75, 88)
        if self.hovered():
            base = lighten(base, 35)
        pygame.draw.rect(surf, (0, 0, 0), self.rect.move(0, 5), border_radius=16)
        pygame.draw.rect(surf, base, self.rect, border_radius=16)
        pygame.draw.rect(surf, C.GOLD if self.enabled else (110, 110, 120), self.rect, 3, border_radius=16)
        text(surf, self.label, self.rect.center, self.size,
             self.text_color if self.enabled else (170, 170, 180), "center", bold=True)


class TextInput:
    """A typing box. Returns 'submit' from handle_event when Enter is pressed."""

    def __init__(self, rect, max_len=28, placeholder="Type here...", size=40):
        self.rect = pygame.Rect(rect)
        self.max_len = max_len
        self.placeholder = placeholder
        self.size = size
        self.value = ""
        self.enabled = True
        self.t = 0.0

    def handle_event(self, e):
        if not self.enabled:
            return None
        if e.type == pygame.TEXTINPUT:
            for ch in e.text:
                if len(self.value) < self.max_len and ch.isprintable():
                    self.value += ch
            return "changed"
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_BACKSPACE:
                self.value = self.value[:-1]
                return "changed"
            if e.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                return "submit"
        return None

    def update(self, dt):
        self.t += dt

    def draw(self, surf, dx=0):
        r = self.rect.move(dx, 0)
        pygame.draw.rect(surf, (0, 0, 0), r.move(0, 5), border_radius=14)
        pygame.draw.rect(surf, (250, 248, 240) if self.enabled else (200, 200, 205), r, border_radius=14)
        pygame.draw.rect(surf, C.GOLD, r, 3, border_radius=14)
        f = font(self.size, bold=True)
        if self.value:
            img = f.render(self.value, True, (30, 30, 50))
        else:
            img = f.render(self.placeholder, True, (160, 160, 170))
        ir = img.get_rect(midleft=(r.left + 18, r.centery))
        clip = surf.get_clip()
        surf.set_clip(r.inflate(-10, -6))
        if ir.right > r.right - 18:
            ir.right = r.right - 18
        surf.blit(img, ir)
        surf.set_clip(clip)
        if self.enabled and int(self.t * 2) % 2 == 0:
            cx = (ir.right + 3) if self.value else (r.left + 16)
            pygame.draw.line(surf, (30, 30, 50), (cx, r.centery - self.size // 2), (cx, r.centery + self.size // 2), 3)

    def clear(self):
        self.value = ""


ARTICLES = ("a", "an", "the", "el", "la", "los", "las", "un", "una", "unos", "unas")


def answer_words(answer):
    """Lower-case words without accents or punctuation."""
    plain = unicodedata.normalize("NFKD", answer.lower())
    plain = "".join(ch for ch in plain if not unicodedata.combining(ch))
    return "".join(ch if ch.isalnum() else " " for ch in plain).split()


def normalize(answer):
    """Letters and digits only, no accents, leading articles removed."""
    words = answer_words(answer)
    while words and words[0] in ARTICLES:
        words.pop(0)
    return "".join(words)
