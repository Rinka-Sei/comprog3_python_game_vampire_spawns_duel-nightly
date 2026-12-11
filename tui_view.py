"""
tui_view.py - VIEW 2: a full-screen, Pokemon-style terminal UI (curses).

Same engine, completely different presentation:
  * status boxes with HP / energy bars in the corners
  * ASCII vampire sprites that turn into bats, shake when hit, and fall as
    tombstones when knocked out
  * an arrow-key move menu next to a scrolling battle log
  * projectile + damage-popup animations and animated bars

Needs a terminal of at least 80x24. Standard library only (on Windows:
pip install windows-curses).
"""

import collections
import curses
import locale
import os
import textwrap

from engine import MOVE_KEYS, MOVES, ROUNDS_PER_NIGHT, Duel

MIN_H, MIN_W = 24, 80
FRAME_MS = 40
MAX_NAME = 16
ARENA_TOP = 7            # first sprite row
SPR_H = 7
BOTTOM_Y = 15            # top row of the menu / log boxes

# glyph sets, chosen in init_glyphs()
G = {}


def init_glyphs(unicode_ok):
    if unicode_ok:
        G.update(tl="┌", tr="┐", bl="└", br="┘", h="─", v="│",
                 full="█", empty="░", arrow="▶", up="↑", down="↓")
    else:
        G.update(tl="+", tr="+", bl="+", br="+", h="-", v="|",
                 full="#", empty=".", arrow=">", up="^", down="v")


init_glyphs(False)


class QuitGame(Exception):
    """Raised when the player asks to leave (Q or Ctrl-C)."""


# ---------------------------------------------------------------- art
_IDLE = [
    r"    _/\_    ",
    r"   ( oo )   ",
    r"   /|vv|\   ",
    r"  / |  | \  ",
    r" /__|  |__\ ",
    r"    |  |    ",
    r"   _|  |_   ",
]
_BAT = [
    r" /\    /\ ",
    r"/  \/\/  \ ",
    r"\  (oo)  /",
    r" \_\vv/_/ ",
]
_KO = [
    r"  .-----.  ",
    r"  | RIP |  ",
    r"  |     |  ",
    r" _|_____|_ ",
]
_REST = [
    r"   ______   ",
    r"  /      \  ",
    r" /  z Z   \ ",
    r" \________/ ",
]

SPR_W = max(len(line) for art in (_IDLE, _BAT, _KO, _REST) for line in art)


def _build(lines, top_pad=None):
    """Pad a sprite to SPR_W x SPR_H. top_pad=None means bottom-aligned."""
    lines = [line.ljust(SPR_W) for line in lines]
    blank = " " * SPR_W
    free = SPR_H - len(lines)
    top = free if top_pad is None else top_pad
    return [blank] * top + lines + [blank] * (free - top)


SPRITES = {
    "idle": _build(_IDLE),
    "bat": _build(_BAT, top_pad=1),
    "ko": _build(_KO),
    "rest": _build(_REST),
}

_FLIP = str.maketrans("/\\()<>[]", "\\/)(><][")


def flipped(lines):
    return [line[::-1].translate(_FLIP) for line in lines]


_FONT = {
    "V": [r"__     __", r"\ \   / /", r" \ \ / / ", r"  \ V /  ", r"   \_/   "],
    "A": [r"    _    ", r"   / \   ", r"  / _ \  ", r" / ___ \ ", "/_/   \\_\\"],
    "M": [r" __  __ ", r"|  \/  |", r"| |\/| |", r"| |  | |", r"|_|  |_|"],
    "P": [r" ____  ", r"|  _ \ ", r"| |_) |", r"|  __/ ", r"|_|    "],
    "I": [r" ___ ", r"|_ _|", r" | | ", r" | | ", r"|___|"],
    "R": [r" ____  ", r"|  _ \ ", r"| |_) |", r"|  _ < ", "|_| \\_\\"],
    "E": [r" _____ ", r"| ____|", r"|  _|  ", r"| |___ ", r"|_____|"],
    "D": [r" ____  ", r"|  _ \ ", r"| | | |", r"| |_| |", r"|____/ "],
    "U": [r" _   _ ", r"| | | |", r"| | | |", r"| |_| |", r" \___/ "],
    "L": [r" _     ", r"| |    ", r"| |    ", r"| |___ ", r"|_____|"],
}


