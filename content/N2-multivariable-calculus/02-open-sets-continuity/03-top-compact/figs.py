"""The pictures of N2 2.3. All holes come from the goat of sums.py: sixty thistles, then in turn the post and the hay rack."""
from math import cos, pi, sin, sqrt

from kit import GOLD, GREEN, INK, PAPER, RED, SKIN, WOOD, arrow, line, save, text

MEADOW = '#dcebd0'


def folk(x, y, s, look, h, w, coat, arm, hair, back='', front=''):
    """A person of this chapter in a winter coat: h is the height, w the half width, arm the place of the hand."""
    top, (ax, ay) = -h + 17, arm
    g = back + '<path d="M-7 -20 V-4 H1 M7 -20 V-4 H15" fill="none" stroke="#4b3a2e" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M{-w*.75:.0f} {top+21} H{w*.75:.0f} L{w} -18 H{-w} Z" fill="{coat}" stroke="{coat}" stroke-width="8" stroke-linejoin="round"/>' + front
    g += f'<path d="M6 {top+27} L{ax} {ay}" stroke="{PAPER}" stroke-width="12" stroke-linecap="round"/><path d="M6 {top+27} L{ax} {ay}" stroke="{coat}" stroke-width="9" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="5" fill="{SKIN}"/>'
    g += f'<circle cx="0" cy="{top}" r="15" fill="{SKIN}"/><g transform="translate(0 {top})">{hair}</g><circle cx="5" cy="{top-1}" r="1.7" fill="{INK}"/><circle cx="11" cy="{top-1}" r="1.7" fill="{INK}"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def bold(x, y, s, size, c, anchor='middle'): return text(x, y, s, size, c, anchor, 'font-weight="bold"')


