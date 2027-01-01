"""The things of chapter 5 that more than one of its tales needs: rafts, animals, lanterns, fruit, slates, crabs and the kitchen table.

Each figs.py of the chapter loads it with runpy, because the program figs looks for modules only in the folder figs/ of the repository.
A function that returns SVG is for s.add(...). A function whose first parameter is s draws on that Sheet.
"""
# ruff: noqa: E501  (the lines are long for the same reason as in figs.py: they hold SVG)
import kit
from landing import CREAM, DARK, INK, RUST, WOOD, foam, rope

CHALK, SLATE, NIGHT = '#fffdf7', '#3f4a4d', '#2f4560'
OUT = f'stroke="{INK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"'


def at(x, y, k, inside, look=1, turn=0):
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k * look} {k})" {OUT}>{inside}</g>'


# ---- the two rafts and who stands on them
def raft(s, x, y, w, k=1.0):
    """A raft of four logs, its upper left corner at (x, y), w wide and 64 k high. Animals stand on it at y + 44 k."""
    for i in range(4):
        s.rect(x, round(y + 16 * k * i, 1), w, 16 * k, '#c9a06c' if i % 2 else '#d6b384', DARK, 2 * k, r=7 * k)
        s.add(f'<ellipse cx="{x + w - 5 * k:.1f}" cy="{y + 16 * k * i + 8 * k:.1f}" rx="{4 * k}" ry="{6.5 * k}" fill="#ecd2a8" stroke="{DARK}" stroke-width="{1.2 * k}"/>')
    s.add(foam(x + w / 2, y + 56 * k, w / 2))


def sheep(x, y, k=1.0, look=1):
    """A sheep with a dark face, about 60 k wide; its feet stand at (x, y)."""
    wool = ''.join(f'<circle cx="{a}" cy="{b}" r="{r}"/>' for a, b, r in ((-16, -26, 12), (-14, -38, 11), (0, -43, 12), (12, -36, 12), (11, -24, 11), (-3, -22, 12)))
    return at(x, y, k, '<path d="M-13 -16 V0 M-4 -14 V0 M6 -14 V0 M14 -16 V0" fill="none" stroke="#3b3a36" stroke-width="4.5"/>'
              f'<g fill="#fffdf7">{wool}</g><g fill="#fffdf7" stroke="none">{wool}</g><path d="M17 -46 Q28 -50 33 -36 Q34 -25 27 -25 Q18 -27 15 -36 Z" fill="#4b4642"/>'
              '<path d="M17 -44 q-9 -1 -10 6 q7 3 11 -2 Z" fill="#4b4642"/><circle cx="25" cy="-39" r="2" fill="#fff" stroke="none"/><path d="M14 -48 q3 -9 10 -4 q5 3 1 7 Z" fill="#fffdf7"/>', look)


def goat(x, y, k=1.0, look=1):
    """A brown goat with two long horns and a beard, about 62 k wide; its feet stand at (x, y). It has no ribbon, so it is not Fifi."""
    return at(x, y, k, '<path d="M-19 -18 V0 M-11 -16 V0 M9 -16 V0 M16 -18 V0" fill="none" stroke="#6b4a2c" stroke-width="4.5"/>'
              '<path d="M-23 -35 Q-4 -41 14 -36 L20 -50 Q32 -56 38 -42 L28 -35 Q26 -20 17 -14 L-19 -14 Q-28 -24 -23 -35 Z" fill="#b5814c"/><path d="M-23 -34 q-7 -4 -6 -12" fill="none" stroke-width="4"/>'
              '<path d="M23 -52 Q16 -70 4 -68 M28 -53 Q24 -74 12 -77" fill="none" stroke="#4b4642" stroke-width="4"/><path d="M33 -37 q1 9 -4 13 q-3 -6 -3 -11 Z" fill="#f4ede0"/>'
              '<path d="M21 -48 q-9 0 -11 6 q7 3 12 -1 Z" fill="#8f6236"/><circle cx="29" cy="-45" r="2" fill="#26241f" stroke="none"/>', look)


ANIMALS = dict(sheep=sheep, goat=goat)


def aboard(s, kinds, x, y, step, k=1.0, look=1):
    """The animals of a list in one row, the first one with its feet at (x, y). Returns where each one stands."""
    places = [(x + step * i, y) for i in range(len(kinds))]
    for kind, (a, b) in zip(kinds, places, strict=True):
        s.add(ANIMALS[kind](a, b, k, look))
    return places


def cabbage(x, y, k=1.0):
    return at(x, y, k, '<circle cy="-11" r="12" fill="#8fbf7f"/><path d="M-11 -9 Q-4 -20 3 -22 M11 -8 Q5 -17 -3 -21 M-8 -2 Q0 -12 9 -3" fill="none" stroke="#4f7d49"/>')