def big_text(word):
    rows = []
    for r in range(5):
        row = ""
        for ch in word:
            glyph = _FONT[ch]
            width = max(len(line) for line in glyph)
            row += glyph[r].ljust(width) + " "
        rows.append(row)
    return rows


# attack projectile text per move key (drawn left-to-right for player 1)
PROJECTILES = {"A": "=-", "B": "/ / /", "D": "~ ~ ~"}


def bar(value, scale, width):
    filled = int(round(width * max(0.0, value) / scale))
    filled = max(0, min(width, filled))
    return G["full"] * filled + G["empty"] * (width - filled)


def move_desc(mv):
    parts = []
    if mv.damage:
        parts.append(f"{mv.damage}dmg")
    if mv.heal:
        parts.append(f"+{mv.heal}hp")
    if mv.key == "C":
        parts.append("dodge")
    parts.append(f"{mv.cost}en")
    return " ".join(parts)


# ---------------------------------------------------------------- screen
class Screen:
    def __init__(self, scr):
        self.scr = scr
        self.duel = None
        self.log = collections.deque(maxlen=80)
        self.col = {"p1": 0, "p2": 0, "good": 0, "warn": 0, "bad": curses.A_BOLD,
                    "over": 0, "en": 0, "dim": curses.A_DIM, "text": 0}
        self.shown_hp = [100.0, 100.0]
        self.shown_en = [50.0, 50.0]
        self.state = ["idle", "idle"]
        self.offset = [0, 0]
        self.flash = [False, False]
        self.effects = []          # (y, x, text, attr)
        self.banner = ""
        self.hint = []
        self.menu = None           # (player index, selected row) or None

    # ---- setup
    def setup_colors(self):
        try:
            curses.curs_set(0)
        except curses.error:
            self.col["dim"] = curses.A_DIM
        if not curses.has_colors():
            return
        curses.start_color()
        bg = curses.COLOR_BLACK
        try:
            curses.use_default_colors()
            bg = -1
        except curses.error:
            bg = curses.COLOR_BLACK
        pairs = [
            ("p1", curses.COLOR_CYAN), ("p2", curses.COLOR_MAGENTA),
            ("good", curses.COLOR_GREEN), ("warn", curses.COLOR_YELLOW),
            ("bad", curses.COLOR_RED), ("over", curses.COLOR_CYAN),
            ("en", curses.COLOR_BLUE),
        ]
        n = 1
        for name, fg in pairs:
            curses.init_pair(n, fg, bg)
            self.col[name] = curses.color_pair(n)
            n += 1
        self.col["bad"] |= curses.A_BOLD
        self.col["p1"] |= curses.A_BOLD
        self.col["p2"] |= curses.A_BOLD

    # ---- low-level drawing
    def put(self, y, x, text, attr=0):
        h, w = self.scr.getmaxyx()
        if y < 0 or y >= h or x >= w:
            return
        if x < 0:
            text = text[-x:]
            x = 0
        text = text[: max(0, w - x)]
        if not text:
            return
        try:
            self.scr.addstr(y, x, text, attr)
        except curses.error:
            return

    def center(self, y, text, attr=0):
        _, w = self.scr.getmaxyx()
        self.put(y, max(0, (w - len(text)) // 2), text, attr)

    def box(self, y, x, h, w, title="", attr=0):
        if h < 2 or w < 2:
            return
        self.put(y, x, G["tl"] + G["h"] * (w - 2) + G["tr"], attr)
        r = 1
        while r < h - 1:
            self.put(y + r, x, G["v"], attr)
            self.put(y + r, x + w - 1, G["v"], attr)
            r += 1
        self.put(y + h - 1, x, G["bl"] + G["h"] * (w - 2) + G["br"], attr)
        if title:
            self.put(y, x + 2, " " + title + " ", attr | curses.A_BOLD)

    def say(self, text, color="text"):
        self.log.append((text, color))

    # ---- scene drawing
    def too_small(self):
        h, w = self.scr.getmaxyx()
        return h < MIN_H or w < MIN_W

    def draw(self):
        self.scr.erase()
        if self.too_small():
            h, w = self.scr.getmaxyx()
            self.put(0, 0, f"Terminal too small ({w}x{h}).")
            self.put(1, 0, f"Please resize to at least {MIN_W}x{MIN_H}.")
            self.scr.refresh()
            return
        h, w = self.scr.getmaxyx()
        self.draw_title_bar(w)
        self.draw_status(0, 1)
        self.draw_status(1, w - 35)
        self.center(6, self.banner, self.col["warn"] | curses.A_BOLD)
        self.draw_sprites(w)
        self.put(ARENA_TOP + SPR_H, 0, G["h"] * (w - 1), self.col["dim"])
        for (y, x, text, attr) in self.effects:
            self.put(y, x, text, attr)
        self.draw_menu(h)
        self.draw_log(h, w)
        self.scr.refresh()

    def draw_title_bar(self, w):
        d = self.duel
        night = min(d.rounds + 1, ROUNDS_PER_NIGHT)
        left = f" VAMPIRE DUEL   Night {d.night}   Round {night}/{ROUNDS_PER_NIGHT} "
        right = " Q: quit "
        line = left + " " * max(0, w - 1 - len(left) - len(right)) + right
        self.put(0, 0, line, curses.A_REVERSE | curses.A_BOLD)

    def hp_attr(self, v):
        if v > 100:
            return self.col["over"]
        if v > 50:
            return self.col["good"]
        if v > 25:
            return self.col["warn"]
        return self.col["bad"]

    def draw_status(self, i, x):
        f = self.duel.fighters[i]
        who = "p1" if i == 0 else "p2"
        y, w = 1, 34
        self.box(y, x, 5, w, f"P{i + 1}", self.col[who])
        self.put(y + 1, x + 2, f.name[:MAX_NAME].ljust(w - 4), self.col[who])
        hp, en = self.shown_hp[i], self.shown_en[i]
        self.put(y + 2, x + 2, "HP ")
        self.put(y + 2, x + 5, bar(hp, max(100.0, hp), 20), self.hp_attr(hp))
        self.put(y + 2, x + 26, f"{int(round(hp)):>4}")
        self.put(y + 3, x + 2, "EN ")
        self.put(y + 3, x + 5, bar(en, 50.0, 20), self.col["en"])
        self.put(y + 3, x + 26, f"{int(round(en)):>4}")

    def sprite_x(self, i, w):
        base = 8 if i == 0 else w - 8 - SPR_W
        return base + self.offset[i]

    def draw_sprites(self, w):
        for i in (0, 1):
            art = SPRITES[self.state[i]]
            if i == 1 and self.state[i] in ("idle", "bat"):
                art = flipped(art)
            attr = self.col["p1"] if i == 0 else self.col["p2"]
            if self.state[i] == "ko":
                attr = self.col["dim"]
            if self.flash[i]:
                attr = self.col["bad"] | curses.A_REVERSE
            x = self.sprite_x(i, w)
            r = 0
            while r < SPR_H:
                self.put(ARENA_TOP + r, x, art[r], attr)
                r += 1

    def draw_menu(self, h):
        bh = h - BOTTOM_Y
        if self.menu is None:
            self.box(BOTTOM_Y, 0, bh, 40, "Battle", self.col["dim"])
            r = 0
            while r < len(self.hint) and r < bh - 2:
                self.put(BOTTOM_Y + 2 + r, 3, self.hint[r], self.col["text"])
                r += 1
            return
        i, sel = self.menu
        f = self.duel.fighters[i]
        who = self.col["p1"] if i == 0 else self.col["p2"]
        self.box(BOTTOM_Y, 0, bh, 40, f"{f.name[:MAX_NAME]}: choose a move", who)
        row = 0
        for key in MOVE_KEYS:
            mv = MOVES[key]
            low = f.energy < mv.cost
            marker = G["arrow"] if row == sel else " "
            text = f"{marker} {key}. {mv.name:<16} {move_desc(mv)}"
            if row == sel:
                attr = curses.A_REVERSE
            elif low:
                attr = self.col["bad"]
            else:
                attr = self.col["text"]
            self.put(BOTTOM_Y + 1 + row, 1, text.ljust(38), attr)
            row += 1
        self.put(BOTTOM_Y + 7, 2, f"{G['up']}{G['down']} + Enter, or press A-E",
                 self.col["dim"])

    def draw_log(self, h, w):
        bh = h - BOTTOM_Y
        self.box(BOTTOM_Y, 40, bh, w - 40, "Battle log", self.col["dim"])
        rows = bh - 2
        width = max(10, w - 44)
        lines = []
        for text, color in list(self.log)[-rows:]:
            for part in textwrap.wrap(text, width) or [""]:
                lines.append((part, color))
        lines = lines[-rows:]
        r = 0
        while r < len(lines):
            text, color = lines[r]
            self.put(BOTTOM_Y + 1 + r, 42, text, self.col[color])
            r += 1

    # ---- timing helpers
    def frame(self, ms=FRAME_MS):
        self.draw()
        curses.napms(ms)

    def wait_key(self, hint="Press any key..."):
        self.menu = None
        self.hint = ["", hint]
        curses.flushinp()
        key = curses.KEY_RESIZE
        while key == curses.KEY_RESIZE:
            self.draw()
            key = self.scr.getch()
        if key in (ord("q"), ord("Q")):
            raise QuitGame()

    # ---- animation primitives
    def sync_bars(self):
        for i in (0, 1):
            self.shown_hp[i] = float(self.duel.fighters[i].health)
            self.shown_en[i] = float(self.duel.fighters[i].energy)

    def tween(self, steps=12):
        start_hp, start_en = list(self.shown_hp), list(self.shown_en)
        end_hp = [float(f.health) for f in self.duel.fighters]
        end_en = [float(f.energy) for f in self.duel.fighters]
        n = 1
        while n <= steps:
            t = n / steps
            for i in (0, 1):
                self.shown_hp[i] = start_hp[i] + (end_hp[i] - start_hp[i]) * t
                self.shown_en[i] = start_en[i] + (end_en[i] - start_en[i]) * t
            self.frame()
            n += 1

    def projectile(self, i, key):
        _, w = self.scr.getmaxyx()
        text = PROJECTILES[key]
        mid = ARENA_TOP + SPR_H // 2
        if i == 0:
            x0 = self.sprite_x(0, w) + SPR_W
            x1 = self.sprite_x(1, w) - len(text)
            attr = self.col["warn"] | curses.A_BOLD
            if key == "B":
                attr = self.col["bad"]
        else:
            text = flipped([text])[0]
            x0 = self.sprite_x(1, w) - len(text)
            x1 = self.sprite_x(0, w) + SPR_W
            attr = self.col["warn"] | curses.A_BOLD
            if key == "B":
                attr = self.col["bad"]
        if key == "D":
            attr = self.col["p2"] if i == 1 else self.col["p1"]
        steps = 10
        n = 0
        while n <= steps:
            x = x0 + (x1 - x0) * n // steps
            self.effects = [(mid, x, text, attr)]
            self.frame(30)
            n += 1
        self.effects = []

    def hit_flash(self, target):
        k = 0
        while k < 6:
            on = k % 2 == 0
            self.flash[target] = on
            self.offset[target] = 1 if on else -1
            self.frame(60)
            k += 1
        self.flash[target] = False
        self.offset[target] = 0

    def popup(self, i, text, color):
        _, w = self.scr.getmaxyx()
        if i == 0:
            x = self.sprite_x(0, w) + SPR_W + 1
        else:
            x = self.sprite_x(1, w) - len(text) - 1
        k = 0
        while k < 10:
            self.effects = [(ARENA_TOP + 2 - (k // 5), x, text,
                             self.col[color] | curses.A_BOLD)]
            self.frame(50)
            k += 1
        self.effects = []

    # ---- input
    def choose_move(self, i):
        curses.flushinp()
        sel = 0
        chosen = None
        while chosen is None:
            self.menu = (i, sel)
            self.draw()
            key = self.scr.getch()
            if key in (curses.KEY_UP, ord("w"), ord("W")):
                sel = (sel - 1) % len(MOVE_KEYS)
            elif key in (curses.KEY_DOWN, ord("s"), ord("S")):
                sel = (sel + 1) % len(MOVE_KEYS)
            elif key in (10, 13, curses.KEY_ENTER):
                chosen = MOVE_KEYS[sel]
            elif key in (ord("q"), ord("Q")):
                raise QuitGame()
            elif 0 <= key < 256 and chr(key).upper() in MOVE_KEYS:
                chosen = chr(key).upper()
        self.menu = None
        return chosen

    def ask_play_again(self):
        self.menu = None
        self.hint = ["", "Play again?", "", "Y = rematch      N = leave"]
        curses.flushinp()
        answer = None
        while answer is None:
            self.draw()
            key = self.scr.getch()
            if key in (ord("y"), ord("Y")):
                answer = True
            elif key in (ord("n"), ord("N"), ord("q"), ord("Q")):
                answer = False
        return answer

    # ---- title / names screen
    def draw_title(self, done, who, buf):
        self.scr.erase()
        y = 1
        for word in ("VAMPIRE", "DUEL"):
            for row in big_text(word):
                self.center(y, row, self.col["bad"])
                y += 1
        self.center(12, "Fight for the right to ascend into a Vampire Lord",
                    self.col["warn"] | curses.A_BOLD)
        rules = [
            "Health starts at 100 (no cap). Energy starts at 50 (cap).",
            "Each night has 3 rounds, then both spawns rest in their coffins.",
            "Rest: +25 HP / +20 EN. At 0 energy only a partial rest: +20 / +13.",
            "Both moves resolve at once. Dodge negates any attack.",
            "Pick moves with the arrow keys + Enter, or press A, B, C, D, E.",
        ]
        r = 0
        while r < len(rules):
            self.center(14 + r, rules[r], self.col["text"])
            r += 1
        row = 20
        for label, value in done:
            self.put(row, 20, f"{label}: {value}", self.col["good"])
            row += 1
        self.put(row, 20, f"{who}: {buf}_", self.col["warn"] | curses.A_BOLD)
        self.put(row + 1, 20, "(Enter to confirm)", self.col["dim"])
        self.scr.refresh()

    def read_name(self, who, done):
        buf = ""
        finished = False
        while not finished:
            self.draw_title(done, who, buf)
            key = self.scr.getch()
            if key in (10, 13, curses.KEY_ENTER):
                finished = True
            elif key in (127, 8, curses.KEY_BACKSPACE):
                buf = buf[:-1]
            elif key == 27:
                raise QuitGame()
            elif 32 <= key <= 126 and len(buf) < MAX_NAME:
                buf += chr(key)
        return buf.strip() or who

    def names_screen(self):
        name1 = self.read_name("Player 1", [])
        name2 = self.read_name("Player 2", [("Player 1", name1)])
        return name1, name2

    # ---- the battle
    def reset_scene(self):
        self.state = ["idle", "idle"]
        self.offset = [0, 0]
        self.flash = [False, False]
        self.effects = []
        self.banner = ""
        self.hint = []
        self.menu = None
        self.sync_bars()

    def battle(self, duel):
        self.duel = duel
        duel.new_game()
        self.reset_scene()
        a, b = duel.fighters[0].name, duel.fighters[1].name
        self.say("-" * 30, "dim")
        self.say(f"The duel between {a} and {b} begins!", "warn")

        while duel.outcome() == "ongoing":
            self.banner = f"Night {duel.night}: choose your moves"
            moves = ["E", "E"]
            i = 0
            while i < 2:
                f = duel.fighters[i]
                if duel.must_skip(i):
                    self.say(f"{f.name} has no more energy. Skipping turn...", "bad")
                    self.banner = f"{f.name} is out of energy!"
                    self.frame(900)
                else:
                    moves[i] = self.choose_move(i)
                    self.say(f"{f.name} is ready.", "dim")
                i += 1
            self.resolve(moves)
            if duel.outcome() == "ongoing" and duel.rest_due:
                self.rest_scene()

        self.finish()

    def resolve(self, moves):
        d = self.duel
        n = [f.name for f in d.fighters]
        self.banner = (f"{n[0]}: {MOVES[moves[0]].name}   vs   "
                       f"{n[1]}: {MOVES[moves[1]].name}")
        k = 0
        while k < 2:
            if moves[k] == "C":
                self.state[k] = "bat"
            k += 1
        self.frame(900)

        report = d.play_round(moves[0], moves[1])
        i = 0
        while i < 2:
            key = report.moves[i]
            mv = MOVES[key]
            t = 1 - i
            if mv.damage > 0:
                self.say(f"{n[i]} uses {mv.name} (-{mv.cost} EN)", "text")
                self.projectile(i, key)
                if report.negated[i]:
                    self.popup(t, "Dodged!", "warn")
                    self.say(f"{n[t]} dodged it!", "warn")
                else:
                    self.hit_flash(t)
                    self.popup(t, f"-{mv.damage}", "bad")
                    self.say(f"{n[t]} took {mv.damage} damage.", "bad")
                    if mv.heal:
                        self.popup(i, f"+{mv.heal}", "good")
                        self.say(f"{n[i]} drained {mv.heal} health.", "good")
            elif key == "C":
                self.say(f"{n[i]} morphs into a bat (-{mv.cost} EN)", "text")
            elif key == "E":
                self.say(f"{n[i]} does nothing.", "dim")
            i += 1

        self.tween()
        i = 0
        while i < 2:
            self.state[i] = "ko" if d.fighters[i].health <= 0 else "idle"
            i += 1
        self.banner = ""
        if d.outcome() == "ongoing":
            self.wait_key()

    def rest_scene(self):
        d = self.duel
        self.banner = "Dawn approaches... both spawns retreat to their coffins"
        self.state = ["rest", "rest"]
        self.frame(700)
        for r in d.rest():
            name = d.fighters[r.index].name
            how = "a complete rest" if r.full else "only a partial rest"
            self.say(f"{name} takes {how}: +{r.heal} HP, +{r.energy} EN",
                     "good" if r.full else "warn")
        self.tween(16)
        self.wait_key()
        self.state = ["idle", "idle"]
        self.banner = ""

    def finish(self):
        d = self.duel
        result = d.outcome()
        a, b = d.fighters[0].name, d.fighters[1].name
        if result == "draw":
            self.banner = "Draw! Nobody ascends to a Vampire Lord..."
            self.say("Draw! Both spawns fall.", "warn")
        elif result == "p1":
            self.banner = f"{a} wins! {a} ascends to a Vampire Lord!"
            self.say(f"{a} ascends to a Vampire Lord!", "good")
        else:
            self.banner = f"{b} wins! {b} ascends to a Vampire Lord!"
            self.say(f"{b} ascends to a Vampire Lord!", "good")


# ---------------------------------------------------------------- entry
def run(stdscr):
    ui = Screen(stdscr)
    ui.setup_colors()
    name1, name2 = ui.names_screen()
    duel = Duel(name1, name2)
    again = True
    while again:
        ui.battle(duel)
        again = ui.ask_play_again()


def main():
    locale.setlocale(locale.LC_ALL, "")
    encoding = (locale.getpreferredencoding(False) or "").lower()
    init_glyphs("utf" in encoding)
    os.environ.setdefault("ESCDELAY", "25")
    try:
        curses.wrapper(run)
    except (QuitGame, KeyboardInterrupt):
        return
