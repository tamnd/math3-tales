"""The things that the pictures of S2, Chapter 12 share.

They are the four animals in squares, tally marks, the graph, the children of the school, the blackboard and the door.

An animal of a graph fills a square of 60 x 60 times k. The votes of the school are in VOTES, so that all tales draw the same numbers.
"""
import re

import kit
from landing import CREAM, DARK, INK, WOOD
from lane import RED, basket, cart, guest, hand_of

VOTES = dict(cat=13, donkey=10, parrot=6, snail=2)
CHILDREN = 31
assert sum(VOTES.values()) == CHILDREN

SLATE, CHALK, PAPER, LINE, START = '#33524a', '#fffdf7', '#fffdf7', '#bfb59c', '#c2410c'
NAMES = {'en': dict(cat='cat', donkey='donkey', parrot='parrot', snail='snail'), 'vi': dict(cat='mèo', donkey='lừa', parrot='vẹt', snail='ốc sên')}


# ---- the animals of the graph
def animal(kind, x, y, k=1.0, fat=1.0):
    """One animal in the middle (x, y) of a square of 60 k. fat > 1 makes it wider."""
    body = dict(
        cat='<path d="M-19 -3 L-20 -25 L-9 -15 Q0 -18 9 -15 L20 -25 L19 -3 Q21 21 0 22 Q-21 21 -19 -3 Z" fill="#26241f"/>'
             '<ellipse cx="-8" cy="1" rx="4.4" ry="5.4" fill="#f2c230"/><ellipse cx="8" cy="1" rx="4.4" ry="5.4" fill="#f2c230"/>'
            '<path d="M-8 -3 V5 M8 -3 V5" stroke="#26241f" stroke-width="2.4"/><path d="M-3 9 H3 L0 12 Z" fill="#e79a8c"/>'
                 '<path d="M-26 8 L-13 10 M-26 15 L-13 13 M26 8 L13 10 M26 15 L13 13" stroke="#8d867a" stroke-width="1.6" stroke-linecap="round"/>',
        donkey='<path d="M-9 -8 Q-21 -18 -17 -28 Q-6 -25 -3 -11 Z M9 -8 Q21 -18 17 -28 Q6 -25 3 -11 Z"'
               ' fill="#8d8a86" stroke="#4d4a46" stroke-width="2"'
               ' stroke-linejoin="round"/><path d="M-12 -9 Q0 -18 12 -9 L10 12 Q10 25 0 25 Q-10 25 -10 12 Z" fill="#a19e99" stroke="#4d4a46" stroke-width="2"/>'
               '<path d="M-5 -13 L0 -3 L5 -13 Z" fill="#4d4a46"/><ellipse cy="17" rx="9.6" ry="7.6" fill="#f0eadc"/>'
                    '<circle cx="-4" cy="16" r="1.7" fill="#3b3a36"/><circle cx="4" cy="16" r="1.7" fill="#3b3a36"/>'
                    '<circle cx="-6" cy="0" r="2.3" fill="#3b3a36"/><circle cx="6" cy="0" r="2.3" fill="#3b3a36"/>',
        parrot='<path d="M-2 14 L-22 27 L-8 22 L-12 28 L8 16 Z" fill="#2f66ad" stroke="#24503a" stroke-width="1.6" stroke-linejoin="round"/>'
             '<path d="M-9 -12 Q-8 -25 5 -25 Q17 -24 16 -10 Q20 15 3 19 Q-14 18 -9 -12 Z" fill="#4f9a55" stroke="#24503a" stroke-width="2"/>'
               '<path d="M14 -19 Q27 -18 23 -4 Q19 -10 13 -9 Z" fill="#f2c230" stroke="#8a6238" stroke-width="1.6" stroke-linejoin="round"/>'
                    '<path d="M-8 -3 Q5 -4 4 13 Q-10 12 -8 -3 Z" fill="#2f7340"/><circle cx="8" cy="-16" r="4" fill="#fff"/>'
                    '<circle cx="9" cy="-16" r="2" fill="#26241f"/>'
               '<path d="M2 19 V25 M8 18 V25" stroke="#8a6238" stroke-width="2.4" stroke-linecap="round"/>',
        snail='<path d="M-24 20 Q-14 12 4 13 Q13 12 14 -2 Q16 -9 21 -6 Q26 -2 22 10 Q19 21 8 21 Z"'
              ' fill="#e6cf9c" stroke="#8a6238" stroke-width="2" stroke-linejoin="round"/><path d="M17 -7 L14 -18 M21 -6 L24 -16" stroke="#8a6238"'
              ' stroke-width="2" stroke-linecap="round"/>'
              '<circle cx="14" cy="-19" r="2.4" fill="#3b3a36"/><circle cx="24" cy="-17" r="2.4" fill="#3b3a36"/>'
                   '<circle cx="-5" cy="-1" r="16" fill="#c98a4b" stroke="#8a6238" stroke-width="2"/>'
              '<path d="M-5 -1 m0 0 q5 -3 5 3 q-2 7 -9 4 q-6 -6 0 -12 q9 -6 14 4"'
              ' fill="none" stroke="#7a4a2b" stroke-width="2.6" stroke-linecap="round"/>')[kind]
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k * fat:.3f} {k:.3f})">{body}</g>'


