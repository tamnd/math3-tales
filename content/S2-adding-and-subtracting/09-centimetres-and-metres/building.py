"""The things of the house that William builds: the open room, hands, rulers, planks, string and the long cat.

Each figs.py of the chapter imports them. A function that returns SVG is for s.add(...); a function whose first parameter is s draws on that Sheet.
All lengths come from one scale for each picture, so a thing of 15 centimetres is drawn as 15 of the same steps.
"""
import random
from math import cos, radians, sin

import kit
from lane import CREAM, DARK, GOLD, INK, RED, WOOD, hand_of, willow

BOARD, BOARD_EDGE = '#e0b878', '#8a6238'                 # new wood and its edge
RULER, STRING = '#f6df8f', '#c8321e'                     # the yellow ruler and the red string
OLIVER, WILLIAM = '#2f6f8f', '#5c7f45'                   # the sleeves, as in kit and lane
SPAN = dict(oliver=15, william=24)                       # a hand from the thumb to the little finger, in centimetres


# ---- the place
def site(s, horizon=236, window=None, posts=(), wall='#f1e3c6', floor='#dcc096'):
    """A room of the new house: bare boards, sawdust, posts from the floor to the ceiling, and a hole for a window without glass."""
    s.rect(0, 0, s.w, horizon, wall)
    for y in range(34, horizon, 34):
        s.line(0, y, s.w, y, '#dcc9a2', 2)
    s.rect(0, horizon, s.w, s.h - horizon, floor)
    for i in range(1, 6):
        y = horizon + (s.h - horizon) * (i / 6) ** 1.4
        s.line(0, round(y, 1), s.w, round(y, 1), '#c3a273', 1.6)
    if window:
        x, y, w, h = window
        s.rect(x, y, w, h, '#dff0f4')
        s.path(f'M{x} {y + h * .66:.0f} q{w * .3:.0f} -{h * .2:.0f} {w * .55:.0f} -{h * .03:.0f} t{w * .45:.0f} -{h * .05:.0f} V{y + h} H{x} Z', fill='#b7cf96')
        s.add(willow(x + w * .7, y + h * .8, h * .0042))
        s.rect(x, y, w, h, 'none', BOARD_EDGE, 9)
    for x in posts:
        s.rect(x - 11, 0, 22, horizon + 6, BOARD, BOARD_EDGE, 2.4)
    s.rect(0, horizon - 5, s.w, 8, WOOD)


def sawdust(s, x, y, w=60, seed=3):
    """A flat heap of sawdust under a saw."""
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="{w / 2}" ry="{w * .11:.1f}" fill="#f2dca4"/>')
    chance = random.Random(seed)
    for _ in range(16):
        s.add(f'<circle cx="{x + chance.uniform(-.8, .8) * w:.0f}" cy="{y + chance.uniform(-.14, .14) * w:.0f}" r="2" fill="#f2dca4"/>')


# ---- hands
def kid_hand(who, x, y, k=1.0, look=1, arm=-62):
    """Where the front hand of kit.person(who, x, y, k, look, arm) is: Oliver or Alice."""
    h, a = dict(oliver=118, alice=104)[who], radians(arm)
    return x + k * look * (7 + 34 * cos(a)), y + k * (-h + 42 - 34 * sin(a))


