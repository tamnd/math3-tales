"""The pictures of A1 14.6: the map on brown paper, one heap and two, the map after the straw, the second cup, and the way home."""
import runpy
from math import asin, cos, degrees, sin
from pathlib import Path

from kit import BLUE, GREEN, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

S = runpy.run_path(str(Path(__file__).with_name('sums.py')))
IRIS, MAP, LAYERS = S['IRIS'], S['MAP'], S['LAYERS']
GLASS, LAWN, LAWN2, BRICK, WATER, BROWN, DOT = '#e4eee6', '#cfe0b8', '#c2d6a8', '#c98f6f', '#bcd3e6', '#e3cfa9', '#5b4a33'
YELLOW, SEA, BRICKRED = '#d8a21b', '#2d6f9a', '#c1440e'


def margaret(x, y, s=1.0, look=1, arm=None, hair='#b9b4a8'):
    """The gardener: a green coat with pockets, grey hair, a straw hat and thick spectacles."""
    g = person(('clara', dict(coat='#4d7448', hair=hair)), x, y, s, look, arm)
    g += f'<g transform="translate({x} {y}) scale({s*look} {s})"><ellipse cx="0" cy="-119" rx="27" ry="5.5" fill="#e2c37a" stroke="{INK}" stroke-width="1.2"/><path d="M-14 -120 C-13 -137 13 -137 14 -120 Z" fill="#e2c37a" stroke="{INK}" stroke-width="1.2"/><path d="M-14 -122 L14 -122" stroke="{RED}" stroke-width="3"/>'
    g += f'<circle cx="3.5" cy="-108" r="5.2" fill="#fff" fill-opacity=".75" stroke="{INK}" stroke-width="2"/><circle cx="13" cy="-108" r="5.2" fill="#fff" fill-opacity=".75" stroke="{INK}" stroke-width="2"/><circle cx="4" cy="-108" r="2.4" fill="{INK}"/><circle cx="13" cy="-108" r="2.4" fill="{INK}"/>'
    return g+'<rect x="-11" y="-52" width="10" height="11" rx="2" fill="none" stroke="#2f4a2c" stroke-width="1.6"/><rect x="-12" y="-34" width="11" height="12" rx="2" fill="none" stroke="#2f4a2c" stroke-width="1.6"/></g>'


def pot(x, y, s=1.0, plant=''):
    g = f'<path d="M{x-12*s} {y-20*s} L{x-8*s} {y} L{x+8*s} {y} L{x+12*s} {y-20*s} Z" fill="#c8703f" stroke="{INK}" stroke-width="1.3"/><rect x="{x-14*s}" y="{y-25*s}" width="{28*s}" height="{6*s}" rx="1.5" fill="#d98352" stroke="{INK}" stroke-width="1.3"/>'
    if plant == 'leaf': g = ''.join(f'<path d="M{x-3*s} {y-24*s} C{x+d*s-3*s} {y-40*s} {x+d*1.5*s} {y-52*s} {x+d*2*s} {y-60*s} C{x+d*1.7*s} {y-44*s} {x+d*s+3*s} {y-36*s} {x+3*s} {y-24*s} Z" fill="{GREEN}" stroke="{INK}" stroke-width=".8"/>' for d in (-7, 1, 8))+g
    if plant == 'cake': g = f'<path d="M{x-10*s} {y-25*s} L{x-7*s} {y-39*s} L{x+9*s} {y-34*s} L{x+10*s} {y-25*s} Z" fill="#e8c98a" stroke="{INK}" stroke-width="1.2"/><path d="M{x-8*s} {y-34*s} L{x+9*s} {y-30*s}" stroke="{RED}" stroke-width="{2.4*s}"/>'+g
    return g


def cup(x, y, c, rim, s=1.0):
    return f'<path d="M{x-13*s} {y-22*s} L{x-10*s} {y} L{x+10*s} {y} L{x+13*s} {y-22*s} Z" fill="{c}" stroke="{INK}" stroke-width="1.4"/><path d="M{x+12*s} {y-17*s} q{11*s} {2*s} {-2*s} {12*s}" fill="none" stroke="{INK}" stroke-width="2.2"/><path d="M{x-13*s} {y-20*s} L{x+13*s} {y-20*s}" stroke="{rim}" stroke-width="{3.4*s}"/>'


def mark(k, x, y, r=5.0):
    """A flower of layer k: a round dot, a square or a triangle."""
    if k == 0: return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{YELLOW}" stroke="{INK}" stroke-width=".9"/>'
    if k == 1: return f'<rect x="{x-.9*r:.1f}" y="{y-.9*r:.1f}" width="{1.8*r:.1f}" height="{1.8*r:.1f}" fill="{SEA}" stroke="{INK}" stroke-width=".9"/>'
    return f'<path d="M{x:.1f} {y-1.2*r:.1f} l{1.1*r:.1f} {2*r:.1f} h{-2.2*r:.1f} Z" fill="{BRICKRED}" stroke="{INK}" stroke-width=".9"/>'


