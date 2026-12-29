"""The pictures of A1 8.2: the bent pattern board, the turns between two degrees, the squares that go flat."""
from math import atan2, cos, degrees, radians, sin

from kit import *

A = lambda x, y: (4*x + y, 2*x + 3*y)          # the pattern board of Nell after the storm

def poly(p, fill, c=INK, w=2, extra=''):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" {extra}/>'

def turn(d):
    v = (cos(radians(d)), sin(radians(d))); w = A(*v)
    return degrees(atan2(v[0]*w[1]-v[1]*w[0], v[0]*w[0]+v[1]*w[1]))

# ---- 1. the loft: the small sail on the table, the large sail on the floor, the same scale for both
sail = [(0, 0), (0, 1.35), (.8, .1)]
b = ['<rect y="318" width="760" height="52" fill="#e9dcc0"/>', '<path d="M0 60 L380 8 L760 60" fill="none" stroke="#cdbb95" stroke-width="10"/>']
fx, fy, u = 236, 304, 43
b += [f'<rect x="214" y="58" width="300" height="262" fill="#cdb48a" stroke="{WOOD}" stroke-width="5"/>']
b += [line(214, y, 514, y, '#bfa577', 1) for y in range(84, 320, 26)]
b += [poly([(fx+u*4*x, fy-u*4*y) for x, y in sail], 'none', '#fff', 2, 'stroke-dasharray="6 6"')]
b += [poly([(fx+u*p, fy-u*q) for p, q in (A(*s) for s in sail)], '#fffdf7', RED, 3, 'fill-opacity=".9"')]
b += [f'<rect x="66" y="226" width="112" height="10" fill="{WOOD}"/>', line(78, 236, 78, 330, WOOD, 7), line(166, 236, 166, 330, WOOD, 7)]
b += [f'<rect x="80" y="150" width="84" height="76" fill="#fff" stroke="{SOFT}"/>', poly([(100+u*x, 218-u*y) for x, y in sail], '#dfe9f7', BLUE, 2.5)]
tip = (fx+u*A(0, 1.35)[0], fy-u*A(0, 1.35)[1])
b += [line(100, 218-u*1.35, 196, 92, INK, 4), line(196, 92, tip[0], tip[1], INK, 4), f'<circle cx="196" cy="92" r="6" fill="{GOLD}" stroke="{INK}"/><circle cx="{tip[0]:.1f}" cy="{tip[1]:.1f}" r="5" fill="#fff" stroke="{INK}"/>']
b += ['<path d="M208 0 C216 34 196 60 206 84" fill="none" stroke="#6b4a2b" stroke-width="11" stroke-linecap="round"/><path d="M210 40 C226 44 240 34 250 22" fill="none" stroke="#6b4a2b" stroke-width="5" stroke-linecap="round"/>']
b += [f'<ellipse cx="{x}" cy="{y}" rx="13" ry="7" fill="{GREEN}" transform="rotate({r} {x} {y})"/>' for x, y, r in ((254, 18, -30), (238, 24, 30), (190, 44, 20), (226, 60, 40), (184, 70, -20), (262, 34, 20))]
b += [person('nell', 566, 344, 1.12, -1, 12), person('oliver', 632, 346, 1.12, -1), person('alice', 32, 346, 1.12, 1)]
b += ['<path d="M664 344 L664 322 C680 312 728 312 744 322 L744 344 Z" fill="#fff" stroke="#bdb8aa" stroke-width="1.5"/><path d="M664 332 L744 332" stroke="#d8d2c2"/>', cat(704, 318, .85, look=-1)]
save('1-loft.svg', 760, 370, b, 'A small sail on a table, and beside it the large sail that the bent board draws: it leans over to the right; the dashed sail is the one that Nell wants; the cat lies on a folded sail')

