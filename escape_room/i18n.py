"""Translations (English / Español).

Use tr("some.key", name=value) to get a string in the current language.
Wordplay puzzles (riddles, the cipher clue) are adapted per language, not
translated literally.
"""
import json

from . import config as C

LANGS = {"en": "English", "es": "Español"}
_current = "en"

# Words players may type for each ornament colour (any language is accepted).
COLOR_WORDS = {
    "red": ["red", "rojo", "roja", "rojos"],
    "green": ["green", "verde", "verdes"],
    "gold": ["gold", "golden", "yellow", "dorado", "dorada", "oro", "amarillo"],
    "blue": ["blue", "azul", "azules"],
}

STRINGS = {
    # ================================================================ ENGLISH
    "en": {
        "colors": {"red": "RED", "green": "GREEN", "gold": "GOLD", "blue": "BLUE"},
        # HUD
        "hud.place": "Santa's Workshop  ·  Christmas Eve",
        "hud.time": "Sleigh leaves in {t}",
        "hud.overtime": "OVERTIME  +{t}",
        "hud.progress": "Puzzles {n}/{total}    Hints {h}",
        "hud.muted": "MUTED",
        # title
        "title.top": "Escape from",
        "title.main": "Santa's Workshop",
        "title.sub": "A Christmas Eve escape room",
        "title.continue": "Continue saved game",
        "title.new": "New Game",
        "title.quit": "Quit",
        "title.keys": "F11 fullscreen  ·  F2 pause  ·  F3 mute",
        # intro
        "intro.heading": "Christmas Eve, 11:00 PM",
        "intro.story": (
            "The elves finished wrapping the very last present and went home to sleep... "
            "but they accidentally LOCKED YOU INSIDE Santa's Workshop!\n\n"
            "Santa's sleigh leaves at MIDNIGHT, and it is parked right behind the workshop door. "
            "If the door isn't open in time, the presents can't be loaded and Christmas will be ruined!\n\n"
            "Search the workshop, solve the puzzles, collect the clues and unlock the door "
            "before the clock strikes twelve. Rumour has it you'll need to get through THREE rooms to reach the sleigh. "
            "Work together: every brain counts!"),
        "intro.start": "Start the clock!",
        "intro.skip": "(click to skip)",
        # overlays
        "pause.title": "Paused",
        "pause.sub": "The clock is stopped.",
        "pause.resume": "Resume",
        "pause.to_title": "Save & exit to title",
        "pause.quit": "Save & quit game",
        "timeup.title": "DONG!  DONG!  DONG!",
        "timeup.text": ("The clock has struck midnight!\n\nSanta peeks through the keyhole: \"Ho ho ho... "
                        "I'll wait a little longer for you. But please hurry!\"\n\n"
                        "The timer now counts your overtime."),
        "timeup.btn": "Keep going!",
        # puzzle frame
        "puzzle.back": "< Back",
        "puzzle.hint": "Hint ({p})",
        "puzzle.already": "Already solved - no hint needed!",
        "puzzle.nomore": "No more hints for this one!",
        "puzzle.fail": "Not quite... try again!",
        "puzzle.stuck": "Stuck? {n} hints available.",
        "puzzle.hint_line": "Hint {i}/{n}: {text}",
        "puzzle.other_hints": "(click to see other hints)",
        "puzzle.solved": "Solved!",
        "puzzle.back_room": "Click to go back to the room",
        "puzzle.check": "Check",
        "puzzle.your_answer": "Your answer...",
        # tree
        "tree.title": "The Twinkling Tree",
        "tree.instructions": ("The ornaments twinkle in a secret pattern. Watch closely, then click them in the "
                              "same order. Get through all 4 rounds to make the star shine!"),
        "tree.hints": [
            "Give each person one colour to watch, and say the colours out loud as they flash.",
            "You can also press the keys 1 to 4 (the numbers under the ornaments).",
            "A mistake costs nothing: the same pattern is simply shown again. Take your time!",
        ],
        "tree.reward": "The star blazes to life and a RED ornament drops from the branches. There's a number painted on it!",
        "tree.start": "Start",
        "tree.again": "Show again",
        "tree.round": "Round {r} of {n}",
        "tree.well_done": "Well done! Round {r} coming up...",
        "tree.oops": "Oops! Wrong ornament. Watch the pattern again...",
        "tree.status.idle": "Gather round the screen and press Start when everyone is watching!",
        "tree.status.wait": "Get ready...",
        "tree.status.show": "Watch carefully...",
        "tree.status.input": "Your turn!\n{p} of {n} clicked",
        "tree.status.done": "The star is shining!",
        # wreath
        "wreath.title": "The Wreath of Lights",
        "wreath.instructions": ("Clicking a bulb flips it AND its two neighbours (on turns off, off turns on). "
                                "Light up all 8 bulbs to wake the wreath!"),
        "wreath.hints": [
            "Clicking the same bulb twice undoes it, and the order of clicks doesn't matter.",
            "Only 3 clicks are needed. Press Reset and think before you click!",
            "Reset, then click the bulbs at 12 o'clock, at about half past 4, and at about half past 7.",
        ],
        "wreath.reward": "The wreath glows brightly and a GREEN ornament rolls out from behind the bow!",
        "wreath.reset": "Reset",
        "wreath.lit": "Lit: {n} / {t}",
        "wreath.clicks": "Clicks: {n}",
        # cookies
        "cookies.title": "The Plate of Cookies",
        "cookies.instructions": ("A note under the cookies says: \"Only clever elves may have the treat!\" "
                                 "Work out what each picture is worth and solve the last line."),
        "cookies.hints": [
            "Start with the first line: three candy canes make 12, so one candy cane is worth...?",
            "Candy cane = 4, bell = 2, cookie = 1. Now look carefully at the last line's signs!",
            "Multiplication comes before addition: 1 + (4 × 2) = 9.",
        ],
        "cookies.reward": "Under the very last cookie there's a GOLD ornament with a number on it!",
        "cookies.answer": "Answer:",
        "cookies.close": "So close! But maths has rules about which sign goes first...",
        "cookies.wrong": "{g}? Not quite... try again!",
        # fireplace
        "fireplace.title": "Stockings by the Fireplace",
        "fireplace.instructions": "Each stocking has a riddle pinned to it. Answer all three riddles to fill the stockings!",
        "fireplace.reward": "Something heavy drops into the last stocking: a BLUE ornament with a number on it!",
        "fireplace.riddles": [
            ("I'm tall when I'm young and short when I'm old. On Christmas Eve I glow with a tiny flame. What am I?",
             ["candle", "candles"],
             ["Something on the dinner table that slowly melts while it burns...",
              "It starts with C and has 6 letters."]),
            ("What do you call a snowman in July?",
             ["puddle", "puddleofwater", "water", "slush"],
             ["What happens to snow when it gets hot?",
              "It's what you jump into with rubber boots: P _ _ _ _ _"]),
            ("What do elves learn at school?",
             ["elfabet", "elphabet", "alphabet", "elfalphabet", "alfabet"],
             ["It's a pun! What is the very first thing every child learns at school?",
              "The ELF-A-BET (like the alphabet, but for elves)!"]),
        ],
        "riddle.correct": "Correct! On to the next stocking...",
        "riddle.wrong": "\"{a}\" doesn't fit... try again!",
        "riddle.n": "Riddle {i} of {n}",
        "riddle.full": "All the stockings are full!",
        # presents
        "presents.title": "The Pile of Presents",
        "presents.instructions": ("The presents are in a jumble! Slide them into order from 1 to 8, with the gap in the "
                                  "bottom-right corner. Click a present next to the gap, or use the arrow keys."),
        "presents.hints": [
            "Solve the top row (1, 2, 3) first. After that, never touch it again!",
            "Next, put 4 and 7 into the left column together, as a pair.",
            "Finally, rotate the last three presents (5, 6, 8) around the gap until they click into place.",
        ],
        "presents.reward": "Inside the last present you find a sealed LETTER from Santa! It's waiting for you on the table.",
        "slider.shuffle": "Shuffle again",
        "slider.goal": "Goal",
        "slider.moves": "Moves: {n}",
        # letter
        "letter.title": "Santa's Secret Letter",
        "letter.instructions": "Santa wrote the important part in code. Turn the decoder wheel to crack it!",
        "letter.hints": [
            "The P.S. is about the song \"The Twelve Days of Christmas\". How many French hens?",
            "Turn the wheel 3 times. Then find each letter of the code on the OUTER ring and read the INNER letter below it.",
            "It says: {plain}",
        ],
        "letter.reward": "You cracked Santa's code! The order of the ornaments is now written on a note in your pocket.",
        "letter.plain": ["OPEN THE DOOR WITH", "THE ORNAMENTS IN", "THIS ORDER:"],
        "letter.dear": "Dear Workshop Helpers,",
        "letter.intro": "I wrote the secret in code, so nosy snowmen can't read it:",
        "letter.sign": "Ho ho ho!  - Santa",
        "letter.ps": "P.S. Turn my wheel by the number of FRENCH HENS my true love gave to me.",
        "letter.code": "CODE",
        "letter.outer": "outer ring",
        "letter.real": "REAL",
        "letter.inner": "inner ring",
        "letter.turned": "Turned: {n}",
        "letter.ask": "What does the letter say? Type the colours in order:",
        "letter.placeholder": "e.g. red, blue, ...",
        "letter.order_wrong": "Right colours... but are they in the right order?",
        "letter.wrong": "That's not what the letter says... keep decoding!",
        # door
        "door.title": "The Workshop Door",
        "door.instructions": "A heavy wooden door with a 4-digit keypad. Santa's sleigh is waiting on the other side!",
        "door.hints": [
            "Every ornament you find has one digit painted on it. You need all four!",
            "Santa's letter (hidden inside the pile of presents) tells you the order of the colours.",
            "The code is {code}.",
        ],
        "door.wrong": "WRONG CODE! The lock buzzes angrily.",
        "door.open": "OPEN",
        "door.clues": "Your clues",
        "door.order": "Santa's order:",
        # room
        "room.presents": "Pile of Presents",
        "room.cookies": "Plate of Cookies",
        "room.letter": "Santa's Letter",
        "room.door": "The Workshop Door",
        "room.fireplace": "Stockings by the Fireplace",
        "room.wreath": "Wreath of Lights",
        "room.tree": "The Twinkling Tree",
        "room.solved": "Solved!",
        "room.inspect": "Click to inspect",
        "room.pocket": "Your pocket:",
        "room.investigate": "Click things in the room to investigate",
        "room.keys": "Esc menu  ·  F2 pause  ·  F11 fullscreen",
        "room.toast": "Click on things in the room to investigate!",
        "room.sign": "SLEIGH BAY",
        # victory
        "victory.title": "YOU ESCAPED!",
        "victory.merry": "Merry Christmas!",
        "victory.time_left": "Time left on the clock:  {t}",
        "victory.overtime": "Overtime:  +{t}",
        "victory.total": "Total time played:  {t}",
        "victory.hints": "Hints used:  {n}",
        "victory.legendary": "LEGENDARY! Santa wants to hire you all as Head Elves!",
        "victory.good": "You did it with time to spare. Christmas is saved!",
        "victory.late": "A little late... but Santa waited for you. Christmas is saved!",
        "victory.back": "Back to title",
    },

    # ================================================================ ESPAÑOL
    "es": {
        "colors": {"red": "ROJO", "green": "VERDE", "gold": "DORADO", "blue": "AZUL"},
        "hud.place": "Taller de Papá Noel  ·  Nochebuena",
        "hud.time": "El trineo sale en {t}",
        "hud.overtime": "TIEMPO EXTRA  +{t}",
        "hud.progress": "Retos {n}/{total}    Pistas {h}",
        "hud.muted": "SILENCIO",
        "title.top": "Escapa del",
        "title.main": "Taller de Papá Noel",
        "title.sub": "Un escape room de Nochebuena",
        "title.continue": "Continuar partida",
        "title.new": "Nueva partida",
        "title.quit": "Salir",
        "title.keys": "F11 pantalla completa  ·  F2 pausa  ·  F3 silencio",
        "intro.heading": "Nochebuena, 23:00",
        "intro.story": (
            "Los elfos terminaron de envolver el último regalo y se fueron a dormir... "
            "¡pero sin querer los dejaron ENCERRADOS en el Taller de Papá Noel!\n\n"
            "El trineo de Papá Noel sale a MEDIANOCHE y está justo detrás de la puerta del taller. "
            "Si la puerta no se abre a tiempo, no se podrán cargar los regalos ¡y la Navidad se arruinará!\n\n"
            "Exploren el taller, resuelvan los acertijos, reúnan las pistas y abran la puerta "
            "antes de que el reloj marque las doce. Dicen que hay que atravesar TRES salas para llegar al trineo. "
            "¡Trabajen en equipo: todas las cabezas cuentan!"),
        "intro.start": "¡Que corra el reloj!",
        "intro.skip": "(clic para saltar)",
        "pause.title": "Pausa",
        "pause.sub": "El reloj está detenido.",
        "pause.resume": "Continuar",
        "pause.to_title": "Guardar y volver al inicio",
        "pause.quit": "Guardar y salir",
        "timeup.title": "¡DONG!  ¡DONG!  ¡DONG!",
        "timeup.text": ("¡El reloj dio la medianoche!\n\nPapá Noel espía por la cerradura: \"Jo, jo, jo... "
                        "Los espero un ratito más. ¡Pero dense prisa!\"\n\n"
                        "Ahora el reloj cuenta el tiempo extra."),
        "timeup.btn": "¡Seguir!",
        "puzzle.back": "< Volver",
        "puzzle.hint": "Pista ({p})",
        "puzzle.already": "¡Ya está resuelto, no hace falta pista!",
        "puzzle.nomore": "¡No quedan más pistas para este reto!",
        "puzzle.fail": "Casi... ¡inténtenlo otra vez!",
        "puzzle.stuck": "¿Atascados? Hay {n} pistas disponibles.",
        "puzzle.hint_line": "Pista {i}/{n}: {text}",
        "puzzle.other_hints": "(clic para ver las otras pistas)",
        "puzzle.solved": "¡Resuelto!",
        "puzzle.back_room": "Clic para volver al taller",
        "puzzle.check": "Comprobar",
        "puzzle.your_answer": "Su respuesta...",
        "tree.title": "El Árbol Centelleante",
        "tree.instructions": ("Los adornos parpadean siguiendo un patrón secreto. Mírenlo con atención y luego hagan "
                              "clic en el mismo orden. ¡Superen las 4 rondas para encender la estrella!"),
        "tree.hints": [
            "Asignen un color a cada persona y digan los colores en voz alta mientras parpadean.",
            "También pueden usar las teclas 1 a 4 (los números debajo de los adornos).",
            "Equivocarse no cuesta nada: simplemente se repite el mismo patrón. ¡Tómense su tiempo!",
        ],
        "tree.reward": "¡La estrella se enciende y un adorno ROJO cae de las ramas! Tiene un número pintado.",
        "tree.start": "Empezar",
        "tree.again": "Ver otra vez",
        "tree.round": "Ronda {r} de {n}",
        "tree.well_done": "¡Muy bien! Ahora viene la ronda {r}...",
        "tree.oops": "¡Uy! Adorno equivocado. Miren el patrón otra vez...",
        "tree.status.idle": "¡Reúnanse frente a la pantalla y pulsen Empezar cuando todos estén mirando!",
        "tree.status.wait": "Prepárense...",
        "tree.status.show": "Miren con atención...",
        "tree.status.input": "¡Su turno!\n{p} de {n} pulsados",
        "tree.status.done": "¡La estrella brilla!",
        "wreath.title": "La Corona de Luces",
        "wreath.instructions": ("Al hacer clic en una luz, cambian ella Y sus dos vecinas (las encendidas se apagan "
                                "y las apagadas se encienden). ¡Enciendan las 8 luces para despertar la corona!"),
        "wreath.hints": [
            "Hacer clic dos veces en la misma luz la deja como estaba, y el orden de los clics no importa.",
            "Solo hacen falta 3 clics. ¡Pulsen Reiniciar y piensen antes de hacer clic!",
            "Reinicien y hagan clic en las luces de las 12 en punto, de las 4 y media y de las 7 y media.",
        ],
        "wreath.reward": "¡La corona brilla con fuerza y un adorno VERDE rueda desde detrás del lazo!",
        "wreath.reset": "Reiniciar",
        "wreath.lit": "Encendidas: {n} / {t}",
        "wreath.clicks": "Clics: {n}",
        "cookies.title": "El Plato de Galletas",
        "cookies.instructions": ("Una nota bajo las galletas dice: \"¡Solo los elfos listos se llevan el premio!\" "
                                 "Averigüen cuánto vale cada dibujo y resuelvan la última línea."),
        "cookies.hints": [
            "Empiecen por la primera línea: tres bastones de caramelo suman 12, así que uno vale...",
            "Bastón = 4, campana = 2, galleta = 1. ¡Ahora miren bien los signos de la última línea!",
            "La multiplicación va antes que la suma: 1 + (4 × 2) = 9.",
        ],
        "cookies.reward": "¡Debajo de la última galleta hay un adorno DORADO con un número!",
        "cookies.answer": "Respuesta:",
        "cookies.close": "¡Casi! Pero las matemáticas tienen reglas sobre qué signo va primero...",
        "cookies.wrong": "¿{g}? Casi... ¡inténtenlo otra vez!",
        "fireplace.title": "Las Botas de la Chimenea",
        "fireplace.instructions": "Cada bota navideña tiene un acertijo. ¡Respondan los tres acertijos para llenar las botas!",
        "fireplace.reward": "¡Algo pesado cae en la última bota: un adorno AZUL con un número!",
        "fireplace.riddles": [
            ("Cuando soy joven soy alta y cuando soy vieja soy bajita. En Nochebuena brillo con una pequeña llama. ¿Qué soy?",
             ["vela", "velas"],
             ["Algo de la mesa de Navidad que se derrite poco a poco mientras arde...",
              "Empieza por V y tiene 4 letras."]),
            ("¿Cómo se llama un muñeco de nieve en pleno verano?",
             ["charco", "charcodeagua", "agua", "aguanieve"],
             ["¿Qué le pasa a la nieve cuando hace mucho calor?",
              "Es eso en lo que saltas con botas de lluvia: C _ _ _ _ _"]),
            ("Tengo agujas pero no sé coser, tengo luces pero no soy una lámpara, y cada diciembre me visten de fiesta. ¿Qué soy?",
             ["arbol", "arboldenavidad", "arbolnavideno", "arbolito", "arbolitodenavidad", "pino", "abeto"],
             ["Miren bien el taller... ¡quizás lo tengan delante!",
              "Es verde, tiene una estrella en la punta y regalos a sus pies."]),
        ],
        "riddle.correct": "¡Correcto! Vamos a la siguiente bota...",
        "riddle.wrong": "\"{a}\" no encaja... ¡inténtenlo otra vez!",
        "riddle.n": "Acertijo {i} de {n}",
        "riddle.full": "¡Todas las botas están llenas!",
        "presents.title": "La Montaña de Regalos",
        "presents.instructions": ("¡Los regalos están revueltos! Deslícenlos para ordenarlos del 1 al 8, con el hueco en la "
                                  "esquina inferior derecha. Hagan clic en un regalo junto al hueco o usen las flechas."),
        "presents.hints": [
            "Resuelvan primero la fila de arriba (1, 2, 3). ¡Después no la toquen más!",
            "Luego coloquen el 4 y el 7 juntos en la columna izquierda, como pareja.",
            "Por último, hagan girar los tres regalos que quedan (5, 6, 8) alrededor del hueco hasta que encajen.",
        ],
        "presents.reward": "¡Dentro del último regalo encuentran una CARTA sellada de Papá Noel! Los espera sobre la mesa.",
        "slider.shuffle": "Mezclar otra vez",
        "slider.goal": "Objetivo",
        "slider.moves": "Movimientos: {n}",
        "letter.title": "La Carta Secreta de Papá Noel",
        "letter.instructions": "Papá Noel escribió lo importante en clave. ¡Giren la rueda descifradora para descubrirlo!",
        "letter.hints": [
            "La P.D. habla de los Reyes Magos que fueron a Belén. ¿Cuántos eran?",
            "Giren la rueda 3 veces. Luego busquen cada letra del código en el anillo EXTERIOR y lean la letra INTERIOR.",
            "Dice: {plain}",
        ],
        "letter.reward": "¡Descifraron el código de Papá Noel! El orden de los adornos quedó anotado en su bolsillo.",
        "letter.plain": ["ABRE LA PUERTA CON", "LOS ADORNOS EN", "ESTE ORDEN:"],
        "letter.dear": "Queridos ayudantes del taller:",
        "letter.intro": "Lo escribí en clave para que nadie más lo pueda leer:",
        "letter.sign": "¡Jo, jo, jo!  - Papá Noel",
        "letter.ps": "P.D. Giren mi rueda tantas veces como REYES MAGOS fueron a Belén.",
        "letter.code": "CÓDIGO",
        "letter.outer": "anillo exterior",
        "letter.real": "REAL",
        "letter.inner": "anillo interior",
        "letter.turned": "Giros: {n}",
        "letter.ask": "¿Qué dice la carta? Escriban los colores en orden:",
        "letter.placeholder": "ej.: rojo, azul, ...",
        "letter.order_wrong": "Los colores están bien... ¿pero el orden?",
        "letter.wrong": "La carta no dice eso... ¡sigan descifrando!",
        "door.title": "La Puerta del Taller",
        "door.instructions": "Una pesada puerta de madera con un teclado de 4 dígitos. ¡El trineo espera al otro lado!",
        "door.hints": [
            "Cada adorno que encuentren tiene un dígito pintado. ¡Necesitan los cuatro!",
            "La carta de Papá Noel (escondida en la montaña de regalos) indica el orden de los colores.",
            "El código es {code}.",
        ],
        "door.wrong": "¡CÓDIGO INCORRECTO! La cerradura zumba enfadada.",
        "door.open": "ABIERTO",
        "door.clues": "Sus pistas",
        "door.order": "Orden de Papá Noel:",
        "room.presents": "Montaña de Regalos",
        "room.cookies": "Plato de Galletas",
        "room.letter": "Carta de Papá Noel",
        "room.door": "Puerta del Taller",
        "room.fireplace": "Botas de la Chimenea",
        "room.wreath": "Corona de Luces",
        "room.tree": "Árbol Centelleante",
        "room.solved": "¡Resuelto!",
        "room.inspect": "Clic para investigar",
        "room.pocket": "Bolsillo:",
        "room.investigate": "Hagan clic en las cosas para investigar",
        "room.keys": "Esc menú  ·  F2 pausa  ·  F11 pantalla completa",
        "room.toast": "¡Hagan clic en las cosas del taller para investigar!",
        "room.sign": "TRINEO",
        "victory.title": "¡ESCAPARON!",
        "victory.merry": "¡Feliz Navidad!",
        "victory.time_left": "Tiempo restante:  {t}",
        "victory.overtime": "Tiempo extra:  +{t}",
        "victory.total": "Tiempo total de juego:  {t}",
        "victory.hints": "Pistas usadas:  {n}",
        "victory.legendary": "¡LEGENDARIO! Papá Noel quiere contratarlos a todos como Elfos Jefes.",
        "victory.good": "¡Lo lograron con tiempo de sobra! ¡La Navidad está a salvo!",
        "victory.late": "Un poquito tarde... pero Papá Noel los esperó. ¡La Navidad está a salvo!",
        "victory.back": "Volver al inicio",
    },
}