# ---- 1: the map on the floor
b = [f'<rect width="760" height="150" fill="{GLASS}"/>']+[line(x, 0, x, 150, '#fff', 5) for x in range(30, 760, 100)]+[line(0, 46, 760, 46, '#fff', 5), '<rect y="150" width="760" height="320" fill="#cdb78f"/>']
b += [line(0, y, 760, y, '#bda67c', 1.4) for y in range(196, 470, 46)]
b += [f'<rect x="58" y="184" width="634" height="220" fill="{BROWN}" stroke="{INK}" stroke-width="1.6"/>', f'<rect x="686" y="182" width="24" height="224" rx="11" fill="#c9ac78" stroke="{INK}" stroke-width="1.6"/>']
u = 76
b += [f'<circle cx="{352+u*x:.1f}" cy="{298-u*y:.1f}" r="4.4" fill="{DOT}"/>' for x, y in MAP]
b += [pot(178, 178, 1.7), person('alice', 178, 138, .92, 1, 60), person('abel', 612, 178, 1.02, -1, None), person('oliver', 470, 178, 1.02, -1, 40)]
b += [f'<g transform="translate(446 128) rotate(-12)"><rect x="-13" y="-65" width="26" height="19" fill="#fffdf7" stroke="{INK}" stroke-width="1.4"/><path d="M0 -65 v19" stroke="{INK}"/></g>']
b += [f'<g transform="translate(352 440) rotate(-90)">{margaret(0, 0, 1.0, 1, None)}</g>', cat(96, 456, .9)]
save('1-paper.svg', 760, 470, b, 'The greenhouse floor with a sheet of brown paper. On the paper lie fifty dots close together on the left, then nothing, then a long swarm of dots on the right. Alice stands on a flower pot, Oliver holds the notebook, the professor stands behind, and Margaret lies on the floor with her nose at the empty place')

# ---- 2: one heap and two
b = [f'<rect width="760" height="430" fill="{PAPER}"/>']
P = lambda x, y: (66+168*(x-4.1), 392-150*(y-1.95))
b += [arrow(40, 392, 742, 392, INK, 2, 10), arrow(56, 408, 56, 14, INK, 2, 10)]
b += [line(P(x, 0)[0], 386, P(x, 0)[0], 398, INK, 1.6)+text(P(x, 0)[0]+(12 if x == 8 else 0), 420, str(x), 19) for x in (5, 6, 7, 8)]+[line(50, P(4, y)[1], 62, P(4, y)[1], INK, 1.6)+text(42, P(4, y)[1]+6, str(y), 19, INK, 'end') for y in (2, 3, 4)]
b += [f'<circle cx="{P(r[0], 0)[0]:.1f}" cy="{P(0, r[1])[1]:.1f}" r="5" fill="{YELLOW if i < 50 else "#8fb3c9"}" stroke="{INK}" stroke-width=".9" fill-opacity=".85"/>' for i, r in enumerate(IRIS)]
for rows, a, z, c, dash in ((IRIS, 4.2, 7.95, INK, 'stroke-dasharray="11 7"'), (IRIS[:50], 4.25, 5.85, '#8a5f00', ''), (IRIS[50:], 4.85, 7.95, '#1f4e6e', '')):
    m, s = S['mean'](rows), S['cov'](rows)
    f = lambda x, m=m, s=s: m[1]+s[0][1]/s[0][0]*(x-m[0])
    b.append(line(*P(a, f(a)), *P(z, f(z)), c, 4, dash))
    x, y = P(m[0], m[1])
    b.append(f'<rect x="{x-9:.1f}" y="{y-9:.1f}" width="18" height="18" fill="#fffdf7" stroke="{c}" stroke-width="2.4"/><path d="M{x-9:.1f} {y-9:.1f} l18 18 m0 -18 l-18 18" stroke="{c}" stroke-width="2"/>')
save('2-heaps.svg', 760, 430, b, 'A hundred and fifty dots, the length of the hanging leaf to the right and its width upwards. A dashed line through all of them falls a little. A line through the yellow island at the upper left rises, and so does a line through the blue mainland at the right. Each line goes through a small pump')

