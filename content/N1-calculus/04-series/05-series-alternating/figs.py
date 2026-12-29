"""The pictures of N1 4.5: the ram on the bank, the chalk on the wall, the prints on the brick, and Friday evening."""
from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

SKY, SNOW, STONE, SLAB, WATER, BRICK = '#dce6ee', '#f6f8fa', '#b9b6ad', '#8f8a80', '#8fb3cf', '#b5563a'
MASON = ('nell', dict(coat='#7d7466', hair='#5a5048'))
AT = [sum((-1)**(k+1)/k for k in range(1, n+1)) for n in range(21)]           # where the ram stands after n steps


def ram(x, y, s, look=1, asleep=False):
    """The ram of the shepherd; (x, y) is on the ground under him."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look:.2f} {s:.2f})">'
    g += ''.join(f'<line x1="{d}" x2="{d}" y1="-14" y2="0" stroke="{INK}" stroke-width="3.4"/>' for d in (-13, -7, 8, 14))
    g += ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#d9cfb8" stroke="{INK}" stroke-width="1.2"/>' for a, b, r in ((-14, -22, 9), (-5, -29, 10), (6, -29, 10), (14, -22, 9), (0, -18, 10)))
    g += f'<rect x="-14" y="-28" width="30" height="13" fill="#d9cfb8"/><ellipse cx="25" cy="-31" rx="7" ry="9" fill="{INK}"/>'
    g += f'<path d="M25 -33 h4" stroke="{PAPER}" stroke-width="1.5"/>' if asleep else f'<circle cx="27" cy="-34" r="1.5" fill="{PAPER}"/>'
    return g+f'<path d="M20 -37 C8 -46 6 -26 17 -25 C23 -25 23 -33 18 -33" fill="none" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/></g>'


def shepherd(x, y, s, look=1, crook=False):
    """The shepherd in a long coat with a wide hat. The crook reaches down to the ground in front."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look} {s})">'
    if crook: g += f'<path d="M44 0 L22 -58 q-5 -13 6 -15 q10 0 8 10" fill="none" stroke="{WOOD}" stroke-width="4" stroke-linecap="round"/>'+''.join(f'<line x1="{44-22*q-3:.1f}" y1="{-58*q+1:.1f}" x2="{44-22*q+3:.1f}" y2="{-58*q-1:.1f}" stroke="{INK}" stroke-width="1.6"/>' for q in (.12, .24, .36, .48))
    g += f'<path d="M-13 0 L-8 -40 Q0 -46 8 -40 L13 0 Z" fill="#6b7d5c" stroke="{INK}" stroke-width="1.4"/><circle cy="-52" r="10" fill="#f0cba8"/><ellipse cy="-59" rx="19" ry="4.5" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/><path d="M-9 -60 Q0 -76 9 -60 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/><circle cx="4" cy="-52" r="1.5" fill="{INK}"/>'
    if crook: g += '<path d="M3 -38 L27 -44" stroke="#f0cba8" stroke-width="5" stroke-linecap="round"/>'
    return g+'</g>'


# 1: Friday morning, seen from the side of the shepherd. One metre is 230 units, and the edge is at 236
W, H, G, X = 640, 330, 262, lambda v: 236+(1-v)*230
body = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<path d="M0 214 Q70 184 236 206 T640 158 V{G} H0 Z" fill="{SNOW}"/>', f'<rect y="306" width="236" height="24" fill="{WATER}"/>']
body += [f'<path d="M236 {H} L232 {G+34} L236 {G} H640 V{H} Z" fill="{STONE}" stroke="{INK}" stroke-width="1.8"/>', f'<path d="M236 {G} H640 V{G+9} Q560 {G+15} 470 {G+9} T300 {G+11} L236 {G+7} Z" fill="{SNOW}" stroke="{SOFT}" stroke-width="1"/>']
for i in range(26):                                                          # the end of the pile, far away
    body += [f'<rect x="{-16+i*.55:.1f}" y="{300-(i+1)*3.4:.1f}" width="66" height="3.4" fill="{SLAB if i % 2 else STONE}" stroke="{INK}" stroke-width=".5"/>']
top = 300-26*3.4
body += [f'<rect x="-10" y="300" width="58" height="30" fill="{SLAB}" stroke="{INK}" stroke-width="1.4"/>', person('oliver', 40, top, .34, 1, 70)]
body += [f'<path d="M{a} {top-34} q{w} -9 0 -18" fill="none" stroke="{RED}" stroke-width="2.2" stroke-linecap="round"/>' for a, w in ((66, 7), (76, 11), (86, 15))]
body += [line(X(v), G-2, X(v), G+20, c, 2.6) for v, c in ((1, PAPER), (.5, RED), (AT[3], PAPER), (AT[4], RED))]
for a, b, h in ((0, 1, 22), (1, .5, 40), (.5, AT[3], 58)):
    body += [arrow(X(a), G+h, X(b)+(3 if b > a else -3), G+h, INK if b > a else RED, 1.8)]
