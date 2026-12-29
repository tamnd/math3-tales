"""The pictures of N1 4.6: the two sheets with strings, the pieces of Alice, the slips of Oliver, and the last stone."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

SKY, SNOW, STONE, SLAB, WATER, BRICK = '#dce6ee', '#f6f8fa', '#b9b6ad', '#8f8a80', '#8fb3cf', '#b5563a'
MASON = ('nell', dict(coat='#7d7466', hair='#5a5048'))
HIS = [y for k in range(1, 6) for y in (2*k-1, 4*k-2, 4*k)]                   # the years in the order of the shepherd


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


# 1: the same payments on both sheets
W, H, T, R = 640, 330, 48, 25
Y = lambda i: T+i*R
body = [f'<rect width="{W}" height="{H}" fill="#e9e3d4"/>']
for x in (140, 366):
    body += [f'<path d="M{x} {T-26} H{x+134} V{Y(10)+8} l-11 -7 l-11 7 l-11 -7 l-11 7 l-11 -7 l-11 7 l-11 -7 l-11 7 l-11 -7 l-11 7 l-11 -7 l-13 7 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/>']
money = lambda n: f'{100/n:.2f}' if 100 % n else f'{100//n}'
for x, years in ((140, range(1, 11)), (366, HIS[:10])):
    for i, n in enumerate(years):
        body += [text(x+(18 if x < 300 else 40), Y(i)+5, f'{n}.', 16, '#8a8578', 'middle' if x < 300 else 'end'), text(x+118, Y(i)+5, money(n), 17, RED if n % 2 == 0 else INK, 'end')]
for i in range(10):
    n = i+1
    j = HIS.index(n)
    c = RED if n % 2 == 0 else BLUE
    if j < 10: body += [f'<path d="M274 {Y(i)} C312 {Y(i)} 328 {Y(j)} 366 {Y(j)}" fill="none" stroke="{c}" stroke-width="2.2"/><circle cx="274" cy="{Y(i)}" r="3.4" fill="{c}"/><circle cx="366" cy="{Y(j)}" r="3.4" fill="{c}"/>']
    else: body += [f'<path d="M274 {Y(i)} C312 {Y(i)} 326 {Y(i)+20} 340 {H}" fill="none" stroke="{c}" stroke-width="2.2"/><circle cx="274" cy="{Y(i)}" r="3.4" fill="{c}"/>']
body += [person('alice', 84, 312, 1.25, 1, 18), person('oliver', 566, 312, 1.25, -1, 22), cat(34, 312, .6)]
save('1-sheets.svg', W, H, body, 'Two long sheets of paper with payments. A string goes from each payment on the left sheet to the same payment on the right one. The strings cross, and one goes out of the picture at the bottom. Alice stands on the left and Oliver on the right')

# 2: three pieces of the sheet; 100 crowns are 190 units
W, H, S = 640, 330, 1.9
body = []
for k in range(3):
    y, a, b, c = 34+k*98, 100/(2*k+1), 100/(4*k+2), 100/(4*k+4)
    f = lambda v: f'{v:.2f}' if abs(v-round(v)) > .001 else f'{v:.0f}'
    body += [f'<path d="M14 {y-20} H290 l-7 11 l7 11 l-7 11 l7 11 l-7 11 l7 11 l-4 10 H14 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.3"/>']
    body += [f'<rect x="78" y="{y-12}" width="{a*S:.1f}" height="20" fill="{GOLD}"/>', f'<rect x="{78+(a-b)*S:.1f}" y="{y+11}" width="{b*S:.1f}" height="16" fill="{RED}"/>', f'<rect x="78" y="{y+33}" width="{c*S:.1f}" height="16" fill="{RED}"/>']
    body += [line(78+(a-b)*S, y-14, 78+(a-b)*S, y+28, INK, 1.6, 'stroke-dasharray="4 3"')]
    body += [text(70, y+4, f(a), 16, INK, 'end'), text(70, y+25, f(b), 16, RED, 'end'), text(70, y+47, f(c), 16, RED, 'end'), arrow(304, y+18, 348, y+18, INK, 2.4)]
    body += [text(424, y+9, f(a-b), 17, INK, 'end'), text(424, y+42, f(c), 17, RED, 'end'), f'<rect x="434" y="{y-6}" width="{(a-b)*S:.1f}" height="20" fill="{GOLD}"/>', f'<rect x="434" y="{y+28}" width="{c*S:.1f}" height="16" fill="{RED}"/>']
body += [f'<path d="M362 14 V{H-14}" stroke="{SOFT}" stroke-width="2"/>', person('alice', 590, 312, 1.1, -1, 20)]
save('2-half.svg', W, H, body, 'On the left three pieces of paper, each with one yellow bar and two red ones. The first red bar covers half of the yellow one. On the right is what is left: a yellow bar of half the length and one red bar, so 50 and 25, then 16.67 and 12.50, then 10 and 8.33')

# 3: up until over, down until under
W, H, L, N = 640, 330, 58, 34
X, Yy = lambda n: L+n*16.6, lambda v: 268-(v+20)*1.28


def slips(goal, n):
    """The totals of Oliver: a payment of the valley when he is not over the goal, else one of the mason."""
    total, i, j, out = 0, 0, 0, [0]
    while len(out) <= n:
        if total <= goal: total, i = total+100/(2*i+1), i+1
        else: total, j = total-50/(j+1), j+1
        out.append(total)
    return out


body = [line(L, 24, L, 294, INK, 2), line(L, 294, 624, 294, INK, 2)]+[text(L-10, Yy(v)+6, str(v), 17, c, 'end') for v, c in ((0, GREEN), (50, INK), (100, INK), (150, BLUE))]
body += [line(L, Yy(v), 624, Yy(v), c, 1.8, 'stroke-dasharray="7 5"') for v, c in ((0, GREEN), (150, BLUE))]
for goal, c in ((150, BLUE), (0, GREEN)):
    row = slips(goal, N)
    body += [f'<path d="M{" L".join(f"{X(i):.1f} {Yy(v):.1f}" for i, v in enumerate(row))}" fill="none" stroke="{c}" stroke-width="2.2" stroke-linejoin="round"/>']
    body += [f'<circle cx="{X(i):.1f}" cy="{Yy(v):.1f}" r="4.2" fill="{GOLD if v > u else RED}" stroke="{INK}" stroke-width=".8"/>' for i, (u, v) in enumerate(zip(row, row[1:], strict=False), 1)]
body += [text(X(n), 316, str(n), 16) for n in (0, 10, 20, 30)]
save('3-slips.svg', W, H, body, 'Two zigzag lines made of yellow steps up and red steps down. The upper one gathers at a dashed line at 150, and the lower one gathers at a dashed line at 0')

# 4: half an hour after midnight, in true proportions
W, H, U, T, E, B = 640, 430, 62, 3.1, 214, 372
F, top = E+5*U, B-90*T
body = [f'<rect width="{W}" height="{H}" fill="#38445a"/>', f'<path d="M0 294 Q120 246 240 282 T470 264 T640 232 V{H} H0 Z" fill="#74829a"/>', f'<rect y="404" width="{W}" height="{H-404}" fill="#2b4560"/>']
body += [f'<path d="M{F:.0f} {H} L{F+7:.0f} {top+80:.0f} L{F:.0f} {top+T:.1f} h7 v-{T} H640 V{H} Z" fill="#7d7c78" stroke="{INK}" stroke-width="1.8"/>', f'<path d="M0 {B} H{E} V{H} H{E-60} Q{E-80} {B+30} {E-130} {B+30} Q26 {B+30} 14 {H} H0 Z" fill="#8b8982" stroke="{INK}" stroke-width="1.8"/>']
body += [f'<circle cx="{x}" cy="{y}" r="1.6" fill="{PAPER}"/>' for x, y in ((40, 40), (276, 22), (352, 34), (426, 18), (60, 130), (180, 24), (586, 14), (240, 74), (20, 90))]
body += ['<path d="M96 40 a16 16 0 1 0 14 24 a13 13 0 0 1 -14 -24 Z" fill="#f6e7b0"/>']
out = E
for i, n in enumerate(range(90, 0, -1)):
    out += U/n
    body += [f'<rect x="{out-2*U:.1f}" y="{B-(i+1)*T:.1f}" width="{2*U}" height="{T}" fill="{SLAB if i % 2 else STONE}" stroke="{INK}" stroke-width=".5"/>']
body += [person(MASON, 494, top, .62, 1, 4), shepherd(546, top, .82, -1), f'<rect x="{F+U*1.12:.1f}" y="{top-4:.1f}" width="14" height="4" fill="{BRICK}" stroke="{INK}" stroke-width=".8"/>', ram(F+U*1.12+20, top-3, .8, -1, True)]
body += [line(164, B, 164, B-80, WOOD, 4), line(164, B-78, 140, B-78, WOOD, 3), f'<circle cx="140" cy="{B-66}" r="30" fill="#f6d77a" opacity=".3"/>', line(140, B-78, 140, B-72, INK, 1.4), f'<circle cx="140" cy="{B-66}" r="7" fill="#f6d77a" stroke="{INK}" stroke-width="1"/>']
body += [person('abel', 24, B, .62, 1, 8), person('alice', 64, B, .6, 1, 62), person('oliver', 104, B, .6, 1, 58), cat(192, B, .42)]
body += [arrow(E, B-10, E+5.0826*U, B-10, PAPER, 1.8), text(E+2.9*U, B-18, '5.08 m', 18, PAPER)]
save('4-across.svg', W, H, body, 'Night with a moon. Ninety flat stones lean out over the whole river, and the last one lies with its end on the high bank. The mason stands on it and tests the bank, and the shepherd stands before her. Beside him the ram sleeps on his brick. Below, the professor, Alice, Oliver and the cat look up')

# the play on paper: two stacks of slips and a line
W, H = 620, 200
body = []
for x0, c, row in ((70, INK, (60, 20, 12, 8.57)), (300, RED, (30, 15, 10, 7.5))):
    for i, v in reversed(list(enumerate(row))):
        body += [f'<rect x="{x0+i*13}" y="{26+i*31}" width="104" height="34" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>', text(x0+92+i*13, 49+i*31, ('+' if c == INK else '-')+(f'{v:g}'), 18, c, 'end')]
body += [arrow(50, 160, 50, 40, INK, 2.6), arrow(280, 40, 280, 160, RED, 2.6), person('oliver', 520, 186, 1.2, -1, 24), cat(580, 186, .6), line(440, 189, 606, 189, SOFT, 2)]
save('play-still.svg', W, H, body, 'Two stacks of paper slips. On the left stand the pluses 60, 20, 12, 8.57 and on the right the minuses 30, 15, 10, 7.5. Oliver stands beside them')