# ---- 3: the map after the straw
b = [f'<rect width="760" height="370" fill="{BROWN}"/>']
u = 98
Q = lambda x, y: (346+u*x, 190-u*y)
b += [line(Q(S['BORDER'], 0)[0], 16, Q(S['BORDER'], 0)[0], 354, INK, 2.6, 'stroke-dasharray="12 7"')]
b += [mark(i//50, *Q(x, y), 5.6) for i, (x, y) in enumerate(MAP)]
b += [f'<circle cx="{Q(*MAP[k-1])[0]:.1f}" cy="{Q(*MAP[k-1])[1]:.1f}" r="11" fill="none" stroke="{INK}" stroke-width="2.4"/>' for k in S['STRAY']]
x, y = [(p+q)/2 for p, q in zip(Q(*MAP[70]), Q(*MAP[138]), strict=True)]
b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="14" fill="none" stroke="#fffdf7" stroke-width="3.4"/>', arrow(x-5, 352, x-5, y+17, INK, 2.6, 11), text(x-14, 356, '71, 139', 20, INK, 'end')]
save('3-straw.svg', 760, 370, b, 'The same map in three colours: yellow dots on the island, blue squares and red triangles on the mainland. A dashed border stands between blue and red, and eight marks on the wrong side of it have rings. An arrow points at a blue square and a red triangle that lie side by side near the border')

# ---- 4: the second cup
b = ['<rect width="760" height="400" fill="#dfe9ee"/>', f'<rect x="0" y="120" width="760" height="150" fill="{BRICK}" stroke="{INK}" stroke-width="1.4"/>']
b += [line(0, y, 760, y, '#b47c5e', 1.2) for y in range(145, 270, 25)]+[line(x+(20 if k % 2 else 0), 120+25*k, x+(20 if k % 2 else 0), 145+25*k, '#b47c5e', 1.2) for k in range(6) for x in range(10, 760, 40)]
b += [f'<rect x="318" y="92" width="124" height="178" fill="#dfe9ee"/><rect x="318" y="168" width="124" height="70" fill="{WATER}"/><rect x="318" y="158" width="124" height="12" fill="#b8cc9c"/><rect x="318" y="238" width="124" height="32" fill="{LAWN}"/>', '<path d="M326 190 q12 -6 24 0 t24 0 t24 0 t24 0 M336 212 q12 -6 24 0 t24 0 t24 0" fill="none" stroke="#fff" stroke-width="2.2"/>']
b += [f'<path d="M352 158 l0 -13 l9 -8 l9 8 l0 13 Z" fill="#f4efe2" stroke="{INK}"/><path d="M349 146 l12 -11 l12 11" fill="none" stroke="{RED}" stroke-width="3.4"/><path d="M386 158 l0 -11 l9 -8 l9 8 l0 11 Z" fill="#f4efe2" stroke="{INK}"/><path d="M383 148 l12 -11 l12 11" fill="none" stroke="{RED}" stroke-width="3.4"/>']
b += [f'<rect x="304" y="84" width="14" height="186" fill="#a9755a" stroke="{INK}" stroke-width="1.4"/><rect x="442" y="84" width="14" height="186" fill="#a9755a" stroke="{INK}" stroke-width="1.4"/>']
b += [f'<path d="M442 96 L494 84 L494 300 L442 270 Z" fill="none" stroke="{INK}" stroke-width="4"/>']+[line(442+k*13, 96-3*k, 442+k*13, 270+7.5*k, INK, 2.6) for k in (1, 2, 3)]
b += [f'<rect y="270" width="760" height="130" fill="{LAWN}"/>', '<path d="M318 270 L442 270 L500 400 L250 400 Z" fill="#ecf1dc"/>']
b += [pot(x, 296, 1.15, 'leaf') for x in (28, 66, 104)]+[pot(x, 296, 1.15, 'leaf') for x in (646, 684, 722)]
b += [margaret(300, 372, 1.12, 1, 20), person(('nell', dict(coat='#8a4b63', hair='#8d8a86')), 470, 372, 1.12, -1, 22)]
b += [cup(410, 264, '#fff', BLUE, 1.0), pot(356, 277, .85, 'cake')]
b += [person('abel', 588, 376, 1.08, -1, 20), pot(533, 260, .85, 'cake'), person('alice', 146, 380, 1.08, 1, 24), person('oliver', 220, 382, 1.08, 1, 30), pot(190, 311, .85, 'cake'), pot(265, 294, .85, 'cake'), cat(684, 388, .95, INK, -1)]
save('4-cup.svg', 760, 400, b, 'The gate in the garden wall stands open, and behind it one sees the river and red roofs. Margaret and Eleanor stand before it. Eleanor holds a white cup with a blue rim. Margaret, the children and the professor have pieces of cake in flower pots, and the cat looks on')

# ---- 5: the way home
M, X, TOP, LOW = 2.5, 430, 74, 324
a = asin(1/2)
aim = X-100*M*sin(a)/cos(a)
b = [f'<rect width="760" height="400" fill="{LAWN}"/>', f'<rect y="{TOP}" width="760" height="{LOW-TOP}" fill="{WATER}"/>']
b += [f'<path d="M{x} {y} q10 -5 20 0 t20 0" fill="none" stroke="#fff" stroke-width="2"/>' for x, y in ((60, 116), (180, 182), (90, 270), (560, 142), (640, 262), (520, 296), (690, 196), (470, 110))]
b += [f'<rect x="0" y="{TOP-12}" width="{X-20}" height="12" fill="{BRICK}" stroke="{INK}" stroke-width="1.2"/><rect x="{X+20}" y="{TOP-12}" width="{740-X}" height="12" fill="{BRICK}" stroke="{INK}" stroke-width="1.2"/>']
b += [line(X-20, TOP-6, X-34, TOP-40, INK, 4), f'<circle cx="{X-9}" cy="{TOP-20}" r="9" fill="#e2c37a" stroke="{INK}" stroke-width="1.6"/><circle cx="{X+11}" cy="{TOP-20}" r="7.5" fill="#8d8a86" stroke="{INK}" stroke-width="1.6"/>']
b += [f'<path d="M{X+125+6*k} {TOP+2} q{3 if k % 2 else -3} 12 0 {18+4*(k % 3)}" fill="none" stroke="{GREEN}" stroke-width="3"/>' for k in range(-4, 5)]
b += [f'<circle cx="{X-125}" cy="{LOW+30}" r="25" fill="#8fb36c" stroke="{INK}" stroke-width="1.4"/><circle cx="{X-132}" cy="{LOW+25}" r="11" fill="#a6c585"/><circle cx="{X-116}" cy="{LOW+37}" r="9" fill="#a6c585"/>']
b += [f'<rect x="{X-26}" y="{LOW-10}" width="52" height="50" fill="#c9a26b" stroke="{INK}" stroke-width="1.5"/>']+[line(X-26, LOW+k, X+26, LOW+k, '#a07d4a', 1.4) for k in (0, 10, 20, 30)]
b += [f'<ellipse cx="{X+10}" cy="{LOW+27}" rx="7" ry="5" fill="#8f8b80" stroke="{INK}"/>', cat(X-8, LOW+35, .42)]
b += [line(X, TOP+4, X, LOW-14, INK, 2.6, 'stroke-dasharray="9 7"'), f'<circle cx="{aim:.1f}" cy="{LOW+4}" r="7" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>']
cy = 186
b += [arrow(X, cy, X-58*sin(a)*1.9, cy+58*cos(a)*1.9, RED, 4.4, 15), arrow(X-58*sin(a)*1.9, cy+58*cos(a)*1.9, X-2, cy+58*cos(a)*1.9, '#2d6f9a', 4.4, 15)]
b += [f'<g transform="translate({X} {cy}) rotate({degrees(a):.1f})"><path d="M-13 -30 L13 -30 C19 -8 15 20 0 38 C-15 20 -19 -8 -13 -30 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.8"/><path d="M-10 -25 L10 -25 C14 -6 11 14 0 28 C-11 14 -14 -6 -10 -25 Z" fill="#e6cfa4"/>'+line(-40, 6, -12, 0, INK, 3.4)+line(40, 6, 12, 0, INK, 3.4)+f'<circle cx="0" cy="-1" r="7.5" fill="#7a4a24" stroke="{INK}"/><circle cx="0" cy="-19" r="7" fill="#d9a441" stroke="{INK}"/><circle cx="0" cy="17" r="6" fill="#d8d4ca" stroke="{INK}"/></g>']
b += [arrow(40, 224, 126, 224, '#2d6f9a', 5, 16), line(728, TOP+4, 728, LOW-4, INK, 1.8), line(720, TOP+4, 736, TOP+4, INK, 1.8), line(720, LOW-4, 736, LOW-4, INK, 1.8), text(716, 206, '100 m', 22, INK, 'end')]
b += [line(aim, LOW+58, X, LOW+58, INK, 1.8), line(aim, LOW+50, aim, LOW+66, INK, 1.8), line(X, LOW+50, X, LOW+66, INK, 1.8), text((aim+X)/2+10, LOW+52, '58 m', 20)]
save('5-home.svg', 760, 400, b, 'The river from above, a hundred metres wide. At the top the open gate with two women, at the bottom the landing with the cat and a flat stone. The bow of the boat points at a red place on the bank 58 metres above the landing, a little above the willow. The river pushes to the right, and a dashed line shows the way straight across')

# ---- the play
b = [f'<rect width="460" height="270" fill="{BROWN}"/>']+[f'<circle cx="{212+60*x:.1f}" cy="{138-60*y:.1f}" r="4.4" fill="{DOT}"/>' for x, y in MAP]
b.append(line(212-60*1.55, 14, 212-60*1.55, 256, INK, 2.6, 'stroke-dasharray="10 6"'))
save('play-still.svg', 460, 270, b, 'A map of dots on brown paper. A dashed border stands in the empty place between the small group on the left and the long swarm on the right')
