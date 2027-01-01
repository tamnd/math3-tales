"""The things of S4 Chapter 1 that figs/lighthouse.py does not have: glasses with buttons, the counter at the front door, sugar in boxes, the rope with a red peg.

A function that returns SVG is for s.add(...), and a function whose first parameter is s draws on that Sheet. k is a scale.
"""
# ruff: noqa: E501
from math import cos, pi, sin

from landing import CREAM, GOLD, INK, rope
from lighthouse import BRASS, RED

THIN = '\u2009'


def big(n):
    """A number as the tales write it: four digits together, and from 10 000 on a thin space between the groups."""
    return str(n) if n < 10000 else f'{n:,}'.replace(',', THIN)


def group(x, y, k, body, turn=0):
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">{body}</g>'


# ---- glasses and brass buttons
def button(x, y, r=12):
    """One brass button from the front."""
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GOLD}" stroke="#7a5a1c" stroke-width="{r * .15:.1f}"/><circle cx="{x}" cy="{y}" r="{r * .68:.1f}" fill="none" stroke="#a97e22" stroke-width="{r * .1:.1f}"/>'
            + ''.join(f'<circle cx="{x + u * r * .24:.1f}" cy="{y + v * r * .24:.1f}" r="{r * .11:.1f}" fill="#5b4327"/>' for u in (-1, 1) for v in (-1, 1)))


def glass(x, y, n, k=1.0):
    """A glass with n buttons, 0 to 10, and each of them can be counted. Its foot stands at (x, y); it is 96 k wide and 122 k high."""
    assert 0 <= n <= 10
    body = '<path d="M-48 -122 L-40 -6 Q-39 0 -33 0 H33 Q39 0 40 -6 L48 -122" fill="#e8f3f5" stroke="none"/><path d="M-40 -104 L-36 -60" stroke="#fff" stroke-width="5"/>'
    for i in range(n):
        row, place = divmod(i, 3)
        body += button((place - (min(3, n - row * 3) - 1) / 2) * 25.5, -18 - row * 25, 12)
    body += '<path d="M-48 -122 L-40 -6 Q-39 0 -33 0 H33 Q39 0 40 -6 L48 -122" fill="none" stroke-width="3"/><ellipse cy="-122" rx="48" ry="7" fill="none" stroke-width="3"/>'
    return group(x, y, k, body)


# ---- the counter at the front door
def wheel(x, y, digit, shift=0.0, k=1.0, paint='#fffdf7'):
    """One wheel of the counter behind its little window, 52 x 68 times k, with the middle at (x, y). shift 0 to 1: the wheel is on its way to the next digit, which comes up from below."""
    num = lambda d, v: f'<text x="26" y="{v:.1f}" font-size="50" font-weight="600" text-anchor="middle" fill="{INK}" stroke="none">{d}</text>'     # noqa: E731
    step = 62
    inside = f'<rect width="52" height="68" fill="{paint}" stroke="none"/>' + num(digit, 52 - shift * step) + (num((digit + 1) % 10, 52 + step - shift * step) if shift else '')
    if shift:
        inside += f'<path d="M0 {68 - shift * step + 2:.1f} H52" stroke="#c9bfa8" stroke-width="2"/>'
    return f'<svg x="{x - 26 * k:.1f}" y="{y - 34 * k:.1f}" width="{52 * k:.1f}" height="{68 * k:.1f}" viewBox="0 0 52 68">{inside}</svg>' + f'<rect x="{x - 26 * k:.1f}" y="{y - 34 * k:.1f}" width="{52 * k:.1f}" height="{68 * k:.1f}" rx="{5 * k:.1f}" fill="none" stroke="{INK}" stroke-width="{3 * k:.1f}"/>'


def counter(s, x, y, n, k=1.0, wheels=6, turning=None, paint=None):
    """The brass counter with its wheels, its upper left corner at (x, y): it is 64 * wheels + 28 wide and 104 high, times k. turning: {place from the right: shift}. paint: {place: colour}.
    Returns where the wheel of a place is, 0 for the ones."""
    digits = f'{n:0{wheels}d}'
    assert len(digits) == wheels
    s.add(group(x, y, k, f'<rect width="{64 * wheels + 28}" height="104" rx="14" fill="{BRASS}" stroke-width="3"/>' + ''.join(f'<circle cx="{u}" cy="{v}" r="3.4" fill="#8a6420" stroke="none"/>' for u in (12, 64 * wheels + 16) for v in (12, 92))))
    at = lambda place: (x + k * (46 + 64 * (wheels - 1 - place)), y + k * 52)      # noqa: E731
    for i, d in enumerate(digits):
        place = wheels - 1 - i
        s.add(wheel(*at(place), int(d), (turning or {}).get(place, 0), k, (paint or {}).get(place, '#fffdf7')))
    return at


