# ruff: noqa: E501
# Drawings have long lines. The style file allows this for figs.py and for figs/*.py, and this shared module is the same kind of file.
"""The things of chapter 10: the sail loft, the striped sail, pieces of cloth, the corner of a page, prints in the sand and the four solids.

A function that returns SVG is for s.add(...). A function whose first parameter is s draws on that Sheet.
A flat shape is a list of corners, so that a program can count its corners and its sides.
"""
from math import atan2, cos, degrees, hypot, pi, radians, sin

import kit
from landing import INK, boat, lighthouse

WALL, SAND, GRAIN, PRINT, EDGE = '#fbf1dc', '#ecd9ac', '#cdb37a', '#d6bc82', '#a98a4c'
RED, BLUE, YELLOW, GREEN, WHITE, BRASS, SHOW = '#d9614c', '#5b93c4', '#efc64f', '#6fa877', '#ffffff', '#e0a82e', '#c2410c'


# ---- the room
def window(x, y, w=190, h=130, boats=True):
    """The window to the sea, with the lighthouse far away and two boats whose sails have their point at the top."""
    sea = y + h * .62
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#dff0f4"/><rect x="{x}" y="{sea:.0f}" width="{w}" height="{y + h - sea:.0f}" fill="#8fc3d6"/>'
    g += lighthouse(x + 24, sea + 2, .42)
    if boats:
        both_boats = boat('red', x + w * .42, y + h * .86, 0, .62) + boat('blue', x + w * .76, y + h * .82, 0, .54)
        for bent, straight in (('M4 -76 Q46 -46 36 -12 H4 Z', 'M4 -76 L46 -12 H4 Z'), ('M-4 -66 Q-24 -36 -26 -12 H-4 Z', 'M-4 -66 L-28 -12 H-4 Z')):
            assert both_boats.count(bent) == 2                                     # in this chapter the sails of the boats are triangles, so their sides are straight
            both_boats = both_boats.replace(bent, straight)
        g += both_boats
    return g + f'<path d="M{x + w / 2} {y} V{y + h}" stroke="#a97f50" stroke-width="5"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#a97f50" stroke-width="8"/>'


def sand(s, y, x=0, w=700, h=None, lines=True):
    """Raked sand, seen from above, from y down to the end of the picture."""
    h = h or s.h - y
    s.rect(x, y, w, h, SAND)
    if lines:
        for i in range(1, int(h / 26) + 1):
            at = y + i * 26 - 8
            if at < y + h - 4:
                s.path(f'M{x + 8} {at} q{(w - 16) / 8:.0f} -5 {(w - 16) / 4:.0f} 0 t{(w - 16) / 4:.0f} 0 t{(w - 16) / 4:.0f} 0 t{(w - 16) / 4:.0f} 0', stroke='#e0ca96', width=2.5)


def room(s, floor=250, view=(470, 30), boats=True):
    s.rect(0, 0, 700, floor, WALL)
    for x in range(70, 700, 90):
        s.line(x, 0, x, floor, '#f2e3c4', 2)
    if view:
        s.add(window(*view, boats=boats))
    sand(s, floor)
    s.line(0, floor, 700, floor, '#cbb07a', 4)


def table(s, x, y, w, h=70):
    """A table from the side; its top is at y."""
    for a in (x + 16, x + w - 26):
        s.rect(a, y + 8, 12, h - 8, '#8a6238', INK, 1.5)
    s.rect(x, y, w, 13, '#b98f5e', INK, 2, 3)


# ---- flat shapes
def turned(points, turn, x=0, y=0, k=1.0):
    """The points turned by an angle in degrees (with the clock) and moved to (x, y)."""
    a = radians(turn)
    return [(x + k * (p * cos(a) - q * sin(a)), y + k * (p * sin(a) + q * cos(a))) for p, q in points]


def corner_angles(points):
    """The angle at each corner in degrees. A shape with n corners has n sides, because after each side comes one corner."""
    out = []
    for i, (x, y) in enumerate(points):
        (a, b), (c, d) = points[i - 1], points[(i + 1) % len(points)]
        one = degrees(atan2(b - y, a - x) - atan2(d - y, c - x)) % 360
        out.append(round(min(one, 360 - one), 3))
    return out