# ---- 2. the turns for whole degrees
X, Y = (lambda d: 60+50*(d+68)), (lambda t: 118-15*t)
b = [line(40, 118, 530, 118, INK, 1.4)]
for t in (-6, -3, 3, 6): b += [line(40, Y(t), 530, Y(t), SOFT, 1), text(34, Y(t)+4, f'{abs(t)}°', 12, INK, 'end')]
b.append(text(34, 122, '0', 12, INK, 'end'))
b.append(f'<rect x="{X(-64)}" y="22" width="50" height="196" fill="#fbe6d2"/>'); b.append(line(X(-64), 118, X(-63), 118, INK, 1.4))
for d in range(-68, -58):
    c = RED if d in (-64, -63) else INK
    b += [line(X(d), 118, X(d), Y(turn(d)), c, 1.5), f'<circle cx="{X(d)}" cy="{Y(turn(d)):.1f}" r="5" fill="{c}"/>', text(X(d), 236, f'{-d}°', 13, c)]
b += [text(X(-63.5), 46, '?', 26, RED)]
save('2-between.svg', 560, 246, b, 'The turn of the line for each whole degree from 68 to 59 below east: from about 6 degrees to one side to 7 degrees to the other side, and the change of side is between 64 and 63')

# ---- 3. the squares
b = []; u = 17
for k, lam in enumerate(range(6)):
    f = lambda x, y, lam=lam: (A(x, y)[0]-lam*x, A(x, y)[1]-lam*y)
    P = [f(0, 0), f(1, 0), f(1, 1), f(0, 1)]; xs, ys = [p[0] for p in P], [p[1] for p in P]
    cx = 92+176*(k % 3); cy = 92+162*(k//3)
    ox, oy = cx-u*(min(xs)+max(xs))/2, cy+u*(min(ys)+max(ys))/2
    area = (4-lam)*(3-lam)-2; c = BLUE if area > 0 else (RED if area == 0 else GOLD)
    b += [line(ox+u*i, cy-62, ox+u*i, cy+52, '#ece6d6', 1) for i in range(-9, 10) if abs(ox+u*i-cx) < 80]
    b += [line(cx-80, oy-u*j, cx+80, oy-u*j, '#ece6d6', 1) for j in range(-9, 10) if -62 <= oy-u*j-cy <= 52]
    if area: b.append(poly([(ox+u*x, oy-u*y) for x, y in P], c, c, 2, 'fill-opacity=".22"'))
    else:
        b.append(line(ox+u*min(P, key=lambda p: (p[1], p[0]))[0], oy-u*min(ys), ox+u*max(P, key=lambda p: (p[1], p[0]))[0], oy-u*max(ys), c, 5))
    b += [f'<circle cx="{ox:.1f}" cy="{oy:.1f}" r="3.4" fill="{INK}"/>', text(cx-74, cy-46, f'{lam}', 19, c, 'start', 'font-weight="bold"')]
save('3-squares.svg', 536, 306, b, 'What is left of a square of one foot after 0, 1, 2, 3, 4 and 5 times the line are taken away; for 2 and for 5 only a line is left')

# ---- the still picture of the play
b = []; u = 26; f = lambda x, y: (A(x, y)[0]-x, A(x, y)[1]-y)
b += [line(40+u*i, 16, 40+u*i, 224, SOFT, 1) for i in range(0, 8)] + [line(40, 224-u*j, 40+u*7, 224-u*j, SOFT, 1) for j in range(0, 9)]
b += [poly([(66+u*x, 198-u*y) for x, y in (f(0, 0), f(1, 0), f(1, 1), f(0, 1))], BLUE, BLUE, 2.5, 'fill-opacity=".22"'), f'<circle cx="66" cy="198" r="4" fill="{INK}"/>']
b += [line(250, 150, 420, 150, INK, 1.4)]
pts = [(250+25*l+10, 150-11*((4-l)*(3-l)-2)) for l in [i/10 for i in range(0, 64)]]
pts = [p for p in pts if p[1] > 14]
b += [f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{GOLD}" stroke-width="3"/>']
b += [f'<circle cx="{260+25}" cy="{150-44}" r="7" fill="{BLUE}"/>'] + [f'<circle cx="{260+25*l}" cy="150" r="5" fill="{RED}"/>' for l in (2, 5)] + [line(260+25*l, 146, 260+25*l, 154, INK, 1.2) + text(260+25*l, 200, str(l), 13) for l in range(7)]
save('play-still.svg', 440, 240, b, 'The square that is left after 1 is taken away has the size 4; the curve of the sizes meets the line at 2 and at 5')
