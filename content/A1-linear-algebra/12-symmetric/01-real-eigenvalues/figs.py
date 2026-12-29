"""The pictures of A1 12.1: the workshop with the two boards, two pages of a notebook, three machines."""
from kit import *

FRED = ('bernard', dict(coat='#5f7480', hair='#8d8a86'))
UMBER = ('clara', dict(coat='#a8492e', hair='#2f2320'))


def spring(x1, x2, y, c=INK, n=7, h=9, w=2.4):
    d = (x2 - x1 - 12) / n
    p = [(x1, y), (x1 + 6, y)] + [(x1 + 6 + d * (i + .5), y + (h if i % 2 else -h)) for i in range(n)] + [(x2 - 6, y), (x2, y)]
    return f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in p)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'


def cup(x, y, s=1.0, c='#d9b48a'):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-9 -18 L9 -18 L7 0 L-7 0 Z" fill="{c}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/><path d="M9 -14 q8 1 6 7 q-2 4 -7 2" fill="none" stroke="{INK}" stroke-width="1.8"/></g>'


def shards(x, y):
    return f'<path d="M{x-16} {y} l4 -11 l9 3 l-2 8 Z M{x+2} {y} l3 -8 l10 2 l1 6 Z M{x-6} {y-1} l5 -5 l6 5 Z" fill="#d9b48a" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/>'


# ---- 1. the workshop
b = ['<rect width="760" height="430" fill="#f1e6d2"/>', '<rect y="350" width="760" height="80" fill="#cdb48d"/>']
b += ['<rect width="26" height="350" fill="#a9825a"/><rect x="734" width="26" height="350" fill="#a9825a"/>', '<rect x="26" y="26" width="708" height="16" fill="#8d6b43"/>']
b += [f'<path d="M{x} 350 l{8} -6" stroke="#b39a72" stroke-width="2"/>' for x in range(40, 730, 90)]
Y = 176
for x1, x2 in ((26, 116), (330, 430), (644, 734)): b += [spring(x1, x2, Y + 6, INK, 9)]
for x1, x2, cups in ((116, 330, 4), (430, 644, 6)):
    b += [line(x1 + 18, 42, x1 + 18, Y, '#9a7b4f', 3), line(x2 - 18, 42, x2 - 18, Y, '#9a7b4f', 3), f'<rect x="{x1}" y="{Y}" width="{x2-x1}" height="13" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>']
    b += [cup(x1 + 46 + (x2 - x1 - 88) / (cups - 1) * i, Y, .95) for i in range(cups)]
# the kiln with the iron door
b += [f'<path d="M560 350 L560 262 C560 214 716 214 716 262 L716 350 Z" fill="#b5674a" stroke="{INK}" stroke-width="2.5"/>', f'<rect x="600" y="262" width="76" height="88" fill="#4a4a50" stroke="{INK}" stroke-width="2"/>']
b += [line(612, 282 + 14 * i, 612 + w, 282 + 14 * i, '#e9e6de', 2.2) for i, w in enumerate((44, 52, 36, 48))]
# the potter at his wheel
b += [person(FRED, 456, 394, 1.24, -1, -24), f'<rect x="372" y="342" width="56" height="9" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><rect x="395" y="351" width="9" height="36" fill="#8d6b43"/><ellipse cx="400" cy="392" rx="46" ry="9" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', cup(398, 342, 1.25, '#c99a6b')]
# the girl with the broom, the children
b += [person(UMBER, 222, 404, 1.05, -1, -30), line(200, 306, 160, 398, '#8d6b43', 5), '<path d="M168 384 L150 408 L176 410 Z" fill="#c79a2b"/>', shards(128, 408), shards(96, 398), shards(142, 392)]
b += [person('oliver', 296, 412, 1.0, -1, 40), person('alice', 338, 418, 1.0, -1, -50)]
save('1-workshop.svg', 760, 430, b, 'A workshop. Two boards with cups hang on ropes, with a spring at the left wall, one between the boards and one at the right wall. A large man with a grey beard sits at a wheel, a girl sweeps up pieces of cups, and two children watch her. At the back stands a kiln with an iron door')

# ---- 2. two pages from the notebook
b = []
for k, (dx1, dx2, p1, p2) in enumerate(((40, 0, 2, -1), (0, 40, -1, 2))):
    y0 = 20 + 172 * k; y = y0 + 84
    b += [f'<rect x="14" y="{y0-8}" width="672" height="156" rx="8" fill="#fff" stroke="{SOFT}" stroke-width="2"/>', f'<rect x="24" y="{y-40}" width="10" height="80" fill="#a9825a"/><rect x="486" y="{y-40}" width="10" height="80" fill="#a9825a"/>']
    a1, a2 = 124 + dx1, 304 + dx2
    b += [spring(34, a1, y, INK), spring(a1 + 100, a2, y, GOLD, 7, 10, 3.2), spring(a2 + 100, 486, y, INK)]
    for x, d, p, c in ((a1, dx1, p1, BLUE), (a2, dx2, p2, RED)):
        if d: b += [f'<rect x="{x-d}" y="{y-13}" width="100" height="26" rx="4" fill="none" stroke="{WOOD}" stroke-width="1.6" stroke-dasharray="5 5"/>', line(x - d + 50, y + 26, x - d + 50, y + 38, INK, 1.4), line(x + 50, y + 26, x + 50, y + 38, INK, 1.4), arrow(x - d + 51, y + 32, x + 49, y + 32, INK, 2, 8), text(x + 63, y + 38, '1', 17)]
        b += [f'<rect x="{x}" y="{y-13}" width="100" height="26" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>']
        s = 1 if p > 0 else -1
        b += [arrow(x + 50 - s * 18 * abs(p), y - 32, x + 50 + s * 18 * abs(p), y - 32, c, 5, 13), text(x + 50, y - 46, f'{p}'.replace('-', '−'), 21, c)]
    b += [text(548, y + 14, '(', 58, SOFT), text(672, y + 14, ')', 58, SOFT), text(585, y + 7, f'{p1}'.replace('-', '−'), 26, BLUE), text(607, y + 7, ',', 26), text(638, y + 7, f'{p2}'.replace('-', '−'), 26, RED)]