def oar(x, y, length, k=1.0, turn=0):
    """An oar that lies with its blade at the right. (x, y) is the left end."""
    n = length / k
    return at(x, y, k, f'<path d="M0 0 H{n - 44:.1f}" stroke="{DARK}" stroke-width="9"/><path d="M1 0 H{n - 44:.1f}" stroke="#d6b384" stroke-width="5.5"/>'
              f'<path d="M{n - 48:.1f} -4 Q{n - 34:.1f} -12 {n:.1f} -10 V10 Q{n - 34:.1f} 12 {n - 48:.1f} 4 Z" fill="#d6b384" stroke="{DARK}"/>', 1, turn)


def rope_plus(s, x, y, r, k=.8):
    """Two pieces of rope, one from side to side and the other round it: the sign + as Ebba ties it."""
    rope(s, f'M{x - r} {y} H{x + r}', k)
    rope(s, f'M{x} {y - r} V{y + r}', k)


# ---- writing
def slate(s, x, y, w, h, words='', size=44):
    """A slate with a wooden frame, its upper left corner at (x, y), and chalk words in the middle."""
    s.rect(x, y, w, h, SLATE, WOOD, 9, r=8)
    s.rect(x - 4.5, y - 4.5, w + 9, h + 9, 'none', DARK, 1.6, r=11)
    if words:
        s.text(x + w / 2, y + h / 2 + size * .35, words, colour=CHALK, size=size, bold=True)


def label(s, x, y, words, size=34):
    """A paper label with its middle at (x, y)."""
    w, h = size * (.9 + .5 * len(str(words))), size * 1.35
    s.rect(round(x - w / 2, 1), round(y - h / 2, 1), round(w, 1), round(h, 1), CREAM, DARK, 2, r=5)
    s.text(x, y + size * .35, words, size=size, bold=True)


def word(s, x, y, words, size=26):
    """A number that somebody says, in a round white field."""
    s.dot(x, y, RUST, size * .78 + 2.5)
    s.dot(x, y, '#ffffff', size * .78)
    s.text(x, y + size * .35, words, size=size, bold=True)


# ---- lanterns
def lantern(x, y, k=1.0, lit=False, upside=False, opacity=1):
    """A paper lantern, 54 k wide and 82 k high. It stands on (x, y), or with upside it hangs from there as a picture in the water."""
    glow = '<ellipse cy="-36" rx="44" ry="46" fill="#ffe08a" stroke="none" opacity=".38"/>' if lit else ''
    body = '#ffd257' if lit else '#e3a08c'
    g = (glow + f'<path d="M-9 -68 Q0 -92 9 -68" fill="none" stroke-width="2.4"/><ellipse cy="-36" rx="26" ry="29" fill="{body}"/><path d="M-9 -63 Q-17 -36 -9 -9 M9 -63 Q17 -36 9 -9 M0 -64 V-8" fill="none" stroke="#b8501e" stroke-width="1.5"/>'
         '<path d="M-13 -68 H13 V-60 H-13 Z M-13 -12 H13 V-2 H-13 Z" fill="#8a3b2a"/>')
    return f'<g opacity="{opacity}">' + (f'<g transform="translate(0 {2 * y}) scale(1 -1)">{at(x, y, k, g)}</g>' if upside else at(x, y, k, g)) + '</g>'


# ---- the kitchen table and what lies on it
def table(s, lower=8):
    """The round table of "Now you" on a light ground; it fills the sheet."""
    rx, ry = s.w / 2 - 15, s.h / 2 - 35
    s.rect(0, 0, s.w, s.h, '#fbf3e2')
    s.add(f'<ellipse cx="{s.w / 2}" cy="{s.h / 2 + 22 + lower}" rx="{rx}" ry="{ry}" fill="#dcb98a"/><ellipse cx="{s.w / 2}" cy="{s.h / 2 + 22}" rx="{rx}" ry="{ry}" fill="#ecd2a8"/>')


def potato(x, y, k=1.0, turn=0):
    return at(x, y, k, '<path d="M-36 4 C-40 -22 -8 -30 10 -24 S44 -12 38 8 S4 28 -12 24 S-34 22 -36 4 Z" fill="#b98f5e"/><path d="M-14 -6 h5 M10 -10 h5 M4 8 h5 M22 2 h4" stroke-width="2.6"/>', 1, turn)


def spoon(x, y, k=1.0, turn=0):
    return at(x, y, k, '<path d="M-8 0 L60 0" fill="none" stroke="#3b3a36" stroke-width="10"/><path d="M-8 0 L60 0" fill="none" stroke="#c98f4e" stroke-width="6"/><ellipse cx="-28" cy="0" rx="25" ry="15" fill="#c98f4e"/><ellipse cx="-28" cy="0" rx="16" ry="8" fill="#b57a3c" stroke="none"/>', 1, turn)


