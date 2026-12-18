"""Main loop, scene stack, countdown timer and game-master shortcuts."""
import pygame

from . import config as C
from . import i18n, ui
from .i18n import tr
from .effects import Snow
from .sound import SoundBank
from .state import GameState


class Game:
    def __init__(self, fullscreen=False, mute=False, lang=None):
        i18n.load_pref()
        if lang:
            i18n.set_lang(lang)
        pygame.mixer.pre_init(44100, -16, 2, 512)
        pygame.init()
        flags = pygame.SCALED | pygame.RESIZABLE
        if fullscreen:
            flags |= pygame.FULLSCREEN
        self.screen = pygame.display.set_mode((C.WIDTH, C.HEIGHT), flags)
        pygame.display.set_caption(C.TITLE)
        pygame.key.start_text_input()
        self.clock = pygame.time.Clock()
        self.sounds = SoundBank(muted=mute)
        self.snow = Snow()
        self.state = GameState()
        self.scenes = []
        self.running = True
        self.in_game = False
        self._autosave = 0.0
        self.go_to_title()

    # ------------------------------------------------------------ scene stack
    @property
    def scene(self):
        return self.scenes[-1]

    def push(self, scene):
        self.scenes.append(scene)
        scene.on_enter()

    def pop(self):
        if len(self.scenes) > 1:
            self.scenes.pop()
            self.scene.on_enter()

    def replace_all(self, scene):
        self.scenes = [scene]
        scene.on_enter()

    # ------------------------------------------------------------ flow
    def go_to_title(self):
        from .scenes.title import TitleScene
        if self.in_game and not self.state.finished:
            self.state.save()
        self.in_game = False
        self.replace_all(TitleScene(self))

    def new_game(self):
        from .scenes.intro import IntroScene
        GameState.delete_save()
        self.state = GameState()
        self.in_game = True
        self.replace_all(IntroScene(self))

    def room_scene(self):
        from .scenes.rooms import ROOMS
        return ROOMS[min(self.state.room, len(ROOMS) - 1)](self)

    def continue_game(self):
        self.state = GameState.load()
        self.in_game = True
        self.replace_all(self.room_scene())

    def start_room(self):
        self.state.save()
        self.replace_all(self.room_scene())

    def next_room(self):
        """Called when a room's exit lock opens."""
        from .scenes.overlays import RoomTransition
        if self.state.room + 1 >= len(C.ROOM_PUZZLES):
            self.win()
            return
        self.state.room += 1
        self.state.save()
        self.replace_all(RoomTransition(self))

    def win(self):
        from .scenes.victory import VictoryScene
        self.state.finished = True
        self.in_game = False
        GameState.delete_save()
        self.replace_all(VictoryScene(self))

    def quit(self):
        if self.in_game and not self.state.finished:
            self.state.save()
        self.running = False

    # ------------------------------------------------------------ main loop
    def run(self):
        while self.running:
            dt = min(self.clock.tick(C.FPS) / 1000.0, 0.1)
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    self.quit()
                    break
                if self._global_key(e):
                    continue
                self.scene.handle_event(e)
            if not self.running:
                break
            self.update(dt)
            self.draw()
        pygame.quit()

    def _global_key(self, e):
        if e.type != pygame.KEYDOWN:
            return False
        mods = pygame.key.get_mods()
        ctrl = mods & pygame.KMOD_CTRL
        if e.key == pygame.K_F11:
            pygame.display.toggle_fullscreen()
            return True
        if e.key == pygame.K_F2 or e.key == pygame.K_PAUSE:
            if self.scene.timer_running:
                from .scenes.overlays import PauseScene
                self.push(PauseScene(self))
            return True
        if e.key == pygame.K_F3:
            self.sounds.toggle_mute()
            return True
        # ---- game-master shortcuts
        if ctrl and e.key == pygame.K_UP and self.in_game:
            self.state.time_left += 60
            return True
        if ctrl and e.key == pygame.K_DOWN and self.in_game:
            self.state.time_left -= 60
            return True
        if ctrl and (mods & pygame.KMOD_SHIFT) and e.key == pygame.K_s:
            solve = getattr(self.scene, "gm_solve", None)
            if solve:
                solve()
            return True
        return False

    def update(self, dt):
        top = self.scene
        if top.timer_running and self.in_game and not self.state.finished:
            self.state.time_left -= dt
            self.state.elapsed += dt
            self._autosave += dt
            if self._autosave >= 10:
                self._autosave = 0.0
                self.state.save()
            if self.state.time_left <= 0 and not self.state.time_up_shown:
                from .scenes.overlays import TimeUpScene
                self.state.time_up_shown = True
                self.push(TimeUpScene(self))
        self.snow.update(dt)
        self.scene.update(dt)

    def draw(self):
        base = len(self.scenes) - 1
        while base > 0 and self.scenes[base].is_overlay:
            base -= 1
        self.scenes[base].draw(self.screen)
        if self.scenes[base].show_hud and self.in_game:
            self.draw_hud(self.screen)
        for s in self.scenes[base + 1:]:
            s.draw(self.screen)
        pygame.display.flip()

    def draw_hud(self, surf):
        bar = pygame.Surface((C.WIDTH, C.HUD_H), pygame.SRCALPHA)
        bar.fill((5, 10, 25, 215))
        surf.blit(bar, (0, 0))
        pygame.draw.line(surf, C.GOLD, (0, C.HUD_H), (C.WIDTH, C.HUD_H), 2)
        ui.text(surf, tr("hud.place"), (24, C.HUD_H // 2), 26, C.CREAM, "midleft", serif=True)
        t = self.state.time_left
        ticks = pygame.time.get_ticks()
        if t >= 0:
            if t > 300:
                col = C.WHITE
            else:
                col = C.RED if (ticks // 500) % 2 else C.GOLD
            label = tr("hud.time", t=ui.format_time(t))
        else:
            col = (255, 90, 90)
            label = tr("hud.overtime", t=ui.format_time(t))
        ui.text(surf, label, (C.WIDTH // 2, C.HUD_H // 2), 40, col, "center", bold=True)
        right = tr("hud.progress", room=self.state.room + 1, rooms=len(C.ROOM_PUZZLES), n=self.state.puzzles_solved,
                   total=len(self.state.room_puzzles), h=self.state.hints_used)
        if self.sounds.muted:
            right = tr("hud.muted") + "    " + right
        ui.text(surf, right, (C.WIDTH - 24, C.HUD_H // 2), 26, C.CREAM, "midright")