def side_lengths(points):
    return [round(hypot(x - a, y - b), 3) for (a, b), (x, y) in zip(points, points[1:] + points[:1], strict=True)]


SAIL = [(-88, -92), (88, -92), (0, 104)]                                           # as Oliver hangs it: two corners at the rope, one point down


def sail(s, points, rings=True, k=1.0):
    """The striped sail. The stripes run beside its short side, so one sees how far it is turned."""
    (a, b), (c, d), (e, f) = points
    s.poly(points, '#fffdf6', INK, 2.5)
    for lo, hi in ((.14, .26), (.38, .50)):
        s.poly([(a + (e - a) * lo, b + (f - b) * lo), (c + (e - c) * lo, d + (f - d) * lo), (c + (e - c) * hi, d + (f - d) * hi), (a + (e - a) * hi, b + (f - b) * hi)], '#7fb0cc')
    s.poly(points, 'none', INK, 2.5)
    if rings:
        for x, y in points:
            ring(s, x, y, k)


def ring(s, x, y, k=1.0):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{8 * k:.1f}" fill="#fff" stroke="{INK}" stroke-width="{7 * k:.1f}"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{8 * k:.1f}" fill="none" stroke="{BRASS}" stroke-width="{4.4 * k:.1f}"/>')


def cloth(s, points, colour, seam=True):
    """A piece of cloth with a seam of short stitches inside the edge."""
    s.poly(points, colour, INK, 2.5)
    if seam:
        n = len(points)
        mx, my = sum(p[0] for p in points) / n, sum(p[1] for p in points) / n
        reach = max(hypot(x - mx, y - my) for x, y in points)
        inner = [(mx + (x - mx) * (1 - 13 / reach), my + (y - my) * (1 - 13 / reach)) for x, y in points]
        for (a, b), (c, d) in zip(inner, inner[1:] + inner[:1], strict=True):
            s.line(a, b, c, d, '#ffffff' if colour != WHITE else '#9aa3a8', 2, '6 5')


def checks(s, points, m, n, colour):
    """A square-cornered cloth of m squares by n squares, so that one can count them along each side. The first side of the list has m of them."""
    a, b, c, d = points
    s.poly(points, colour, INK, 2.5)
    thread = '#fff' if colour != WHITE else '#9aa3a8'

    def part(p, q, t):
        return p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t
    for i in range(1, m):
        s.line(*part(a, b, i / m), *part(d, c, i / m), thread, 1.8)
    for j in range(1, n):
        s.line(*part(a, d, j / n), *part(b, c, j / n), thread, 1.8)
    s.poly(points, 'none', INK, 2.5)


def page(s, x, y, turn=0, k=1.0):
    """The torn corner of a page: its one whole corner is at (x, y), and its edges run to the right and down when turn is 0."""
    pts = [(0, 0), (74, 0), (66, 14), (71, 28), (58, 36), (60, 50), (44, 52), (38, 66), (24, 62), (14, 74), (0, 70)]
    s.poly(turned(pts, turn, x, y, k), '#fffdf6', INK, 2)
    for d in (16, 28, 40):
        a, b = turned([(14, d), (52 - d * .5, d)], turn, x, y, k)
        s.line(*a, *b, '#b6b0a2', 2)


def walk(s, points, gap=15, colour=SHOW):
    """The way of a finger round a shape: a dotted line outside its sides with a sharp turn at each corner. It begins and ends at the first corner, where the finger points."""
    n = len(points)
    mx, my = sum(p[0] for p in points) / n, sum(p[1] for p in points) / n
    out = []
    for i, (x, y) in enumerate(points):                                            # move each corner away from the two sides that meet there
        (a, b), (c, d) = points[i - 1], points[(i + 1) % n]
        u, v = hypot(a - x, b - y), hypot(c - x, d - y)
        bx, by = (a - x) / u + (c - x) / v, (b - y) / u + (d - y) / v
        half = radians(corner_angles(points)[i] / 2)
        k = -gap / sin(half) / hypot(bx, by)
        assert bx * (mx - x) + by * (my - y) > 0
        out.append((x + k * bx, y + k * by))
    (sx, sy), (px, py) = out[0], out[-1]
    L = hypot(px - sx, py - sy)
    u, v = (px - sx) / L, (py - sy) / L                                            # from the first corner back along the last side
    ex, ey = sx + 20 * u, sy + 20 * v
    path = f'M{sx:.1f} {sy:.1f} ' + ' '.join(f'L{x:.1f} {y:.1f}' for x, y in out[1:]) + f' L{ex + 16 * u:.1f} {ey + 16 * v:.1f}'
    s.path(path, stroke=colour, width=4.5, opacity=0, extra='stroke-linecap="round" stroke-dasharray="1 9"')
    s.poly([(ex, ey), (ex + 18 * u - 9 * v, ey + 18 * v + 9 * u), (ex + 18 * u + 9 * v, ey + 18 * v - 9 * u)], colour)
    s.add(finger(sx - 8, sy - 2, 78))
    return out


