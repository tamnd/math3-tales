"""The pictures of A1 11.1: five nights on squared paper, the court, three floors of tiles, the ladder to the line where all agree."""
from kit import *

HENRY = ('abel', dict(coat='#3d5a66', hair='#4a3a2c', h=158))
THOMAS = ('officer', dict(coat='#2f4f7f', hair='#a9764a'))
FREDERICK = ('boris', dict(coat='#5f7488', hair='#a9a59b', h=152))
YARROW = ('clara', dict(coat='#7a5a3a', hair='#a9a39a'))
NIGHTS = [1.5, 4.5, 5, 5.5, 8.5]


def dot(p, c, r=6):
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{c}" stroke="#fff" stroke-width="1.5"/>'

# ---- 1. the five nights and the three skies
P = lambda t, y: (56+44*t, 388-9.2*y)
b = [f'<rect x="34" y="20" width="690" height="394" fill="#fff" stroke="{SOFT}"/>']
b += [line(*P(t, 0), *P(t, 39), '#eae4d4', 1) for t in range(13)] + [line(*P(0, y), *P(12.4, y), '#eae4d4', 1) for y in range(0, 40, 5)]
b += [line(*P(0, 0), *P(12.4, 0), INK, 2), line(*P(12, 0), *P(12, 39), GOLD, 3)]
b += [text(P(0, 0)[0]-10, P(0, y)[1]+5, y, 13, INK, 'end') for y in (10, 20, 30)]
for i, j, c in ((0, 1, BLUE), (1, 2, GREEN), (3, 4, RED)):
    k = (NIGHTS[j]-NIGHTS[i])/(j-i); end = NIGHTS[i]+k*(12-i); s = i if i else 0
    b += [line(*P(s, NIGHTS[i]), *P(12, end), c, 2.5, 'stroke-dasharray="8 6"'), dot(P(12, end), c, 8), text(P(12, 0)[0]+16, P(0, end)[1]+6, f'{end:g}', 20, c, 'start')]
b += [dot(P(t, y), INK, 6) for t, y in enumerate(NIGHTS)]
b += [text(P(t, 0)[0], 406, n, 14) for t, n in enumerate('12345')] + [text(P(12, 0)[0], 406, '13', 14, GOLD)]
# the telescope at the left, over the marks
b += [f'<g transform="translate(150 136)">{line(0, 0, -34, 92, WOOD, 6)}{line(0, 0, 34, 92, WOOD, 6)}{line(0, 0, 4, 98, WOOD, 6)}<g transform="rotate(-32)"><rect x="-58" y="-13" width="110" height="26" rx="4" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><rect x="52" y="-17" width="16" height="34" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><rect x="-74" y="-7" width="16" height="14" fill="{INK}"/></g><circle r="6" fill="{INK}"/></g>']
save('1-nights.svg', 760, 430, b, 'Five marks for five nights at 1.5, 4.5, 5, 5.5 and 8.5. Three dashed lines through pairs of marks reach night 13 at 37.5, 10 and 32.5. A telescope stands in the corner')

# ---- 2. the court: five witnesses in front of their chairs, the judge, the cat on the judge's cushion
b = ['<rect width="760" height="430" fill="#efe6d2"/>', f'<path d="M0 150 C120 -40 640 -40 760 150 L760 0 L0 0 Z" fill="#2b3a55"/><path d="M0 150 C120 -40 640 -40 760 150" fill="none" stroke="{WOOD}" stroke-width="8"/>']
b += ['<rect y="356" width="760" height="74" fill="#c9ad7f"/>'] + [line(0, y, 760, y, '#b4976a', 1.5) for y in (374, 396)]
b += [line(360, 214, 314, 372, WOOD, 9), line(360, 214, 408, 372, WOOD, 9), line(360, 214, 364, 382, WOOD, 9)]
b += [f'<g transform="translate(360 206) rotate(-52)"><rect x="-86" y="-19" width="156" height="38" rx="6" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><rect x="70" y="-24" width="22" height="48" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><rect x="-110" y="-10" width="24" height="20" rx="3" fill="{INK}"/><circle cx="-60" cy="28" r="9" fill="{GOLD}" stroke="{INK}" stroke-width="2"/></g>', f'<circle cx="360" cy="208" r="9" fill="{INK}"/>']
def chair(x, c=WOOD):
    return f'<g stroke="{c}" stroke-width="6" stroke-linecap="round"><path d="M{x-20} 392 L{x-20} 306 M{x+20} 392 L{x+20} 352 M{x-20} 392 L{x-20} 352 L{x+20} 352" fill="none"/></g>'
for i, who in enumerate(('sorrel', THOMAS, FREDERICK, YARROW, 'edmund')):
    x = 450+67*i; b += [f'<g opacity=".55">{chair(x+4)}</g>', person(who, x, 398, 1.0, -1), text(x, 420, f'{NIGHTS[i]:g}', 19)]
