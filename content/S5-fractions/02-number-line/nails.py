"""The things of S5 Chapter 2 that figs/cakes.py does not have: the candle, the star and the wheel that prints it, the long cat, the jug, the clothes peg and a card.

The tales of this chapter import it. All functions return SVG for s.add(...), and a place on the counter comes from at(number) of counter.
"""
# ruff: noqa: E501
from math import cos, pi, radians, sin

from cakes import BRASS, CREAM, DARK, INK, OAK, PAPER_A, RUST, fraction

GLASS, WATER = '#eef7fa', '#8cc3de'
YELLOW, BLUE = '#f4c53a', '#4f86c0'


def candle(x, y, colour=YELLOW, k=1.0):
    """A candle that does not burn, 64 k high. The middle of its foot stands exactly at (x, y)."""
    return (f'<g transform="translate({x:.2f} {y}) scale({k})" stroke="{DARK}" stroke-width="2" stroke-linejoin="round"><path d="M-7 -6 V-52 Q0 -57 7 -52 V-6 Z" fill="{colour}"/>'
            f'<path d="M-7 -38 L7 -46 M-7 -24 L7 -32 M-7 -10 L7 -18" stroke="#fff" stroke-width="3" opacity=".8"/><path d="M0 -55 q-2 -5 1 -9" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/><path d="M-13 0 L-11 -7 H11 L13 0 Z" fill="{BRASS}"/></g>')


def star(x, y, r=10, colour=RUST, line=None):
    """A star with five points and its middle at (x, y)."""
    d = ' '.join(f'{x + r * (1 if i % 2 == 0 else .45) * sin(pi * i / 5):.1f},{y - r * (1 if i % 2 == 0 else .45) * cos(pi * i / 5):.1f}' for i in range(10))
    return f'<polygon points="{d}" fill="{colour}" stroke="{line or colour}" stroke-width="1.5" stroke-linejoin="round"/>'


def wheel(x, y, r, turn=0, handle=True, look=1, h=90):
    """Anton's wheel of wood; it touches the paper at (x, y). turn is in full turns: after each full turn the star is at the bottom again. h: how high the handle is.
    It is drawn true: r is the length of one turn on the paper, divided by 2 pi."""
    a = 2 * pi * turn
    g = ''
    if handle:
        g += f'<path d="M{x:.1f} {y - r:.1f} L{x + look * h * .62:.1f} {y - h:.1f}" stroke="{DARK}" stroke-width="6" stroke-linecap="round"/><path d="M{x + look * h * .43:.1f} {y - h * .74:.1f} L{x + look * h * .62:.1f} {y - h:.1f}" stroke="{RUST}" stroke-width="12" stroke-linecap="round"/>'
    g += f'<circle cx="{x:.1f}" cy="{y - r:.1f}" r="{r:.1f}" fill="{OAK}" stroke="{DARK}" stroke-width="2.6"/><circle cx="{x:.1f}" cy="{y - r:.1f}" r="{r * .16:.1f}" fill="{INK}"/>'
    return g + star(x + r * .62 * -sin(a), y - r + r * .62 * cos(a), r * .36, RUST, CREAM)


def long_cat(x1, x2, y, eyes='shut', k=None):
    """Euclid at full length on the height y. The tip of his nose is exactly at x1 and the tip of his tail exactly at x2."""
    w, side = abs(x2 - x1) / 200, 1 if x2 > x1 else -1
    k = k or w
    g = f'<g transform="translate({x1:.2f} {y}) scale({side * w:.4f} {k:.4f})" stroke-linecap="round" stroke-linejoin="round">'
    g += f'<path d="M140 -9 Q158 -4 172 -6 T196 -6" fill="none" stroke="{INK}" stroke-width="8"/>'
    g += f'<path d="M26 -2 Q22 -34 62 -42 Q112 -52 142 -32 Q160 -16 148 -2 Z" fill="{INK}"/><path d="M108 -3 Q104 -26 128 -27 Q146 -25 145 -6" fill="none" stroke="#5d5a52" stroke-width="2"/>'
    g += f'<path d="M12 -4 h26 M104 -4 h28" stroke="{INK}" stroke-width="8"/><path d="M12 -4 h20" stroke="#5d5a52" stroke-width="1.4"/>'
    g += f'<path d="M12 -34 L14 -54 L26 -42 Z M26 -42 L38 -54 L40 -32 Z" fill="{INK}"/><ellipse cx="23" cy="-25" rx="20" ry="18" fill="{INK}" stroke="#5d5a52" stroke-width="1.6"/>'
    g += '<path d="M0 -22 l7 -4 v8 Z" fill="#e9a9a0"/>'
    if eyes == 'shut':
        g += '<path d="M9 -30 q3.5 4 7 0 M24 -30 q3.5 4 7 0" fill="none" stroke="#fffdf7" stroke-width="2.2"/>'
    else:
        g += '<circle cx="13" cy="-30" r="4.4" fill="#f5d93f"/><circle cx="28" cy="-30" r="4.4" fill="#f5d93f"/><circle cx="12" cy="-30" r="1.9" fill="#111"/><circle cx="27" cy="-30" r="1.9" fill="#111"/>'
    return g + '<path d="M8 -18 q4 4 8 1" fill="none" stroke="#fffdf7" stroke-width="1.5"/></g>'