def finger(x, y, turn=0, k=1.0):
    """A hand whose first finger points at (x, y) from below."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"><path d="M-6 6 Q0 -4 6 6 V34 Q10 28 16 32 Q22 28 26 34 Q33 32 33 40 V54 Q33 70 18 72 H4 Q-4 70 -12 56 L-20 44 Q-18 36 -10 42 L-6 46 Z" fill="#f0cba8"/>'
            f'<path d="M4 72 H24 V88 H4 Z" fill="#2f6f8f"/></g>')


# ---- Oliver in the loft
def cap(x, y, k=1.0, turn=0):
    """A white sailor's cap with a blue band. (x, y) is the middle of its band."""
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"><path d="M-17 -5 Q-25 -18 -12 -20 Q2 -25 14 -20 Q25 -17 17 -5 Z" fill="#fff"/>'
            '<path d="M-17 -6 H17 V2 H-17 Z" fill="#3f78b5"/></g>')


def hang(points, pins, x, y, k=1.0):
    """The points as the sail hangs still. One pin: that corner is at (x, y), and the middle of the sail is straight below it.
    Two pins: the side between these two corners is level, its middle is at (x, y), and the rest of the sail is below it."""
    n = len(points)
    mx, my = sum(p[0] for p in points) / n, sum(p[1] for p in points) / n
    px, py = sum(points[i][0] for i in pins) / len(pins), sum(points[i][1] for i in pins) / len(pins)
    if len(pins) == 1:
        turn = 90 - degrees(atan2(my - py, mx - px))
    else:
        (a, b), (c, d) = (points[i] for i in pins)
        turn = -degrees(atan2(d - b, c - a))
        if turned([(mx - px, my - py)], turn)[0][1] < 0:
            turn += 180
    return turned([(a - px, b - py) for a, b in points], turn, x, y, k)


def oliver(x, y, k=1.0, look=1, arm=None):
    """Oliver with the cap on. The feet stand at (x, y)."""
    return kit.person('oliver', x, y, k, look, arm) + cap(x - 1 * k * look, y - 111 * k, .98 * k, -4 * look)


def oliver_bent(x, y, k=1.0):
    """Oliver from the side. He has his back to the right, bends down to the left and looks back through his own legs, so his head hangs upside down."""
    g = f'<g transform="translate({x} {y}) scale({k})" stroke-linecap="round" stroke-linejoin="round">' + shadow(4, 2, 50, 8)
    g += '<path d="M8 -62 L34 -3 h-8" fill="none" stroke="#3d3d47" stroke-width="10"/>'
    g += '<path d="M4 -66 Q-34 -84 -40 -44" fill="none" stroke="#2f6f8f" stroke-width="25"/>'
    g += '<path d="M-16 -87 Q-14 -74 -20 -64 M-31 -80 Q-26 -68 -32 -59 M-47 -66 Q-38 -60 -30 -52" fill="none" stroke="#fff" stroke-width="3" stroke-opacity=".75"/>'
    g += '<path d="M8 -64 L-4 -3 h-8" fill="none" stroke="#4a4a55" stroke-width="11"/><circle cx="8" cy="-64" r="12" fill="#4a4a55"/>'
    g += '<path d="M-38 -50 L-8 -30" stroke="#fbf1dc" stroke-width="10"/><path d="M-38 -50 L-8 -30" stroke="#2f6f8f" stroke-width="7"/><circle cx="-6" cy="-29" r="4.6" fill="#f0cba8"/>'
    g += f'<g transform="translate(-42 -25) scale(1 -1)"><circle r="15.5" fill="#f0cba8"/><path d="M-16.5 3 C-20 -20 12 -26 15.5 -4 C6 -3 -2 -8 -6 -9 C-8 -3 -11 2 -16.5 3 Z" fill="#8a5a2b"/><circle cx="4" cy="-1" r="1.8" fill="{INK}"/><circle cx="11" cy="-1" r="1.8" fill="{INK}"/><path d="M4 6 q4 3.5 7 0" fill="none" stroke="{INK}" stroke-width="1.5"/></g>'
    return g + '</g>'