body += [ram(X(AT[4])+18, G, 1.5, -1), shepherd(600, G, 1.55, -1, True)]
save('1-ram.svg', W, H, body, 'A snowy bank over a river. A ram with horns stands near the edge, and arrows on the ground show his steps: a long one forward, a half back, a third forward. Behind him the shepherd measures the prints with a crook that has notches. Far away Oliver stands on the pile of stones and shouts')

# 2: the wall. The strokes are at their true places; one metre is 400 units
W, H, L, S = 640, 330, 60, 400
X = lambda v: L+v*S
body = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<rect y="286" width="{W}" height="44" fill="{SNOW}"/>', f'<rect x="0" y="34" width="{X(1)+26}" height="252" fill="#77736b" stroke="{INK}" stroke-width="1.8"/>']
for r in range(6):                                                           # the joints of the wall
    y = 34+r*42
    body += [line(0, y, X(1)+26, y, '#6b675f', 1.4)]+[line(x, y, x, y+42, '#6b675f', 1.4) for x in range(40 if r % 2 else 90, int(X(1))+20, 100)]
body += [f'<rect x="{X(AT[6]):.1f}" y="104" width="{(AT[5]-AT[6])*S:.1f}" height="98" fill="{GOLD}" opacity=".38"/>', line(X(0), 202, X(1), 202, PAPER, 2)]
for n in range(1, 7):
    c = PAPER if n % 2 else '#ff9a80'
    body += [line(X(AT[n]), 104, X(AT[n]), 202, c, 5), text(X(AT[n])+{3: 6, 5: 4, 4: 6, 6: -4}.get(n, 0), 94 if n % 2 else 224, f'{100*AT[n]:.0f}', 17, c, {3: 'start', 5: 'end', 4: 'end', 6: 'start'}.get(n, 'middle'))]
body += [line(X(0), 192, X(0), 212, PAPER, 3), text(X(0), 230, '0', 17, PAPER)]
body += [ram(X(.70)-12, 200, .8)]
body += [person(MASON, 604, 304, .94, -1, 40), person('alice', 540, 318, .92, -1, 8), person('oliver', 432, 322, .92, -1, 58), cat(120, 312, .6)]
save('2-chalk.svg', W, H, body, 'The stone wall of the bridge with six strokes of chalk. White strokes at 100, 83 and 78 come down, and red strokes at 50, 58 and 62 come up. The narrow field between the last two is yellow, and a ram is drawn in it. Oliver, Alice and the mason stand in front')

# 3: the prints from step 5 to step 20, and the brick under them. The scale goes from 55 to 85 centimetres
W, H = 640, 390
X, Yy = lambda v: 62+(v-.55)*1850, lambda n: 52+(n-5)*18.6
b0, b1 = X(AT[9]-.1), X(AT[9])
body = [f'<rect x="{b0:.1f}" y="{Yy(9)-9:.1f}" width="{b1-b0:.1f}" height="{Yy(20)-Yy(9)+18:.1f}" fill="{BRICK}" opacity=".3" stroke="{BRICK}" stroke-width="2"/>']
body += [line(X(.69315), 30, X(.69315), Yy(20)+14, INK, 1.8, 'stroke-dasharray="7 5"')]
body += [f'<path d="M{" L".join(f"{X(AT[n]):.1f} {Yy(n):.1f}" for n in range(5, 21))}" fill="none" stroke="{INK}" stroke-width="1.2" opacity=".45"/>']
body += [f'<circle cx="{X(AT[n]):.1f}" cy="{Yy(n):.1f}" r="5.5" fill="{BLUE if n % 2 else RED}"/>' for n in range(5, 21)]
body += [text(40, Yy(n)+6, str(n), 16) for n in range(5, 21)]
body += [line(62, 356, 617, 356, INK, 1.8)]+[line(X(v/100), 351, X(v/100), 361, INK, 1.8) for v in range(55, 86, 5)]+[text(X(v/100), 380, str(v), 16) for v in range(55, 86, 5)]
body += [text(X(.69315), 22, '69.3', 17)]
save('3-brick.svg', W, H, body, 'Dots for the steps 5 to 20, one below the other. They jump to and fro, and the jumps get shorter. From step 9 on every dot lies inside a red brown strip, which is the brick, and they go past a dashed line at 69.3 each time')