def lemon(x, y, k=1.0, turn=0):
    """72 k wide and 48 k high, round its middle (x, y)."""
    return at(x, y, k, '<path d="M-36 0 C-28 -4 -24 -24 0 -24 S28 -4 36 0 C28 4 24 24 0 24 S-28 4 -36 0 Z" fill="#edc03e"/><path d="M-14 -10 q6 -6 14 -5" fill="none" stroke="#fff6cf" stroke-width="3.4"/>', 1, turn)


def plum(x, y, k=1.0, turn=0):
    """40 k wide, round its middle (x, y); a seam and a stalk tell it from a ball."""
    return at(x, y, k, '<path d="M0 -20 q-2 -9 5 -13" fill="none" stroke="#6b4a2c" stroke-width="4"/><ellipse rx="21" ry="22" fill="#7b4a91"/><path d="M0 -21 Q-10 0 0 21" fill="none" stroke="#4f2b61"/><path d="M8 -12 q6 5 5 12" fill="none" stroke="#d3b3e0" stroke-width="3.2"/>', 1, turn)


def onion(x, y, k=1.0):
    return at(x, y, k, '<path d="M0 -26 Q-3 -38 3 -46 M0 -26 Q6 -36 12 -40" fill="none" stroke="#7d9a4f" stroke-width="4"/><path d="M0 -28 C6 -20 30 -16 28 4 C26 22 8 24 0 24 S-26 22 -28 4 C-30 -16 -6 -20 0 -28 Z" fill="#d98b4f"/><path d="M0 -26 Q-16 0 0 23 M0 -26 Q16 0 0 23" fill="none" stroke="#a65f2b"/>')


def crab(x, y, k=1.0):
    """A crab from the front, about 74 k wide; it stands on (x, y)."""
    legs = 'M-20 -10 L-34 -4 L-36 0 M-16 -6 L-24 0 M20 -10 L34 -4 L36 0 M16 -6 L24 0'
    return at(x, y, k, f'<path d="{legs}" fill="none" stroke="#a8392b" stroke-width="4"/><path d="M-22 -18 Q-34 -22 -32 -32 M22 -18 Q34 -22 32 -32" fill="none" stroke="#a8392b" stroke-width="4.5"/>'
              '<path d="M-32 -30 Q-44 -38 -34 -50 L-31 -41 L-25 -49 Q-21 -36 -32 -30 Z M32 -30 Q44 -38 34 -50 L31 -41 L25 -49 Q21 -36 32 -30 Z" fill="#dd6a4a"/>'
              '<path d="M-7 -26 V-35 M7 -26 V-35" fill="none" stroke-width="3"/><ellipse cy="-15" rx="25" ry="14" fill="#dd6a4a"/><circle cx="-7" cy="-37" r="4.5" fill="#fff"/><circle cx="7" cy="-37" r="4.5" fill="#fff"/><circle cx="-7" cy="-37" r="1.6" fill="#26241f" stroke="none"/><circle cx="7" cy="-37" r="1.6" fill="#26241f" stroke="none"/><path d="M-6 -11 q6 5 12 0" fill="none"/>')


def bottle(x, y, k=1.0, turn=0):
    """A green bottle with a cork and a rolled letter in it, 46 k wide and 130 k high; it stands on (x, y)."""
    return at(x, y, k, '<path d="M-23 0 V-66 Q-23 -84 -9 -92 V-116 H9 V-92 Q23 -84 23 -66 V0 Q0 6 -23 0 Z" fill="#a9d3b4" fill-opacity=".85"/><path d="M-10 -8 V-72 H10 V-8 Z" fill="#fffaf0"/><path d="M-10 -40 H10" stroke="#cf4a3c" stroke-width="5"/>'
              '<path d="M-8 -116 V-130 H8 V-116 Z" fill="#c98f4e"/><path d="M-16 -62 V-14" stroke="#fff" stroke-width="3.4" opacity=".8"/>', 1, turn)


def cloth(s, x, y, w, h, colour):
    """A kitchen cloth with a striped border."""
    s.rect(x, y, w, h, '#fffdf7', colour, 3, r=6)
    s.rect(x + 9, y + 9, w - 18, h - 18, 'none', colour, 4, r=3)


def finger(x, y, k=1.0, turn=0):
    """A hand that points down; the tip of the finger is at (x, y)."""
    return at(x, y, k, f'<path d="M-6 -4 Q0 4 6 -4 V-30 H20 Q28 -34 26 -48 L22 -72 H-8 Q-16 -60 -14 -46 L-6 -34 Z" fill="{kit.SKIN}"/><path d="M6 -30 V-42 M14 -31 V-42" fill="none" stroke-width="1.6"/>', 1, turn)