# ---- sugar: lumps of 1 cm in boxes of 10 cm, in a corner of 1 m
SUGAR, BOX = ('#ffffff', '#eceff2', '#d9dfe5'), ('#8fbadb', '#6d9ec6', '#5686b0')
SLOPE = (cos(pi / 6), sin(pi / 6))


def corner(x, y, u):
    """Places in a corner of a room: point(i, j, h) is i to the right along one wall, j to the left along the other wall, and h up. u: the length of one."""
    return lambda i, j, h: (round(x + (i - j) * u * SLOPE[0], 1), round(y + (i + j) * u * SLOPE[1] - h * u, 1))


def block(s, point, low, size, tints=BOX, edge=INK, width=1.0, outline=2.2):
    """A block of little cubes from the corner low = (i, j, h), size = (a, b, c) cubes long. One sees its top and its two front faces, and each line between two cubes."""
    (i, j, h), (a, b, c) = low, size
    faces = (([(i, j, h + c), (i + a, j, h + c), (i + a, j + b, h + c), (i, j + b, h + c)], tints[0]),
             ([(i, j + b, h + c), (i + a, j + b, h + c), (i + a, j + b, h), (i, j + b, h)], tints[1]),
             ([(i + a, j, h + c), (i + a, j + b, h + c), (i + a, j + b, h), (i + a, j, h)], tints[2]))
    for shape, colour in faces:
        s.poly([point(*p) for p in shape], fill=colour, stroke=edge, width=outline)
    run = lambda p, q: s.line(*point(*p), *point(*q), edge, width)                # noqa: E731
    if width:
        for t in range(1, a):
            run((i + t, j, h + c), (i + t, j + b, h + c))
            run((i + t, j + b, h + c), (i + t, j + b, h))
        for t in range(1, b):
            run((i, j + t, h + c), (i + a, j + t, h + c))
            run((i + a, j + t, h + c), (i + a, j + t, h))
        for t in range(1, c):
            run((i, j + b, h + t), (i + a, j + b, h + t))
            run((i + a, j, h + t), (i + a, j + b, h + t))


def walls(s, point, far=14, high=14, left='#f6ead0', right='#efe0c0', floor='#dcb98a'):
    """The two walls and the floor of the corner, over the whole sheet."""
    s.rect(0, 0, s.w, s.h, floor)
    s.poly([point(0, 0, 0), point(far, 0, 0), point(far, 0, high), point(0, 0, high)], fill=right)
    s.poly([point(0, 0, 0), point(0, far, 0), point(0, far, high), point(0, 0, high)], fill=left)
    for p in ((far, 0, 0), (0, far, 0), (0, 0, high)):
        s.line(*point(0, 0, 0), *point(*p), '#b79a6a', 2)


def sticks(s, point, long=10, which='ijh', width=9):
    """The three sticks of one metre that stand in the corner, each with ten parts in red and white."""
    for axis, name in enumerate('ijh'):
        if name not in which:
            continue
        on = lambda t, a=axis: point(*[t if n == a else 0 for n in range(3)])      # noqa: E731
        s.line(*on(0), *on(long), INK, width + 3)
        for t in range(10):
            s.line(*on(long * t / 10), *on(long * (t + 1) / 10), RED if t % 2 == 0 else '#fff', width)


# ---- the rope with the red peg
def peg(x, y, k=1.0, colour=RED, side=1):
    """A clothes peg that holds the rope at (x, y). Its two ends point to the side: 1 is the right, -1 the left. The tip of its mouth is exactly at the height y."""
    return f'<g transform="translate({x} {y}) scale({k * side} {k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M-10 -8 H34 L62 -13 V-3 L34 -1 H-10 Z" fill="{colour}"/><path d="M-10 8 H34 L62 13 V3 L34 1 H-10 Z" fill="{colour}"/><path d="M22 -10 V10" stroke="#777" stroke-width="5"/></g>'


