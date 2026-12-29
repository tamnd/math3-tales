"""The pictures of F1 7.2. The floors come from sums.py."""
import re

from kit import GOLD, INK, PAPER, RED, WOOD, line, paw, person, save, text
from sums import FIRST, FOURTH, SECOND, THIRD, lay

NIGHT, DARK, ROCK, ROCK2, LIT, MOON = '#2f3a55', '#232b40', '#6d6577', '#544d60', '#ffd36b', '#f6efcf'


def lamp(x, y, s=1.0, on=False, to=None, glow=True):
    """A lamp on a step; its foot is at (x, y). `to` is the place that the brass hand reaches, from the foot; without it the hand is folded."""
    g = f'<circle cx="0" cy="-25" r="30" fill="{LIT}" opacity=".2"/><circle cx="0" cy="-25" r="19" fill="{LIT}" opacity=".25"/>' if on and glow else ''
    g += f'<path d="M-6 0 H6 M0 0 V-14" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/><path d="M-8 -14 L-9.5 -33 H9.5 L8 -14 Z" fill="{LIT if on else "#5b5a57"}" stroke="{INK}" stroke-width="1.8"/><path d="M-12 -33 L0 -43 L12 -33 Z" fill="{INK}"/>'
    if on: g += '<path d="M0 -17 C-6 -22 -1 -25 0 -30 C2 -25 6 -22 0 -17 Z" fill="#e8762c"/>'
    g += f'<path d="M-9 -23 h-5 m0 -3 v6" stroke="{GOLD}" stroke-width="2.4" fill="none"/>'
    if to:
        a, b = to
        g += f'<path d="M9 -22 Q{a*.55:.1f} {-24:.1f} {a:.1f} {b:.1f}" stroke="{GOLD}" stroke-width="3" fill="none"/><path d="M{a-1:.1f} {b+4:.1f} L{a+5:.1f} {b-3:.1f} M{a:.1f} {b:.1f} l6 2 M{a:.1f} {b:.1f} l1 -6" stroke="{GOLD}" stroke-width="2.4" stroke-linecap="round"/>'
    else: g += f'<path d="M9 -20 q6 2 5 10" stroke="{GOLD}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">{g}</g>'


def bare(s):
    """The same lamp without its brass hand."""
    return re.sub('<path d="M9 -20 q6 2 5 10"[^>]*/>', '', s)


def stairs(x, y, w, h, n, depth, c=ROCK, c2=ROCK2):
    """n steps that go up to the right from the foot (x, y); each step is w wide and h high."""
    d = f'M{x} {y}'+''.join(f' V{y-(k+1)*h:.1f} H{x+(k+1)*w:.1f}' for k in range(n))
    return f'<path d="{d} V{y+depth} H{x} Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'+''.join(line(x+k*w, y-k*h, x+k*w, y-(k+1)*h, c2, 3) for k in range(n))


def stars(p): return ''.join(f'<circle cx="{x}" cy="{y}" r="1.8" fill="{MOON}"/>' for x, y in p)
def cloud(x, y, s=1.0, c='#8d95a8', o=.95): return f'<path transform="translate({x} {y}) scale({s})" d="M-90 20 Q-112 -10 -74 -18 Q-66 -48 -30 -38 Q-8 -64 24 -40 Q62 -52 70 -20 Q106 -14 90 20 Z" fill="{c}" opacity="{o}"/>'


SAND, TILE = '#e3d3a6', ['#c9795a', '#d9a878', '#a9b8a0', '#8fa9b8']


def floor(elbows, n, x, y, u, hole=None, tint=None, gap=1.6, sand=SAND):
    """A floor of n by n squares of side u with some elbows on it. tint gives the colour of each elbow."""
    b = [f'<rect x="{x}" y="{y}" width="{n*u}" height="{n*u}" fill="{sand}" stroke="{INK}" stroke-width="2"/>']
    b += [line(x+k*u, y, x+k*u, y+n*u, '#c5b27e', 1)+line(x, y+k*u, x+n*u, y+k*u, '#c5b27e', 1) for k in range(1, n)]
    for i, p in enumerate(elbows): b.append(tile(p, x, y, u, tint(i, p) if tint else TILE[i % 4], gap))
    if hole: b.append(f'<rect x="{x+hole[0]*u+2}" y="{y+hole[1]*u+2}" width="{u-4}" height="{u-4}" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>')
    return ''.join(b)


