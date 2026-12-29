"""The pictures of A1 10.1. Every bar is drawn from the numbers of the tale."""
from math import cos, radians, sin

from kit import BLUE, GOLD, GREEN, INK, RED, SOFT, WOOD, arrow, cat, line, person, save, text

ELEANOR = ('nell', dict(coat='#2b3350', hair='#3a2a22', h=132))
VERITY = ('oliver', dict(coat='#3f7a4a', hair='#26211f', legs='#4a4a55', h=128))
ARTHUR = ('dealer', dict(coat='#80868f', hair='#5d5850', legs='#4a4a55'))
WAVE, MARCH, STRANGER, ROW = (1, 1, -1, -1), (1, -1, 1, -1), (1, -1, -1, 1), (10, -6, -4, 0)
BLACK = '#26211f'


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def disc(x, y, r, c, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" {extra}/>'


def piano(x, y, s=1.0):
    """A grand piano seen from its long side, with the keys on the left; (x, y) is the floor under the front leg."""
    g = [f'<path d="M26 -112 L188 -186 L312 -176 L250 -112 Z" fill="#3a332f" stroke="{BLACK}" stroke-width="3" stroke-linejoin="round"/>',
         line(150, -112, 158, -166, WOOD, 5),
         f'<path d="M-22 -112 H266 Q288 -112 286 -88 V-74 H-22 Z" fill="{BLACK}"/>', rect(-46, -90, 40, 16, BLACK), rect(-44, -96, 38, 7, '#fff', f'stroke="{INK}"'),
         *(line(-44+k*7.6, -96, -44+k*7.6, -89, INK, 1) for k in range(1, 5)), rect(-10, -106, 270, 4, GOLD)]
    for u in (-4, 118, 250):
        g += [line(u, -74, u, -8, BLACK, 9), disc(u, -5, 5, GOLD, f'stroke="{INK}"')]
    g += [line(28, -74, 28, -14, BLACK, 4), f'<path d="M28 -12 h-16" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/>']
    return f'<g transform="translate({x} {y}) scale({s})">{"".join(g)}</g>'


# ---- 1: the hall
b = [rect(0, 0, 760, 390, '#ece3d2'), "<path d=\"M560 0 L760 0 V390 L640 330 L560 300 Z\" fill=\"#ddd0b8\"/>", line(560, 0, 560, 300, '#b9a98a', 2)]
b += [rect(70, 40, 96, 120, '#dceaf0', f'stroke="{WOOD}" stroke-width="8"'), line(118, 40, 118, 160, WOOD, 4), line(70, 100, 166, 100, WOOD, 4)]
b += ['<path d="M70 160 L166 160 L330 330 L130 330 Z" fill="#fff" opacity=".35"/>']
b += [f'<path d="M0 318 L560 300 L760 372 V390 H0 Z" fill="#c9a877" stroke="{INK}"/>', *(line(40+k*110, 317-k*3.4, 10+k*140, 390, '#a5814f', 1.5) for k in range(6))]
b += [piano(372, 352, .98)]
# the strings and their shares
for k, (h, c) in enumerate(((44, '#8fb8ff'), (16, '#ff9b6a'), (32, '#9fe0b0'), (10, '#fff'), (24, '#f0c95a'))):
    x = 478+k*32
    b += [f'<path d="M{x} {238-h} q7 {h*.25:.1f} 0 {h*.5:.1f} t0 {h*.5:.1f}" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round"/>']
b += [cat(436, 243, .72, INK, 1)]
b += [person(ELEANOR, 292, 356, 1.08, 1, 8), person('oliver', 168, 366, 1.05, 1, 20), person('alice', 86, 368, 1.05, 1, -50), person(VERITY, 706, 378, 1.05, -1, 10), line(658, 262, 658, 282, GOLD, 4)]
save('1-hall.svg', 760, 390, b, 'An empty hall with a dusty window. A grand piano stands in the corner, and a cat stands on its strings. Over the strings there are waves of different sizes. A woman sits at the keys, and a tuner and two children listen')


# ---- 2: the beats, one under the other
def bars(x, y, v, u, c, w=46, step=110):
    """Bars for the four beats around the line y; u is the height of one."""
    out = [line(x-46, y, x+3*step+46, y, SOFT, 2)]
    for i, t in enumerate(v):
        h = u*abs(t)
        out += [rect(x+i*step-w/2, y-h if t > 0 else y, w, h, c, f'stroke="{INK}" stroke-width="1.5"') if t else '']
    return out


b = []
for y, v, c, s in ((70, WAVE, BLUE, 'W'), (190, MARCH, RED, 'M'), (330, [WAVE[i]*MARCH[i] for i in range(4)], '#cfc6b2', '×')):
    b += bars(170, y, v, 38, c) + [text(74, y+9, s, 28, INK if s == '×' else c)]
    b += [text(170+110*i, y-14 if t < 0 else y+26, '1' if t > 0 else '−1', 20) for i, t in enumerate(v)]
b += [line(54, 256, 620, 256, INK, 2), text(590, 339, '= 0', 30)]
save('2-beats.svg', 660, 390, b, 'Four beats in three rows. The upper row goes up, up, down, down. The second goes up, down, up, down. The products under them are 1, −1, −1 and 1, and the sum is 0')

# ---- 3: the row of Arthur is taken apart
b, u = [], 9
for k, (n, v, c, s) in enumerate(((1, ROW, '#8d877a', ''), (2, WAVE, BLUE, '2'), (3, MARCH, RED, '3'), (5, STRANGER, GREEN, '5'))):
    y = (126, 266, 370, 492)[k]
    w = [n*t for t in v]
    b += bars(190, y, w, u, c) + ([text(76, y+11, s, 34, c)] if s else [])
    b += [text(190+110*i, (y-u*t-8 if t > 0 else y-10 if t == 0 else y-8), str(t).replace('-', '−'), 20) for i, t in enumerate(w)]
b += [line(54, 214, 600, 214, INK, 2), '<path d="M36 228 q-14 0 -14 14 V364 q0 12 -10 14 q10 2 10 14 V524 q0 14 14 14" fill="none" stroke="#8d877a" stroke-width="3"/>']
save('3-shares.svg', 620, 559, b, 'The upper row of bars has the heights 10, −6, −4 and 0. Under it are its three parts: 2, 2, −2, −2, then 3, −3, 3, −3, then 5, −5, −5, 5')

# ---- 4: the two angles
b = []
for x, deg in ((70, 90), (390, 78.463)):
    y, r = 240, 190
    a = radians(deg)
    b += [arrow(x, y, x+r, y, BLUE, 6, 18), arrow(x, y, x+r*cos(a), y-r*sin(a), RED, 6, 18), text(x+r+4, y+32, 'W', 24, BLUE), text(x+r*cos(a)+26, y-r*sin(a)+14, 'M', 24, RED)]
    if deg == 90:
        b += [f'<path d="M{x} {y-30} h30 v30" fill="none" stroke="{INK}" stroke-width="2.5"/>', text(x+66, y-44, '90°', 24)]
    else:
        b += [f'<path d="M{x+42} {y} A42 42 0 0 0 {x+42*cos(a):.1f} {y-42*sin(a):.1f}" fill="none" stroke="{INK}" stroke-width="2.5"/>', text(x+86, y-44, '&lt; 90°', 24), line(x, y, x, y-r, SOFT, 3, 'stroke-dasharray="3 8"')]
save('4-angles.svg', 640, 290, b, 'Two pairs of arrows. In the first pair the angle is 90 degrees. In the second pair one arrow leans towards the other, and the angle is 78.5 degrees')

# ---- the still picture of the play
b = []
for x, y, v, c, s in ((130, 60, WAVE, BLUE, 'W'), (130, 146, MARCH, RED, 'M')):
    b += bars(x, y, v, 26, c, 40, 84) + [text(52, y+9, s, 26, c)]
b += bars(130, 280, (1, -2, 0, 1), 30, GOLD, 40, 84) + [text(52, 290, '?', 32, INK), line(30, 200, 610, 200, INK, 2)]
b += [text(130+84*i, 372, s, 20) for i, s in enumerate(('1', '−2', '0', '1'))]
b += [arrow(520, 330, 520, 230, INK, 4, 14), arrow(520, 330, 520+100*cos(radians(66)), 330-100*sin(radians(66)), GOLD, 5, 14), text(566, 366, '?', 28)]
save('play-still.svg', 640, 390, b, 'The bars of the Wave and of the March, and under them four bars of a new tune, with a question mark')
