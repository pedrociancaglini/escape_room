"""Falling snow."""
import math
import random

import pygame

from . import config as C


class Snow:
    def __init__(self, count=160):
        rnd = random.Random()
        self.flakes = [[rnd.uniform(0, C.WIDTH), rnd.uniform(0, C.HEIGHT), rnd.uniform(25, 80),
                        rnd.uniform(1.5, 4.2), rnd.uniform(0, 6.28)] for _ in range(count)]

    def update(self, dt):
        for f in self.flakes:
            f[1] += f[2] * dt
            f[4] += dt
            f[0] += math.sin(f[4]) * 18 * dt
            if f[1] > C.HEIGHT + 5:
                f[1] = -5
                f[0] = random.uniform(0, C.WIDTH)

    def draw(self, surf):
        for x, y, _, size, _ in self.flakes:
            pygame.draw.circle(surf, C.SNOW, (int(x), int(y)), int(size))