def tile(p, x, y, u, c, gap=1.6):
    """One elbow: the big square of four without the square that is missing."""
    a, b = min(s[0] for s in p), min(s[1] for s in p)
    miss = next((i, j) for i in (0, 1) for j in (0, 1) if (a+i, b+j) not in p)
    g, U = gap, 2*u
    P = {(0, 0): [(u+g, g), (U-g, g), (U-g, U-g), (g, U-g), (g, u+g), (u+g, u+g)], (1, 0): [(g, g), (u-g, g), (u-g, u+g), (U-g, u+g), (U-g, U-g), (g, U-g)],
         (0, 1): [(g, g), (U-g, g), (U-g, U-g), (u+g, U-g), (u+g, u-g), (g, u-g)], (1, 1): [(g, g), (U-g, g), (U-g, u-g), (u-g, u-g), (u-g, U-g), (g, U-g)]}[miss]
    return '<path d="M'+' L'.join(f'{x+a*u+s:.1f} {y+b*u+t:.1f}' for s, t in P)+f' Z" fill="{c}" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/>'


def lamptop(x, y, r):
    """The lamp seen from above, with its light."""
    return f'<circle cx="{x}" cy="{y}" r="{r*1.7}" fill="{LIT}" opacity=".45"/><rect x="{x-r*.7}" y="{y-r*.7}" width="{r*1.4}" height="{r*1.4}" rx="2" fill="{INK}"/><circle cx="{x}" cy="{y}" r="{r*.45}" fill="{LIT}"/>'


