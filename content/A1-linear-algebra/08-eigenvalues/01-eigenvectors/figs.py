"""The pictures of A1 8.1: the rubber sheet, the arrow that is chased, the sliding cards."""
from math import atan2, cos, radians, sin

from kit import *

A = lambda x, y: (2*x + y, x + 2*y)          # the machine of the tale
PAWS = [(1, -1), (-1.35, .35), (-.55, 1.3), (.45, .95), (1.4, .3), (-1.0, -.75), (.15, -1.35)]
def sheet(cx, cy, u, f, special=False, faint=False):
    b, R = [], 1.75
    for i in range(-3, 4):
        t = i*R/3
        for p, q in (((t, -R), (t, R)), ((-R, t), (R, t))):
            (x1, y1), (x2, y2) = f(*p), f(*q)
            b.append(line(cx+u*x1, cy-u*y1, cx+u*x2, cy-u*y2, SOFT, 1))
    for k in range(24):
        a = radians(15*k); v = f(cos(a), sin(a)); c, w = '#8d897d', 1.3
        if special and 15*k in (45, 225): c, w = BLUE, 3
        if special and 15*k in (135, 315): c, w = RED, 3
        b.append(arrow(cx, cy, cx+u*v[0], cy-u*v[1], c, w, 7))
    return b

cx, cy, u = 322, 168, 74; R = 1.75*u
b = ['<rect y="306" width="760" height="54" fill="#efe6d0"/>', f'<rect x="{cx-R-13}" y="{cy-R-13}" width="{2*R+26}" height="{2*R+26}" fill="{PAPER}" stroke="{WOOD}" stroke-width="13" rx="4"/>']
b += sheet(cx, cy, u, lambda x, y: (x, y))
b += [paw(cx+u*x, cy-u*y, 1.25) for x, y in PAWS]
b += [line(cx+R+13, 190, cx+R+44, 190, INK, 5), line(cx+R+44, 190, cx+R+44, 222, INK, 5), line(cx+R+36, 222, cx+R+54, 222, WOOD, 8)]
b += [person('abel', 553, 338, 1.12, -1, -24), person('oliver', 118, 338, 1.12, 1, 18), person('alice', 58, 340, 1.12, 1)]
b += [f'<rect x="628" y="206" width="112" height="126" fill="{WOOD}"/>', line(684, 214, 684, 326, PAPER, 2),
      f'<circle cx="677" cy="268" r="2.6" fill="{PAPER}"/><circle cx="691" cy="268" r="2.6" fill="{PAPER}"/>', cat(684, 206, 1.05)]
b += [paw(x, y, .7) for x, y in ((470, 345), (492, 338), (514, 349), (620, 345), (641, 350))]
save('1-frame.svg', 760, 360, b, 'Alice and Oliver look at a rubber sheet in a frame, with 24 arrows and 7 paw prints; the professor holds the crank; the cat sits on the cupboard')

cx, cy = 46, 238; b = [line(cx, cy, cx+212, cy-212, BLUE, 1.5, 'stroke-dasharray="5 5"')]
v = (1.0, 0.0); lab = []
for n in range(6):
    a = atan2(v[1], v[0]); L = 262 - 8*n if n < 1 else 250
    c = [INK, '#5d5a52', '#77736a', '#918d82', '#aaa699', '#c0bcae'][n]
    x, y = cx+L*cos(a), cy-L*sin(a)
    b.append(arrow(cx, cy, x, y, c, 2.2, 10))
    if n < 4: lab.append(text(x+8, y+4, f'{n}', 14, INK, 'start'))
    v = A(*v)
b += lab + [text(cx+216, cy-216, '45°', 14, BLUE, 'start')]
save('2-chase.svg', 345, 255, b, 'The directions of one arrow after 0, 1, 2 and more trips: 0, 26.6, 38.7, 42.9, 44.3 and 44.8 degrees, closer and closer to 45')

b = []
b += sheet(118, 190, 46, lambda x, y: (x, y), True)
b += [paw(118+46*x, 190-46*y, .8) for x, y in PAWS]
b += [arrow(118, 190, 118+46, 190-46, BLUE, 3, 9), arrow(118, 190, 118+46, 190+46, RED, 3, 9)]
b += [arrow(228, 190, 262, 190, INK, 2.5, 11)]
cx, cy, u = 430, 190, 34
b += sheet(cx, cy, u, A, True)
b += [paw(cx+u*A(*p)[0], cy-u*A(*p)[1], .7) for p in PAWS]
b += [arrow(cx, cy, cx+3*u, cy-3*u, BLUE, 3.4, 11), arrow(cx, cy, cx+u, cy+u, RED, 3.4, 9)]
b += [text(168, 138, '(1, 1)', 13, BLUE, 'start'), text(170, 252, '(1, −1)', 13, RED, 'start'),
      text(cx+3*u+6, cy-3*u-4, '(3, 3)', 13, BLUE, 'start'), text(cx+u+10, cy+u+16, '(1, −1)', 13, RED, 'start')]
save('3-before-after.svg', 640, 380, b, 'Before and after the machine: (1, 1) goes to (3, 3), and (1, -1) stays (1, -1)')

def cards(x0, k):
    b, n, w, h = [], 14, 150, 9
    base = 170; mid = n*h/2
    for i in range(n):
        y = base-(i+1)*h; s = k*((i+.5)*h-mid)
        b.append(f'<rect x="{x0+s:.1f}" y="{y}" width="{w}" height="{h-1}" fill="#f3ecd9" stroke="{SOFT}"/>')
    cx, cy = x0+w/2, base-mid
    for j in range(8):
        a = radians(45*j); x, y = 50*cos(a), 50*sin(a)
        hor = j in (0, 4)
        b.append(arrow(cx, cy, cx+x+k*y, cy-y, BLUE if hor else INK, 3 if hor else 1.8, 9))
    return b
b = cards(30, 0) + [arrow(212, 107, 246, 107, INK, 2.5, 11)] + cards(300, .8)
save('4-cards.svg', 500, 195, b, 'The side of a pile of cards before and after a push; only the arrows along the cards keep their direction')

b, a = [], radians(30); v = (cos(a), sin(a)); w = A(*v)
for i in range(-3, 4):
    for p, q in (((i, -3), (i, 3)), ((-3, i), (3, i))): b.append(line(180+52*p[0], 130-52*p[1], 180+52*q[0], 130-52*q[1], SOFT, 1))
b += [arrow(180, 130, 180+52*w[0], 130-52*w[1], '#93b4f5', 5, 14), arrow(180, 130, 180+52*v[0], 130-52*v[1], INK, 4, 11)]
save('play-still.svg', 360, 260, b, 'An arrow at 30 degrees goes in, and an arrow at about 40 degrees comes out')