# 4: eighty-nine stones on Friday evening, in true proportions
W, H, U, T, E, B = 640, 400, 62, 3.1, 214, 340
F, top = E+5*U, B-90*T
body = [f'<rect width="{W}" height="{H}" fill="#46536b"/>', f'<path d="M0 262 Q120 214 240 250 T470 232 T640 200 V{H} H0 Z" fill="#8390a6"/>', f'<rect y="372" width="{W}" height="{H-372}" fill="#34506c"/>']
body += [f'<path d="M{F:.0f} {H} L{F+7:.0f} {top+80:.0f} L{F:.0f} {top:.0f} H640 V{H} Z" fill="#7d7c78" stroke="{INK}" stroke-width="1.8"/>', f'<path d="M0 {B} H{E} V{H} H{E-60} Q{E-80} {B+30} {E-130} {B+30} Q26 {B+30} 14 {H} H0 Z" fill="#8b8982" stroke="{INK}" stroke-width="1.8"/>']
body += [f'<circle cx="{x}" cy="{y}" r="1.6" fill="{PAPER}"/>' for x, y in ((40, 40), (112, 64), (276, 22), (372, 34), (436, 18), (60, 130), (180, 24), (586, 14))]
P, out = B-89*T, E
for i, n in enumerate(range(90, 1, -1)):
    out += U/n
    body += [f'<rect x="{out-2*U:.1f}" y="{B-(i+1)*T:.1f}" width="{2*U}" height="{T}" fill="{SLAB if i % 2 else STONE}" stroke="{INK}" stroke-width=".5"/>']
body += [f'<path d="M-70 {B} q4 -14 20 -12 h96 q20 0 18 12 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/>', f'<rect x="-64" y="{B-20}" width="124" height="8" fill="{STONE}" stroke="{INK}" stroke-width="1.2"/>']
body += [line(164, B, 164, B-80, WOOD, 4), line(164, B-78, 140, B-78, WOOD, 3), f'<circle cx="140" cy="{B-66}" r="30" fill="#f6d77a" opacity=".3"/>', line(140, B-78, 140, B-72, INK, 1.4), f'<circle cx="140" cy="{B-66}" r="7" fill="#f6d77a" stroke="{INK}" stroke-width="1"/>']
body += [person(MASON, 86, B, .62, 1, 12), person('alice', 126, B, .58, 1, 60), person('oliver', 190, B, .58, -1, 20)]
body += [f'<path d="M206 {B-46} Q370 {B-60} {F+30} {top-6}" fill="none" stroke="{PAPER}" stroke-width="1.2"/>', line(392, 215, 385, 230, PAPER, 1.2), line(392, 215, 399, 230, PAPER, 1.2), f'<path d="M378 230 H406 L402 248 H382 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/>', f'<rect x="385" y="219" width="14" height="12" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>']
body += [f'<rect x="{F+U*.65:.1f}" y="{top-4}" width="14" height="4" fill="{BRICK}" stroke="{INK}" stroke-width=".8"/>', ram(F+U*.65+20, top-3, .8, -1, True), shepherd(608, top, .8, -1)]
body += [arrow(E, B-10, E+4.0826*U, B-10, PAPER, 1.8), line(E+4.0826*U, B-4, E+4.0826*U, P, PAPER, 1.2, 'stroke-dasharray="4 4"'), text(E+2.4*U, B-18, '4.08 m', 18, PAPER)]
save('4-evening.svg', W, H, body, 'Night. Eighty-nine flat stones lean far out over the river, four metres and eight centimetres. The last stone lies on a sack beside a lamp, with the mason, Alice and Oliver. On the high bank the ram sleeps with his front hooves on a brick, and a basket with a sheet of paper hangs on a line over the river')

# the play on paper: six steps on a line, 12, 6, 4, 3, 2.4 and 2
W, H, X = 620, 200, lambda v: 40+v*30
steps, p, body = [12, -6, 4, -3, 2.4, -2], 0, [line(X(0), 160, X(12.6), 160, INK, 2)]
for i, d in enumerate(steps):
    y, c = 28+i*20, INK if d > 0 else RED
    body += [arrow(X(p), y, X(p+d), y, c, 2.4), line(X(p+d), y, X(p+d), 160, c, 1, 'stroke-dasharray="3 4"')]
    p += d
body += [line(X(v), 155, X(v), 165, INK, 1.4) for v in range(13)]+[text(X(v), 185, str(v), 15) for v in (0, 3, 6, 9, 12)]
body += [f'<rect x="452" y="166" width="46" height="14" fill="{BRICK}" stroke="{INK}" stroke-width="1.2"/>', ram(524, 180, 1.3, -1), line(436, 181, 604, 181, SOFT, 2)]
save('play-still.svg', W, H, body, 'Six arrows over a ruler, one below the other: 12 forward, 6 back, 4 forward, 3 back, then 2.4 and 2. Beside them stands a ram in front of a brick')