def layer(x, y, s=1.0, look=1):
    """The tile layer on her knees: broad, a red scarf, a blue smock, leather on the knees and a pencil behind the ear."""
    g = f'<path d="M-34 -6 L-8 -8 L4 -26" stroke="#4a4a55" stroke-width="15" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M-8 -12 h16 v13 h-16 Z" fill="#a0623a" stroke="{INK}" stroke-width="1"/>'
    g += f'<path d="M-17 -26 C-20 -56 -10 -66 8 -66 C22 -64 22 -40 18 -24 Z" fill="#4f7396"/><circle cx="16" cy="-80" r="15.5" fill="#f0cba8"/><path d="M0 -80 C-4 -102 30 -102 31 -86 C20 -90 10 -88 0 -80 Z" fill="{RED}"/><path d="M1 -82 l-10 8 l3 -11 Z" fill="{RED}"/>'
    g += f'<path d="M3 -84 L20 -90" stroke="{GOLD}" stroke-width="3.4" stroke-linecap="round"/><circle cx="20" cy="-79" r="1.7" fill="{INK}"/><circle cx="27" cy="-79" r="1.7" fill="{INK}"/><path d="M20 -71 h7" stroke="{INK}" stroke-width="1.4"/>'
    g += f'<path d="M8 -56 L26 -34 L40 -26" stroke="{PAPER}" stroke-width="13" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M8 -56 L26 -34 L40 -26" stroke="#4f7396" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="42" cy="-25" r="5" fill="#f0cba8"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def tube(x, y, s=1.0):
    """The speaking tube in the rock, with a whistle on a chain."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-46 0 H-14" stroke="{GOLD}" stroke-width="9"/><path d="M-16 -6 L6 -17 V17 L-16 6 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><ellipse cx="6" cy="0" rx="5" ry="17" fill="#8a6a1c" stroke="{INK}" stroke-width="1.6"/><path d="M0 17 q4 14 10 16" stroke="{INK}" stroke-width="1.4" fill="none"/><rect x="7" y="31" width="13" height="7" rx="2" fill="#dfe3e4" stroke="{INK}"/></g>'


# ---- 1: the floor for the corner, and a wish from below
W, H, u, X, Y = 760, 440, 40, 250, 86
old = lay(3, FIRST)
gone = next(p for p in old if SECOND in p)
b = [f'<rect width="{W}" height="{H}" fill="#dfe6ee"/><path d="M0 0 H{W} V72 H640 V62 H420 V74 H180 V60 H0 Z" fill="{ROCK}" stroke="{INK}" stroke-width="1.6"/>']
b += [floor([p for p in old if p != gone], 8, X, Y, u, FIRST)]
b += [f'<rect x="{X+c*u+3}" y="{Y+r*u+3}" width="{u-6}" height="{u-6}" fill="none" stroke="{RED}" stroke-width="3" {"" if (c, r) == SECOND else "stroke-dasharray=&quot;5 4&quot;".replace("&quot;", chr(34))}/>' for c, r in gone]
b += [f'<g transform="translate({X+SECOND[0]*u+20} {Y+SECOND[1]*u+34})">{lamp(0, 0, .72)}</g>']
b += [f'<path d="M{X-14} {Y+8*u+16} H{X+8*u+14}" stroke="{WOOD}" stroke-width="7"/>'+''.join(f'<path d="M{X-10+k*48} {Y+8*u+4} v24" stroke="{WOOD}" stroke-width="5"/>' for k in range(8))]
b += [tube(160, 118, 1.1), f'<path d="M172 92 q10 -34 60 -34 h40 v-34 h-190 v34 h72 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>', ''.join(line(96, yy, 96+w, yy, '#9a978d', 3) for yy, w in ((36, 160), (47, 110)))]
b += [person('oliver', 206, 420, 1.12, 1, -8)]
b += [f'<g transform="translate(226 326) rotate(-14)">{tile(frozenset([(0, 0), (1, 0), (1, 1)]), 0, 0, 24, "#d9a878")}</g>']
b += [layer(640, 420, 1.15, -1), text(X+20, Y-0+27, '1', 24, RED), text(X+SECOND[0]*u-12, Y+SECOND[1]*u+29, '2', 24, RED)]
b += [''.join(paw(612+k*28, 262-k*30, 1.1, '#8b93a3') for k in range(5))]
save('1-landing.svg', W, H, b, 'The landing from above, eight by eight squares, covered with elbows of three squares; the square in the corner at the back on the left is free, but the lamp now has to stand at the railing, third from the left, where Oliver has lifted out an elbow, and two squares there have no third one')

# ---- 2: the order
W, H, u = 760, 300, 27
b = [f'<rect width="{W}" height="{H}" fill="#fffdf7"/>']
new = lay(3, THIRD)
middle = new[0]
quarters = [p for p in new if p != middle and {c % 4 for c, r in p} == {1, 2} and {r % 4 for c, r in p} == {1, 2}]
small = [p for p in new if p != middle and p not in quarters]
assert (len(quarters), len(small)) == (4, 16)
for i, (e, cap) in enumerate((([middle], '1'), ([middle, *quarters], '1 + 4'), (new, '1 + 4 + 16'))):
    x = 18+i*250
    b += [floor(e, 8, x, 24, u, THIRD, lambda k, p: RED if p == middle else GOLD if p in quarters else '#a9b8a0')]
    b += [line(x+4*u, 18, x+4*u, 30+8*u, INK, 2.4), line(x-6, 24+4*u, x+6+8*u, 24+4*u, INK, 2.4)] if i == 0 else []
    b += [text(x+4*u, 24+8*u+38, cap, 24)]
save('2-order.svg', W, H, b, 'The same floor three times: first with one elbow across the middle, then with one more elbow across the middle of each quarter, then with sixteen more in the small blocks; one white square stays free for the lamp')

# ---- 3: the match and the hand
W, H, u = 760, 320, 32
b = [f'<rect width="{W}" height="{H}" fill="#fffdf7"/>']
for i, h in enumerate(((0, 0), (1, 0), (0, 1), (1, 1))):
    b += [floor(lay(1, h), 2, 30+(i % 2)*96, 62+(i//2)*96, u, h, lambda k, p: '#a9b8a0')]
b += [text(110, 290, '2 \u00d7 2', 24), line(248, 40, 248, 270, '#d8d2c2', 2)]
hole, q = (1, 2), 104
x, y = 292, 38
b += [f'<rect x="{x}" y="{y}" width="{2*q}" height="{2*q}" fill="{SAND}" stroke="{INK}" stroke-width="2"/>', line(x+q, y, x+q, y+2*q, INK, 2, 'stroke-dasharray="6 5"'), line(x, y+q, x+2*q, y+q, INK, 2, 'stroke-dasharray="6 5"')]
b += [tile(frozenset([(1, 0), (0, 1), (1, 1)]), x+q-26, y+q-26, 26, RED), f'<rect x="{x+34}" y="{y+22}" width="24" height="24" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>']
b += [f'<path d="M516 142 h34 m0 0 l-10 -7 m10 7 l-10 7" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>']
for i, j in ((0, 0), (1, 0), (0, 1), (1, 1)):
    x2, y2, k = 566+i*96, 48+j*96, 84
    b += [f'<rect x="{x2}" y="{y2}" width="{k}" height="{k}" fill="{SAND}" stroke="{INK}" stroke-width="2"/>']
    b += [f'<rect x="{x2+28}" y="{y2+18}" width="20" height="20" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>' if (i, j) == (0, 0) else f'<rect x="{x2 if i else x2+k-21}" y="{y2 if j else y2+k-21}" width="21" height="21" fill="{RED}" stroke="{INK}" stroke-width="1.3"/>']
b += [text(396, 290, 'n + 1', 24, extra='font-style="italic"'), text(656, 290, 'n, n, n, n', 24, extra='font-style="italic"')]
save('3-step.svg', W, H, b, 'On the left four small floors of two by two squares, each with another free square and one elbow; on the right a big floor with one free square and an elbow across the middle, and beside it the four quarters, and each of them has one square that is free or taken')

# ---- 4: the lamp stands, and the light goes on
W, H = 760, 450
b = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>', stars([(40, 40), (130, 90), (220, 36), (330, 70), (420, 30), (90, 160)]), cloud(690, 20, 1.3)]
b += [f'<path d="M0 {H} V372 H20 V350 H340 V322 H392 V294 H444 V266 H496 V238 H{W} V{H} Z" fill="{ROCK}" stroke="{INK}" stroke-width="1.6"/>']
b += [f'<path d="M20 350 H340 L300 330 H60 Z" fill="{TILE[0]}" stroke="{INK}" stroke-width="1.4"/>'+''.join(line(20+k*40, 350, 60+k*30, 330, INK, 1.1) for k in range(1, 8))+line(38, 341, 322, 341, INK, 1.1)]
b += [bare(lamp(180, 344, 2.0, True)), f'<path d="M160 298 H12 M12 298 v10" stroke="{GOLD}" stroke-width="3.4" fill="none"/>', f'<path d="M200 300 Q280 290 352 296" stroke="{GOLD}" stroke-width="3.4" fill="none"/>']
b += [lamp(366, 322, 1.1, True, (44, -48)), lamp(418, 294, 1.1, True, (44, -48)), lamp(470, 266, 1.1, True, (36, -40)), bare(lamp(534, 238, 1.25)), ''.join(f'<circle cx="{x}" cy="{y}" r="1.8" fill="{PAPER}"/>' for x, y in ((543, 206), (543, 213)))]

b += [f'<rect x="580" y="96" width="180" height="142" fill="#8a5a44" stroke="{INK}" stroke-width="2"/><path d="M566 100 L668 26 L760 92 V104 Z" fill="#f4f6fa" stroke="{INK}" stroke-width="2"/><rect x="600" y="140" width="52" height="98" fill="#f2c665" stroke="{INK}" stroke-width="2"/><rect x="684" y="136" width="48" height="44" fill="#f2c665" stroke="{INK}" stroke-width="2"/><path d="M708 136 V180 M684 158 H732" stroke="{INK}" stroke-width="2"/>']
b += [f'<path d="M610 238 V206 H642 V238 M610 206 V168" stroke="{WOOD}" stroke-width="5" fill="none"/>', f'<g><path d="M618 206 L638 206 L638 234 l-9 0" stroke="#4a4a55" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M611 202 L613 172 L627 172 L630 202 Z" fill="#5f7f45" stroke="#5f7f45" stroke-width="5" stroke-linejoin="round"/><circle cx="621" cy="157" r="12" fill="#f0cba8"/><path d="M609 158 C608 142 632 142 633 152 C624 150 614 150 609 158 Z" fill="#8d8a86"/><circle cx="616" cy="157" r="1.5" fill="{INK}"/><circle cx="611" cy="157" r="0" fill="{INK}"/><path d="M616 180 L606 196 L622 199" stroke="#5f7f45" stroke-width="6.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="620" y="193" width="15" height="9" fill="#c9a25a" stroke="{INK}"/></g>']
b += [person('oliver', 492, 238, .72, 1, 10), person('alice', 440, 266, .72, 1, 10), person('abel', 250, 344, .9, 1, -20), layer(90, 346, .95, 1)]
save('4-houses.svg', W, H, b, 'Night on the landing: the tall lamp burns on the new floor, three more lamps burn on the steps above, and before the first house stands a dark lamp without a hand; a man sits in the lit door with a matchbox')

# ---- the play, standing still
b, u = ['<rect width="420" height="260" fill="#fffdf7"/>'], 28
some = [p for p in lay(3, FOURTH) if p == lay(3, FOURTH)[0] or max(c for c, r in p) < 4 and max(r for c, r in p) < 6]
b += [floor(some, 8, 98, 18, u, None, lambda k, p: RED if k == 0 else TILE[1+k % 3]), lamptop(98+FOURTH[0]*u+u/2, 18+FOURTH[1]*u+u/2, 12), text(50, 146, '?', 54, RED)]
save('play-still.svg', 420, 260, b, 'A floor of eight by eight squares with a lamp on one square; some elbows lie on it, and one of them lies across the middle')
