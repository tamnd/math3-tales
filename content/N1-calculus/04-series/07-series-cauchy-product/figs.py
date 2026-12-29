"""The pictures of N1 4.7: the hay wagon, the table with slanted lines, the hay of each evening, and the stake."""
from fractions import Fraction as F

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

SKY, SNOW, STONE, SLAB, WATER, BRICK, HAY = '#dce6ee', '#f6f8fa', '#b9b6ad', '#8f8a80', '#8fb3cf', '#b5563a', '#dcc06a'
LOTS = (GOLD, RED, BLUE, GREEN, '#7c3aed', WOOD, SOFT)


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


def bale(x, y, w=74, h=48):
    """A bale of hay with two strings; (x, y) is the lower left corner."""
    g = f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="6" fill="{HAY}" stroke="{INK}" stroke-width="1.4"/>'
    g += ''.join(f'<path d="M{x+w*a:.1f} {y-h*b:.1f} l{9 if k % 2 else -8} {-4 if k % 3 else 5}" stroke="#a88a3a" stroke-width="1.5"/>' for k, (a, b) in enumerate(((.14, .3), (.16, .72), (.46, .2), (.5, .5), (.44, .8), (.84, .26), (.86, .6), (.62, .84))))
    return g+line(x+w*.28, y-h, x+w*.28, y, '#8a5a3c', 2)+line(x+w*.72, y-h, x+w*.72, y, '#8a5a3c', 2)


def frac(x, y, v, size=17, c=INK):
    """A fraction in the middle of a box, on one line."""
    return text(x, y, f'{v.numerator}' if v.denominator == 1 else f'{v.numerator}/{v.denominator}', size, c)


# 1: Saturday noon at the wagon
W, H, B = 640, 330, 290
body = [f'<rect width="{W}" height="{H}" fill="{SKY}"/>', f'<path d="M0 190 Q140 140 300 178 T640 146 V{H} H0 Z" fill="{SNOW}"/>', f'<rect y="{B}" width="{W}" height="{H-B}" fill="{STONE}"/>', line(0, B, W, B, INK, 1.8)]
body += [bale(x, 206) for x in (52, 130, 208)]+[bale(x, 157) for x in (74, 152)]+[bale(113, 108)]
body += [f'<rect x="36" y="206" width="264" height="32" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>', line(300, 226, 344, 250, WOOD, 7)]
for x in (88, 248):
    body += [f'<circle cx="{x}" cy="256" r="33" fill="{PAPER}" stroke="{INK}" stroke-width="6"/><circle cx="{x}" cy="256" r="6" fill="{INK}"/>', *[line(x-29*c, 256-29*s, x+29*c, 256+29*s, INK, 2.6) for c, s in ((1, 0), (.5, .866), (-.5, .866))]]
body += [person('edmund', 372, B+2, 1.05, 1, 26), shepherd(438, B+2, 1.6, -1), person('oliver', 504, B+18, .98, -1, 40), person('alice', 566, B+18, .98, -1, -30), cat(614, B+18, .62, look=-1)]
save('1-wagon.svg', W, H, body, 'A wagon with six bales of hay stands on the bridge. Edmund and the shepherd stand before it, close to each other. Oliver, Alice and the cat stand on the right')

# 2: the table with the slanted lines
W, H, X0, Y0, R = 640, 400, 152, 56, 58
body = [f'<rect width="{W}" height="{H}" fill="#d9b98c"/>']
body += [f'<path d="M{X0} {Y0+5.45*R:.0f} V{Y0} H{X0+6.7*R:.0f}" fill="none" stroke="{INK}" stroke-width="2.4"/>']
body += [line(X0+k*R, Y0, X0+k*R, Y0+(5.45 if k < 6 else 5.2)*R, INK, 1.1) for k in range(1, 7)]+[line(X0, Y0+k*R, X0+6.7*R, Y0+k*R, INK, 1.1) for k in range(1, 6)]
for n in range(5):                                                            # the evenings, from the left edge to the top edge
    a, b = (X0+R*.31, Y0+R*(n+.69)), (X0+R*(n+.69), Y0+R*.31)
    body += [line(*a, *b, LOTS[n], 34, 'opacity=".42"')]
body += [f'<circle cx="{X0+(i+.5)*R}" cy="{Y0+(i+.5)*R}" r="24" fill="none" stroke="{INK}" stroke-width="2.6"/>' for i in range(5)]
body += [frac(X0+(j+.5)*R, Y0+(i+.5)*R+6, F(1, 2**(i+j))) for i in range(5) for j in range(6)]
body += [text(X0+(j+.5)*R, Y0-14, str(j+1), 18) for j in range(6)]+[text(X0-18, Y0+(i+.5)*R+6, str(i+1), 18) for i in range(5)]
body += [text(X0+6.45*R, Y0+(i+.5)*R+2, '. . .', 18) for i in range(5)]
body += [person('alice', 60, 388, 1.2, 1, 40), person('oliver', 596, 388, 1.15, -1, 26)]
save('2-table.svg', W, H, body, 'A large table of boxes, drawn with chalk on wood. In the corner stands 1, and each step to the right or down halves the number. Five slanted stripes in different colours join the boxes with the same number. Rings mark the boxes from the corner downwards: 1, 1/4, 1/16, 1/64, 1/256')

