"""The pictures of A1 11.2: the lath on five cords, the level lath and the lath at rest, the floor with two streets."""
from kit import *

MARKS = [1.5, 4.5, 5, 5.5, 8.5]
REST = [2+1.5*t for t in range(5)]
LATH = '#d9b779'


def nail(x, y):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{INK}"/>'


def lath(P, ya, yb, over=.45, w=13):
    k = (yb-ya)/4; (x1, y1), (x2, y2) = P(-over, ya-k*over), P(4+over, yb+k*over)
    return line(x1, y1, x2, y2, INK, w+3) + line(x1, y1, x2, y2, LATH, w)


def cords(P, ys, w=4):
    return [line(*P(t, MARKS[t]), *P(t, ys[t]), RED, w) for t in range(5) if MARKS[t] != ys[t]]

# ---- 1. the wall: sheet, nails, cords, lath, the wheel with the bag of sand
P = lambda t, y: (150+92*t, 372-30*y)
b = ['<rect width="760" height="460" fill="#e9dec8"/>', '<rect y="410" width="760" height="50" fill="#c9ad7f"/>', f'<rect x="96" y="76" width="472" height="318" fill="#fff" stroke="{SOFT}" stroke-width="2"/>']
b += [line(*P(t, 0), *P(t, 9.4), '#eae4d4', 1.2) for t in range(5)] + [line(*P(-.4, y), *P(4.4, y), '#eae4d4', 1.2) for y in range(0, 10)]
b += [text(P(t, 0)[0], 390, t, 16) for t in range(5)]
m = P(2, 5)
b += [f'<path d="M{m[0]} {m[1]} L{m[0]} 40 M{m[0]-16} 24 L60 24" fill="none" stroke="{INK}" stroke-width="2.5"/>', f'<path d="M{m[0]} 40 A16 16 0 0 0 {m[0]-16} 24" fill="none" stroke="{INK}" stroke-width="2.5"/>', f'<circle cx="{m[0]-16}" cy="40" r="15" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><circle cx="{m[0]-16}" cy="40" r="4" fill="{INK}"/><circle cx="60" cy="38" r="14" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><circle cx="60" cy="38" r="4" fill="{INK}"/>']
b += [line(46, 40, 46, 214, INK, 2.5), f'<path d="M40 214 L52 214 L68 236 C74 262 60 272 46 272 C32 272 18 262 24 236 Z" fill="#b89a63" stroke="{INK}" stroke-width="2"/>']
b += cords(P, [5]*5, 5) + [lath(P, 5, 5)] + [nail(*P(t, MARKS[t])) for t in range(5)] + [f'<circle cx="{P(t, 5)[0]}" cy="{P(t, 5)[1]}" r="3.5" fill="{INK}"/>' for t in (0, 1, 3, 4)]
b += [f'<path d="M578 362 L646 362 M586 362 L580 432 M638 362 L644 432" stroke="{WOOD}" stroke-width="8" stroke-linecap="round"/>', person('alice', 612, 358, 1.4, -1, 42), person('oliver', 706, 436, 1.35, -1, 40), cat(250, 446, .8)]
save('1-lath.svg', 760, 460, b, 'A sheet with five nails at different heights. Red elastic cords join the nails to a level wooden lath. A thread from the middle of the lath runs over two wheels to a bag of sand. A girl holds the end of the lath, a boy points, a cat sits below')

# ---- 2. level and at rest, with errors and the two sums
b = []
for k, (ya, yb) in enumerate(((5, 5), (2, 8))):
    ox = 20+366*k; good = k == 1; ys = [ya+(yb-ya)/4*t for t in range(5)]
    P = lambda t, y, ox=ox: (ox+38+56*t, 262-23*y)
    b += [f'<rect x="{ox}" y="16" width="354" height="394" rx="10" fill="#fff" stroke="{GREEN if good else SOFT}" stroke-width="{4 if good else 2}"/>'] + [line(*P(t, 0), *P(t, 9.6), '#eae4d4', 1.2) for t in range(5)]
    b += cords(P, ys, 5) + [lath(P, ya, yb, .4, 9)] + [nail(*P(t, MARKS[t])) for t in range(5)]
    for t in range(5):
        e = MARKS[t]-ys[t]; c = SOFT if not e else (BLUE if e > 0 else RED); s = '0' if not e else f'{e:+g}'.replace('-', '−'); p = '0' if not e*t else f'{e*t:+g}'.replace('-', '−')
        b += [text(P(t, 0)[0], 288, t, 15), text(P(t, 0)[0], 326, s, 18, INK if not e else c), text(P(t, 0)[0], 370, p, 18, INK if not e*t else c)]
    b += [line(ox+10, 300, ox+344, 300, SOFT, 1.5), line(ox+10, 342, ox+344, 342, SOFT, 1.5), line(ox+294, 306, ox+294, 380, SOFT, 1.5), text(ox+322, 326, '0', 21, GREEN, 'middle', 'font-weight="bold"'), text(ox+322, 370, 0 if good else 15, 21, GREEN if good else RED, 'middle', 'font-weight="bold"')]
    b += [text(ox+177, 400, '2.5' if good else '25', 19, GREEN if good else INK)]