# ---- the four solids. (x, y) is the middle of the place where the thing stands
def shadow(x, y, rx, ry):
    return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="#8a6f3c" fill-opacity=".30"/>'


def cube(x, y, k=1.0, lid='top'):
    """A wooden crate of 70 k in each direction, seen from above and from the right. lid: the face that is painted red (top, front or side), or None if it is turned away."""
    a, p, q = 70, 30, 24
    face = dict(front='#cfa26b', top='#e8c795', side='#9c7143') | ({lid: {'top': '#e58a76', 'front': '#d9614c', 'side': '#a94636'}[lid]} if lid else {})
    g = shadow(x + 20 * k, y - 4 * k, 66 * k, 13 * k) + f'<g transform="translate({x - 15 * k:.1f} {y}) scale({k})" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round">'
    g += f'<path d="M{-a / 2} 0 V{-a} H{a / 2} V0 Z" fill="{face["front"]}"/><path d="M{-a / 2} {-a} l{p} {-q} h{a} l{-p} {q} Z" fill="{face["top"]}"/><path d="M{a / 2} 0 V{-a} l{p} {-q} V{-q} Z" fill="{face["side"]}"/>'
    g += f'<g fill="none" stroke-width="1.3" stroke-opacity=".6"><path d="M{-a / 2} {-a / 3:.1f} h{a} M{-a / 2} {-2 * a / 3:.1f} h{a}"/><path d="M{a / 2} {-a / 3:.1f} l{p} {-q} M{a / 2} {-2 * a / 3:.1f} l{p} {-q}"/>'
    return g + f'<path d="M{-a / 2 + p / 3:.1f} {-a - q / 3:.1f} h{a} M{-a / 2 + 2 * p / 3:.1f} {-a - 2 * q / 3:.1f} h{a}"/></g></g>'


def wave(x, y, w):
    return f'<path d="M{x} {y} q{w / 8} -9 {w / 4} 0 t{w / 4} 0 t{w / 4} 0 t{w / 4} 0" fill="none" stroke="#fff" stroke-width="4"/>'


def can(x, y, k=1.0):
    """A tin that stands. 64 k wide and 92 k high, with a round lid that one sees from above."""
    r, e, h = 32, 11, 84
    g = shadow(x + 12 * k, y - 2 * k, 48 * k, 13 * k) + f'<g transform="translate({x} {y - e * k:.1f}) scale({k})" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round">'
    g += f'<path d="M{-r} {-h} V0 A{r} {e} 0 0 0 {r} 0 V{-h} Z" fill="#c9ced2"/><path d="M{-r} {-h + 14} V-12 A{r} {e} 0 0 0 {r} -12 V{-h + 14} A{r} {e} 0 0 1 {-r} {-h + 14} Z" fill="#4f86ba" stroke-width="1.4"/>'
    g += f'<path d="M{-r} -34 q8 1 16 8 t16 1 t16 2 t16 -9" fill="none" stroke="#fff" stroke-width="4"/>'
    g += f'<path d="M{r * .45:.1f} {-h + 10} V{e * .88:.1f} A{r} {e} 0 0 0 {r} 0 V{-h} Z" fill="#000" fill-opacity=".20" stroke="none"/><path d="M{-r * .72:.1f} {-h + 9} V{e * .68:.1f} L{-r * .46:.1f} {e * .86:.1f} V{-h + 11} Z" fill="#fff" fill-opacity=".38" stroke="none"/>'
    return g + f'<ellipse cy="{-h}" rx="{r}" ry="{e}" fill="#e9edef"/><ellipse cy="{-h}" rx="{r - 6}" ry="{e - 3}" fill="#d4dade" stroke-width="1.3"/></g>'


