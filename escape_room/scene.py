"""Base class for every screen in the game."""


class Scene:
    timer_running = False   # does the countdown tick while this scene is on top?
    show_hud = True         # draw the timer bar on top?
    is_overlay = False      # draw the scene below first?

    def __init__(self, game):
        self.game = game

    def on_enter(self):
        pass

    def handle_event(self, e):
        pass

    def update(self, dt):
        pass

    def draw(self, surf):
        pass
