"""The pictures of N1 4.4: the sledge with the boots, the parts, the two totals, and sixty stones with a ram."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

SKY, SNOW, STONE, SLAB, WATER, ICE = '#dce6ee', '#f6f8fa', '#b9b6ad', '#8f8a80', '#8fb3cf', '#eaf4fb'
MASON = ('nell', dict(coat='#7d7466', hair='#5a5048'))


def boot(x, y, s, lace, look=1, nails=True):
    """A boot; (x, y) is on the ground under the heel."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look:.2f} {s:.2f})"><path d="M-8 -34 H8 V-15 Q20 -13 22 -4 H-8 Z" fill="#6d4a30" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/>'
    g += ''.join(f'<line x1="1" x2="9" y1="{a}" y2="{a-3}" stroke="{lace}" stroke-width="2.4"/>' for a in (-28, -23, -18))
    if nails: g += f'<path d="M-8 -4 {"l2.5 5 l2.5 -5 "*6}" fill="{INK}"/>'
    return g+'</g>'


def ram(x, y, s, look=1):
    """The ram of the shepherd; (x, y) is on the ground under him."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look:.2f} {s:.2f})">'
    g += ''.join(f'<line x1="{d}" x2="{d}" y1="-14" y2="0" stroke="{INK}" stroke-width="3.4"/>' for d in (-13, -7, 8, 14))
    g += ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#d9cfb8" stroke="{INK}" stroke-width="1.2"/>' for a, b, r in ((-14, -22, 9), (-5, -29, 10), (6, -29, 10), (14, -22, 9), (0, -18, 10)))
    g += f'<rect x="-14" y="-28" width="30" height="13" fill="#d9cfb8"/><ellipse cx="25" cy="-31" rx="7" ry="9" fill="{INK}"/><circle cx="27" cy="-34" r="1.5" fill="{PAPER}"/>'
    return g+f'<path d="M20 -37 C8 -46 6 -26 17 -25 C23 -25 23 -33 18 -33" fill="none" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/></g>'


def shepherd(x, y, s):
    """The shepherd in a long coat with a wide hat, seen from far away. The horn lies in front, and its bell is on the left."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M-13 0 L-8 -40 Q0 -46 8 -40 L13 0 Z" fill="#6b7d5c" stroke="{INK}" stroke-width="1.4"/><circle cy="-52" r="10" fill="#f0cba8"/><ellipse cy="-59" rx="19" ry="4.5" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/><path d="M-9 -60 Q0 -76 9 -60 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/><circle cx="-4" cy="-52" r="1.5" fill="{INK}"/></g>'
    return g


# 1: Thursday at eight
W, H, B = 640, 330, 290
body = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<path d="M0 196 Q120 150 260 184 T640 150 V{H} H0 Z" fill="{SNOW}"/>', f'<rect y="{B}" width="{W}" height="{H-B}" fill="{STONE}"/>', line(0, B, W, B, INK, 1.8)]
for i in range(30):                                                           # the pile with ice on it
    x = 26-i*1.3
    body += [f'<rect x="{x:.1f}" y="{B-(i+1)*4.6:.1f}" width="124" height="4.6" fill="{SLAB if i % 2 else STONE}" stroke="{INK}" stroke-width=".5"/>']
top = B-30*4.6
body += [f'<path d="M-14 {top-9} H104 Q114 {top-8} 113 {top+4} l3 22 l4 -20 l3 34 l4 -31 l3 18 l4 -14 Q134 {top-2} 112 {top-11} Z" fill="{ICE}" stroke="{WATER}" stroke-width="1.6"/>']
body += [line(262, 80, 262, 262, WOOD, 6), line(556, 80, 556, 262, WOOD, 6), line(248, 84, 570, 84, WOOD, 7)]
for i, c in enumerate((GREEN, '#7c3aed', RED, SOFT, GOLD, BLUE)):
    x, s = 286+i*50, 1.0 if c != GOLD else 1.35
    body += [line(x, 87, x, 104, c, 2.2), boot(x-4, 104+36*s, s, c), f'<rect x="{x-14}" y="{112+36*s:.1f}" width="28" height="20" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>', line(x-9, 119+36*s, x+9, 119+36*s, c, 2), line(x-9, 125+36*s, x+5, 125+36*s, SOFT, 1.6)]