def letter(s, x, y, w, h, words='', size=60):
    """A piece of paper that was rolled up in a bottle, its upper left corner at (x, y): two folds and a wavy edge at the right."""
    edge = ''.join(f' q{5 if i % 2 else -5} {h / 8:.1f} 0 {h / 4:.1f}' for i in range(4))
    s.path(f'M{x} {y} H{x + w}{edge} H{x} Z', fill='#fffaf0', stroke=DARK, width=2.2)
    for part in (1 / 3, 2 / 3):
        s.line(round(x + w * part, 1), y + 3, round(x + w * part, 1), y + h - 3, '#e2d3b2', 2)
    if words:
        s.text(x + w / 2, y + h / 2 + size * .35, words, size=size, bold=True)


# ---- a tray, a box of lanterns, and the jetty in the evening
def tray(s, things, x, y, k=1.0, squash=1.0, turn=0):
    """The tray from above, with its middle at (x, y). things: ('lemon' or 'plum', x, y) from the middle of the tray. squash below 1 shows it from the side.

    turn=180 is for a tray that has been turned: the stalks of the plums then point down."""
    w, h = 500 * k, 180 * k * squash
    s.rect(x - w / 2, y - h / 2 + 7, w, h, DARK, r=22)
    s.rect(x - w / 2, y - h / 2, w, h, '#d99a5b', DARK, 2.4, r=22)
    s.rect(x - w / 2 + 12 * k, y - h / 2 + 10 * k, w - 24 * k, h - 20 * k, '#f0cf9f', DARK, 1.4, r=14)
    for kind, a, b in sorted(things, key=lambda thing: thing[2]):
        s.add((lemon if kind == 'lemon' else plum)(x + a * k, y + b * k * squash + 3 * k, k * (.9 if kind == 'lemon' else .92) * (1 if squash == 1 else .9), turn))


def box(s, x, y, k=1.0, lid=True, n=6):
    """The lantern box, 210 wide and 130 high with its lid; its lower left corner is at (x, y)."""
    s.rect(x, y - 112 * k, 210 * k, 112 * k, '#d6b384', DARK, 2.6, r=4)
    for i in (1, 2):
        s.line(x, y - 112 * k + 37 * k * i, x + 210 * k, y - 112 * k + 37 * k * i, DARK, 1.3)
    for a in (0, 194):
        s.rect(x + a * k, y - 112 * k, 16 * k, 112 * k, WOOD, DARK, 1.8)
    if lid:
        s.rect(x - 8 * k, y - 130 * k, 226 * k, 20 * k, WOOD, DARK, 2.6, r=4)
    label(s, x + 105 * k, y - 55 * k, str(n), round(46 * k))


BOARDS, FOOT, WATER, K = 150, 236, 270, .8                              # the jetty, the lower end of a lantern, the surface of the water, the size


def evening(s, calm=True, boards=True):
    s.rect(0, 0, s.w, s.h, '#3b4a6b')
    s.rect(0, 150, s.w, 120, '#56608a')
    for x, y in ((60, 34), (190, 62), (390, 30), (520, 70), (650, 40)):
        s.dot(x, y, '#fff3c4', 2.6)
    s.path(f'M0 {WATER} V226 Q140 196 300 232 T560 226 T700 236 V{WATER} Z', fill='#34465a')
    s.rect(0, WATER, s.w, s.h - WATER, '#2b4a63')
    if calm:
        for x, y, w in ((40, 300, 50), (330, 292, 70), (620, 316, 54), (180, 412, 80), (480, 420, 70)):
            s.line(x, y, x + w, y, '#6f93a8', 1.6)
    else:
        for i, y in enumerate(range(286, s.h - 6, 17)):
            x0 = -30 + 23 * (i % 3)
            s.path(f'M{x0} {y} ' + 'q12 -11 24 0 t24 0 ' * 16, stroke='#86abbd', width=3, opacity=0, extra='stroke-linecap="round" stroke-opacity=".8"')
    if boards:
        s.rect(0, BOARDS, s.w, 13, WOOD, DARK, 1.8)
        for x in (24, 676):
            s.rect(x - 7, BOARDS - 12, 14, 190, DARK, r=2)


def hang(s, row, below=True, above=True):
    """The lanterns of one row, and their mirror pictures in calm water."""
    for x in row:
        if above:
            s.line(x, BOARDS + 12, x, FOOT - 80 * K + 2, INK, 2.2)
            s.add(lantern(x, FOOT, K, lit=True))
        if below:
            s.add(lantern(x, 2 * WATER - FOOT, K, lit=True, upside=True, opacity=.72))