def half_cat(x, y, k=1.0, side='left'):
    """A cat cut down the middle. (x, y) is the middle of the whole square, and one half of the square stays empty."""
    a, c = (-30, 'l') if side == 'left' else (0, 'r')
    return (f'<defs><clipPath id="half-cat-{c}"><rect x="{a}" y="-30" width="30" height="60"/></clipPath>'
         f'</defs><g transform="translate({x:.1f} {y:.1f}) scale({k})"><g clip-path="url(#half-cat-{c})">{animal("cat", 0, 0)}</g>'
            f'<path d="M0 -20 V24" stroke="{START}" stroke-width="2.4" stroke-dasharray="4 3"/></g>')


# ---- tally marks
def tally(x, y, n, k=1.0, colour=INK, grouped=True):
    """n marks that stand on y. Each fifth lies across the other four; not grouped: all stand, 14 k apart. Each mark is 46 k high."""
    def mark(d):
        return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{5 * k:.1f}" stroke-linecap="round"/>'
    if not grouped:
        return ''.join(mark(f'M{x + 15.5 * i * k:.1f} {y:.1f} l{1.5 * k:.1f} {-46 * k:.1f}') for i in range(n))
    g = ''
    for i in range(n):
        at = x + (i // 5) * 82 * k
        if i % 5 == 4:
            g += mark(f'M{at - 9 * k:.1f} {y - 8 * k:.1f} L{at + 53 * k:.1f} {y - 38 * k:.1f}')
        else:
            g += mark(f'M{at + 14.5 * (i % 5) * k:.1f} {y:.1f} l{1.5 * k:.1f} {-46 * k:.1f}')
    return g


# ---- the graph
def squares(s, x, y, columns, rows, cell, start=True, colour=LINE):
    """Empty squares of one size, and the thick line at the left where each row starts."""
    for i in range(rows + 1):
        s.line(x, y + i * cell, x + columns * cell, y + i * cell, colour, 1.6)
    for j in range(columns + 1):
        s.line(x + j * cell, y, x + j * cell, y + rows * cell, colour, 1.6)
    if start:
        s.line(x, y - 6, x, y + rows * cell + 6, START, 5)


def row(s, kind, n, x, y, cell, half=False):
    """n animals in squares that lie side by side; (x, y) is the upper left corner of the first square. half: half a cat comes last."""
    k = cell / 64
    for i in range(n):
        s.add(animal(kind, x + (i + .5) * cell, y + cell / 2, k))
    if half:
        s.add(half_cat(x + (n + .5) * cell, y + cell / 2, k))


def graph(s, x, y, cell, lang, columns=7, order=('cat', 'donkey', 'parrot', 'snail'), names=True, size=22):
    """The graph of the school with one picture for two children: cat 6 and a half, donkey 5, parrot 3, snail 1."""
    squares(s, x, y, columns, len(order), cell)
    for i, kind in enumerate(order):
        whole, half = divmod(VOTES[kind], 2)
        row(s, kind, whole, x, y + i * cell, cell, half == 1)
        if names:
            s.text(x - 14, y + (i + .5) * cell + 7, NAMES[lang][kind], at='end', size=size)


TITLE = dict(en='Which animal for the door?', vi='Vẽ con gì lên cửa?')
KEY = dict(en='One picture is 2 children.', vi='Một hình là 2 bạn.')


def key(s, x, y, lang, size=22):
    """The sentence under the graph, with an empty square and two children for those who do not read yet: it holds for each animal.

    (x, y) is its middle; it is 400 wide and 56 high."""
    s.rect(x - 200, y - 28, 400, 56, '#fdf3d6', DARK, 2, r=8)
    s.rect(x - 188, y - 18, 36, 36, '#fffdf7', INK, 2)
    s.add(kid(x - 126, y + 23, .58, 3), kid(x - 99, y + 23, .58, 8))
    s.text(x - 78, y + 8, KEY[lang], at='start', size=size)


# ---- the children of the school
COATS = ('#cf4a3c', '#2f66ad', '#5f8f5b', '#8a5aa0', '#d98a2b', '#3d8f8f', '#b0577a', '#6a6f7d')
HAIRS = ('#3a2a20', '#8a5a2b', '#26211f', '#c9973f', '#5a3a28', '#a8492e')
SKINS = ('#f1c9a5', '#dba77b', '#b98058', '#8f5f3f')


def kid(x, y, k=1.0, i=0, hand=False, hat=False, face=True, hold=0):
    """A child of the school from the front, 74 k high; (x, y) is the point between the shoes.

    i chooses coat, hair and skin. hand: one arm is up, to 96 k. hat: the girl with the red pointed hat.
    hold: the arm on this side, 1 is right and -1 left, reaches out so far that the two hands of a pair meet; its size is half of the way in units of k."""
    coat, hair, skin = COATS[(i * 3 + i // 8) % 8], HAIRS[(i * 5 + i // 6) % 6], SKINS[(i * 7 + i // 4) % 4]
    style = i % 5
    if hat:
        coat, hair, skin, style = '#2f66ad', '#26211f', SKINS[0], 1
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><path d="M-5 -2 V-16 M5 -2 V-16" stroke="#4a4a55" stroke-width="6" stroke-linecap="round"/>'
    if style == 1:
        g += f'<path d="M-12 -56 Q-20 -46 -17 -34 M12 -56 Q20 -46 17 -34" fill="none" stroke="{hair}" stroke-width="6" stroke-linecap="round"/>'
    brow = -56 if style != 2 else -50
    if style == 4:
        g += f'<circle cx="0" cy="-77" r="6" fill="{hair}"/>'
    if hand:
        g += (f'<path d="M9 -38 L17 -86" stroke="#fff" stroke-width="10" stroke-linecap="round"/>'
              f'<path d="M9 -38 L17 -86" stroke="{coat}" stroke-width="7.4" stroke-linecap="round"/>'
              f'<circle cx="17.6" cy="-91" r="5.4" fill="{skin}" stroke="#8a6238" stroke-width="1"/>')
    else:
        g += f'<path d="M10 -38 L{f"{hold:.1f} -25" if hold > 0 else "14 -21"}" stroke="{coat}" stroke-width="7" stroke-linecap="round"/>'
    g += (f'<path d="M-10 -38 L{f"{hold:.1f} -25" if hold < 0 else "-14 -21"}" stroke="{coat}" stroke-width="7" stroke-linecap="round"/>'
          f'<path d="M-9 -41 H9 L13 -15 H-13 Z" fill="{coat}" stroke="{coat}" stroke-width="4" stroke-linejoin="round"/>')
    g += (f'<circle cx="0" cy="-58" r="14" fill="{skin}" stroke="#8a6238" stroke-width=".8"/>'
          f'<path d="M-14.6 {brow} C-18 -80 18 -80 14.6 {brow} C8 -64 -6 -66 -14.6 {brow} Z" fill="{hair}"/>')
    if style == 3:
        g += ('<path d="M-15 -62 C-15 -79 15 -79 15 -62 Z" fill="#f2c230" stroke="#8a6238" stroke-width="1.2"/>'
              '<path d="M-16 -62 H17" stroke="#8a6238" stroke-width="3" stroke-linecap="round"/>')
    if hat:
        g += (f'<path d="M-15 -65 L3 -99 L15 -65 Z" fill="{RED}" stroke="#8f2d22" stroke-width="1.6" stroke-linejoin="round"/>'
              f'<circle cx="3" cy="-100" r="5" fill="#fff" stroke="#8f2d22" stroke-width="1.4"/>')
    if face:
        g += (f'<circle cx="-5" cy="-56" r="1.7" fill="{INK}"/><circle cx="5" cy="-56" r="1.7" fill="{INK}"/>'
              f'<path d="M-4 -50.5 q4 3 8 0" fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round"/>')
    return g + '</g>'


# who chose what: the number i of kid for each child of the school, and HAT is the place of the girl with the red hat among the donkey's children
LOOKS = dict(cat=range(40, 53), donkey=range(20, 30), parrot=range(5, 11), snail=(16, 19))
HAT = 1
assert all(len(LOOKS[a]) == VOTES[a] for a in VOTES)


def voter(kind, j, x, y, k=1.0, **more):
    """The child j, from 0 on, of those who chose this animal."""
    return kid(x, y, k, LOOKS[kind][j], hat=kind == 'donkey' and j == HAT, **more)


# ---- where Euclid slept: the graph of Oliver, one picture for one nap
NAPS = dict(tray=8, basket=5, wall=4, cart=3)
assert sum(NAPS.values()) == 20
PLACES = {'en': dict(tray='tray', basket='basket', wall='wall', cart='cart'), 'vi': dict(tray='khay', basket='giỏ', wall='tường', cart='xe')}


def spot(x, y, k=1.0):
    """What Oliver draws for the cat asleep: a round black thing, 36 k wide, that could be many things."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><ellipse rx="18" ry="15.5" fill="#26241f"/>'
            f'<path d="M4 9 Q12 8 13 1" fill="none" stroke="#8d867a" stroke-width="2.4" stroke-linecap="round"/></g>')


def place(kind, x, y, k=1.0):
    """A small picture of a place where Euclid sleeps, about 56 x 44 times k with its middle at (x, y)."""
    if kind == 'tray':
        g = (f'<rect x="-27" y="-18" width="54" height="36" rx="4" fill="{RED}" stroke="{DARK}" stroke-width="2.5"/>'
             f'<rect x="-20" y="-11" width="40" height="22" rx="2" fill="#e8897d"/>')
    elif kind == 'basket':
        g = basket(0, 20, .27)
    elif kind == 'wall':
        g = (''.join(f'<rect x="{a}" y="{b}" width="18" height="12" rx="2" fill="#c9c2b4" stroke="{DARK}" stroke-width="1.8"/>'
                     for a, b in ((-27, 6), (-9, 6), (9, 6), (-18, -6), (0, -6), (-27, -18), (-9, -18), (9, -18))))
    else:
        g = cart(0, 21, .17, donkey=False)
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k})">{g}</g>'


def naps(s, x, y, cell, columns=8):
    """Oliver's graph without a word: eight, five, four and three round things in squares of one size."""
    squares(s, x, y, columns, len(NAPS), cell)
    for i, n in enumerate(NAPS.values()):
        for j in range(n):
            s.add(spot(x + (j + .5) * cell, y + (i + .5) * cell, cell / 50))


def pair(kind, j, x, y, d, k=1.0):
    """The children j and j + 1 of this animal, hand in hand; the middle between them is x, and each stands d from it."""
    return (voter(kind, j, x - d, y, k, hold=d / k) + voter(kind, j + 1, x + d, y, k, hold=-d / k)
            + f'<circle cx="{x:.1f}" cy="{y - 25 * k:.1f}" r="{5.2 * k:.1f}" fill="{SKINS[1]}" stroke="#8a6238" stroke-width="1"/>')


# ---- two kinds of fruit; the apple is in lane
def pear(x, y, k=1.0, half=False):
    clip = '<defs><clipPath id="half-pear"><rect x="-30" y="-30" width="30" height="60"/></clipPath></defs>' if half else ''
    g = (f'<path d="M0 -14 C-7 -14 -7 -5 -11 1 C-20 15 -11 24 0 24 C11 24 20 15 11 1 C7 -5 7 -14 0 -14 Z"'
         f' fill="#c9cf57" stroke="{DARK}" stroke-width="2"/><path d="M0 -14 Q1 -21 6 -25" fill="none" stroke="{DARK}" stroke-width="3"'
         f' stroke-linecap="round"/>')
    if half:
        g = f'<g clip-path="url(#half-pear)">{g}</g><path d="M0 -20 V26" stroke="{START}" stroke-width="2.4" stroke-dasharray="4 3"/>'
    return f'{clip}<g transform="translate({x:.1f} {y:.1f}) scale({k})">{g}</g>'


def banana(x, y, k=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})">'
            f'<path d="M-22 -14 Q-20 16 18 12 Q24 10 22 5 Q-4 6 -14 -17 Q-19 -21 -22 -14 Z"'
            f' fill="#f2c230" stroke="{DARK}" stroke-width="2" stroke-linejoin="round"/></g>')


# ---- the school
def board(s, x, y, w, h, chalk=True):
    """The blackboard in its wooden frame, with a ledge; chalk: a piece lies on it."""
    s.rect(x, y, w, h, SLATE, DARK, 9, r=4)
    s.rect(x - 4, y + h + 3, w + 8, 9, WOOD, DARK, 2)
    if chalk:
        s.rect(x + w - 70, y + h - 3, 22, 7, '#fff', INK, 1)


def door(x, y, k=1.0, kind=None, wall=True):
    """The blue door of the school with its white round place; (x, y) is the middle of its foot. It is 250 k high.

    kind: the animal that is painted in the circle."""
    g = f'<g transform="translate({x} {y}) scale({k})">'
    if wall:
        g += f'<path d="M-96 0 V-172 Q-96 -262 0 -262 Q96 -262 96 -172 V0 Z" fill="#e9dcc0" stroke="{DARK}" stroke-width="3"/>'
    g += (f'<path d="M-76 0 V-170 Q-76 -244 0 -244 Q76 -244 76 -170 V0 Z" fill="#3f78b5" stroke="{DARK}" stroke-width="4"/>'
          f'<path d="M-38 0 V-46 M0 0 V-46 M38 0 V-46" stroke="#2c5688" stroke-width="3"/><path d="M-76 -46 H76" stroke="#2c5688" stroke-width="3"/>')
    g += (f'<circle cx="60" cy="-70" r="6" fill="#f2c230" stroke="{DARK}" stroke-width="2"/>'
          f'<circle cx="0" cy="-140" r="54" fill="#fffdf7" stroke="{DARK}" stroke-width="3"/>')
    return g + (animal(kind, 0, -140, 1.5) if kind else '') + '</g>'


def sheet_of_paper(s, x, y, w, h, pins=True):
    s.rect(x + 5, y + 6, w, h, '#000', r=3, opacity=.12)
    s.rect(x, y, w, h, PAPER, '#a89c80', 2, r=3)
    if pins:
        for a in (x + 14, x + w - 14):
            s.dot(a, y + 13, RED, 5)


def desk(s, x, y, w, h=26):
    """A school desk from the side; (x, y) is the left end of its upper edge."""
    for a in (x + 14, x + w - 14):
        s.line(a, y + 10, a, y + 70, DARK, 8)
    s.rect(x, y, w, h, WOOD, DARK, 2.5, r=4)


def ida(x, y, k=1.0, look=1, arm=34, holds=''):
    """Ida without her chalk. holds: a drawing that lies in her hand, with its own zero there; it is not turned round when she looks left."""
    g, n = re.subn(r'<rect x="[^"]*" y="[^"]*" width="6" height="14" rx="2" fill="#fff"[^>]*/>', '', guest('ida', x, y, k, look, arm))
    assert n == 1
    a, b = hand_of('ida', x, y, k, look, arm)
    return g + (f'<g transform="translate({a:.1f} {b:.1f}) scale({k})">{holds}</g>' if holds else '')


SCISSORS = (f'<g transform="rotate(-38)" stroke="{INK}" stroke-width="1.4"><path d="M4 0 L36 -9 L33 -3 Z M4 0 L36 8 L32 9 Z" fill="#cfd8dc"/>'
            f'<circle cx="-4" cy="-5" r="5" fill="none" stroke="{RED}" stroke-width="3.4"/>'
            f'<circle cx="-4" cy="6" r="5" fill="none" stroke="{RED}" stroke-width="3.4"/></g>')


def cat(x, y, k=1.0, look=1):
    """Euclid."""
    return kit.cat(x, y, k, '#26241f', look)


assert CREAM