def jug(x, y, wide, high, n, full, labels=True, size=26):
    """A straight jug of glass for one litre; (x, y) is the left end of its bottom, inside. Its bottom is 0, and the line near its rim is 1, and high is this distance.
    n: the spaces between 0 and 1. full: the water, as a Fraction of the litre."""
    top = y - high
    g = f'<path d="M{x + wide} {top + high * .12:.1f} q{high * .25:.1f} 0 {high * .25:.1f} {high * .3:.1f} t{-high * .25:.1f} {high * .32:.1f}" fill="none" stroke="#7aa9bb" stroke-width="11" stroke-linecap="round"/>'
    g += f'<path d="M{x} {top - 30} L{x - 14} {top - 42} M{x} {top - 30} V{y} H{x + wide} V{top - 36}" fill="none" stroke="#7aa9bb" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><rect x="{x + 2}" y="{top - 34}" width="{wide - 4}" height="{high + 33}" fill="{GLASS}"/>'
    level = float(y - high * full)
    if full:
        g += f'<rect x="{x + 2}" y="{level:.1f}" width="{wide - 4}" height="{y - 2 - level:.1f}" fill="{WATER}"/><path d="M{x + 2} {level:.1f} H{x + wide - 2}" stroke="#2f7aa0" stroke-width="3.4"/>'
    for i in range(n + 1):
        b = y - high * i / n
        g += f'<path d="M{x} {b:.1f} h{wide * (.42 if i in (0, n) else .3):.1f}" stroke="{INK}" stroke-width="{4 if i in (0, n) else 3}"/>'
        if labels and i in (0, n):
            g += f'<text x="{x - 16}" y="{b + size * .36:.1f}" font-size="{size}" font-weight="700" text-anchor="end" fill="{INK}">{i // n}</text>'
    return g


def peg(x, y, colour=RUST, k=1.0, up=False):
    """A clothes peg that sits on a string; the point where it holds is exactly (x, y). It hangs down, or it stands with up=True."""
    return (f'<g transform="translate({x:.2f} {y}) scale({k} {-k if up else k})" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"><path d="M-2 -12 H-8 L-6 2 L-10 40 H-3 L-1 4 Z M2 -12 H8 L6 2 L10 40 H3 L1 4 Z" fill="{colour}"/>'
            '<path d="M-7 8 H7" stroke="#c9ccc9" stroke-width="4"/></g>')


def card(x, y, name, size=26, wide=None):
    """A paper card with a fraction; (x, y) is its middle."""
    w, h = wide or size * 2.1, size * 2.9
    return f'<rect x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="6" fill="{PAPER_A}" stroke="{DARK}" stroke-width="2.2"/>' + fraction(x, y, name, size)


def torn(x, y1, y2, colour=CREAM):
    """An open edge: here the thing goes on, and the picture does not."""
    n = max(3, round((y2 - y1) / 16))
    pts = ''.join(f' L{x + (7 if i % 2 else -7):.1f} {y1 + (y2 - y1) * i / n:.1f}' for i in range(n + 1))
    return f'<path d="M{x + 90} {y1} {pts} L{x + 90} {y2} Z" fill="{colour}"/>'


def hand_of(x, y, k=1.0, look=1, arm=-62, high=118):
    """Where the front hand of Oliver (118) or Alice (104) is, as kit.person draws it."""
    a = radians(arm)
    return x + k * look * (7 + 34 * cos(a)), y + k * (42 - high - 34 * sin(a))