# ---------------------------------------------------------------- rooms 2 and 3
MORE = {
    # ================================================================ ENGLISH
    "en": {
        "hud.progress": "Room {room}/{rooms}  ·  Puzzles {n}/{total}  ·  Hints {h}",
        "reward.close": "Click to continue",
        "transition.enter": "Go in!",
        "transition.room": "Room {n} of {total}",
        "room0.name": "Santa's Workshop",
        "room0.toast": "Click on things in the room to investigate!",
        "room1.name": "The Toy Factory",
        "room1.intro": (
            "The workshop door swings open... but it doesn't lead to the sleigh! Behind it is the TOY FACTORY, "
            "full of machines, conveyor belts and half-finished toys. At the far end there's another door, "
            "with a strange lock made of coloured symbols.\n\n"
            "Search the factory and fix the machines... and keep your eyes peeled: the elves have hidden "
            "5 CANDY CANES somewhere in this room!"),
        "room1.toast": "Explore the factory... and find the 5 hidden candy canes!",
        "room1.exit": "The Exit Door",
        "room1.pipes": "The Candy Machine",
        "room1.orders": "The Order Board",
        "room1.piano": "The Music Box Piano",
        "room1.board": "ORDERS",
        "room1.sign": "STABLE",
        "room1.canes": "Candy canes: {n}/{total}",
        "room2.name": "The Reindeer Stable",
        "room2.intro": (
            "You made it to the REINDEER STABLE! Santa's sleigh is right there, loaded with presents... "
            "but nothing is ready: the reindeer aren't harnessed, they're thirsty, and the sleigh's "
            "launch panel is locked.\n\nGet everything ready and take off before midnight!"),
        "room2.toast": "Get the reindeer and the sleigh ready for take-off!",
        "room2.sleigh": "Santa's Sleigh",
        "room2.jugs": "The Water Trough",
        "room2.memory": "The Letter Box",
        "room2.reindeer": "The Reindeer Harness",
        "room2.letters": "LETTERS",
        "candies.reward": "You found all 5 candy canes! Tied to the last one is a token with a SNOWFLAKE and a gold border.",
        "pipes.title": "The Candy Machine",
        "pipes.instructions": ("The candy pipes are all twisted! Click a pipe piece to rotate it, and connect the "
                               "machine on the left to the jar on the right."),
        "pipes.hints": [
            "Start at the machine and work one piece at a time: pink candy shows what is already connected.",
            "The path goes up first, runs along the top, and then snakes down towards the jar.",
            "From the machine: right, up, right, right, down, down, left, down, right, right, up, right.",
        ],
        "pipes.reward": "Candy pours into the jar... and out pops a token with a STAR and a red border!",
        "pipes.moves": "Turns: {n}",
        "piano.title": "The Music Box",
        "piano.instructions": ("The music box is broken, but its sheet music is still here. Read the notes and play "
                               "the tune on the piano (click the keys or use the keyboard)."),
        "piano.hints": [
            "Use the note guide on the left: compare how high each note sits on the lines.",
            "Most of the song is one note: the one sitting on the bottom line (E).",
            "Play: E E E, E E E, E G C D E. It's Jingle Bells!",
        ],
        "piano.reward": "The music box plays again! Inside it you find a token with a BELL and a green border.",
        "piano.names": ["C", "D", "E", "F", "G", "A", "B", "C"],
        "piano.guide": "Note guide",
        "piano.song": "Music box song",
        "piano.progress": "{n}/{total}",
        "piano.wrong": "Wrong note! Start again from the beginning.",
        "orders.title": "The Order Board",
        "orders.instructions": ("Four elves each made one toy, but the order list got smudged. "
                                "Use the clues to work out who made what!"),
        "orders.hints": [
            "Start with Holly: which toy runs on rails?",
            "Pip has the shortest name, so Pip made the drum.",
            "Pip: drum, Holly: train, Jingle: teddy bear, Tinsel: doll.",
        ],
        "orders.reward": "The orders are sorted! The head elf gives you a token with a TREE and a blue border.",
        "orders.board": "Notes from the head elf",
        "orders.clues": [
            "Holly's toy runs on rails.",
            "The drum was made by the elf with the shortest name.",
            "Tinsel did not make the teddy bear.",
        ],
        "orders.note": "Click the buttons on the right to choose each elf's toy.",
        "orders.toys": {"train": "Train", "teddy": "Teddy bear", "doll": "Doll", "drum": "Drum"},
        "orders.incomplete": "Choose a toy for every elf first!",
        "orders.wrong": "{n} of {total} are right... keep thinking!",
        "exit2.title": "The Exit Door",
        "exit2.instructions": "The door to the stable has a lock with four coloured symbol dials.",
        "exit2.hints": [
            "Each token you found has a coloured border and a symbol.",
            "Set each dial to the symbol on the token of the same colour.",
            "Gold: snowflake, red: star, blue: tree, green: bell.",
        ],
        "lock.open": "Open",
        "lock.wrong": "The lock won't budge... check the symbols!",
        "lock.opened": "OPEN!",
        "lock.tokens": "Your tokens:",
        "reindeer.title": "The Reindeer Team",
        "reindeer.instructions": ("The reindeer must be harnessed in the right order. "
                                  "Click each position to choose a reindeer, and follow the clues."),
        "reindeer.hints": [
            "Start with the clues that give an exact place: the front, and next to the sleigh.",
            "Dasher is 1st and Blitzen is 5th. Comet goes right behind Dasher...",
            "Dasher, Comet, Dancer, Cupid, Blitzen.",
        ],
        "reindeer.reward": "The team is ready! Comet, in position 2, gives you a RED HORSESHOE with the number 2.",
        "reindeer.names": {"dasher": "Dasher", "dancer": "Dancer", "comet": "Comet", "cupid": "Cupid",
                           "blitzen": "Blitzen"},
        "reindeer.clues": [
            "Blitzen likes to stand right next to the sleigh.",
            "Dasher is the fastest, so he leads the team at the very front.",
            "Comet always runs right behind Dasher.",
            "Cupid doesn't like being in the middle.",
        ],
        "reindeer.front": "← front",
        "reindeer.click": "Click a position to change the reindeer",
        "reindeer.incomplete": "Put a reindeer in every position first!",
        "reindeer.duplicate": "Each reindeer can only go in one place!",
        "reindeer.wrong": "{n} of 5 are in the right place...",
        "jugs.title": "The Water Trough",
        "jugs.instructions": ("The reindeer are thirsty, but they must drink EXACTLY 4 litres. You only have a "
                              "5-litre jug and a 3-litre jug, and the tap never runs dry."),
        "jugs.hints": [
            "You can pour one jug into the other until the other is full or the first is empty.",
            "Fill the big jug and pour it into the small one: 2 litres are left in the big one...",
            "Fill 5, pour into 3, empty 3, pour the 2 into 3, fill 5, top up the 3: 4 litres left!",
        ],
        "jugs.reward": "Exactly 4 litres! The reindeer drink happily and you find a GREEN BUCKET with a 4 painted on it.",
        "jugs.fill": "Fill",
        "jugs.empty": "Empty",
        "jugs.pour_right": "Pour →",
        "jugs.pour_left": "← Pour",
        "jugs.goal": "Goal: exactly {n} litres in the BIG jug",
        "jugs.name": "{n}-litre jug",
        "jugs.moves": "Moves: {n}",
        "memory.title": "The Letter Box",
        "memory.instructions": "Each little door hides a drawing from a child's letter. Find all the matching pairs!",
        "memory.hints": [
            "Turn the cards over in order, row by row, and say out loud what you see.",
            "Give each person one row to remember.",
            "There's no penalty for wrong guesses: keep going!",
        ],
        "memory.reward": "All pairs found! Behind the last little door is a BLUE KEY with the number 7.",
        "memory.pairs": "Pairs: {n}/{total}",
        "memory.tries": "Tries: {n}",
        "sleigh.title": "Santa's Sleigh",
        "sleigh.instructions": "The sleigh's launch panel has three coloured levers. Set them correctly and take off!",
        "sleigh.hints": [
            "Each lever's colour matches an item you found in the stable.",
            "Look at the numbers on the horseshoe, the bucket and the key.",
            "Red 2, green 4, blue 7.",
        ],
        "sleigh.launch": "TAKE OFF!",
        "sleigh.locked": "Some levers are still locked. Find the missing items!",
        "sleigh.wrong": "The sleigh shudders... but doesn't take off!",
        "sleigh.missing": "Locked",
        "sleigh.liftoff": "Ho ho ho! Here we go!",
        # texts changed for the three-room version
        "intro.heading": "Christmas Eve, 10:30 PM",
        "door.instructions": "A heavy wooden door with a 4-digit keypad. It leads deeper into Santa's workshop!",
        "room.sign": "FACTORY",
    },

    # ================================================================ ESPAÑOL
    "es": {
        "hud.progress": "Sala {room}/{rooms}  ·  Retos {n}/{total}  ·  Pistas {h}",
        "reward.close": "Clic para continuar",
        "transition.enter": "¡Entrar!",
        "transition.room": "Sala {n} de {total}",
        "room0.name": "El Taller de Papá Noel",
        "room0.toast": "¡Hagan clic en las cosas del taller para investigar!",
        "room1.name": "La Fábrica de Juguetes",
        "room1.intro": (
            "La puerta del taller se abre... ¡pero no lleva al trineo! Detrás está la FÁBRICA DE JUGUETES, "
            "llena de máquinas, cintas transportadoras y juguetes a medio hacer. Al fondo hay otra puerta, "
            "con una extraña cerradura de símbolos de colores.\n\n"
            "Exploren la fábrica y arreglen las máquinas... y abran bien los ojos: ¡los elfos escondieron "
            "5 BASTONES DE CARAMELO en algún lugar de esta sala!"),
        "room1.toast": "Exploren la fábrica... ¡y encuentren los 5 bastones de caramelo escondidos!",
        "room1.exit": "La Puerta de Salida",
        "room1.pipes": "La Máquina de Caramelos",
        "room1.orders": "La Pizarra de Pedidos",
        "room1.piano": "El Piano de la Caja de Música",
        "room1.board": "PEDIDOS",
        "room1.sign": "ESTABLO",
        "room1.canes": "Bastones: {n}/{total}",
        "room2.name": "El Establo de los Renos",
        "room2.intro": (
            "¡Llegaron al ESTABLO DE LOS RENOS! El trineo de Papá Noel está ahí mismo, cargado de regalos... "
            "pero nada está listo: los renos no tienen el arnés puesto, tienen sed, y el panel de despegue "
            "del trineo está bloqueado.\n\n¡Prepárenlo todo y despeguen antes de medianoche!"),
        "room2.toast": "¡Preparen a los renos y el trineo para despegar!",
        "room2.sleigh": "El Trineo de Papá Noel",
        "room2.jugs": "El Bebedero",
        "room2.memory": "El Buzón de Cartas",
        "room2.reindeer": "Los Arneses de los Renos",
        "room2.letters": "CARTAS",
        "candies.reward": "¡Encontraron los 5 bastones! Atada al último hay una ficha con un COPO DE NIEVE y borde dorado.",
        "pipes.title": "La Máquina de Caramelos",
        "pipes.instructions": ("¡Las tuberías de caramelo están torcidas! Hagan clic en una pieza para girarla y "
                               "conecten la máquina de la izquierda con el frasco de la derecha."),
        "pipes.hints": [
            "Empiecen desde la máquina, pieza por pieza: el caramelo rosa muestra lo que ya está conectado.",
            "El camino primero sube, recorre la parte de arriba y luego baja zigzagueando hacia el frasco.",
            "Desde la máquina: derecha, arriba, derecha, derecha, abajo, abajo, izquierda, abajo, derecha, derecha, arriba, derecha.",
        ],
        "pipes.reward": "¡El caramelo cae en el frasco... y sale una ficha con una ESTRELLA y borde rojo!",
        "pipes.moves": "Giros: {n}",
        "piano.title": "La Caja de Música",
        "piano.instructions": ("La caja de música está rota, pero aquí está su partitura. Lean las notas y toquen "
                               "la melodía en el piano (hagan clic en las teclas o usen el teclado)."),
        "piano.hints": [
            "Usen la guía de notas de la izquierda: comparen la altura de cada nota en las líneas.",
            "Casi toda la canción es la misma nota: la que está sobre la línea de abajo (Mi).",
            "Toquen: Mi Mi Mi, Mi Mi Mi, Mi Sol Do Re Mi. ¡Es Jingle Bells (Navidad, Navidad)!",
        ],
        "piano.reward": "¡La caja de música vuelve a sonar! Dentro encuentran una ficha con una CAMPANA y borde verde.",
        "piano.names": ["Do", "Re", "Mi", "Fa", "Sol", "La", "Si", "Do"],
        "piano.guide": "Guía de notas",
        "piano.song": "Canción de la caja de música",
        "piano.progress": "{n}/{total}",
        "piano.wrong": "¡Nota equivocada! Empiecen otra vez desde el principio.",
        "orders.title": "La Pizarra de Pedidos",
        "orders.instructions": ("Cuatro elfos hicieron un juguete cada uno, pero la lista de pedidos se borroneó. "
                                "¡Usen las pistas para averiguar quién hizo qué!"),
        "orders.hints": [
            "Empiecen por Holly: ¿qué juguete va sobre vías?",
            "Pip tiene el nombre más corto, así que Pip hizo el tambor.",
            "Pip: tambor, Holly: tren, Jingle: osito, Tinsel: muñeca.",
        ],
        "orders.reward": "¡Pedidos ordenados! El elfo jefe les da una ficha con un ÁRBOL y borde azul.",
        "orders.board": "Notas del elfo jefe",
        "orders.clues": [
            "El juguete de Holly va sobre vías.",
            "El tambor lo hizo el elfo con el nombre más corto.",
            "Tinsel no hizo el osito de peluche.",
        ],
        "orders.note": "Hagan clic en los botones de la derecha para elegir el juguete de cada elfo.",
        "orders.toys": {"train": "Tren", "teddy": "Osito", "doll": "Muñeca", "drum": "Tambor"},
        "orders.incomplete": "¡Primero elijan un juguete para cada elfo!",
        "orders.wrong": "{n} de {total} están bien... ¡sigan pensando!",
        "exit2.title": "La Puerta de Salida",
        "exit2.instructions": "La puerta del establo tiene una cerradura con cuatro ruedas de símbolos de colores.",
        "exit2.hints": [
            "Cada ficha que encontraron tiene un borde de color y un símbolo.",
            "Pongan en cada rueda el símbolo de la ficha del mismo color.",
            "Dorada: copo de nieve, roja: estrella, azul: árbol, verde: campana.",
        ],
        "lock.open": "Abrir",
        "lock.wrong": "La cerradura no se mueve... ¡revisen los símbolos!",
        "lock.opened": "¡ABIERTA!",
        "lock.tokens": "Sus fichas:",
        "reindeer.title": "El Tiro de Renos",
        "reindeer.instructions": ("Hay que enganchar a los renos en el orden correcto. Hagan clic en cada "
                                  "posición para elegir un reno y sigan las pistas."),
        "reindeer.hints": [
            "Empiecen por las pistas que dicen un lugar exacto: delante de todo y junto al trineo.",
            "Brioso va 1º y Relámpago 5º. Cometa va justo detrás de Brioso...",
            "Brioso, Cometa, Bailarín, Cupido, Relámpago.",
        ],
        "reindeer.reward": "¡El tiro está listo! Cometa, en la posición 2, les da una HERRADURA ROJA con el número 2.",
        "reindeer.names": {"dasher": "Brioso", "dancer": "Bailarín", "comet": "Cometa", "cupid": "Cupido",
                           "blitzen": "Relámpago"},
        "reindeer.clues": [
            "A Relámpago le gusta ir justo al lado del trineo.",
            "Brioso es el más rápido, así que va el primero de todos.",
            "Cometa siempre corre justo detrás de Brioso.",
            "A Cupido no le gusta ir en el medio.",
        ],
        "reindeer.front": "← delante",
        "reindeer.click": "Hagan clic en una posición para cambiar el reno",
        "reindeer.incomplete": "¡Primero pongan un reno en cada posición!",
        "reindeer.duplicate": "¡Cada reno solo puede ir en un lugar!",
        "reindeer.wrong": "{n} de 5 están en su lugar...",
        "jugs.title": "El Bebedero",
        "jugs.instructions": ("Los renos tienen sed, pero deben beber EXACTAMENTE 4 litros. Solo tienen una jarra "
                              "de 5 litros y otra de 3 litros, y el grifo nunca se acaba."),
        "jugs.hints": [
            "Pueden verter una jarra en la otra hasta que la otra se llene o la primera se vacíe.",
            "Llenen la grande y viértanla en la pequeña: quedan 2 litros en la grande...",
            "Llenar 5, verter en 3, vaciar 3, pasar los 2 a la de 3, llenar 5, completar la de 3: ¡quedan 4!",
        ],
        "jugs.reward": "¡Exactamente 4 litros! Los renos beben felices y encuentran un CUBO VERDE con un 4 pintado.",
        "jugs.fill": "Llenar",
        "jugs.empty": "Vaciar",
        "jugs.pour_right": "Verter →",
        "jugs.pour_left": "← Verter",
        "jugs.goal": "Objetivo: exactamente {n} litros en la jarra GRANDE",
        "jugs.name": "Jarra de {n} litros",
        "jugs.moves": "Movimientos: {n}",
        "memory.title": "El Buzón de Cartas",
        "memory.instructions": "Cada puertita esconde un dibujo de la carta de un niño. ¡Encuentren todas las parejas!",
        "memory.hints": [
            "Den vuelta las cartas en orden, fila por fila, y digan en voz alta lo que ven.",
            "Que cada persona se encargue de recordar una fila.",
            "Equivocarse no tiene castigo: ¡sigan intentándolo!",
        ],
        "memory.reward": "¡Todas las parejas! Detrás de la última puertita hay una LLAVE AZUL con el número 7.",
        "memory.pairs": "Parejas: {n}/{total}",
        "memory.tries": "Intentos: {n}",
        "sleigh.title": "El Trineo de Papá Noel",
        "sleigh.instructions": "El panel de despegue del trineo tiene tres palancas de colores. ¡Ajústenlas y despeguen!",
        "sleigh.hints": [
            "El color de cada palanca coincide con un objeto que encontraron en el establo.",
            "Miren los números de la herradura, el cubo y la llave.",
            "Roja 2, verde 4, azul 7.",
        ],
        "sleigh.launch": "¡DESPEGAR!",
        "sleigh.locked": "Hay palancas bloqueadas. ¡Encuentren los objetos que faltan!",
        "sleigh.wrong": "El trineo tiembla... ¡pero no despega!",
        "sleigh.missing": "Bloqueada",
        "sleigh.liftoff": "¡Jo, jo, jo! ¡Allá vamos!",
        "intro.heading": "Nochebuena, 22:30",
        "door.instructions": "Una pesada puerta de madera con un teclado de 4 dígitos. ¡Lleva al interior del taller!",
        "room.sign": "FÁBRICA",
    },
}

for _lang, _extra in MORE.items():
    STRINGS[_lang].update(_extra)


def get_lang():
    return _current


def set_lang(lang, remember=True):
    global _current
    if lang in STRINGS:
        _current = lang
        if remember:
            save_pref()


def tr(key, **kw):
    value = STRINGS[_current].get(key)
    if value is None:
        value = STRINGS["en"][key]
    if kw and isinstance(value, str):
        value = value.format(**kw)
    return value


def color_name(key):
    return tr("colors")[key]


def plain_letter_lines():
    """Santa's letter in plain text (the cipher encodes these lines)."""
    return tr("letter.plain") + [", ".join(color_name(c) for c in C.CODE_ORDER)]


def load_pref():
    try:
        data = json.loads(C.SETTINGS_FILE.read_text(encoding="utf-8"))
        set_lang(data.get("lang", "en"), remember=False)
    except (OSError, ValueError, AttributeError):
        pass


def save_pref():
    try:
        C.SETTINGS_FILE.write_text(json.dumps({"lang": _current}), encoding="utf-8")
    except OSError:
        pass