def span(x, y, w, who='oliver', below=True):
    """A hand that is spread as wide as it goes. The thumb begins at x, a little lower, and the tip of the little finger is at (x + w, y).

    The arm comes from below, or from above."""
    sleeve, k = dict(oliver=OLIVER, william=WILLIAM)[who], w / 100
    flip = 1 if below else -1
    fingers = [((38, -25), (41, 4), (44, 36)), ((56, -31), (56, 2), (55, 34)), ((76, -21), (71, 4), (65, 38)), ((93, 2), (84, 22), (71, 46))]
    d = ' '.join(f'M{a[0]} {a[1]} Q{b[0]} {b[1]} {c[0]} {c[1]}' for a, b, c in fingers)
    thumb = 'M10 23 Q20 35 27 51 T46 76'                                         # short and thick, and it begins low at the palm
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.3f} {k * flip:.3f})" stroke-linecap="round" stroke-linejoin="round" fill="none">'
    palm = '<path d="M38 42 H68 L66 78 H42 Z" {}/>'
    g += f'<path d="{d}" stroke="{INK}" stroke-width="14"/><path d="{thumb}" stroke="{INK}" stroke-width="20"/>' + palm.format(f'stroke="{INK}" stroke-width="18"')
    g += f'<path d="{d}" stroke="{kit.SKIN}" stroke-width="9.6"/><path d="{thumb}" stroke="{kit.SKIN}" stroke-width="15.6"/>' + palm.format(f'stroke="{kit.SKIN}" stroke-width="13.4" fill="{kit.SKIN}"')
    g += f'<path d="M5.5 25 Q5 18.5 11 18.5 Q15 19 16 24" stroke="{INK}" stroke-width="1.6"/>'
    g += f'<path d="M36 86 H72 L75 116 H33 Z" fill="{sleeve}" stroke="{INK}" stroke-width="3"/>'
    if who == 'oliver':
        g += '<path d="M36 97 H72 M35 108 H73" stroke="#fff" stroke-width="4"/>'
    else:
        g += '<path d="M36 94 H72" stroke="#3f5a2e" stroke-width="5"/>'
    return g + '</g>'


def spans(s, x, y, count, w, who, numbers=True, size=20):
    """A row of spread hands, one behind the other with no hole, and the number of each hand under it. Returns where the last one ends."""
    for i in range(count):
        s.add(span(x + i * w, y, w, who))
        if numbers:
            s.text(x + (i + .54) * w, y + w * 1.16 + size + 2, str(i + 1), size=size, bold=True)
    return x + count * w


# ---- wood
def board(s, x, y, w, h, grain=True):
    s.rect(x, y, w, h, BOARD, BOARD_EDGE, 2.4, r=2)
    if grain:
        d = ''.join(f'M{a:.0f} {y + h * f:.1f} h{min(46, x + w - a - 6):.0f} ' for f, start in ((.3, 20), (.72, 56))
                    for a in range(int(x + start), int(x + w - 20), 96))
        if d:
            s.path(d, stroke='#c69a5a', width=1.8, opacity=0, extra='stroke-linecap="round"')


def table(s, x, y, w, high, thick=14):
    """A table from the front with its upper left corner at (x, y): w wide and high down to the floor."""
    for a in (x + 8, x + w - 20):
        s.rect(a, y + thick, 12, high - thick, '#b98a50', BOARD_EDGE, 2.2)
    s.rect(x + 14, y + thick, w - 28, thick * .8, '#cda063', BOARD_EDGE, 2)
    board(s, x, y, w, thick, grain=False)


def trestle(s, x, y, high, k=1.0):
    """A wooden support for a plank; the plank lies at y."""
    s.path(f'M{x - 7 * k} {y + 6} L{x - 22 * k} {y + high} M{x + 7 * k} {y + 6} L{x + 22 * k} {y + high} M{x - 15 * k} {y + high * .6:.0f} H{x + 15 * k}',
           stroke=BOARD_EDGE, width=7 * k, opacity=0, extra='stroke-linecap="round"')
    s.rect(x - 20 * k, y, 40 * k, 9, '#b98a50', BOARD_EDGE, 2)


def saw(x, y, k=1.0, turn=0):
    """A hand saw. Its teeth look down and its grip is at (x, y); the blade goes to the left."""
    teeth = ''.join('l-4 6 l-4 -6 ' for _ in range(13))
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="2"'
            f' stroke-linejoin="round"><path d="M4 -16 L-104 2 V10 L4 10 {teeth}" fill="#cfd8dc"/>'
            f'<path d="M0 -20 H22 Q32 -4 24 14 H2 Z M9 -10 V4 H17 Q20 -4 16 -10 Z" fill="#b5651d" fill-rule="evenodd"/></g>')