save('2-rest.svg', 760, 426, b, 'Left: a level lath. The errors −3.5, −0.5, 0, 0.5 and 3.5 add up to 0, but with the nights they add up to 15, and the squares to 25. Right: a slanted lath from 2 to 8. The errors are −0.5, 1, 0, −1 and 0.5, both sums are 0, and the squares add up to 2.5')

# ---- 3. the floor of all laths with two streets, the ladder square to both
O = (100, 316); U, V = (104, 16), (80, -80)
Q = lambda s, t, h=0: (O[0]+s*U[0]+t*V[0], O[1]+s*U[1]+t*V[1]-h)
b = [f'<rect x="20" y="16" width="720" height="394" rx="10" fill="#fff" stroke="{SOFT}"/>', '<polygon points="{}" fill="#dfe8f3" stroke="#b9c9de" stroke-width="2"/>'.format(' '.join('{:.1f},{:.1f}'.format(*Q(*c)) for c in ((-.35, -.25), (4.1, -.25), (4.1, 1.75), (-.35, 1.75))))]
b += [line(*Q(s, -.25), *Q(s, 1.75), '#c6d4e6', 1.3) for s in (1, 2, 3, 4)] + [line(*Q(-.35, t), *Q(4.1, t), '#c6d4e6', 1.3) for t in (.5, 1, 1.5)]
F0 = Q(2, 1); T0 = Q(2, 1, 158)
b += [arrow(*O, *Q(1, 0), BLUE, 6, 16), arrow(*O, *Q(0, 1), GREEN, 6, 16), text(Q(1, 0)[0]+8, Q(1, 0)[1]+30, '1, 1, 1, 1, 1', 19, BLUE), text(Q(0, 1)[0]-20, Q(0, 1)[1]-14, '0, 1, 2, 3, 4', 19, GREEN)]
b += [line(*F0, *T0, RED, 8)] + [line(F0[0]-12, F0[1]-h, F0[0]+12, F0[1]-h, RED, 3.5) for h in range(20, 150, 20)]
for d, c in ((U, BLUE), (V, GREEN)):
    n = hypot(*d); dx, dy = 26*d[0]/n, 26*d[1]/n
    b += [f'<path d="M{F0[0]+dx:.1f} {F0[1]+dy:.1f} L{F0[0]+dx:.1f} {F0[1]+dy-26:.1f} L{F0[0]:.1f} {F0[1]-26:.1f}" fill="none" stroke="{c}" stroke-width="2.5"/>', line(*F0, F0[0]+3.2*dx, F0[1]+3.2*dy, c, 2, 'stroke-dasharray="6 5"')]
b += [f'<circle cx="{F0[0]:.1f}" cy="{F0[1]:.1f}" r="8" fill="{LATH}" stroke="{INK}" stroke-width="2"/>', nail(*T0), text(T0[0]+18, T0[1]+4, '1.5, 4.5, 5, 5.5, 8.5', 19, INK, 'start'), text(F0[0]+4, F0[1]+34, '2, 3.5, 5, 6.5, 8', 19, WOOD), text(F0[0]-24, F0[1]-84, '√2.5', 20, RED, 'end')]
b += [cat(700, 398, .85, look=-1)]
save('3-floor.svg', 760, 426, b, 'A flat floor with two arrows, 1, 1, 1, 1, 1 and 0, 1, 2, 3, 4. Above it is the point of the five nails. A red ladder of length the square root of 2.5 stands on the floor at 2, 3.5, 5, 6.5, 8, square to both directions')

# ---- the still picture of the play: the level lath and two balances
P = lambda t, y: (60+76*t, 278-25*y)
b = [line(*P(t, 0), *P(t, 10), '#eae4d4', 1.2) for t in range(5)] + [text(P(t, 0)[0], 302, t, 15) for t in range(5)]
b += cords(P, [5]*5, 5) + [lath(P, 5, 5, .4, 10)] + [nail(*P(t, MARKS[t])) for t in range(5)]
for y, a, c in ((92, 0, GREEN), (222, 34, RED)):
    b += [f'<path d="M464 {y+44} A72 72 0 0 1 608 {y+44}" fill="none" stroke="{SOFT}" stroke-width="8"/>', arrow(536, y+44, 536+62*sin(radians(a)), y+44-62*cos(radians(a)), c, 5, 13), f'<circle cx="536" cy="{y+44}" r="7" fill="{INK}"/>']
b += [text(536, 164, '0', 20, GREEN), text(536, 294, '15', 20, RED)]
save('play-still.svg', 640, 330, b, 'A level lath on five cords and two balances. The upper one points to 0 and the lower one to 15')