b += ['<ellipse cx="651" cy="283" rx="27" ry="6" fill="#e3c878" stroke="#b4976a"/><path d="M637 282 C639 267 665 267 667 282 Z" fill="#e3c878" stroke="#b4976a"/>']
b += [chair(62, '#7a3b2e'), f'<rect x="38" y="342" width="48" height="12" rx="6" fill="{RED}"/>', cat(64, 343, .95), person('alice', 118, 408, 1.0, 1), person('oliver', 176, 398, 1.0, 1, 12), person(HENRY, 254, 398, 1.0, 1, 34)]
save('2-court.svg', 760, 430, b, 'A round room under a dome with a telescope on three legs. Five witnesses stand in front of five chairs with the numbers 1.5, 4.5, 5, 5.5 and 8.5. A boy asks, a girl listens, an astronomer guards the telescope, and the cat sits on the cushion of the judge')

# ---- 3. floors of tiles for 10, 12 and 11
b = []; u = 32
for k, (x, c) in enumerate(((10, SOFT), (12, SOFT), (11, GREEN))):
    ox = 24+246*k; n = sum((v-x)**2 for v in (10, 12, 11))
    b += [f'<rect x="{ox}" y="18" width="222" height="300" rx="10" fill="#fff" stroke="{c}" stroke-width="{4 if x == 11 else 2}"/>', text(ox+111, 56, x, 30, GREEN if x == 11 else INK)]
    b += [line(ox+18, 246, ox+204, 246, INK, 2)]
    for i, (v, col) in enumerate(((10, BLUE), (11, GOLD), (12, RED))):
        e = abs(v-x); cx = ox+(45, 111, 177)[i]
        b += [text(cx, 270, v, 17, col)]
        b += [f'<rect x="{cx-e*u/2+u*p:.1f}" y="{246-u*(q+1)}" width="{u}" height="{u}" fill="{col}" stroke="#fff" stroke-width="2"/>' for p in range(e) for q in range(e)]
        if not e: b += [dot((cx, 246), col, 5)]
    b += [text(ox+111, 303, f'= {n}', 24, GREEN if x == 11 else INK)]
save('3-tiles.svg', 760, 336, b, 'Three cards for the lengths 10, 12 and 11. On each error lies a square of tiles: 5 tiles for 10, 5 tiles for 12 and only 2 tiles for 11')

# ---- 4. the arrow (10, 12, 11), the line of agreement and the ladder
b = [f'<rect x="24" y="18" width="712" height="374" rx="10" fill="#fff" stroke="{SOFT}"/>']
O = (84, 336); a = atan2(-222, 520); E = (cos(a), sin(a)); N = (sin(a), -cos(a))
if N[1] > 0: N = (-N[0], -N[1])
Q = lambda s, h=0: (O[0]+s*E[0]+h*N[0], O[1]+s*E[1]+h*N[1])
b += [line(*Q(-30), *Q(640), BLUE, 4)] + [dot(Q(s), BLUE, 5) for s in (150, 300, 600)]
for s, t in ((150, '3, 3, 3'), (300, '6, 6, 6')): b += [text(Q(s)[0]+16, Q(s)[1]+26, t, 17, BLUE, 'start')]
foot, top = Q(480), Q(480, 104)
b += [arrow(*O, *top, INK, 4, 14), line(*top, *foot, RED, 7), *[line(*Q(480-9, h), *Q(480+9, h), RED, 3) for h in range(18, 100, 16)]]
b += [line(*Q(462), *Q(462, 18), INK, 2), line(*Q(462, 18), *Q(480, 18), INK, 2), dot(foot, GREEN, 9), dot(top, INK, 6)]
b += [text(top[0]-14, top[1]-14, '10, 12, 11', 21, INK, 'end'), text(foot[0]+18, foot[1]+28, '11, 11, 11', 21, GREEN, 'start'), text(Q(498, 56)[0]+14, Q(498, 56)[1]+8, '√2', 23, RED, 'start'), dot(O, INK, 5), text(O[0]-10, O[1]+26, '0', 17)]
b += [person('alice', 622, 384, 1.0, -1, 40), cat(690, 384, .8, look=-1)]
save('4-ladder.svg', 760, 410, b, 'A blue line through 3, 3, 3 and 6, 6, 6. The arrow to 10, 12, 11 ends beside it. A short red ladder of length the square root of 2 stands square to the line at 11, 11, 11')

# ---- the still picture of the play: the length 10.5 and its three squares
X = lambda x: 320+64*(x-11)
b = [line(40, 250, 600, 250, INK, 2)]
for v, c in ((10, BLUE), (11, GOLD), (12, RED)):
    e = abs(v-10.5); w = 64*e
    b += [f'<rect x="{min(X(v), X(10.5)):.1f}" y="{250-w:.1f}" width="{w:.1f}" height="{w:.1f}" fill="{c}" opacity=".7" stroke="#fff" stroke-width="2"/>', dot((X(v), 250), c, 7), text(X(v), 280, v, 17, c)]
b += [line(X(10.5), 60, X(10.5), 262, GREEN, 4), text(X(10.5), 48, '10.5', 22, GREEN), text(520, 110, '2.75', 34)]
save('play-still.svg', 640, 330, b, 'The length 10.5 with the squares on its distances to 10, 11 and 12. Together they are 2.75')