def card(s, x, y, words, w=96, h=44, size=26, string=False):
    """A sign of cardboard with (x, y) in its middle."""
    if string:
        s.path(f'M{x - w * .36:.0f} {y - h / 2} L{x} {y - h / 2 - 18} L{x + w * .36:.0f} {y - h / 2}', stroke=DARK, width=2, opacity=0)
    s.rect(x - w / 2, y - h / 2, w, h, CREAM, INK, 2.4, r=5)
    s.text(x, y + size * .36, words, size=size, bold=True)


# ---- rulers, pencils, string
def ruler(s, x, y, unit, first, last, h=62, left=False, right=False, zero=14, size=20, start=0, numbers=True):
    """A ruler with its upper edge at y. It shows the marks from first to last, and the mark n stands at x + (n - start) * unit.
    left, right: this end is broken off, half a step before the first mark or after the last one. zero: how much wood is beside a mark at a whole end.
    Returns where the mark n stands."""
    at = lambda n: x + (n - start) * unit                                        # noqa: E731
    a, b = at(first) - (unit * .5 if left else zero), at(last) + (unit * .5 if right else zero)
    shape = [(a, y)] if not left else [(a + 5, y), (a - 4, y + h * .22), (a + 6, y + h * .42), (a - 5, y + h * .63), (a + 4, y + h * .82), (a - 2, y + h)]
    shape += [(a, y + h)] if not left else []
    shape += [(b, y + h), (b, y)] if not right else [
        (b + 3, y + h), (b - 5, y + h * .8), (b + 5, y + h * .6), (b - 4, y + h * .38), (b + 4, y + h * .2), (b - 2, y)]
    s.poly(shape, RULER, INK, 2.4)
    for n in range(first, last + 1):
        s.line(at(n), y + 1, at(n), y + (20 if n % 5 == 0 else 15), INK, 2.6)
        if numbers and (unit >= 24 or n % 5 == 0):
            s.text(at(n), y + 22 + size, str(n), size=size, bold=True)
    return at


def pencil(s, x1, x2, y, h=20, colour='#3f78b5'):
    """A pencil that lies flat with its middle at the height y: its blunt end at x1 and its point at x2."""
    tip = min(34, abs(x2 - x1) * .25) * (1 if x2 > x1 else -1)
    s.poly([(x1, y - h / 2), (x2 - tip, y - h / 2), (x2, y), (x2 - tip, y + h / 2), (x1, y + h / 2)], '#f1d3a0', INK, 2.2)
    s.poly([(x1, y - h / 2), (x2 - tip, y - h / 2), (x2 - tip, y + h / 2), (x1, y + h / 2)], colour, INK, 2.2)
    s.line(x1 + tip * .2, y - h * .16, x2 - tip * 1.2, y - h * .16, '#ffffff', 2)
    s.poly([(x2 - tip * .32, y - h * .16), (x2, y), (x2 - tip * .32, y + h * .16)], INK)


def string(s, d, k=1.0):
    """The red string of William along the SVG path d."""
    s.path(d, stroke='#7d1c10', width=6.4 * k, opacity=0, extra='stroke-linecap="round" stroke-linejoin="round"')
    s.path(d, stroke=STRING, width=4 * k, opacity=0, extra='stroke-linecap="round" stroke-linejoin="round"')


def spoon(x1, x2, y, k=1.0, colour='#cfd8dc'):
    """A spoon that lies flat: the end of its handle at x1 and the end of its bowl at x2."""
    side = 1 if x2 > x1 else -1
    bowl = 46 * k
    return (f'<g stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"><path d="M{x1:.1f} {y - 6 * k:.1f}'
            f' Q{x1 + side * 40 * k:.1f} {y - 9 * k:.1f} {x2 - side * bowl:.1f} {y - 4 * k:.1f} V{y + 4 * k:.1f}'
            f' Q{x1 + side * 40 * k:.1f} {y + 9 * k:.1f} {x1:.1f} {y + 6 * k:.1f} Z" fill="{colour}"/>'
            f'<ellipse cx="{x2 - side * bowl / 2:.1f}" cy="{y:.1f}" rx="{bowl / 2:.1f}" ry="{15 * k:.1f}" fill="{colour}"/><ellipse'
            f' cx="{x2 - side * bowl * .46:.1f}" cy="{y:.1f}" rx="{bowl * .3:.1f}" ry="{9 * k:.1f}" fill="#eef3f5" stroke="none"/>'
            f'</g>')


