"""Things for the board by the door that only S3 Chapter 10 needs: paint and smears, a ladybird, a pushing hand, a ladder, kitchen things, and what holds eggs without a box."""
# ruff: noqa: E501
from math import cos, sin

from landing import CREAM, DARK, INK, WOOD
from market import board

HENS, DUCKS, GEESE = '#e59a4a', '#5f97c9', '#a9a39a'
BROWN, WHITE = '#c98a57', '#fffdf7'
SKIN = '#f1c9a5'


def painted_egg(x, y, k=1.0, colour=HENS):
    """An egg of paint, 27 x 35 times k, as Mina puts it on the board."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><path d="M0 -17.5 C8 -17.5 13.5 -4 13.5 4 C13.5 12 8 17.5 0 17.5 C-8 17.5 -13.5 12 -13.5 4 C-13.5 -4 -8 -17.5 0 -17.5 Z" fill="{colour}" stroke="{INK}" stroke-width="1.6"/>'
            '<path d="M-6 -3 Q-4 -10 1 -11" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" opacity=".7"/></g>')


def smear(s, x, y, wide, high, colour, seed=1):
    """Wet paint after many fingers: broad strokes that run into each other. Nobody can count them, and that is their job."""
    for i in range(22):
        a, b, c = sin(i * 7.3 + seed), cos(i * 4.1 + seed * 2), sin(i * 2.7 + seed * 5)
        px, py = x + (wide - 80) * i / 21, y + high * .3 * a
        s.path(f'M{px:.0f} {py:.0f} q{24 + 10 * b:.0f} {20 * c:.0f} {44 + 10 * c:.0f} {10 * b:.0f} t{18 + 8 * a:.0f} {-12 * c:.0f}', stroke=colour, width=round(24 + 7 * b, 1), opacity=0, extra=f'stroke-linecap="round" stroke-opacity="{.4 + .25 * abs(c):.2f}"')


def paper(s, *where, **more):
    """The board of figs/market.py as a sheet of white paper with no wooden frame, for what the child draws at home."""
    n = len(s.body)
    b = board(s, *where, **more)
    s.body[n] = s.body[n].replace('#fdf6e6', '#ffffff').replace(WOOD, '#b9b3a4').replace('stroke-width="11"', 'stroke-width="2"')
    s.body[n + 1] = ''
    return b


def finger(x, y, turn=0, k=1.0, paint=None):
    """A hand with one long finger. Its tip is at (x, y). With turn 0 the finger points to the left, and turn goes with the clock. paint: the colour on its tip."""
    dab = f'<path d="M16 -8 H9 Q0 -8 0 0 Q0 8 9 8 H16 Z" fill="{paint}"/>' if paint else ''
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"><path d="M9 -8 H46 Q52 -22 64 -20 L92 -18 V24 H56 Q46 22 46 8 H9 Q0 8 0 0 Q0 -8 9 -8 Z" fill="{SKIN}"/>{dab}'
            '<path d="M48 8 H64 M50 16 H64" fill="none" stroke-width="1.8"/><path d="M92 -22 H118 V28 H92 Z" fill="#8fb39a"/></g>')


def ladybird(x, y, k=1.0, look=1, turn=0, flying=False):
    """A ladybird from the side, 40 x 26 times k; she stands at (x, y). With look -1 and turn 90 she climbs up the right side of a bar."""
    wings = ('<path d="M0 -20 Q-26 -50 -44 -38 Q-34 -18 -4 -16 Z" fill="#e6eef2" stroke-width="1.6"/><path d="M2 -20 Q-8 -52 8 -56 Q22 -40 8 -17 Z" fill="#d6352b"/>' if flying else '')
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k * look} {k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M-10 -5 L-14 0 M0 -5 V0 M9 -5 L12 0" stroke-width="2.8" fill="none"/>'
            f'<path d="M10 -6 Q10 -18 18 -17 Q26 -14 24 -5 Z" fill="{INK}"/><path d="M21 -16 Q24 -23 29 -23" fill="none" stroke-width="2"/><circle cx="21" cy="-11" r="2.2" fill="#fff" stroke="none"/>{wings}'
            '<path d="M-20 -4 Q-19 -26 0 -26 Q15 -25 16 -4 Z" fill="#d6352b"/><g fill="#26241f" stroke="none"><circle cx="-10" cy="-12" r="3.6"/><circle cx="0" cy="-19" r="3.4"/><circle cx="6" cy="-9" r="3.6"/></g></g>')


def crumb(x, y, k=1.0, turn=0):
    return f'<path transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k} {k * .8:.2f})" d="M-9 2 L-6 -7 L2 -9 L9 -3 L7 6 L-3 8 Z" fill="#e0b063" stroke="#7d5524" stroke-width="2" stroke-linejoin="round"/>'


def chair(x, y, h=60):
    """A stool from the side, h high, so that one can stand on it. (x, y) is the middle between its feet."""
    return (f'<g stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round"><path d="M{x - 24} {y} L{x - 18} {y - h + 8} M{x + 24} {y} L{x + 18} {y - h + 8} M{x - 21} {y - h * .4} H{x + 21}" stroke-width="7" fill="none"/>'
            f'<rect x="{x - 32}" y="{y - h}" width="64" height="11" rx="3" fill="#c79a63"/></g>')


def spoon(x, y, k=1.0, turn=0):
    """A spoon, 120 long times k, with its middle at (x, y); the bowl is at the top."""
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" fill="#cfd6da" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"><path d="M-4 -18 L-5 54 Q0 62 5 54 L4 -18 Z"/><ellipse cx="0" cy="-38" rx="14" ry="21"/></g>'


def fork(x, y, k=1.0, turn=0):
    """A fork, 120 long times k, with its middle at (x, y); the prongs are at the top."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" fill="#cfd6da" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round">'
            '<path d="M-13 -58 H-8 V-36 H-3 V-58 H3 V-36 H8 V-58 H13 V-32 Q13 -18 4 -14 L5 54 Q0 62 -5 54 L-4 -14 Q-13 -18 -13 -32 Z"/></g>')


