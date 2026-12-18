# 🎄 Escape from Santa's Workshop

A Christmas escape room you play together on one computer. It's made for a projector or TV on Christmas Eve.

> *It's Christmas Eve, 10:30 PM. The elves went home and accidentally locked you inside Santa's Workshop.
> The sleigh leaves at **midnight**, and to reach it you must get through **three rooms**.
> Solve the puzzles, collect the clues and open each door before the clock strikes twelve!*

All graphics and sounds are generated in code, so there are no asset files to download.

## Quick start

Requires **Python 3.9+**.

```bash
pip install -r requirements.txt
python main.py --fullscreen
```

On Windows you can also double-click **`play.bat`**.

### Options

| Option | What it does |
|---|---|
| `--fullscreen` | Start in fullscreen (best for the projector). **F11** toggles at any time. |
| `--minutes 45` | Change the length of the countdown (default 90). |
| `--hint-penalty 30` | Seconds removed from the clock per hint (default 60). Use `0` for free hints. |
| `--mute` | Start with the sound off. **F3** toggles. |
| `--lang es` | Play in Spanish (`en` for English). |

### 🇪🇸 Español

The game can be played in **English or Spanish**. Pick the language with the **English / Español** buttons on the title screen, or use `--lang es`. The game remembers your choice.
The riddles and the cipher clue are adapted for Spanish rather than translated word for word: the letter's P.S. refers to the **Reyes Magos** instead of "French hens".
All the texts are in `escape_room/i18n.py`. Answers are accepted with or without accents.

Para jugar en español: `python main.py --fullscreen --lang es`, o elige **Español** en la pantalla de inicio.

## How to play

* Click objects in the workshop (the tree, the wreath, the fireplace, the cookies, the presents...) to open their puzzles.
* Every puzzle you solve gives you a **clue**. Collected clues appear in **your pocket** at the bottom of the screen.
* Each room ends with a lock (a door or the sleigh). Open it to move on to the next room.
* Stuck? Each puzzle has 3 hints, revealed one at a time. **Each hint costs 1 minute.** Click the hint box to look at earlier hints again.
* If the clock reaches midnight, Santa gives you extra time and the timer counts your overtime, so you can always finish.

| Room | Puzzles | Exit |
|---|---|---|
| 1. Santa's Workshop | colour-memory tree, "lights out" wreath, picture maths, riddles, sliding presents, secret letter with a decoder wheel | 4-digit keypad door |
| 2. The Toy Factory | candy-machine pipes, music box (read sheet music and play the piano), logic order board, 5 hidden candy canes | symbol-dial lock |
| 3. The Reindeer Stable | reindeer order from clues, water jugs (measure 4 litres), memory cards | sleigh launch panel |

Plan on **60–90 minutes** for a family group. Progress is shown in the top bar (room and puzzles).

## Keys

| Key | Action |
|---|---|
| Mouse | Everything |
| **Esc** | Back to the room / menu (save & quit) |
| **F2** | Pause (stops the clock) |
| **F3** | Mute / unmute |
| **F11** | Fullscreen on/off |

### Game-master shortcuts (keep these secret!)

| Key | Action |
|---|---|
| **Ctrl + ↑ / Ctrl + ↓** | Add / remove one minute |
| **Ctrl + Shift + S** | Instantly solve the puzzle that is open (emergency skip) |

The answers are in [SOLUTIONS.md](SOLUTIONS.md). ⚠️ **Spoilers!** Don't let the players read it.

## Saving

Progress is saved automatically to `savegame.json` after every puzzle and every 10 seconds.
If the computer crashes or someone closes the window, choose **Continue saved game** on the title screen.

## Projector tips

* The game draws at 1600×900 and scales to any screen, so 16:9 projectors look best.
* Run it fullscreen and put the laptop where one person can drive the mouse while everyone shouts suggestions.
* Turn the volume up: the memory game uses sounds as well as colours.

## Customising

* `escape_room/config.py`: timer length, hint penalty, ornament digits, the door code order and colours.
* Each puzzle lives in its own file in `escape_room/puzzles/`. To add a puzzle, subclass `PuzzleScene` (see `base.py`) and add a hotspot for it in `escape_room/scenes/room.py`.

## Project layout

```
main.py                  entry point / command-line options
escape_room/
  game.py                main loop, scene stack, timer, HUD
  state.py               progress + save/load
  ui.py                  fonts, drawing helpers, buttons, text input
  sound.py               tiny synthesiser (all sounds made in code)
  scenes/                title, intro, room (hub), overlays, victory
  puzzles/               one file per puzzle + the final door
```

Merry Christmas! 🎅
