"""Tiny synthesiser: every sound is generated in code, no audio files needed."""
import array
import math
import threading

import pygame

NOTES = {
    "C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23, "G4": 392.00,
    "A4": 440.00, "B4": 493.88, "C5": 523.25, "D5": 587.33, "E5": 659.25,
    "F5": 698.46, "G5": 783.99, "A5": 880.00, "B5": 987.77, "C6": 1046.50,
}
TWO_PI = 2 * math.pi

# Jingle Bells chorus (public domain, 1857): (note, beats)
_JB_LINE = [("E5", 1), ("E5", 1), ("E5", 2), ("E5", 1), ("E5", 1), ("E5", 2),
            ("E5", 1), ("G5", 1), ("C5", 1.5), ("D5", 0.5), ("E5", 4),
            ("F5", 1), ("F5", 1), ("F5", 1.5), ("F5", 0.5),
            ("F5", 1), ("E5", 1), ("E5", 1), ("E5", 0.5), ("E5", 0.5)]
JINGLE = (_JB_LINE + [("E5", 1), ("D5", 1), ("D5", 1), ("E5", 1), ("D5", 2), ("G5", 2)]
          + _JB_LINE + [("G5", 1), ("G5", 1), ("F5", 1), ("D5", 1), ("C5", 4)])


def _wave(kind, phase):
    if kind == "bell":
        return (math.sin(phase) + 0.45 * math.sin(2 * phase) + 0.2 * math.sin(3 * phase)) / 1.65
    if kind == "square":
        return 1.0 if math.sin(phase) >= 0 else -1.0
    return math.sin(phase)


class SoundBank:
    def __init__(self, muted=False):
        self.enabled = False
        self.muted = muted
        self.sounds = {}
        try:
            init = pygame.mixer.get_init()
            if not init:
                pygame.mixer.init(44100, -16, 2, 512)
                init = pygame.mixer.get_init()
        except pygame.error:
            return
        if not init or init[1] != -16:
            return
        self.rate, _, self.channels = init
        self.enabled = True
        self._build_short()
        threading.Thread(target=self._build_long, daemon=True).start()

    # ------------------------------------------------------------ synthesis
    def _render(self, notes, volume=0.3, kind="bell", decay=3.0):
        out = array.array("h")
        ch = self.channels
        for freq, dur in notes:
            n = int(self.rate * dur)
            if not freq:
                out.extend([0] * (n * ch))
                continue
            step = TWO_PI * freq / self.rate
            attack = max(1, int(self.rate * 0.008))
            for i in range(n):
                env = min(1.0, i / attack) * math.exp(-decay * i / n)
                tail = n - i
                if tail < attack:
                    env *= tail / attack
                v = int(_wave(kind, step * i) * env * volume * 32767)
                out.extend((v,) * ch)
        return pygame.mixer.Sound(buffer=out.tobytes())

    def _build_short(self):
        N = NOTES
        r = self._render
        self.sounds["click"] = r([(N["C6"], 0.05)], 0.15, "sine", 6)
        self.sounds["success"] = r([(N["C5"], 0.09), (N["E5"], 0.09), (N["G5"], 0.09), (N["C6"], 0.45)], 0.3)
        self.sounds["correct"] = r([(N["G5"], 0.08), (N["C6"], 0.3)], 0.28)
        self.sounds["fail"] = r([(150, 0.16), (105, 0.32)], 0.12, "square", 1.5)
        self.sounds["hint"] = r([(N["E5"], 0.12), (N["B5"], 0.35)], 0.22)
        for i, note in enumerate(["G4", "C5", "E5", "G5"]):
            self.sounds[f"simon{i}"] = r([(N[note], 0.45)], 0.32, "bell", 2.0)

    def _build_long(self):
        N = NOTES
        try:
            self.sounds["unlock"] = self._render(
                [(N["G4"], 0.12), (N["C5"], 0.12), (N["E5"], 0.12), (N["G5"], 0.12), (N["C6"], 0.7)], 0.3)
            self.sounds["dong"] = self._render([(196.0, 1.2), (196.0, 1.2), (196.0, 1.6)], 0.4, "bell", 2.5)
            for n in ("C4", "D4", "E4", "F4", "G4", "A4", "B4", "C5"):
                self.sounds[f"piano_{n}"] = self._render([(N[n], 0.7)], 0.32, "bell", 3.5)
            beat = 0.21
            self.sounds["jingle"] = self._render([(N[n], b * beat) for n, b in JINGLE], 0.28, "bell", 2.2)
        except pygame.error:
            pass

    # ------------------------------------------------------------ playback
    def ready(self, name):
        return name in self.sounds

    def play(self, name):
        if self.enabled and not self.muted:
            snd = self.sounds.get(name)
            if snd is not None:
                snd.play()

    def toggle_mute(self):
        self.muted = not self.muted
        if self.muted and self.enabled:
            pygame.mixer.stop()
