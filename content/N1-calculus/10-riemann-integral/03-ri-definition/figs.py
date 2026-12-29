"""The pictures of N1 10.3: the landing under the small window, and the three walls that throw numbers out."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text
from sums import high, low

TIN, WALL, ROOF, SKY = '#c9d2d6', '#e6d3b1', '#b5583f', '#dce6ee'
CLERK, QUILSEV = ('bernard', dict(coat='#26365e', hair='#8d8a86', h=128)), ('clara', dict(coat='#4b6b58', hair='#a9a29a'))


def tinbox(x, y, w=44, h=16):
    return (f'<path d="M{x-w/2} {y-h} L{x-w/2+6} {y-h-8} H{x+w/2+6} V{y-8} L{x+w/2} {y} Z" fill="#aab6bc" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h}" fill="{TIN}" stroke="{INK}" stroke-width="1.6"/>')


# 1: the landing
W, H = 640, 420
body = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<rect y="372" width="{W}" height="48" fill="#d9cbb0"/>', f'<rect x="210" y="52" width="430" height="320" fill="{WALL}" stroke="{INK}" stroke-width="2.4"/>', f'<path d="M190 54 L240 4 H640 V54 Z" fill="{ROOF}" stroke="{INK}" stroke-width="2.4"/>']
# the landing and the stair
body += [f'<rect x="248" y="244" width="392" height="14" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>']+[line(x, 258, x, 372, WOOD, 9) for x in (262, 430, 606)]
body += [f'<path d="M248 244 L96 372 H118 L258 256 Z" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>']+[f'<rect x="{96+k*19.6:.1f}" y="{358-k*16.2:.1f}" width="26" height="6" fill="#caa677" stroke="{INK}" stroke-width="1.4"/>' for k in range(8)]
# the door and the small window with the shutter, the glove, the rope and the box
body += [f'<rect x="556" y="118" width="62" height="126" fill="#8a6a42" stroke="{INK}" stroke-width="2.4"/><circle cx="566" cy="184" r="4" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/>']
body += [f'<rect x="444" y="82" width="76" height="70" fill="#4a4a55" stroke="{INK}" stroke-width="2.4"/><rect x="436" y="152" width="92" height="8" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>', f'<path d="M482 82 H520 V152 H482 Z" fill="{GREEN}" stroke="{INK}" stroke-width="2"/>']+[line(487, 82+k*10, 515, 82+k*10, INK, 1.2) for k in range(1, 7)]
body += [f'<path d="M470 150 V126 C470 116 452 116 452 128 V152 Z" fill="{RED}" stroke="{INK}" stroke-width="1.8"/>']+[f'<path d="M{454+k*5} 152 v9" stroke="#e8b48f" stroke-width="4.4" stroke-linecap="round"/>' for k in range(4)]
body += [f'<path d="M468 160 L494 172 L494 196" fill="none" stroke="{INK}" stroke-width="1.8"/>', tinbox(492, 214), f'<rect x="478" y="180" width="26" height="17" fill="{PAPER}" stroke="{INK}" stroke-width="1.4" transform="rotate(-8 491 189)"/>']
# people
body += [f'<rect x="300" y="214" width="116" height="8" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/>'+line(312, 222, 312, 244, INK, 4)+line(404, 222, 404, 244, INK, 4)]
body += [person('oliver', 330, 243, .92, 1, 30), person('alice', 392, 243, .92, 1, 70), cat(276, 243, .6), person(QUILSEV, 158, 332, .92, 1, 46), f'<rect x="176" y="250" width="34" height="42" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>']+[line(182, 260+k*8, 204, 260+k*8, INK, 1.4) for k in range(4)]
body += [person(CLERK, 54, 410, .96, 1), person('abel', 344, 408, .96, 1, 20), person(('clara', dict(coat='#5f7a52', hair='#e9e6de', h=112)), 518, 408, .96, -1, 30)]
save('1-landing.svg', W, H, body, 'A house wall with an outside stair and a landing. On the landing Alice and Oliver stand at a bench below a small window with a half closed shutter. A gloved hand lets a tin box down on a rope. A woman with a sheet of paper comes up the stair, and the clerk, the professor and an old woman stand below')

# 2: three lines, each ten times as large as the one above
W, H = 640, 430
L, R = 170, 530
body = []
rows = ((100, '100', (5300, 5330, 5333, 5333.5, 5350), ()), (1000, '1\u2009000', (5330, 5333, 5333.5), ((5300, -1), (5350, 1))), (10000, '10\u2009000', (5333, 5333.5), ((5330, -1),)))
P = [lambda v, n=n: L+(R-L)*float((v-low(n))/(high(n)-low(n))) for n, *_ in rows]
name = lambda v: f'5\u2009{v-5000:.1f}' if v % 1 else f'5\u2009{v-5000}'          # noqa: E731
for k, (n, *_) in enumerate(rows):
    y = 96+k*140
    if k:
        a, b = P[k-1](low(n)), P[k-1](high(n))
        body += [f'<path d="M{a:.1f} {y-140} L{L} {y-30} H{R} L{b:.1f} {y-140} Z" fill="#f3ead2"/>']
for k, (_, s, ins, outs) in enumerate(rows):
    y = 96+k*140
    body += [line(60, y, 600, y, INK, 2), line(L, y, R, y, INK, 5), f'<rect x="{L-12}" y="{y-30}" width="12" height="48" fill="{GREEN}" stroke="{INK}" stroke-width="1.8"/><rect x="{R}" y="{y-30}" width="12" height="48" fill="{BLUE}" stroke="{INK}" stroke-width="1.8"/>', text(14, y-38, s, 24, INK, 'start')]
    for v in ins:
        body += [f'<circle cx="{P[k](v):.1f}" cy="{y}" r="8" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>']
    lab = {0: ((5300, 0), (5330, -28), (5350, 20)), 1: ((5330, 0), (5333, -26), (5333.5, 38)), 2: ((5333, 0), (5333.5, 0))}[k]
    body += [text(P[k](v)+dx, y-16, name(v), 21) for v, dx in lab]
    for v, d in outs:
        x = 86 if d < 0 else 592
        body += [f'<circle cx="{x}" cy="{y}" r="8" fill="{PAPER}" stroke="{RED}" stroke-width="2.6"/>', arrow(L-22 if d < 0 else R+22, y+30, x, y+30, RED, 4), text(x, y-16, name(v), 21, RED)]
save('2-throw-out.svg', W, H, body, 'Three lines, for 100, 1000 and 10000 strips. On each of them lie the numbers that are still between the green wall of the boards and the blue wall of the sheets. On the second line 5300 and 5350 are outside, and on the third line 5330 is outside too. The numbers 5333 and 5333.5 are left')

# the play without a program
W, H = 420, 240
body = ['<rect x="96" y="62" width="228" height="84" fill="#f3ead2"/>', line(16, 112, 404, 112, INK, 3), f'<rect x="84" y="62" width="14" height="84" fill="{GREEN}" stroke="{INK}" stroke-width="2"/><rect x="322" y="62" width="14" height="84" fill="{BLUE}" stroke="{INK}" stroke-width="2"/>']
body += [f'<circle cx="{x}" cy="112" r="11" fill="{c}" stroke="{INK}" stroke-width="2.4"/>' for x, c in ((130, GOLD), (204, GOLD), (214, GOLD), (262, GOLD))]+[f'<circle cx="44" cy="112" r="11" fill="{PAPER}" stroke="{RED}" stroke-width="3"/>', arrow(78, 162, 36, 162, RED, 4)]
body += [text(91, 44, '5\u2009283.5', 20, GREEN), text(329, 44, '5\u2009383.5', 20, BLUE), text(210, 206, '100', 28)]
save('play-still.svg', W, H, body, 'A line with a green wall on the left at 5283.5 and a blue wall on the right at 5383.5. Four numbers lie between the walls and one lies outside')
