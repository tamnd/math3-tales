"""The pictures of A1 11.6: the stripe of the dome, two crossings, five drawings with a thumb, Saturday night."""
import runpy
from pathlib import Path

from kit import *

S = runpy.run_path(str(Path(__file__).with_name('sums.py')))
HENRY = ('abel', dict(coat='#3d5a66', hair='#4a3a2c', h=158))
FRED = ('bernard', dict(coat='#5f7480', hair='#8d8a86'))
WILLIAM = ('bernard', dict(coat='#b07a3c', hair='#6b4a2e'))
THOMAS = ('officer', dict(coat='#2f4f7f', hair='#a9764a'))
YARROW = ('clara', dict(coat='#7a5a3a', hair='#a9a39a'))
NIGHT, STAR = '#22304a', '#f4e3b0'


def dot(x, y, c, r=6, w=1.5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="#fff" stroke-width="{w}"/>'


def star(x, y, r=4, c=STAR):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"/>'


# ---- 1. the sky over the Fence: the slit of the dome along the twenty, the small window of the telescope
U = 17
X = lambda x: 205+U*x
Y = lambda y: 392-U*y
b = [f'<rect width="760" height="440" fill="{NIGHT}"/>']
b += [f'<path d="M{X(-2.5):.1f} {Y(20.7):.1f} L{X(-.7):.1f} {Y(22.5):.1f} L{X(22.5):.1f} {Y(-.7):.1f} L{X(20.7):.1f} {Y(-2.5):.1f} Z" fill="#46608c"/>']
b += [line(X(-1), Y(21), X(21), Y(-1), GOLD, 3)]
b += [star(X(x), Y(y), 1.6, '#aab6cc') for x, y in ((3, 4), (6, 9), (2, 13), (15, 15), (19, 12), (24, 6), (27, 18), (12, 20), (-6, 8), (-9, 17), (8, 2), (28, 10), (-4, 3))]
b += [star(X(20*k/6), Y(0), 6) for k in range(7)]
for x, y, lab in ((20, 0, '20 + 0'), (10, 10, '10 + 10'), (0, 20, '0 + 20')):
    b += [dot(X(x), Y(y), GOLD, 7), text(X(x)+20, Y(y)-10, lab, 22, '#fff', 'start')]
b += [f'<circle cx="{X(5):.1f}" cy="{Y(15):.1f}" r="{1.5*U}" fill="none" stroke="#fff" stroke-width="3"/>']
b += [arrow(X(0), 424, X(20), 424, STAR, 3, 11), arrow(X(-3), Y(0), X(-3), Y(20), STAR, 3, 11), text(X(10), 416, 'x', 20, STAR), text(X(-3)-16, Y(10), 'y', 20, STAR)]
save('1-stripe.svg', 760, 440, b, 'A night sky. Seven stars stand in a row at the bottom. A slanting golden line runs from 20 + 0 at the right through 10 + 10 to 0 + 20 at the top left. A small circle on the line is the window of the telescope')

# ---- 2. the needle and the honest crossing
b = []
V = 14.2
for ox in (24, 392):
    b += [f'<rect x="{ox}" y="18" width="344" height="356" rx="10" fill="#fff" stroke="{SOFT}"/>']
P = lambda ox, x, y: (ox+34+V*x, 346-V*y)
A = lambda ox, p, q, c, w, e='': line(*P(ox, *p), *P(ox, *q), c, w, e)
for ox in (24, 392):
    b += [A(ox, (-.8, 0), (21, 0), INK, 1.5), A(ox, (0, -.8), (0, 21.6), INK, 1.5)]
b += [A(24, (20.4, -.4), (-.4, 20.4), GOLD, 9), A(24, (20.4, -.4), (-.4, 20.4), INK, 1.5)]
b += [dot(*P(24, 10, 10), GREEN, 9), dot(*P(24, 0, 20), RED, 9), arrow(P(24, 10, 10)[0]+22, P(24, 10, 10)[1]-14, P(24, 0, 20)[0]+38, P(24, 0, 20)[1]+2, RED, 4, 13)]
b += [text(P(24, 10, 10)[0]-14, P(24, 10, 10)[1]+26, '10, 10', 20, GREEN, 'end'), text(P(24, 0, 20)[0]+48, P(24, 0, 20)[1]-2, '0, 20', 20, RED, 'start'), text(P(24, 9, 15)[0], P(24, 9, 15)[1]-8, '0.01', 26, RED, 'start')]
b += [f'<rect x="{P(392, 0, 12)[0]:.1f}" y="{P(392, 0, 12)[1]:.1f}" width="{20*V:.1f}" height="{2*V:.1f}" fill="{BLUE}" opacity=".16"/>', A(392, (20.4, -.4), (-.4, 20.4), GOLD, 5), A(392, (0, 11), (20, 11), BLUE, 4), A(392, (8, 12), (10, 10), RED, 7)]
b += [dot(*P(392, 9, 11), GREEN, 9), text(P(392, 9, 11)[0]+14, P(392, 9, 11)[1]-25, '9, 11', 20, GREEN, 'start'), arrow(P(392, 17, 0)[0], P(392, 0, 13.6)[1], P(392, 17, 0)[0], P(392, 0, 12)[1], BLUE, 3, 9), arrow(P(392, 17, 0)[0], P(392, 0, 8.4)[1], P(392, 17, 0)[0], P(392, 0, 10)[1], BLUE, 3, 9), text(P(392, 17, 0)[0]+16, P(392, 0, 13)[1], '1', 26, BLUE, 'start')]
save('2-crossing.svg', 760, 390, b, 'Left: two lines that lie on top of each other, with the crossing at 10, 10 and at 0, 20. A mistake of 0.01 makes the whole way. Right: a slanting line and a level one cross at 9, 11. If the level one is wrong by 1, the crossing stays near')

# ---- 3. Frederick's sheet: five nights, the row of seven stars, thumbs up to the light
b = [f'<path d="M20 26 L738 18 L742 392 L24 398 Z" fill="#fbf6e8" stroke="{SOFT}" stroke-width="2"/>', *[line(20+144*k, 26-1.6*k, 24+144*k, 397-k, '#ddd2b8', 1.5, 'stroke-dasharray="5 5"') for k in range(1, 5)]]
H = 38


def thumb(x, y, c):
    """a thumb laid level, coming in from the right; its nail is at the left end"""
    return f'<path d="M{x+88} {y-H+3} H{x+18} C{x-6} {y-H+3} {x-6} {y-3} {x+18} {y-3} H{x+88} Z" fill="{c}" stroke="#8a5a3c" stroke-width="2"/><path d="M{x+20} {y-H+10} C{x+2} {y-H+9} {x+2} {y-10} {x+20} {y-10} Z" fill="#fbe7d6" stroke="#8a5a3c" stroke-width="1.2"/>'


for k, h in enumerate(S['THUMB']):
    ox, base = 34+143*k, 312
    along = float(S['FIRST'][k]-h)
    b += [dot(ox+8+18*j, base, INK, 4.5) for j in range(7)]
    b += [thumb(ox+36, base-6-H*j, '#e8b48c' if j % 2 == 0 else '#f0c8a6') for j in range(int(h))]
    lx = ox+10+5*along
    b += [star(lx, base-6-H*int(h), 8, GOLD), f'<circle cx="{lx:.1f}" cy="{base-6-H*int(h)}" r="8" fill="none" stroke="{INK}" stroke-width="1.5"/>', line(lx, base-10, lx, base-18-H*int(h)+24, INK, 1.2, 'stroke-dasharray="3 4"')]
    b += [text(ox+62, 362, int(h), 32, BLUE)]
save('3-thumb.svg', 760, 412, b, 'A sheet with five drawings. Over a row of seven dots thumbs are laid level on top of each other until they reach the light: 1, 3, 3, 3 and 5 of them')

# ---- 4. Saturday night
b = [f'<rect width="760" height="450" fill="{NIGHT}"/>']
b += [star(x, y, r, '#cfd6e4') for x, y, r in ((40, 60, 1.6), (110, 30, 2), (190, 84, 1.4), (300, 40, 1.8), (380, 100, 1.5), (430, 26, 2), (500, 70, 1.4), (60, 150, 1.5), (420, 170, 1.6), (150, 130, 1.8), (740, 300, 1.4))]
b += ['<path d="M0 262 C90 214 190 210 262 214 C400 224 520 330 760 372 L760 450 L0 450 Z" fill="#3f5a4a"/>']
b += [f'<rect x="96" y="140" width="136" height="92" fill="#cbb58d" stroke="{INK}" stroke-width="2"/>', f'<path d="M88 142 A76 76 0 0 1 240 142 Z" fill="#7d8790" stroke="{INK}" stroke-width="2"/>', f'<path d="M172 142 L182 66 A76 76 0 0 1 206 80 L200 142 Z" fill="#141d30" stroke="{INK}" stroke-width="1.5"/>']
b += [f'<g transform="translate(180 128) rotate(-58)"><rect x="-26" y="-9" width="84" height="18" rx="4" fill="{GOLD}" stroke="{INK}" stroke-width="1.5"/><rect x="58" y="-12" width="12" height="24" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/></g>', f'<path d="M206 232 V186 A15 15 0 0 1 236 186 V232 Z" transform="translate(-18 0)" fill="#f0d692" stroke="{INK}" stroke-width="1.5"/>']
# the queue goes down the hill
hill = lambda x: 214+(x-262)*.27+(0 if x < 330 else (x-330)*.09)
queue = [('sorrel', 268), (WILLIAM, 306), ('edmund', 344), ('nell', 382), (THOMAS, 420), (YARROW, 470), ('clara', 520), ('magnus', 560), ('dealer', 602), ('boris', 644), ('officer', 690)]
for who, x in queue:
    b += [person(who, x, hill(x)+22, .56, -1, 8 if who == YARROW else None)]
b += [line(x-13, hill(x)-13, x-13, hill(x)-4, INK, 1.2)+star(x-13, hill(x), 5, '#ffd76a') for x in (306, 420, 560, 644)]
b += [f'<path d="M498 {hill(498)+22:.0f} l3 -14 h-20 l3 14 Z" transform="translate(4 0)" fill="#b5663a" stroke="{INK}"/>', line(495, hill(498)+8, 495, hill(498)-16, '#6b4a2e', 2)]
b += [f'<ellipse cx="{495+dx}" cy="{hill(498)+dy:.0f}" rx="6" ry="2.6" fill="#8fbf7a" transform="rotate({r} {495+dx} {hill(498)+dy:.0f})"/>' for dx, dy, r in ((-6, -8, 30), (6, -12, -30), (-5, -17, 30))]
b += [person(FRED, 730, hill(730)+24, .6, -1), person('oliver', 40, 256, .62, 1, 30), person('alice', 74, 246, .62, 1), cat(20, 270, .5)]
# the round window: 3 fingers wide, the light 0.7 along and 0.7 below the middle
cx, cy, r = 618, 128, 104
b += [line(236, 82, 520, 90, '#8fa3c4', 1.5, 'stroke-dasharray="4 6"'), f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#0f1728" stroke="{GOLD}" stroke-width="7"/>']
k = r/1.5
b += [line(cx-k*1.02, cy-k*1.02, cx+k*1.02, cy+k*1.02, '#9fb0cc', 1.5), line(cx-12, cy, cx+12, cy, '#fff', 1.5), line(cx, cy-12, cx, cy+12, '#fff', 1.5)]
lx, ly = cx+k*.7, cy+k*.7
b += [f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="16" fill="{STAR}" opacity=".25"/>', star(lx, ly, 8), star(cx-50, cy+40, 1.8), star(cx+30, cy-62, 1.6), star(cx-34, cy-70, 1.4)]
save('4-night.svg', 760, 450, b, 'Night. An observatory with an open dome stands on a hill, and a long line of people with lanterns goes down the slope. One of them carries a small tree in a pot. A round window shows the light a little to the right and below the middle')

# ---- the still picture of the play
b = [f'<rect x="150" y="10" width="340" height="310" rx="10" fill="{NIGHT}"/>']
Q = lambda x, y: (178+13.6*x, 300-13.6*y)
b += [star(*Q(20*j/6, 0), 5) for j in range(7)] + [line(*Q(20, 0), *Q(0, 20), GOLD, 4), line(*Q(-1, 11), *Q(21, 11), '#8fb4ff', 4), f'<circle cx="{Q(9, 11)[0]:.1f}" cy="{Q(9, 11)[1]:.1f}" r="{1.5*13.6:.1f}" fill="none" stroke="#fff" stroke-width="3"/>', dot(*Q(9, 11), '#fff', 5)]
b += [text(Q(9, 11)[0]+30, Q(9, 11)[1]-14, '9, 11', 24, '#fff', 'start')]
save('play-still.svg', 640, 330, b, 'A golden slanting line and a blue level line over seven stars cross at 9, 11. A white circle around the crossing is the window of the telescope')