def cup(x, y, k=1.0, colour='#c96a5b'):
    """A cup with a handle, 64 x 50 times k; it stands at (x, y)."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"><path d="M24 -38 q20 -2 18 14 q-3 14 -22 14" fill="none" stroke-width="7"/><path d="M24 -38 q20 -2 18 14 q-3 14 -22 14" fill="none" stroke="{colour}" stroke-width="3"/>'
            f'<path d="M-26 -48 H26 Q27 -12 14 0 H-14 Q-27 -12 -26 -48 Z" fill="{colour}"/><path d="M-26 -36 H26" stroke="{CREAM}" stroke-width="4"/></g>')


def button(x, y, k=1.0, colour='#3f8f74'):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{INK}" stroke-width="2.2"><circle r="15" fill="{colour}"/><circle r="10.5" fill="none" stroke-width="1.4"/>'
            '<g fill="#fff" stroke-width="1.2"><circle cx="-3.6" cy="-3.6" r="2"/><circle cx="3.6" cy="-3.6" r="2"/><circle cx="-3.6" cy="3.6" r="2"/><circle cx="3.6" cy="3.6" r="2"/></g></g>')


def ladder(s, x, y, rungs, unit, wide=92, top=None):
    """A ladder seen from the front. rungs: the numbers at which a rung sits, and each one is at y - number * unit."""
    top = top or max(rungs)
    for side in (x, x + wide):
        s.line(side, y + 12, side, y - top * unit - 20, DARK, 11)
        s.line(side, y + 12, side, y - top * unit - 20, '#c79a63', 7)
    for n in rungs:
        s.line(x, y - n * unit, x + wide, y - n * unit, DARK, 11)
        s.line(x, y - n * unit, x + wide, y - n * unit, '#dcb47c', 7)


def six(draw_egg, k, rows=(3, 3)):
    """Six eggs that look out of something round: one row behind and one in front."""
    out, n = '', 0
    for r, row in enumerate(rows):
        for i in range(row):
            out += draw_egg((i - (row - 1) / 2) * 27 * k, (r - 1) * 19 * k, k, 'plain')
            n += 1
    assert n == 6
    return out


def holder(kind, x, y, eggs, k=1.0):
    """What the last four customers had: a hat, a boot, a teapot or a flower pot, 110 wide times k, and it stands at (x, y). eggs: SVG of the eggs, drawn from the opening."""
    ink = f'stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"'
    behind, front, mouth = dict(
        hat=('<ellipse cx="0" cy="-50" rx="46" ry="13" fill="#3a3340"/>', '<path d="M-46 -50 L-38 -6 Q0 8 38 -6 L46 -50 Q0 -26 -46 -50 Z" fill="#6d5a86"/><path d="M-45 -46 Q-62 -44 -66 -56 Q-56 -62 -46 -54 M45 -46 Q62 -44 66 -56 Q56 -62 46 -54" fill="#6d5a86"/><path d="M-42 -28 Q0 -8 42 -28" fill="none" stroke="#f2c230" stroke-width="7"/>', -54),
        boot=('<ellipse cx="-4" cy="-66" rx="42" ry="11" fill="#33261a"/>', '<path d="M-46 -66 L-42 -4 H56 Q62 -32 36 -36 L38 -66 Q-4 -46 -46 -66 Z" fill="#8a5a33"/><path d="M-43 -6 H58 V4 H-43 Z" fill="#33261a"/>', -70),
        pot=('<ellipse cx="0" cy="-56" rx="46" ry="12" fill="#5b2f1c"/>', '<path d="M-38 -44 L-28 0 H28 L38 -44 Z" fill="#c8693f"/><path d="M-50 -58 L-46 -38 H46 L50 -58 Q0 -34 -50 -58 Z" fill="#d9794c"/>', -60),
        teapot=('<ellipse cx="0" cy="-54" rx="40" ry="11" fill="#1e3b38"/>', '<path d="M-40 -54 Q-58 -22 -32 0 H32 Q58 -22 40 -54 Q0 -34 -40 -54 Z" fill="#4c9a8f"/><path d="M44 -40 Q62 -40 70 -62 L80 -58 Q74 -18 48 -18 Z" fill="#4c9a8f"/><path d="M-46 -42 Q-74 -46 -70 -22 Q-66 -6 -44 -12" fill="none" stroke-width="8"/>', -58))[kind]
    return f'<g transform="translate({x} {y}) scale({k})" {ink}>{behind}<g transform="translate(0 {mouth})">{eggs}</g>{front}</g>'


def pot(x, y, k=1.0, colour=HENS):
    """An empty pot of paint that lies on its side, with the brush beside it, 190 x 90 times k. (x, y) is the middle below it."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"><path d="M-84 -66 H-20 V0 H-84 Z" fill="#b9c2c6"/><ellipse cx="-84" cy="-33" rx="13" ry="33" fill="#b9c2c6"/>'
            f'<ellipse cx="-20" cy="-33" rx="15" ry="33" fill="#69747a"/><ellipse cx="-17" cy="-33" rx="9" ry="24" fill="#4c565b"/><path d="M-20 -66 Q28 -60 8 -6" fill="none"/><path d="M-9 -12 q20 2 22 12 h-26 q-6 -8 4 -12 Z" fill="{colour}"/>'
            f'<path d="M30 -10 L88 -26 l3 9 L33 0 Z" fill="#c79a63"/><path d="M88 -28 l14 -5 l6 16 l-14 6 Z" fill="#8d979c"/><path d="M102 -33 Q128 -42 132 -24 Q124 -14 108 -17 Z" fill="{colour}"/></g>')
