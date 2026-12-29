"""The pictures of T1 4.2: the drum of eleven, its rim, and all the rope of five knots."""
from math import cos, pi, radians, sin

from kit import BLUE, INK, PAPER, RED, SKIN, WOOD, cat, line, person, save, text

HILL, HILL2, WALL, STONE = '#7f9a76', '#8fa888', '#efe6d2', '#d9d2c3'
ROPE, DARK = '#c9a66b', '#8a6a3a'


def pirra(x, y, s=1.0, look=1, arm=10):
    """Pirrakarr: small and square, a brown waistcoat, a plaited grey beard, a knitted cap."""
    a = radians(arm)
    ax, ay = 14+34*cos(a), -66-34*sin(a)
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-9 -26 V-3 H-2 M9 -26 V-3 H16" fill="none" stroke="#3b3a36" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M-22 -76 H20 L24 -20 H-24 Z" fill="#6f8f8a" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/><path d="M-20 -76 H18 L21 -30 H-23 Z" fill="#7a5638" stroke="{INK}" stroke-width="1"/>'
    g += f'<line x1="14" y1="-66" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{PAPER}" stroke-width="13" stroke-linecap="round"/><line x1="14" y1="-66" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#6f8f8a" stroke-width="10" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="5.6" fill="{SKIN}"/>'
    g += f'<ellipse cx="1" cy="-93" rx="16" ry="17" fill="{SKIN}"/><path d="M-15 -90 C-14 -72 -4 -66 3 -66 C12 -67 18 -76 17 -88 C10 -82 -4 -82 -15 -90 Z" fill="#b9b4a8" stroke="{INK}" stroke-width=".7"/>'
    g += ''.join(f'<ellipse cx="{4+(1.6 if i % 2 else -1.6)}" cy="{-63+i*7}" rx="6" ry="4.6" transform="rotate({24 if i % 2 else -24} 4 {-63+i*7})" fill="#c8c3b8" stroke="{INK}" stroke-width=".8"/>' for i in range(4))
    g += f'<circle cx="4" cy="-34" r="3.4" fill="{RED}"/><path d="M-17 -96 C-17 -120 17 -122 18 -98 C8 -102 -6 -102 -17 -96 Z" fill="#8f4331" stroke="{INK}" stroke-width="1"/><circle cx="6" cy="-92" r="1.8" fill="{INK}"/><circle cx="13" cy="-92" r="1.8" fill="{INK}"/><path d="M2 -98 h7 M11 -98 h6" stroke="#8d897f" stroke-width="2.4"/></g>'
    return g


def coil(x, y, s=1.0, n=4):
    """A coil of rope that lies flat, seen from the side."""
    g = f'<g transform="translate({x} {y}) scale({s})">'
    for i in range(n): g += f'<ellipse cx="{2 if i % 2 else -1}" cy="{-7-i*10}" rx="{40-i}" ry="12" fill="{ROPE}" stroke="{DARK}" stroke-width="1.6"/>'+''.join(f'<path d="M{-32+k*11} {-2-i*10} l6 -8" stroke="{DARK}" stroke-width="1.3"/>' for k in range(7))
    t = -7-(n-1)*10
    return g+f'<ellipse cx="0" cy="{t-1}" rx="20" ry="5.4" fill="#5a4632"/></g>'


def strand(d, w=11):
    """A thick rope along a path."""
    return f'<path d="{d}" fill="none" stroke="{DARK}" stroke-width="{w}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{ROPE}" stroke-width="{w-3}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{DARK}" stroke-width="{w-3}" stroke-dasharray="1.6 7"/>'


def spot(cx, cy, r, i, n=12, ry=None):
    a = 2*pi*i/n
    return cx+r*sin(a), cy-(ry or r)*cos(a)


BEAN, BAD = '#5c7f4a', '#c8553d'