def can_lying(x, y, k=1.0):
    """The same tin on its round side. One sees one of its two flat ends at the left."""
    r, e, h = 32, 12, 84
    g = shadow(x + 6 * k, y - 1 * k, 58 * k, 8 * k) + f'<g transform="translate({x - h / 2 * k:.1f} {y - r * k:.1f}) scale({k})" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round">'
    g += f'<path d="M0 {-r} H{h} A{e} {r} 0 0 1 {h} {r} H0 Z" fill="#c9ced2"/><path d="M12 {-r} H{h - 14} A{e} {r} 0 0 1 {h - 14} {r} H12 A{e} {r} 0 0 0 12 {-r} Z" fill="#4f86ba" stroke-width="1.4"/>'
    g += f'<path d="M34 {-r} q-1 8 6 16 t2 16 t2 16 t-8 16" fill="none" stroke="#fff" stroke-width="4"/>'
    g += f'<path d="M0 {r * .45:.1f} H{h + 11} Q{h + 8} {r * .9:.1f} {h} {r} H0 Z" fill="#000" fill-opacity=".20" stroke="none"/><path d="M8 {-r * .74:.1f} H{h + 6} V{-r * .46:.1f} H9 Z" fill="#fff" fill-opacity=".38" stroke="none"/>'
    return g + f'<ellipse rx="{e}" ry="{r}" fill="#e9edef"/><ellipse rx="{e - 3}" ry="{r - 6}" fill="#d4dade" stroke-width="1.3"/></g>'


def ball(x, y, k=1.0, turn=0):
    """A ball of 64 k, red and white, with a light spot at the left and its dark side at the right."""
    r = 32
    g = shadow(x + 9 * k, y - 2 * k, 34 * k, 9 * k) + f'<g transform="translate({x} {y - r * k:.1f}) scale({k})"><g transform="rotate({turn})"><circle r="{r}" fill="#fff"/>'
    g += f'<path d="M-10 -30.4 Q-34 0 -10 30.4 Q12 0 -10 -30.4 Z M14 -28.8 Q24 0 14 28.8 A{r} {r} 0 0 0 14 -28.8 Z" fill="#cf4a3c"/></g>'
    g += f'<path d="M{r * sin(.5):.1f} {-r * cos(.5):.1f} A{r} {r} 0 1 1 {-r * cos(.35):.1f} {r * sin(.35):.1f} A{r * 1.25:.0f} {r * 1.25:.0f} 0 0 0 {r * sin(.5):.1f} {-r * cos(.5):.1f} Z" fill="#000" fill-opacity=".20"/>'
    return g + f'<ellipse cx="-12" cy="-15" rx="8" ry="5.5" transform="rotate(-40 -12 -15)" fill="#fff" fill-opacity=".9"/><circle r="{r}" fill="none" stroke="{INK}" stroke-width="2.4"/></g>'


def cone(x, y, k=1.0):
    """A cone of yellow paper that stands on its round side, 68 k wide and 100 k high."""
    r, e, h = 34, 11, 92
    g = shadow(x + 14 * k, y - 2 * k, 48 * k, 12 * k) + f'<g transform="translate({x} {y - e * k:.1f}) scale({k})" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round">'
    g += f'<path d="M0 {-h} L{-r} 0 A{r} {e} 0 0 0 {r} 0 Z" fill="#f3cf5e"/><path d="M0 {-h} L10 {e * .95:.1f} A{r} {e} 0 0 0 {r} 0 Z" fill="#000" fill-opacity=".20" stroke="none"/><path d="M0 {-h} L-24 {e * .7:.1f} L-16 {e * .88:.1f} Z" fill="#fff" fill-opacity=".45" stroke="none"/>'
    return g + f'<path d="M0 {-h} Q-4 -40 4 {e}" fill="none" stroke-width="1.4"/></g>'


def cone_lying(x, y, k=1.0):
    """The same cone on its side. One sees its flat round face at the right, the point is at the left."""
    g = shadow(x, y - 1 * k, 54 * k, 7 * k) + f'<g transform="translate({x - 48 * k:.1f} {y - 3 * k:.1f}) rotate(-19) scale({k})" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round">'
    g += '<path d="M0 0 L92 -34 A12 34 0 0 1 92 34 Z" fill="#f3cf5e"/><path d="M0 0 L92 12 L92 34 Z" fill="#000" fill-opacity=".20" stroke="none"/><path d="M0 0 L84 -25 L86 -14 Z" fill="#fff" fill-opacity=".45" stroke="none"/>'
    return g + '<ellipse cx="92" rx="12" ry="34" fill="#fae6a6"/></g>'