def knot_rope(s, x, top, step, spaces=10, k=1.0, over=0):
    """A rope that hangs from (x, top) with a knot at each end of its equal spaces. Returns where a part of it is: at(0) is the lowest knot, at(10) the highest, at(3.5) in the middle between two."""
    at = lambda t: (x, round(top + step * (spaces - t), 1))                       # noqa: E731
    rope(s, f'M{x} {top - over} V{top + step * spaces + 26}', k)
    for i in range(spaces + 1):
        a, b = at(i)
        s.add(f'<ellipse cx="{a}" cy="{b}" rx="{10 * k:.1f}" ry="{8 * k:.1f}" fill="#e9cf97" stroke="#7a5a2c" stroke-width="{2 * k:.1f}"/><path d="M{a - 7 * k:.1f} {b + 3 * k:.1f} Q{a} {b - 7 * k:.1f} {a + 7 * k:.1f} {b - 2 * k:.1f}" fill="none" stroke="#7a5a2c" stroke-width="{1.8 * k:.1f}"/>')
    return at


def card(s, x, y, words, size=26, colour=CREAM, side=1):
    """A card of cardboard on a string that goes to the rope at (x, y). side 1: it hangs at the right of the rope, -1 at the left."""
    w = (len(words) * .56 + 1.1) * size
    a = x + 22 if side == 1 else x - 22 - w
    s.line(x, y, a if side == 1 else a + w, y, '#7a5a2c', 2.4)
    s.rect(round(a, 1), round(y - size * .85, 1), round(w, 1), round(size * 1.7, 1), colour, INK, 2.2, r=5)
    s.text(round(a + w / 2, 1), round(y + size * .36, 1), words, size=size, bold=True)
    return a, w


def mouth(x, y, k, look, high, mood, skin='#f0cba8'):
    """Another mouth for kit.person or guest: 'sad' or 'oh'. high is how high this person is (118 for Oliver, 104 for Alice). It covers the smile, so draw it after the person."""
    hy = -high + 17
    form = f'<path d="M3.5 {hy + 10} q4 -4 7.5 0" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>' if mood == 'sad' else f'<ellipse cx="7.5" cy="{hy + 8}" rx="2.3" ry="3" fill="{INK}"/>'
    return f'<g transform="translate({x} {y}) scale({k * look} {k})"><ellipse cx="7.5" cy="{hy + 7.5}" rx="5.4" ry="3.6" fill="{skin}"/>{form}</g>'


def little_tower(s, x, y, high, half=30, gold=0.0):
    """The lighthouse from outside, small: (x, y) is the middle of its foot. The steps up to the part gold of its height are swept, and that part is golden."""
    edge = lambda f: half * (1 - .25 * f)                                          # noqa: E731
    s.poly([(x - half, y), (x - edge(1), y - high), (x + edge(1), y - high), (x + half, y)], fill='#fff', stroke=INK, width=2.4)
    if gold:
        s.poly([(x - half, y), (x - edge(gold), y - high * gold), (x + edge(gold), y - high * gold), (x + half, y)], fill=GOLD, stroke=INK, width=1.6)
    for i in range(1, 10):
        s.line(x - edge(i / 10) + 4, y - high * i / 10, x - edge(i / 10) + half * .5, y - high * i / 10, INK, 1.6)
    u = half * .5
    s.add(group(x, y - high, 1, f'<rect x="{-half * .95:.1f}" y="-7" width="{half * 1.9:.1f}" height="7" fill="{RED}"/><rect x="{-u}" y="{-half * .95:.1f}" width="{2 * u}" height="{half * .95 - 7:.1f}" fill="#fbdc86"/><path d="M{-u - 5} {-half * .95:.1f} Q0 {-half * 1.9:.1f} {u + 5} {-half * .95:.1f} Z" fill="{RED}"/>'))


def broom(x, y, k=1.0, turn=0):
    """Vesta's broom: (x, y) is where her hand holds it, and the bristles are 74 k below."""
    return group(x, y, k, '<path d="M0 -58 V52" stroke-width="8"/><path d="M0 -58 V52" stroke="#c98f4e" stroke-width="4.5"/><path d="M-9 48 H9 L17 78 H-17 Z" fill="#dcc177"/><path d="M-9 76 L-5 54 M0 76 V54 M9 76 L5 54" stroke="#8d7434" stroke-width="1.5"/>', turn)