save('2-two-pages.svg', 700, 360, b, 'Above: the first board has moved by one. The pulls are 2 and minus 1. Below: the second board has moved by one. The pulls are minus 1 and 2')

# ---- 3. three machines
U = 26
b = []
MACH = (((0, -1), (1, 0)), ((2, 1), (0, 1)), ((2, -1), (-1, 2)))
for k, m in enumerate(MACH):
    ox, oy = 118 + 236 * k, 132
    b += [f'<rect x="{ox-108}" y="{oy-112}" width="216" height="224" fill="#fff" stroke="{SOFT}"/>']
    if k: b += [line(ox - 104, oy, ox + 104, oy, BLUE, 2.6)] if k == 1 else [line(ox - 94, oy + 94, ox + 94, oy - 94, BLUE, 2.6)]
    if k: b += [line(ox - 100, oy - 100, ox + 100, oy + 100, RED, 2.6)]
    b += [f'<circle cx="{ox}" cy="{oy}" r="{U}" fill="none" stroke="{SOFT}" stroke-width="1.5"/>']
    G = 1.5537  # no end of an arrow falls on a half pixel, so each computer rounds in the same way
    for i in range(24):
        t = radians(15 * i); x, y = round(cos(t), 9), round(sin(t), 9)
        p, q = m[0][0] * x + m[0][1] * y, m[1][0] * x + m[1][1] * y
        if k and abs(x * q - y * p) < 1e-9:  # this arrow keeps its road
            b += [arrow(ox, oy, ox + U * G * p, oy - U * G * q, BLUE if i % 12 == (0 if k == 1 else 3) else RED, 4, 10)]
        else: b += [arrow(ox, oy, ox + U * G * p, oy - U * G * q, '#8a8780', 1.3, 6)]
    if not k:  # one arrow goes in to the east and comes out to the north
        b += [line(ox, oy, ox + 74, oy, GOLD, 3, 'stroke-dasharray="6 5"'), arrow(ox, oy, ox, oy - 74, GOLD, 4, 11), f'<path d="M{ox+74} {oy-7} A74 74 0 0 0 {ox+13} {oy-73}" fill="none" stroke="{GOLD}" stroke-width="2"/>', f'<path d="M{ox+8} {oy-74} l11 -4 l-2 9 Z" fill="{GOLD}"/>']
    if k == 2: b += [f'<path d="M{ox+11} {oy-11} L{ox+22} {oy} L{ox+11} {oy+11}" fill="none" stroke="{INK}" stroke-width="2"/>']
    for i in (0, 1):
        for j in (0, 1): b += [text(ox - 16 + 34 * j, 276 + 26 * i, f'{m[i][j]}'.replace('-', '−'), 21, GOLD if i != j else INK)]
    b += [f'<path d="M{ox-34} 256 q-10 26 0 52 M{ox+36} 256 q10 26 0 52" fill="none" stroke="{INK}" stroke-width="1.8"/>']
save('3-three-machines.svg', 708, 322, b, 'Three times twenty-four arrows. The first machine turns every arrow. The second keeps two lines that cross at 45 degrees. The third keeps two lines that cross at a right angle')

# ---- the still picture of the play
b = [f'<rect x="14" y="14" width="252" height="252" fill="#fff" stroke="{SOFT}"/>', line(24, 256, 256, 24, BLUE, 3), line(24, 24, 256, 256, RED, 3), f'<path d="M152 128 L164 140 L152 152" fill="none" stroke="{INK}" stroke-width="2"/>']
for i in range(24):
    t = radians(15 * i); x, y = round(cos(t), 9), round(sin(t), 9); p, q = 1 * x + 3 * y, 3 * x + 1 * y
    b += [arrow(140, 140, 140 + 27 * p, 140 - 27 * q, '#8a8780', 1.3, 6)]
for i in (0, 1):
    for j in (0, 1): b += [f'<rect x="{318+82*j}" y="{54+74*i}" width="66" height="58" rx="8" fill="#fff" stroke="{GOLD if i != j else INK}" stroke-width="2.4"/>', text(351 + 82 * j, 92 + 74 * i, '3' if i != j else '1', 28, GOLD if i != j else INK)]
b += [f'<rect x="379" y="112" width="24" height="18" rx="4" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><path d="M384 112 v-6 a7 7 0 0 1 14 0 v6" fill="none" stroke="{INK}" stroke-width="2.4"/>', text(391, 232, '0 · 0 + 4 · 3 · 3 = 36', 20)]
save('play-still.svg', 500, 280, b, 'A machine with the numbers 1, 3, 3, 1 and a lock between the two equal corners. Its two roads cross at a right angle, and under the root stands 36')