body += [f'<path d="M236 262 H586 Q612 262 612 240" fill="none" stroke="{WOOD}" stroke-width="7" stroke-linecap="round"/><path d="M228 284 H590 Q622 284 622 252" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>', *[line(x, 264, x, 283, INK, 3) for x in (270, 410, 550)]]
body += [cat(160, B, .6), person(MASON, 196, B+4, .86, 1, 26), person('edmund', 596, B+4, .88, -1, 20), person('oliver', 424, B+18, .92, -1, 58), person('alice', 478, B+18, .92, -1, 8)]
save('1-sledge.svg', W, H, body, 'A sledge with a rail, and on the rail hang boots with nails, each pair with laces of another colour and with a card. Beside it stand the mason, Oliver, Alice and Edmund. On the left is the pile with ice on it')

# 2: only the parts
W, H, L, T0, U = 640, 330, 64, 60, 210
X, Yy = lambda n: L+(n-1)*41, lambda v: T0+(1-v)*U
body = [line(L, T0+U, 616, T0+U, INK, 2), line(L, T0-24, L, T0+U, INK, 2), line(L, Yy(1), 616, Yy(1), INK, 2.4), text(L-10, Yy(1)+6, '1', 18, INK, 'end'), text(L-10, Yy(0)+6, '0', 18, INK, 'end'), text(L-10, Yy(.5)+6, '1/2', 17, INK, 'end')]
body += [line(L, Yy(.9), 616, Yy(.9), BLUE, 1.8, 'stroke-dasharray="7 5"'), text(L-10, Yy(.9)+9, '0.9', 17, BLUE, 'end')]
for c, f in ((GREEN, lambda n: .5), (GOLD, lambda n: 1/n), (RED, lambda n: (n-1)/n)):
    body += [f'<path d="M{" L".join(f"{X(n):.1f} {Yy(f(n)):.1f}" for n in range(2, 15))}" fill="none" stroke="{c}" stroke-width="1.6" opacity=".55"/>']
    body += [f'<circle cx="{X(n):.1f}" cy="{Yy(f(n)):.1f}" r="{7 if c == GREEN or n > 2 else 4}" fill="{c}"/>' for n in range(2, 15)]
body += [text(X(n), T0+U+24, str(n), 16) for n in range(2, 15)]
body += [f'<circle cx="{X(11)}" cy="{Yy(10/11):.1f}" r="13" fill="none" stroke="{RED}" stroke-width="2.4"/>', arrow(X(11), T0-26, X(11), Yy(10/11)-16, RED, 2), text(X(11), T0-32, '10/11', 17, RED)]
body += [boot(X(5)+4, Yy(.62), .62, RED, 1, False), boot(X(8), Yy(.53), .62, GREEN, 1, False), boot(X(8), Yy(.16), .62, GOLD, 1, False)]
save('2-parts.svg', W, H, body, 'Three rows of dots over the half hours 2 to 14. The green dots stay at one half. The yellow ones go down to nought. The red ones creep up to one, and in half hour 11 they are over the dashed line at 0.9')

