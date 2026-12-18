"""Game-wide settings. Tweak these to customise the escape room."""
from pathlib import Path

TITLE = "Escape from Santa's Workshop"

# Logical resolution. The window is scaled to fit any screen / projector.
WIDTH, HEIGHT = 1600, 900
FPS = 60
HUD_H = 60

# How long the players have (the story starts at 10:30 PM, sleigh leaves at midnight).
GAME_MINUTES = 90
# Time penalty for every hint revealed.
HINT_PENALTY_SECONDS = 60

SAVE_FILE = Path(__file__).resolve().parent.parent / "savegame.json"
SETTINGS_FILE = Path(__file__).resolve().parent.parent / "settings.json"

# ---------------------------------------------------------------- colours
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
CREAM = (255, 246, 225)
RED = (205, 35, 50)
DARK_RED = (120, 15, 25)
GREEN = (35, 150, 75)
DARK_GREEN = (15, 80, 40)
GOLD = (245, 195, 65)
BLUE = (65, 135, 235)
NIGHT = (8, 14, 36)
NIGHT2 = (28, 40, 82)
GREY = (120, 120, 135)
SNOW = (235, 245, 255)
PANEL = (15, 25, 50)

# ---------------------------------------------------------------- the clues
# Each puzzle rewards one ornament with a digit painted on it.
# NOTE: the cookie puzzle's answer is 9, so keep gold = 9.
ORNAMENTS = {
    "red": {"name": "Red", "color": RED, "digit": 2},      # Twinkling Tree
    "green": {"name": "Green", "color": GREEN, "digit": 4},  # Wreath of Lights
    "gold": {"name": "Gold", "color": GOLD, "digit": 9},    # Plate of Cookies
    "blue": {"name": "Blue", "color": BLUE, "digit": 6},    # Stockings
}
ORNAMENT_ORDER = ["red", "green", "gold", "blue"]  # order shown in the pocket

# Santa's (encrypted) letter tells the players this order.
CODE_ORDER = ["green", "gold", "red", "blue"]
DOOR_CODE = "".join(str(ORNAMENTS[c]["digit"]) for c in CODE_ORDER)  # 4926
CIPHER_SHIFT = 3  # "three French hens"

# ---------------------------------------------------------------- rooms
# Puzzles of each room that count towards progress (each room also has an exit lock).
ROOM_PUZZLES = [
    ["tree", "wreath", "cookies", "fireplace", "presents", "letter"],  # 1. Santa's Workshop
    ["pipes", "piano", "orders", "candies"],                           # 2. Toy Factory
    ["reindeer", "jugs", "memory"],                                    # 3. Reindeer Stable
]
ROOM_EXITS = ["door", "exit2", "sleigh"]

# Room 2: tokens (colour, symbol) and the symbol lock on the exit door.
TOKENS = {
    "tok_red": (RED, "star"),         # Candy Machine (pipes)
    "tok_green": (GREEN, "bell"),     # Music Box (piano)
    "tok_blue": (BLUE, "tree"),       # Order Board (logic)
    "tok_gold": (GOLD, "snowflake"),  # 5 hidden candy canes
}
LOCK_SYMBOLS = ["star", "bell", "tree", "snowflake", "gift", "cane"]

# Room 3: items (colour, digit) and the sleigh's three levers.
STABLE_ITEMS = {
    "horseshoe": (RED, 2),   # reindeer order (Comet is 2nd)
    "bucket": (GREEN, 4),    # 4 litres of water
    "key": (BLUE, 7),        # memory game
}
SLEIGH_LEVERS = ["horseshoe", "bucket", "key"]
