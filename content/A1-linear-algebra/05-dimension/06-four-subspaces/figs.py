"""The pictures of A1 5.6. The rooms, the gauge and the widths are drawn from the numbers of sums.py."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text

BRASS, CHEESE, NIGHT, LIGHT = '#d3a63c', '#f2cf63', '#5f7d97', '#fbe7a8'


def minus(s):
    return str(s).replace('-', '−')


def piece(x, y, t, u=5, c=CHEESE):
    """A small key of cheese with two teeth of the lengths t and 2t; (x, y) is the middle of the bow."""
    a, b = u*t, 2*u*t
    return (f'<circle cx="{x}" cy="{y}" r="8" fill="none" stroke="{c}" stroke-width="5"/><circle cx="{x}" cy="{y}" r="11" fill="none" stroke="{INK}" stroke-width="1"/>'
            f'<path d="M{x+10} {y-4} h42 v{8+b:.1f} h-10 v{-b:.1f} h-6 v{a:.1f} h-10 v{-a:.1f} h-16 Z" fill="{c}" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/>')


# ---- 1: the machine
b = ['<rect width="760" height="400" fill="#e9dfc8"/><rect y="318" width="760" height="82" fill="#b99a6e"/>', *(line(0, 318+20*j, 760, 318+20*j, '#a5875c', 1.5) for j in range(1, 5))]
b += [f'<rect x="40" y="42" width="96" height="84" fill="#cfe2ea" stroke="{WOOD}" stroke-width="7"/>', line(88, 42, 88, 126, WOOD, 5), line(40, 84, 136, 84, WOOD, 5)]
b += [f'<rect x="262" y="118" width="236" height="150" rx="10" fill="#7d8c86" stroke="{INK}" stroke-width="2.5"/><rect x="250" y="268" width="260" height="16" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><path d="M272 284 v72 h18 v-72 M470 284 v72 h18 v-72" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>']
b += [f'<rect x="318" y="134" width="124" height="66" rx="5" fill="{BRASS}" stroke="{INK}" stroke-width="2"/>', *(text(346+34*i, 160+28*j, v, 22) for j, row in enumerate(((1, 2, 3), (2, 4, 6))) for i, v in enumerate(row))]
for i, y in enumerate((144, 192, 240)): b += [line(262, y, 238, y, '#4c5a61', 7), f'<circle cx="232" cy="{y}" r="17" fill="none" stroke="#4c5a61" stroke-width="6"/>', line(232, y, 232+17*(1, .5, -.8)[i], y-17*(0, .86, .6)[i], '#4c5a61', 4), f'<circle cx="{232+17*(1, .5, -.8)[i]:.1f}" cy="{y-17*(0, .86, .6)[i]:.1f}" r="6" fill="{(RED, BLUE, GREEN)[i]}" stroke="{INK}" stroke-width="1.5"/>']
# two files over the clamp
b += [f'<rect x="498" y="134" width="70" height="14" fill="#4c5a61" stroke="{INK}" stroke-width="1.5"/><rect x="516" y="148" width="11" height="58" fill="#b8c2c6" stroke="{INK}" stroke-width="1.5"/><rect x="544" y="148" width="11" height="78" fill="#b8c2c6" stroke="{INK}" stroke-width="1.5"/>', *(line(517, 154+8*k, 526, 151+8*k, '#7d8c86', 1.5) for k in range(6)), *(line(545, 154+8*k, 554, 151+8*k, '#7d8c86', 1.5) for k in range(9))]
b += [f'<path d="M500 192 h16 v14 h11 v-14 h17 v34 h11 v-34 h13 v52 h-68 Z" fill="{CHEESE}" stroke="{INK}" stroke-width="2"/><circle cx="510" cy="232" r="4" fill="#d9ad3f"/><circle cx="534" cy="226" r="5" fill="#d9ad3f"/><path d="M498 244 h74 v14 h-74 Z" fill="#4c5a61" stroke="{INK}" stroke-width="1.5"/>']
b += [f'<circle cx="{x}" cy="{y}" r="2.6" fill="{CHEESE}" stroke="{INK}" stroke-width=".7"/>' for x, y in ((520, 292), (548, 300), (566, 286), (590, 306), (532, 312), (600, 280))]
b += [person('edmund', 74, 384, 1.16, 1, 34), person('oliver', 176, 384, 1.12, 1, 22)]
b += [f'<rect x="590" y="136" width="158" height="112" rx="4" fill="#cdb084" stroke="{WOOD}" stroke-width="6"/>']
b += [piece(608, 212, 1, 3.4), piece(676, 206, 2, 3.4), piece(608, 168, .5, 3.4), piece(676, 158, 3, 3.4), person('alice', 690, 386, 1.12, -1, 62)]
save('1-machine.svg', 760, 400, b, 'Oliver stands at a machine with three handles on the left; on the right two files cut a piece of cheese, and the second file has gone down twice as far; Alice stands under a board with cheese keys, on each of them the second tooth is twice as long as the first; on the brass plate stand the numbers 1, 2, 3 and 2, 4, 6')

# ---- 2: the plan of the house
u = 72
b = []


def room(x, y, w, h, c):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="5"/>'


b += [room(60, 24, 200, u, LIGHT), room(60, 24+u, 200, 2*u, NIGHT), room(380, 24, 200, u, LIGHT), room(380, 24+u, 200, u, NIGHT)]
b += [f'<rect x="262" y="36" width="116" height="{u-24}" fill="{LIGHT}"/>', line(262, 34, 378, 34, INK, 4), line(262, 86, 378, 86, INK, 4), f'<rect x="286" y="44" width="68" height="34" rx="6" fill="#7d8c86" stroke="{INK}" stroke-width="2"/>', *(f'<circle cx="286" cy="{50+11*i}" r="4.5" fill="{c}" stroke="{INK}"/>' for i, c in enumerate((RED, BLUE, GREEN)))]
b += [arrow(356, 61, 392, 61, INK, 4, 12), text(162, 69, '(1, 2, 3)', 25), text(160, 24+u+58, '(−2, 1, 0)', 23, PAPER), text(160, 24+u+112, '(−3, 0, 1)', 23, PAPER), text(486, 69, '(1, 2)', 25), text(480, 24+u+45, '(−2, 1)', 23, PAPER)]
for x, n in ((34, 3), (606, 2)):
    b += [line(x, 26, x, 22+n*u, INK, 2), *(line(x-7, 24+u*k, x+7, 24+u*k, INK, 2) for k in range(n+1))]
b += [text(16, 24+1.5*u+8, 3, 24), text(626, 24+u+8, 2, 24)]
save('2-house.svg', 642, 262, b, 'The plan of a house: on the left, three paces wide, a bright room with (1, 2, 3) and a dark room twice as wide with (−2, 1, 0) and (−3, 0, 1); in the middle the machine; on the right, two paces wide, a bright room with (1, 2) and a dark one with (−2, 1)')

# ---- 3: the line and the gauge
s, ox, oy = 46, 210, 252


def P(x, y):
    return ox+s*x, oy-s*y


b = [line(*P(i, -1), *P(i, 5.2), SOFT, 1.5) for i in range(-3, 6)]+[line(*P(-3.6, j), *P(5.6, j), SOFT, 1.5) for j in range(-1, 6)]
b += [line(*P(-.5, -1), *P(2.6, 5.2), GOLD, 7), line(*P(2, -1), *P(-3.6, 1.8), NIGHT, 3)]
b += [arrow(*P(0, 0), *P(-2, 1), NIGHT, 6, 16), line(*P(1, 1), *P(.6, 1.2), RED, 4)]
b += [f'<circle cx="{P(x, 2*x)[0]}" cy="{P(x, 2*x)[1]}" r="8" fill="{CHEESE}" stroke="{INK}" stroke-width="2"/>' for x in (0, 1, 2)]
b += [f'<circle cx="{P(1, 1)[0]}" cy="{P(1, 1)[1]}" r="8" fill="{RED}" stroke="{INK}" stroke-width="2"/>']
b += [f'<rect x="{x-w/2}" y="{y-20}" width="{w}" height="28" rx="5" fill="{PAPER}" opacity=".92"/>'+text(x, y, t, 20, c) for x, y, w, t, c in ((P(1, 2)[0]+48, P(1, 2)[1]+8, 58, '(1, 2)', '#8a6414'), (P(2, 4)[0]+48, P(2, 4)[1]+8, 58, '(2, 4)', '#8a6414'), (P(1, 1)[0]+48, P(1, 1)[1]+8, 58, '(1, 1)', RED), (P(-2, 1)[0]-2, P(-2, 1)[1]-20, 76, '(−2, 1)', '#3d5a73'))]
save('3-gauge.svg', 480, 306, b, 'Squared paper with a yellow line through (1, 2) and (2, 4); the red point (1, 1) lies beside the line; at a right angle to the yellow line lies a blue one with an arrow to (−2, 1)')

# ---- 4: the widths for m = 4, n = 6, r = 3
q = 40
b = []
for x, n in ((70, 6), (410, 4)):
    for k in range(n): b.append(f'<rect x="{x}" y="{16+q*k}" width="140" height="{q}" fill="{LIGHT if k < 3 else NIGHT}" stroke="{INK}" stroke-width="{1.2}"/>')
    b += [f'<rect x="{x}" y="16" width="140" height="{3*q}" fill="none" stroke="{INK}" stroke-width="4"/><rect x="{x}" y="{16+3*q}" width="140" height="{(n-3)*q}" fill="none" stroke="{INK}" stroke-width="4"/>', text(x+70, 86, 3, 32), text(x+70, 16+3*q+(n-3)*q/2+11, n-3, 32, PAPER)]
b += [text(40, 146, 6, 30), text(582, 106, 4, 30), *(arrow(220, 36+q*k, 400, 36+q*k, GOLD, 4, 13) for k in range(3))]
save('4-widths.svg', 620, 272, b, 'On the left a column of six stripes, three bright and three dark; on the right a column of four stripes, three bright and one dark; three arrows lead from the bright stripes on the left to the bright ones on the right')

# ---- the play, standing still
b = ['<rect width="420" height="250" fill="#e9dfc8"/>', f'<rect x="110" y="30" width="150" height="104" rx="8" fill="#7d8c86" stroke="{INK}" stroke-width="2"/><rect x="132" y="46" width="106" height="62" rx="4" fill="{BRASS}"/>', *(text(156+30*i, 72+26*j, v, 20) for j, row in enumerate(((1, 2, 3), (2, 4, 6))) for i, v in enumerate(row))]
for i, (y, v) in enumerate(((46, 1), (82, 1), (118, 0))): b += [line(110, y, 84, y, '#4c5a61', 5), f'<circle cx="68" cy="{y}" r="15" fill="{PAPER}" stroke="{(RED, BLUE, GREEN)[i]}" stroke-width="4"/>', text(68, y+6, v, 18)]
b += [f'<rect x="290" y="30" width="16" height="42" fill="#b8c2c6" stroke="{INK}"/><rect x="336" y="30" width="16" height="84" fill="#b8c2c6" stroke="{INK}"/>', text(298, 94, 3, 22), text(344, 136, 6, 22)]
b += [f'<rect x="60" y="168" width="100" height="22" fill="{LIGHT}" stroke="{INK}" stroke-width="2"/><rect x="60" y="190" width="100" height="44" fill="{NIGHT}" stroke="{INK}" stroke-width="2"/><rect x="250" y="168" width="100" height="22" fill="{LIGHT}" stroke="{INK}" stroke-width="2"/><rect x="250" y="190" width="100" height="22" fill="{NIGHT}" stroke="{INK}" stroke-width="2"/>']
save('play-still.svg', 420, 250, b, 'A machine with the handles at 1, 1 and 0; the files stand at 3 and 6; below it is the plan of the house with two bright rooms and two dark ones')