# 3: the two totals
W, H, L, T0 = 640, 330, 58, 40
U, X = 62, lambda n: L+n*30.5
Yy = lambda v: 284-v*U
body = [line(L, 284, 620, 284, INK, 2), line(L, 26, L, 284, INK, 2)]+[text(L-10, Yy(v)+6, str(v), 17, RED if v == 3 else INK, 'end') for v in (0, 1, 2, 3)]
body += [line(L, Yy(3), 620, Yy(3), RED, 2.6)]
g = [3-3/2**n for n in range(1, 19)]
r = [sum(1/k for k in range(1, n+1)) for n in range(1, 19)]
for row, c, w in ((g, GREEN, 3.4), (r, RED, 3.4)):
    d = f'M{X(0):.1f} {Yy(0):.1f}'
    for n, v in enumerate(row): d += f' V{Yy(v):.1f} H{X(n+1):.1f}'
    body += [f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>']
body += [line(X(10), 60, X(10), 284, INK, 1.5, 'stroke-dasharray="5 4"'), f'<circle cx="{X(10):.1f}" cy="{Yy(r[10]):.1f}" r="7" fill="{RED}"/>', text(X(10), 50, '3.02', 18, RED)]
body += [text(X(n), 308, s, 17) for n, s in ((0, '8:00'), (4, '10:00'), (10, '13:00'), (16, '16:00'))]+[line(X(n), 284, X(n), 291, INK, 1.6) for n in range(0, 19, 2)]
body += [boot(X(1)+16, Yy(2.55), .7, GREEN, 1, False), boot(X(4)+8, Yy(1.5), .7, RED, 1, False)]
save('3-totals.svg', W, H, body, 'Two staircases over the day. The green one starts higher and stays below the line at three crowns. The red one starts lower, and at one o\'clock it goes through the line')

# 4: sixty stones on Thursday evening, in true proportions
W, H, U, T, E, B = 640, 400, 62, 3.1, 214, 340
F, top = E+5*U, B-90*T
body = [f'<rect width="{W}" height="{H}" fill="#56657f"/>', f'<path d="M0 262 Q120 214 240 250 T470 232 T640 200 V{H} H0 Z" fill="#93a0b4"/>', f'<rect y="372" width="{W}" height="{H-372}" fill="#3f5a78"/>']
body += [f'<path d="M{F:.0f} {H} L{F+7:.0f} {top+80:.0f} L{F:.0f} {top:.0f} H640 V{H} Z" fill="#7d7c78" stroke="{INK}" stroke-width="1.8"/>', f'<path d="M0 {B} H{E} V{H} H{E-60} Q{E-80} {B+30} {E-130} {B+30} Q26 {B+30} 14 {H} H0 Z" fill="#8b8982" stroke="{INK}" stroke-width="1.8"/>']
body += [f'<circle cx="{x}" cy="{y}" r="1.6" fill="{PAPER}"/>' for x, y in ((40, 40), (112, 64), (300, 40), (372, 84), (436, 30), (250, 90))]
P, out = B-60*T, E
body += [person('oliver', 226, P+17, .56, 1, -8)]                             # his legs are behind the stones, so he sits
for i, n in enumerate(range(90, 30, -1)):
    out += U/n
    body += [f'<rect x="{out-2*U:.1f}" y="{B-(i+1)*T:.1f}" width="{2*U}" height="{T}" fill="{SLAB if i % 2 else STONE}" stroke="{INK}" stroke-width=".5"/>']
body += [line(170, P, 170, P-88, WOOD, 4), line(170, P-86, 196, P-86, WOOD, 3), f'<circle cx="196" cy="{P-74}" r="26" fill="#f6d77a" opacity=".32"/>', line(196, P-86, 196, P-80, INK, 1.4), f'<circle cx="196" cy="{P-74}" r="7" fill="#f6d77a" stroke="{INK}" stroke-width="1"/>']
body += [boot(258, P-14, .5, '#7c3aed'), f'<path d="M190 {P} v-13 h18 v13 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1"/>', line(204, P-10, 212, P-24, INK, 2.4)]
body += [line(E, P-6, E, B, PAPER, 1.2, 'stroke-dasharray="4 4"'), arrow(E+90, P+52, out+4, P+52, PAPER, 1.8), text(E+98, P+58, '1.09 m', 18, PAPER, 'start')]
body += [ram(F+27, top, .8, -1), shepherd(604, top, .8)]
body += [f'<path d="M{F+68} {top-46} Q{F+44} {top-62} {F+18} {top-48}" fill="none" stroke="{PAPER}" stroke-width="1.6" stroke-dasharray="4 4"/>']
body += [person(MASON, 34, B, .6, 1, 40), person('alice', 72, B, .6, 1, 10)]
save('4-sixty.svg', W, H, body, 'Evening. Sixty flat stones lean out by one metre and nine centimetres. On top Oliver sits under a lamp and greases boots. On the edge of the other bank stands a ram with horns')

# the play on paper: a row of dots under a fence
W, H = 620, 200
X, Yy = lambda n: 60+(n-1)*36, lambda v: 26+(1-v)*140
body = [line(44, Yy(1), 420, Yy(1), INK, 2), line(44, Yy(0), 420, Yy(0), INK, 2), line(44, Yy(.75), 420, Yy(.75), BLUE, 2.4, 'stroke-dasharray="8 5"'), text(36, Yy(1)+6, '1', 18, INK, 'end'), text(36, Yy(0)+6, '0', 18, INK, 'end')]
body += [f'<circle cx="{X(n)}" cy="{Yy((n-1)/n):.1f}" r="7" fill="{RED}"/><circle cx="{X(n)}" cy="{Yy(1/n):.1f}" r="7" fill="{GOLD}"/>' for n in range(2, 11)]
body += [boot(452, 190, 1.1, RED), boot(520, 190, 1.1, GOLD), cat(588, 190, .62, INK, -1), line(436, 193, 604, 193, SOFT, 2)]
save('play-still.svg', W, H, body, 'Red dots creep up and get over a dashed fence. Yellow dots go down and stay below it. Beside them stand a boot with red laces and a boot with yellow laces')