def herder(x, y, s=1.0, look=1, arm=(30, -74)):
    """The herder: broad, in a coat of several fleeces, with a hood and a long staff."""
    hair = '<path d="M-17 14 C-24 -10 -14 -24 2 -22 C16 -22 20 -8 15 -5 C6 -9 -4 -9 -8 -2 C-10 6 -11 10 -17 14 Z" fill="#6b4a33"/><path d="M4 7 q4 2 8 0" fill="none" stroke="#3b3a36" stroke-width="1.6" stroke-linecap="round"/>'
    wool = ''.join(f'<circle cx="{a}" cy="{b}" r="8" fill="#e9dfc8" stroke="#c4b697" stroke-width="1.2"/>' for b in range(-90, -18, 13) for a in range(-16 - (b+90)//26, 18 + (b+90)//26, 10))
    staff = f'<path d="M{arm[0]} 0 V-138 C{arm[0]} -156 {arm[0]+18} -154 {arm[0]+16} -140" fill="none" stroke="#8a6a48" stroke-width="5" stroke-linecap="round"/>'
    return folk(x, y, s, look, 132, 18, '#d8caa8', arm, hair, staff, wool)


def goat(x, y, s=1.0, look=1, up=False):
    """Certainly, the lead goat: brown and white, horns, a beard and a bell. With up she stretches her neck."""
    g = ''.join(f'<path d="M{a} -28 L{a+d} -2" stroke="#7a5638" stroke-width="5.5" stroke-linecap="round"/>' for a, d in ((-20, -3), (-13, 2), (14, -2), (20, 3)))
    g += '<path d="M-26 -34 C-24 -48 14 -48 24 -44 C28 -34 22 -24 4 -24 C-14 -22 -26 -24 -26 -34 Z" fill="#fff" stroke="#7a5638" stroke-width="2"/><path d="M2 -46 C12 -48 26 -46 25 -36 C22 -26 10 -24 4 -24 Z" fill="#7a5638"/><path d="M-26 -38 L-33 -48" stroke="#7a5638" stroke-width="5" stroke-linecap="round"/>'
    hx, hy, r = (30, -76, -28) if up else (32, -62, 0)
    g += f'<path d="M14 -42 L{hx-5} {hy-2} L{hx+6} {hy+6} L26 -34 Z" fill="#7a5638"/><path d="M{hx-6} {(hy-40)//2+4} l10 5 l-3 11 h-10 z" fill="#d6a531" stroke="#3b3a36" stroke-width="1"/>'
    g += f'<g transform="translate({hx} {hy}) rotate({r})"><path d="M-6 -7 C0 -12 10 -8 20 2 C20 8 12 9 4 7 C-4 6 -8 0 -6 -7 Z" fill="#fff" stroke="#7a5638" stroke-width="1.8"/><path d="M-2 -9 C-8 -24 -18 -28 -24 -26 M3 -9 C0 -24 -8 -32 -14 -32" fill="none" stroke="#5c5248" stroke-width="4" stroke-linecap="round"/><path d="M-6 -3 L-16 1 L-6 4 Z" fill="#7a5638"/><path d="M8 7 l1 12 l5 -11 Z" fill="#fff" stroke="#7a5638" stroke-width="1.2"/><circle cx="6" cy="-2" r="1.9" fill="#3b3a36"/></g>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look} {s})">{g}</g>'


CHEESE, RIND, CUT = '#f7dd8a', '#c98a2b', '#a5533a'
def goatplace(k):  # noqa: E302
    if k <= 60:
        r, a = 95*sqrt(k*0.7548777 % 1), 2*pi*(k*0.5698403 % 1)
        return 125+r*cos(a), 130+r*sin(a)
    j = (k-59)/2 if k % 2 else (k-60)/2
    return (-120/j, -160/j) if k % 2 else (200-80/j, -100+60/j)


def hole(x, y, r=3.4, c=INK): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"/>'


# ---- 1: the cheese at noon
X, Y, S = 380, 262, .8
b = [f'<rect width="760" height="524" fill="{MEADOW}"/><circle cx="{X}" cy="{Y+8}" r="248" fill="#8a6a48" opacity=".5"/><circle cx="{X}" cy="{Y}" r="246" fill="{CHEESE}" stroke="{RIND}" stroke-width="12"/>']
b += [line(X, Y-240, X, Y+240, CUT, 4), line(X-240, Y, X+240, Y, CUT, 4)]
b += [hole(X+S*x, Y-S*y) for x, y in map(goatplace, range(1, 101))]
b += [bold(X+162, Y-22, '60', 34, RED), bold(X-120, Y-110, '0', 34, RED), bold(X-150, Y+92, '20', 34, RED), bold(X+80, Y+142, '20', 34, RED)]
b += [text(X+S*110, Y-S*245, 'thistles', 18), text(X+S*188, Y+S*160, 'hay rack', 18), text(X-14, Y-12, 'the post', 18, INK, 'end')]
b += [f'<path d="M{X-S*6-3} {Y+S*8+3} L{X-70} {Y+190} " stroke="#5f6b74" stroke-width="4" stroke-linecap="round"/><circle cx="{X-71}" cy="{Y+194}" r="6" fill="none" stroke="#5f6b74" stroke-width="3"/>']
b += [bold(66, 80, 'north', 18, INK), arrow(66, 60, 66, 22, INK, 4, 14), herder(76, 500, 1.3, 1, (52, -72)), goat(690, 500, 1.0, -1)]
save('3-cheese.svg', 760, 524, b, 'A round cheese that is cut in four through the middle. Sixty holes in the upper right piece, none in the upper left one, twenty in each of the lower ones')

# ---- 2: the six pieces, each drawn with the same size
b = [f'<rect width="760" height="560" fill="{PAPER}"/>']
W, COUNTS = 218, (20, 19, 18, 16, 12, 3)
for i in range(6):
    side, x0, y0 = 600/2**(i+1), 22+(i % 3)*249, 40+(i//3)*272
    x1, y1, q = x0+W, y0, W/side
    b += [f'<rect x="{x0}" y="{y0}" width="{W}" height="{W}" fill="{CHEESE}" stroke="{CUT}" stroke-width="3"/>']
    if i < 5:
        b += [f'<rect x="{x0+W/2}" y="{y0}" width="{W/2}" height="{W/2}" fill="{GOLD}" opacity=".45"/>', line(x0+W/2, y0, x0+W/2, y0+W, CUT, 2, 'stroke-dasharray="7 6"'), line(x0, y0+W/2, x1, y0+W/2, CUT, 2, 'stroke-dasharray="7 6"')]
    b += [hole(x1+q*x, y1-q*y, 4) for x, y in map(goatplace, range(61, 101, 2)) if x > -side and y > -side]
    b += [f'<circle cx="{x1}" cy="{y1}" r="8" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', bold(x0+4, y0-12, f'{side:.4g} m' if i < 5 else '9.4 m', 19, INK, 'start'), bold(x0+18, y0+W-16, str(COUNTS[i]), 30, RED, 'start')]
b += [text(262-30, 30, 'the post', 16, WOOD, 'end')]
save('3-cuts.svg', 760, 560, b, 'Six squares of cheese, each a quarter of the one before and drawn at the same size. Each has a corner at the post, and the holes run to this corner')

# ---- 3: with a rind, without a rind, without an end
b = [f'<rect width="760" height="330" fill="{PAPER}"/>']
for cx, rind in ((130, True), (380, False)):
    b += [f'<circle cx="{cx}" cy="140" r="104" fill="{CHEESE}" ' + (f'stroke="{RIND}" stroke-width="13"/>' if rind else f'stroke="{RIND}" stroke-width="2.5" stroke-dasharray="3 8"/>')]
    b += [hole(cx+104-(150/k**1.25), 140-52/k**1.25*sin(k), 4.2) for k in range(1, 40)] if not rind else [hole(cx+(104-150/k**1.25), 140-52/k**1.25*sin(k), 4.2) for k in range(1, 40)]
    b += [f'<circle cx="{cx+104}" cy="140" r="12" fill="{GREEN if rind else PAPER}" fill-opacity="{.45 if rind else 1}" stroke="{GREEN if rind else RED}" stroke-width="4"/>']
b += [f'<path d="M756 40 H560 C520 40 512 90 512 140 C512 190 520 240 560 240 H756 Z" fill="{CHEESE}"/><path d="M756 40 H560 C520 40 512 90 512 140 C512 190 520 240 560 240 H756" fill="none" stroke="{RIND}" stroke-width="13"/>']
b += [hole(548+42*k, 172-60/(k+1), 5) for k in range(5)] + [arrow(560, 196, 748, 196, RED, 5, 16)]
b += [bold(130, 290, 'with a rind', 21, GREEN), bold(380, 290, 'without a rind', 21, RED), bold(634, 290, 'without an end', 21, RED), text(130, 316, 'closed and bounded', 17), text(380, 316, 'not closed', 17), text(634, 316, 'not bounded', 17)]
save('3-rind.svg', 760, 330, b, 'Three cheeses. In the first the holes crowd at the rind. In the second they crowd at an edge that is missing. The third has no end, and the holes run away')

# ---- the still picture of the play
b = [f'<rect width="418" height="230" fill="{PAPER}"/><rect x="104" y="10" width="210" height="210" fill="{CHEESE}" stroke="{RIND}" stroke-width="5"/>', line(209, 12, 209, 218, CUT, 3), line(106, 115, 312, 115, CUT, 3)]
b += [hole(209+x*.34, 115-y*.34, 2.4) for x, y in map(goatplace, range(1, 101))]
b += [bold(52, 74, '0', 28, RED), bold(366, 74, '60', 28, RED), bold(52, 180, '20', 28, RED), bold(366, 180, '20', 28, RED)]
save('play-still.svg', 418, 230, b, 'A square cheese in four pieces with 0, 60, 20 and 20 holes')
