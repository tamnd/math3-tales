"""The pictures of A1 8.8: the red boat on the chart, the fog, the twelve boats, the start, the still of the play."""
from kit import *

SHARES = [(.8, .6), (1.2, -.6), (1.6, .8), (2, -2), (2.3, .3), (2.6, -.7), (2.9, .9), (3.2, -.4), (3.5, .6), (3.8, -.8), (4.1, .2), (0, 4)]
COLOURS = [HULL[i] for i in (2, 3, 1, 0, 5, 1, 2, 3, 5, 1, 2, 4)]
ROAD = 'stroke-dasharray="1 9"'


def place(share, nights):
    """Where a boat is, in squares east and north of the middle."""
    a, b = share; b /= 2**nights
    return 2*a-b, a+b


def post(x, y, s=1.0):
    """The iron post with the little gate, (x, y) at the water."""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-5" y="-46" width="10" height="50" fill="#55524c" stroke="{INK}" stroke-width="1.5"/>'
            f'<path d="M-11 -46 L-11 -60 A11 11 0 0 1 11 -60 L11 -46 Z" fill="none" stroke="{INK}" stroke-width="3"/>' + line(0, -71, 0, -46, INK, 2) + '</g>')


def hull(x, y, c, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-128 -20 C-60 -8 60 -8 134 -26 L108 26 L-104 26 Z" fill="{c}" stroke="{INK}" stroke-width="2"/><path d="M-118 -4 C-60 6 60 6 124 -8" fill="none" stroke="#fff" stroke-width="2" opacity=".5"/></g>'

# ---- 1. the red boat on the old chart
b = []; X, Y, u = 70, 300, 104
b.append(f'<rect x="{X-44}" y="22" width="706" height="318" fill="#f3e9d0" stroke="{WOOD}" stroke-width="3"/>')
for i in range(7): b.append(line(X+u*i, 40, X+u*i, Y+26, '#dccfae', 1.2))
for i in range(3): b.append(line(X-30, Y-u*i, X+u*6.2, Y-u*i, '#dccfae', 1.2))
b.append(line(X, Y, X+u*4.7, Y-u*2.35, GOLD, 6, ROAD))
for n in range(6):
    x, y = place((2, -2), n); b.append(arrow(X, Y, X+u*x, Y-u*y, RED if n == 5 else '#d98f74', 3 if n == 5 else 2, 13))
for n, (dx, dy) in enumerate(((8, 24), (24, 6), (26, 4))):
    x, y = place((2, -2), n); b.append(text(X+u*x+dx, Y-u*y+dy, 'I II III'.split()[n], 18, RED, 'middle'))
b += [boat(X+u*4.06+26, Y-u*1.94-16, HULL[0], .62), post(X, Y+8, .72)]
b += [text(X+u*i, Y+44-18 if i else Y+26, i, 17, '#7a6a45') for i in range(1, 6)]
save('1-chart.svg', 760, 360, b, 'An old chart with an iron post in the middle. Six arrows run from the post to the places of the red boat on six evenings. They turn less each time and come near to a dotted road that goes two squares east for each square north')

# ---- 2. Sunday morning in the fog
b = ['<rect width="760" height="400" fill="#dfe6e8"/>', '<rect y="250" width="760" height="150" fill="#b9d0d8"/>']
b += [f'<g opacity=".5">{boat(92, 236, HULL[2], 1.5)}</g>', f'<g opacity=".2">{boat(262, 206, HULL[3], 1.0)}</g>', f'<g opacity=".1">{boat(400, 194, HULL[1], .7)}</g>']
b += [f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{k}" fill="#f4f7f7" opacity=".55"/>' for x, y, r, k in ((120, 180, 190, 26), (350, 236, 250, 20), (640, 120, 200, 34), (300, 90, 240, 30), (690, 220, 150, 26))]
b += [f'<path d="M{x} {y} q10 -7 20 0 t20 0" fill="none" stroke="#fff" stroke-width="2.4"/>' for x, y in ((40, 330), (150, 372), (620, 362), (690, 318), (330, 384))]
b += [person('alice', 520, 352, 1.12, -1, 30), person('nell', 430, 356, 1.0, 1, 4), person('oliver', 344, 350, 1.06, -1, 4)]
b += [line(468, 262, 520, 356, WOOD, 7), f'<ellipse cx="526" cy="368" rx="8" ry="19" transform="rotate(-28 526 368)" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/>']
b += [f'<circle cx="301" cy="269" r="13" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><circle cx="301" cy="269" r="9" fill="#fff"/>' + arrow(301, 276, 301, 262, RED, 2, 7)]
b += [hull(430, 326, '#8a5a3a', 1.12), '<path d="M250 352 C330 366 520 366 610 350 L610 400 L250 400 Z" fill="#b9d0d8"/>', '<path d="M262 356 q14 -8 28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0" fill="none" stroke="#fff" stroke-width="2.4"/>']
b += [f'<path d="M{760-k} 120 A{k} {k} 0 0 1 {760-k*.7:.0f} {120-k*.7:.0f} M{760-k} 120 A{k} {k} 0 0 0 {760-k*.7:.0f} {120+k*.7:.0f}" fill="none" stroke="#8a979b" stroke-width="4" stroke-linecap="round" opacity="{.75-k/220:.2f}"/>' for k in (30, 60, 90)]
save('2-fog.svg', 760, 400, b, 'A rowing boat in thick fog. Oliver sits in the bow with a compass, Nell rows, Alice counts. The call from the pier comes out of the white on the right. In front of them a yellow boat comes out of the fog, and behind it two more are almost invisible')

# ---- 3. the twelve boats, Monday and Sunday
b = []; X, u = 236, 46
for Y, nights in ((262, 0), (552, 6)):
    b += [f'<rect x="12" y="{Y-250}" width="676" height="280" fill="#e2eff4"/>']
    for i in range(-4, 10): b.append(line(X+u*i, Y-250, X+u*i, Y+30, '#cfe0e7', 1))
    for i in range(6): b.append(line(12, Y-u*i, 688, Y-u*i, '#cfe0e7', 1))
    b.append(line(X, Y, X+u*9.3, Y-u*4.65, GOLD, 5, ROAD))
    if not nights: b.append(line(X, Y, X-u*4.6, Y-u*4.6, '#7c3aed', 2, 'stroke-dasharray="6 7" opacity=".6"'))
    b.append(post(X, Y+6, .5))
    order = sorted(range(12), key=lambda i: place(SHARES[i], nights)[1], reverse=True)
    for i in order:
        x, y = place(SHARES[i], nights); b.append(boat(X+u*x+(0 if i < 11 or not nights else -17), Y-u*y-5, COLOURS[i], .46 if i < 11 else .36))
save('3-twelve.svg', 700, 594, b, 'Two charts. On Monday eleven boats lie loosely on both sides of a dotted road, and a small purple boat lies on another road to the northwest. On Sunday the eleven lie on the dotted road and the purple boat lies beside the post in the middle')

# ---- 4. the start
b = ['<rect width="760" height="430" fill="#e6f1f5"/>', '<rect y="250" width="760" height="180" fill="#a9cfdd"/>', '<path d="M0 250 C60 214 130 212 190 250 Z" fill="#bcd0a4"/>', '<path d="M610 250 C660 206 730 204 760 222 L760 250 Z" fill="#bcd0a4"/>']
b += [f'<g opacity=".8">{boat(x, 244-(i % 3)*5, HULL[i % 6], .52)}</g>' for i, x in enumerate(range(206, 612, 34))]
b += [boat(x, y, c, .72 if c != HULL[4] else .5) for x, y, c in ((404, 316, HULL[2]), (468, 300, HULL[0]), (530, 322, HULL[3]), (596, 302, HULL[1]), (660, 324, HULL[5]), (720, 304, HULL[2]), (500, 362, HULL[5]), (566, 372, HULL[1]), (632, 366, HULL[2]), (698, 374, HULL[3]), (738, 346, HULL[1]), (436, 364, HULL[4]))]
b += [f'<path d="M{x} {y} q8 -6 16 0 t16 0" fill="none" stroke="#fff" stroke-width="2"/>' for x, y in ((420, 402), (560, 408), (680, 412), (500, 420))]
b += [f'<rect x="0" y="372" width="372" height="16" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/>'] + [f'<rect x="{x}" y="388" width="13" height="42" fill="#8a6a42"/>' for x in (30, 130, 230, 330)]
b += [f'<rect x="{x}" y="28" width="11" height="346" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/>' for x in (58, 330)]
b += [line(52, 40, 352, 40, INK, 3)]
b += [f'<path d="M76 92 Q104 124 130 110 T196 104 T262 114 T322 96 Q306 170 318 236 Q288 206 258 220 T200 234 T138 224 T82 240 Q92 160 76 92 Z" fill="#fff" stroke="{INK}" stroke-width="2"/>']
b += [f'<path d="M{x} {y} Q{x+10} {y+62} {x+dx} {z} L{x+dx+34} {z-6} Q{x+42} {y+64} {x+36} {y+2} Z" fill="{RED}" opacity=".9"/>' for x, y, dx, z in ((116, 113, 0, 226), (188, 107, 4, 235), (258, 113, 0, 220))]
b += [line(76, 92, 62, 52, INK, 1.6), line(322, 96, 340, 54, INK, 1.6)]
b += [person('oliver', 128, 372, .98, 1, 26), person('alice', 212, 372, .98, -1, 40), line(150, 283, 196, 283, '#55524c', 7), person('sorrel', 290, 372, .98, 1, 52), cat(38, 372, .62, '#22211f')]
save('4-start.svg', 760, 430, b, 'Sunday at noon. On the pier Oliver and Alice pull one long iron pin together, and the red and white starting sail falls from between two masts. Sorrel lifts her arm, the cat watches, and the boats begin to run')

# ---- the still of the play
b = []; X, Y, u = 320, 262, 40
b.append('<rect width="640" height="340" fill="#e2eff4"/>')
for i in range(-8, 9): b.append(line(X+u*i, 0, X+u*i, 340, '#c9dce4', 1))
for i in range(-2, 6): b.append(line(0, Y-u*i, 640, Y-u*i, '#c9dce4', 1))
b += [line(X, Y, X+u*7.8, Y-u*3.9, GOLD, 5, ROAD), line(X, Y, X-u*4, Y+u*2, GOLD, 5, ROAD), post(X, Y+6, .55)]
trail = [place((2, 3), n) for n in range(6)]
b += [f'<circle cx="{X+u*x:.1f}" cy="{Y-u*y:.1f}" r="5" fill="{RED}" opacity=".55"/>' for x, y in trail] + [boat(X+u*trail[0][0], Y-u*trail[0][1]-8, HULL[0], .7)]
save('play-still.svg', 640, 340, b, 'The bay with the iron post in the middle and a dotted road through it. A red boat lies one square east and five north, and dots show its places in the next nights, nearer to the road each time')