# 3: the hay, evening by evening
W, H, L, T0, S = 640, 340, 56, 32, 62
Yy = lambda v: T0+(4-float(v))*S
body = [line(L, T0-14, L, T0+4*S, INK, 2), line(L, T0+4*S, 626, T0+4*S, INK, 2), line(L, Yy(4), 626, Yy(4), RED, 2, 'stroke-dasharray="7 5"')]+[text(L-14, Yy(v)+6, str(v), 18, RED if v == 4 else INK, 'end') for v in range(5)]
total, dots = F(0), []
for n in range(7):
    x = L+22+n*80
    for i in range(n+1):
        v = F(1, 2**n)
        body += [f'<rect x="{x}" y="{Yy(v*(i+1)):.1f}" width="50" height="{float(v)*S:.1f}" fill="{LOTS[i]}" stroke="{PAPER}" stroke-width="{1 if n < 5 else 0}"/>']
    total += F(n+1, 2**n)
    dots.append((x+25, Yy(total)))
    body += [text(x+25, T0+4*S+26, str(n+1), 18)]
body += [f'<path d="M{" L".join(f"{x} {y:.1f}" for x, y in dots)}" fill="none" stroke="{INK}" stroke-width="2.2"/>', *[f'<circle cx="{x}" cy="{y:.1f}" r="5.5" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>' for x, y in dots]]
save('3-evenings.svg', W, H, body, 'Seven columns for seven evenings, with the heights 1, 1, 3/4, 1/2, 5/16, 3/16 and 7/64. Column n is made of n equal pieces in n colours. Above them a line with dots climbs from 1 to 3.86 and stays under a dashed line at 4')

# 4: the stake and the house
W, H, B = 640, 340, 296
body = [f'<rect width="{W}" height="{H}" fill="#43506a"/>', f'<path d="M0 214 Q150 150 320 196 T640 176 V{H} H0 Z" fill="#8492aa"/>', f'<path d="M0 {B-12} Q200 {B-24} 420 {B-6} T640 {B-14} V{H} H0 Z" fill="{SNOW}"/>']
body += [f'<circle cx="{x}" cy="{y}" r="1.6" fill="{PAPER}"/>' for x, y in ((30, 40), (96, 86), (180, 30), (268, 74), (344, 26), (420, 60), (606, 30))]
body += [f'<rect x="446" y="150" width="150" height="{B-158}" fill="#a89a86" stroke="{INK}" stroke-width="1.8"/><path d="M430 154 L521 88 L612 154 Z" fill="#6f4a3a" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><path d="M438 146 L521 86 L604 146 l-8 -2 L521 97 L447 144 Z" fill="{SNOW}"/>']
body += [f'<rect x="464" y="184" width="50" height="44" fill="#f6d77a" stroke="{INK}" stroke-width="1.8"/>', line(489, 184, 489, 228, INK, 1.6), line(464, 206, 514, 206, INK, 1.6), f'<rect x="540" y="206" width="38" height="{B-214}" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/><circle cx="571" cy="250" r="2.6" fill="{INK}"/>', f'<path d="M462 232 L386 {B-6} H506 L516 232 Z" fill="#f6d77a" opacity=".28"/>']
body += [f'<path d="M{x} {B-4} q-3 -12 -7 -16 M{x} {B-4} q0 -14 1 -20 M{x} {B-4} q3 -10 8 -14" fill="none" stroke="#6b7d5c" stroke-width="2"/>' for x in (188, 206, 262, 282, 300)]
body += [f'<rect x="228" y="176" width="16" height="{B-176}" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/><rect x="186" y="150" width="100" height="42" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>', text(236, 179, '8192', 26)]
body += [person('abel', 44, B+20, .95, 1, -30), person('oliver', 128, B+20, .95, 1, 14), person('alice', 338, B+20, .95, -1, 40), f'<path d="M286 232 l26 -8 l7 22 l-26 8 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.3"/>', cat(398, B+20, .6)]
save('4-stake.svg', W, H, body, 'Evening in the snow. A stake with the number 8,192 stands in some grass. Alice holds a folded paper beside it, and Oliver and the professor look on. On the right is a small house with light in the window')

# the play on paper: six times six boxes with 64 in the corner
W, H, R = 620, 200, 31
body = []
for n in range(6): body += [line(170+R*.33, 7+R*(n+.67), 170+R*(n+.67), 7+R*.33, LOTS[n], 19, 'opacity=".45"')]
body += [f'<rect x="{170+j*R}" y="{7+i*R}" width="{R}" height="{R}" fill="none" stroke="{INK}" stroke-width="1"/>' for i in range(6) for j in range(6)]
body += [frac(170+(j+.5)*R, 7+(i+.5)*R+5, F(64, 2**(i+j)), 14) for i in range(6) for j in range(6) if i+j < 7]
body += [arrow(372, 60, 424, 60, INK, 2.4), text(440, 50, '64, 64, 48,', 18, INK, 'start'), text(440, 76, '32, 20, 12', 18, INK, 'start'), person('alice', 90, 186, 1.2, 1, 40), cat(584, 188, .6, look=-1), line(24, 190, 150, 190, SOFT, 2), line(540, 191, 610, 191, SOFT, 2)]
save('play-still.svg', W, H, body, 'Six times six boxes with 64 in the corner. Each step to the right or down halves the number. Slanted stripes join the boxes, and their sums are 64, 64, 48, 32, 20 and 12')
