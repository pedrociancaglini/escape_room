"""Escape from Santa's Workshop - start the game.

    python main.py                 # windowed (resizable)
    python main.py --fullscreen    # best for the projector
    python main.py --minutes 45    # shorter game
    python main.py --lang es       # en español
"""
import argparse

from escape_room import config as C


def main():
    parser = argparse.ArgumentParser(description=C.TITLE)
    parser.add_argument("--fullscreen", action="store_true", help="start in fullscreen (F11 toggles)")
    parser.add_argument("--minutes", type=int, default=C.GAME_MINUTES, help="length of the countdown")
    parser.add_argument("--hint-penalty", type=int, default=C.HINT_PENALTY_SECONDS,
                        help="seconds removed from the clock per hint")
    parser.add_argument("--mute", action="store_true", help="start with sound off (F3 toggles)")
    parser.add_argument("--lang", choices=["en", "es"], help="language: en (English) or es (Español)")
    args = parser.parse_args()
    C.GAME_MINUTES = args.minutes
    C.HINT_PENALTY_SECONDS = args.hint_penalty

    from escape_room.game import Game
    Game(fullscreen=args.fullscreen, mute=args.mute, lang=args.lang).run()


if __name__ == "__main__":
    main()