def finger(x, y, k=1.0, turn=0, who='oliver'):
    """A hand with one finger that points down; the tip of the finger is at (x, y), and the finger is 16 k wide."""
    sleeve = dict(oliver=OLIVER, alice='#d9a41c', william=WILLIAM)[who]
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="2.2"'
            f' stroke-linejoin="round"><path d="M-9 -84 H33 L35 -112 H-11 Z" fill="{sleeve}"/>'
            f'<path d="M-8 -8 Q-8 0 0 0 Q8 0 8 -8 V-36 Q12 -28 18 -30 Q24 -27 27 -31 Q34 -32 33 -42 V-86 H-8 Z" fill="{kit.SKIN}"/>'
            f'<path d="M8 -36 V-50 M18 -31 V-48 M27 -32 V-46" fill="none"/><path d="M-4 -6 Q0 -11 4 -6" fill="none"'
            f' stroke-width="1.6"/></g>')


# ---- the cat, as long as he is
def long_cat(x, y, length, k=1.0, awake=True):
    """Euclid lies on his belly with his nose to the right. From his back to his nose he is length long; the tail does not count.
    (x, y) is the floor under his back end.
    k is how thick he is: with the same k a greater length is the same cat, stretched."""
    b = length
    g = f'<g transform="translate({x:.1f} {y:.1f})" fill="{INK}" stroke-linecap="round" stroke-linejoin="round">'
    g += f'<path d="M{6 * k} {-12 * k} C{-18 * k} {-8 * k} {-22 * k} {-30 * k} {-8 * k} {-40 * k}" fill="none" stroke="{INK}" stroke-width="{6.5 * k}"/>'
    g += (f'<path d="M0 0 Q{-2 * k} {-27 * k} {20 * k} {-27 * k} H{b - 30 * k:.1f} Q{b - 12 * k:.1f} {-26 * k} {b - 12 * k:.1f} 0'
          f' Z"/><path d="M{b - 26 * k:.1f} {-3.4 * k} H{b - 3 * k:.1f} M{b - 34 * k:.1f} {-2 * k} H{b - 8 * k:.1f}"'
          f' stroke="{INK}" stroke-width="{6.5 * k}"/>')
    hx, hy = b - 12 * k, -27 * k
    g += (f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{12 * k}"/><path d="M{hx - 10 * k:.1f} {hy - 5 * k:.1f} L{hx - 9 * k:.1f}'
          f' {hy - 20 * k:.1f} L{hx:.1f} {hy - 10 * k:.1f} Z M{hx + 1 * k:.1f} {hy - 10 * k:.1f} L{hx + 8 * k:.1f}'
          f' {hy - 19 * k:.1f} L{hx + 10 * k:.1f} {hy - 5 * k:.1f} Z"/>')
    if awake:
        g += f'<circle cx="{hx + 4 * k:.1f}" cy="{hy - 1 * k:.1f}" r="{2 * k}" fill="#fffdf7"/>'
    else:
        g += f'<path d="M{hx + 1 * k:.1f} {hy - 1 * k:.1f} q{3 * k} {3 * k} {6 * k} 0" fill="none" stroke="#fffdf7" stroke-width="{1.8 * k}"/>'
    return g + '</g>'


__all__ = ['BOARD', 'BOARD_EDGE', 'CREAM', 'DARK', 'GOLD', 'INK', 'OLIVER', 'RED', 'RULER', 'SPAN', 'STRING', 'WILLIAM',
           'board', 'card', 'finger', 'hand_of', 'kid_hand', 'long_cat', 'pencil', 'ruler', 'saw',
           'sawdust', 'site', 'span', 'spans', 'spoon', 'string', 'table', 'trestle']