def rim(cx, cy, p, a, R=112, mark=True):
    """The rim of the drum of p with the beans of the multiples of a."""
    pt = lambda i, r: f'{spot(cx, cy, r, i, p)[0]:.1f} {spot(cx, cy, r, i, p)[1]:.1f}'
    half = lambda i, j, c: f'<path d="M{pt(i, R)} A{R} {R} 0 0 1 {pt(j, R)} L{pt(j, R-32)} A{R-32} {R-32} 0 0 0 {pt(i, R-32)} Z" fill="{c}" stroke="{INK}" stroke-width="2"/>'
    g = f'<circle cx="{cx}" cy="{cy}" r="{R-32}" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>'+half(.5, p/2, '#fffdf7')+half(p/2, p-.5, '#57544d')
    used = [k*a % p for k in range(1, (p+1)//2)]
    for i in range(p):
        (x, y), (u, v) = spot(cx, cy, R-16, i, p), spot(cx, cy, R+21, i, p)
        if i in used and mark: g += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{BAD if 2*i > p else BEAN}" stroke="{PAPER}" stroke-width="2.4"/>'
        g += text(round(u, 1), round(v+7, 1), i, 21, RED if i in used and 2*i > p else INK, 'middle', 'font-weight="700"')
    return g


# ---- 1: the room with the drum
b = [f'<rect width="720" height="420" fill="{WALL}"/><rect y="346" width="720" height="74" fill="#cdb38a"/>', line(0, 346, 720, 346, INK, 1.5), line(0, 384, 720, 384, '#b99c70', 1.4)]
b += [f'<rect x="34" y="98" width="196" height="9" fill="{WOOD}" stroke="{INK}" stroke-width="1"/>', coil(80, 98, .8, 4), coil(158, 98, .8, 2)]
# trestle and drum
b += ['<path d="M352 386 L390 214 L428 386 M364 340 H416" fill="none" stroke="#6b4a2a" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>']
cx, cy, p = 390, 206, 11
R = 112
q = lambda i, r: f'{spot(cx, cy, r, i, p)[0]:.1f} {spot(cx, cy, r, i, p)[1]:.1f}'
b += [f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{WOOD}" stroke="{INK}" stroke-width="2.4"/>']
b += [f'<path d="M{q(i, R)} A{R} {R} 0 0 1 {q(j, R)} L{q(j, R-20)} A{R-20} {R-20} 0 0 0 {q(i, R-20)} Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/>' for i, j, c in ((.5, 5.5, '#fffdf7'), (5.5, 10.5, '#57544d'))]
b += [f'<path d="M{q(i, 20)} L{q(i, R-22)}" stroke="#7a5530" stroke-width="7"/>' for i in range(0, 11, 2)]+[f'<circle cx="{cx}" cy="{cy}" r="17" fill="#6b4a2a" stroke="{INK}" stroke-width="2"/>']
# the nail and the tongue
b += [f'<path d="M{cx} {cy-R} v-16" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><path d="M{cx+4} {cy-R-20} L{cx+92} {cy-R-38}" stroke="{WOOD}" stroke-width="10" stroke-linecap="round"/><circle cx="{cx+92}" cy="{cy-R-38}" r="6" fill="{INK}"/><path d="M{cx+92} {cy-R-38} V0" stroke="#6b4a2a" stroke-width="7"/>', f'<path d="M{cx-26} {cy-R-32} l-12 -12 M{cx-8} {cy-R-40} l-4 -17 M{cx-36} {cy-R-14} l-17 -4" stroke="{RED}" stroke-width="3.4" stroke-linecap="round"/>']
# the rope with red knots goes to the hand of the keeper
b += [strand(f'M{cx+R-4} {cy+34} C{cx+R+4} 300 520 330 566 296', 11)]
b += [f'<circle cx="{x}" cy="{y}" r="8.5" fill="{RED}" stroke="{INK}" stroke-width="1.4"/>' for x, y in ((505, 288), (545, 309))]
b += [pirra(610, 394, 1.4, -1, -4), strand('M566 296 C574 340 640 360 690 402', 11)]
b += [person('oliver', 74, 398, 1.18, 1, 34), person('alice', 160, 402, 1.18, 1, 16), cat(270, 402, .95, INK, 1)]
save('1-drum.svg', 720, 420, b, 'A big wooden drum on a trestle, half of its rim white and half dark; a nail at the top lifts a wooden tongue; Pirrakarr holds the rope with red knots; Oliver, Alice and the cat look on')

# ---- 2: the rim twice
b = [f'<rect width="640" height="330" fill="{PAPER}"/>', rim(160, 156, 11, 7), rim(480, 156, 11, 2), text(160, 169, 7, 38, PAPER, 'middle', 'font-weight="700"'), text(480, 169, 2, 38, PAPER, 'middle', 'font-weight="700"')]
save('2-rim.svg', 640, 330, b, 'Two rims with the places 0 to 10, the right half white and the left half dark; on the first beans at 7, 3, 10, 6 and 2, on the second beans at 2, 4, 6, 8 and 10')

# ---- 3: all the rope
b = [f'<rect width="720" height="352" fill="{PAPER}"/>']
U, X, H = 14, 70, 50
for k in range(1, 6):
    y, n, r = 24+(k-1)*H, 7*k//11, 7*k % 11
    b += [text(X-16, y+24, 7*k, 23, INK, 'end', 'font-weight="700"')]
    b += [f'<rect x="{X+i*11*U}" y="{y}" width="{11*U}" height="32" fill="{ROPE}" stroke="{INK}" stroke-width="1.8"/>'+text(X+i*11*U+11*U/2, y+24, 11, 21, INK) for i in range(n)]
    bad = 2*r > 11
    b += [f'<rect x="{X+n*11*U}" y="{y}" width="{r*U}" height="32" fill="{BAD if bad else BEAN}" stroke="{INK}" stroke-width="1.8"/>'+text(X+n*11*U+r*U/2, y+24, r, 21, '#fff', 'middle', 'font-weight="700"')]
    if bad: b += [f'<rect x="{X+(n*11+r)*U}" y="{y}" width="{(11-r)*U}" height="32" fill="none" stroke="{RED}" stroke-width="2.4" stroke-dasharray="6 4"/>']
    s = 11-r if bad else r
    b += [text(676, y+25, s, 27, RED if bad else BEAN, 'middle', 'font-weight="700"')]
b += [line(20, 276, 700, 276, INK, 2), text(X-16, 312, 105, 23, INK, 'end', 'font-weight="700"'), text(X+18, 312, '= 7 · 11 + 28', 23, INK, 'start'), text(676, 312, 15, 27, INK, 'middle', 'font-weight="700"')]
save('3-rope.svg', 720, 336, b, 'Five lengths of rope, 7, 14, 21, 28 and 35, cut into full turns of 11 and ends 7, 3, 10, 6, 2; the ends 7, 10 and 6 are red, and measured from the other side they are 4, 1 and 5; the sum is 105, which is 7 times 11 and 28, and the new ends give 15')

# ---- the still picture of the play
b = [f'<rect width="640" height="300" fill="{PAPER}"/>', rim(180, 150, 13, 5, 106), text(180, 163, 13, 36, PAPER, 'middle', 'font-weight="700"')]
for k in range(1, 7): b += [text(404, 36+(k-1)*36, 5*k, 23, INK, 'end'), text(470, 36+(k-1)*36, 5*k//13, 24, BLUE, 'middle', 'font-weight="700"')]
b += [line(362, 228, 496, 228, INK, 2), text(470, 262, 5, 28, BLUE, 'middle', 'font-weight="700"')]
b += [f'<circle cx="576" cy="{y}" r="34" fill="{c}" stroke="{INK}" stroke-width="2.4"/><circle cx="576" cy="{y}" r="26" fill="none" stroke="{INK}" stroke-width="1.2"/>' for y, c in ((92, RED), (196, '#c9ccd0'))]
save('play-still.svg', 640, 300, b, 'The rim of a drum of 13 with beans at 5, 10, 2, 7, 12 and 4; beside it the lengths 5 to 30 with the clicks 0, 0, 1, 1, 1, 2, together 5; and a lid that is red on one side and tin on the other')