# ---- prints in the sand, seen from above
def dent(d, extra=''):
    """A print: its upper left edge throws a shadow into it and its lower right edge is light, so that it looks pressed in."""
    name = 'p' + ''.join(c for c in d if c.isalnum())
    return (f'<g {extra}><clipPath id="{name}"><path d="{d}"/></clipPath><path d="{d}" fill="#fbf1d6" transform="translate(3.5 3.5)"/><g clip-path="url(#{name})"><path d="{d}" fill="#b0925a"/><path d="{d}" fill="{PRINT}" transform="translate(7 7)"/></g>'
            f'<path d="{d}" fill="none" stroke="{EDGE}" stroke-width="2" stroke-linejoin="round"/></g>')


def round_path(x, y, rx, ry=None):
    ry = ry or rx
    return f'M{x - rx:.1f} {y:.1f} a{rx} {ry} 0 1 0 {2 * rx} 0 a{rx} {ry} 0 1 0 {-2 * rx} 0 Z'


def print_square(x, y, a=70, turn=0):
    return dent(f'M{x - a / 2} {y - a / 2} h{a} v{a} h{-a} Z', f'transform="rotate({turn} {x} {y})"')


def print_circle(x, y, r=32):
    return dent(round_path(x, y, r))


def print_dot(x, y, r=11):
    return dent(round_path(x, y, r))


def print_stripe(x, y, length, width=84, turn=0):
    return dent(f'M{x} {y - width / 2} h{length} v{width} h{-length} Z', f'transform="rotate({turn} {x} {y})"')


def paws(x, y, turn=0, k=1.0):
    """One print of a cat's paw that walks to the right when turn is 0."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" fill="{EDGE}"><ellipse rx="6" ry="7"/>'
    return g + ''.join(f'<circle cx="{9.5 * cos(a * pi / 180):.1f}" cy="{9.5 * sin(a * pi / 180):.1f}" r="2.7"/>' for a in (-60, -20, 20, 60)) + '</g>'


def cat_asleep(x, y, k=1.0, paw='#ecd9ac'):
    """Euclid asleep on his side, with his head at the left. (x, y) is the middle of his base. paw: the colour of the tips of his paws."""
    g = f'<g transform="translate({x} {y}) scale({k})" fill="#26241f"><path d="M-40 0 C-54 -14 -40 -40 0 -42 C44 -44 62 -18 54 0 Z"/><path d="M50 -4 C74 -6 70 10 44 7 H16" fill="none" stroke="#26241f" stroke-width="8" stroke-linecap="round"/>'
    g += '<circle cx="-42" cy="-16" r="17"/><path d="M-55 -26 L-57 -45 L-43 -32 Z M-40 -32 L-29 -45 L-27 -25 Z"/><path d="M-53 -15 q4 4 8 0 M-40 -15 q4 4 8 0" fill="none" stroke="#fffaf0" stroke-width="1.8" stroke-linecap="round"/>'
    for a, b in ((-24, 1), (-2, 2)):
        g += f'<ellipse cx="{a}" cy="{b - 1}" rx="14" ry="6.5"/><ellipse cx="{a - 9}" cy="{b}" rx="7" ry="5.6" fill="{paw}" stroke="#a98a4c" stroke-width="1"/>'
    return g + '</g>'


def rake(x, y, k=1.0, turn=0):
    """A wooden rake. (x, y) is the upper end of its stick."""
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{INK}" stroke-linecap="round"><path d="M0 0 V150" stroke-width="8"/><path d="M0 0 V150" stroke="#b98f5e" stroke-width="5"/>'
            '<path d="M-26 150 H26" stroke-width="10"/><path d="M-26 150 H26" stroke="#b98f5e" stroke-width="7"/><path d="M-22 156 v9 M-11 156 v9 M0 156 v9 M11 156 v9 M22 156 v9" stroke="#8a6238" stroke-width="3.6"/></g>')
