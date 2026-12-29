"""The pictures of T1 1.8. The places of the coats and the tables of the clubs are computed as in sums.py."""
from math import cos, pi, sin

from kit import GOLD, INK, PAPER, RED, SKIN, SOFT, WOOD, arrow, cat, line, person, save, text

WALL, FLOOR, STONE, NIGHT = '#efe6d2', '#b9a88a', '#b9b2a4', '#3d4560'
KARR = ('boris', dict(coat='#6a5136', hair='#8a7a66'))
GRUN = ('clara', dict(coat='#3f6b6b', hair='#5a4030', h=136))
WOOL = ['#8b94a3', '#b08d57', '#7c9a86', '#a9736a', '#8f86ad', '#c0a24f', '#6f9bb0', '#b57f9a', '#94a05f', '#a5887a', '#7b88b8', '#c08c5a']
SHADE = {0: '#f7e3a8', 1: '#6fa3bf', 2: '#d98a6a', 3: '#8fb487'}


def belt(x, y, s=1.0):
    g = line(x-23*s, y-66*s, x+23*s, y-66*s, '#d9c08a', 5*s)
    return g+''.join(f'<circle cx="{x+(i-5)*4.3*s:.1f}" cy="{y-66*s:.1f}" r="{2.7*s:.1f}" fill="#f3e3b8" stroke="{INK}" stroke-width=".8"/>' for i in range(11))


def candle(x, y, s=1.0):
    return f'<circle cx="{x}" cy="{y-34*s}" r="{34*s}" fill="{GOLD}" opacity=".25"/><rect x="{x-4*s}" y="{y-24*s}" width="{8*s}" height="{24*s}" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/><path d="M{x} {y-42*s} c{7*s} {9*s} {4*s} {16*s} 0 {16*s} s{-7*s} {-7*s} 0 {-16*s} Z" fill="{GOLD}" stroke="{RED}" stroke-width="1.2"/>'


def man(x, y, h, k, hem, sleeve, w=17, hair='#5a4030', beard=False, toes=False):
    """A runner from the front in a coat of the wrong size. hem is the height of the hem over the floor, sleeve is the length of the sleeves (an arm has 46)."""
    sh, hy, c = y-h+40, y-h+18, WOOL[k]
    g = ''.join(f'<path d="M{x+d} {sh+30} L{x+d} {y-3}" stroke="#4a4a55" stroke-width="8" stroke-linecap="round"/>'+(line(x+d, y-3, x+d+(1 if d > 0 else -1)*7, y-3, '#4a4a55', 7) if not toes else '') for d in (-7, 7))
    for d in (-1, 1):
        ex, ey = x+d*(w+2+17), sh+6+42
        t = min(1, sleeve/46)
        g += line(x+d*(w-3), sh+7, ex, ey, SKIN, 7)+f'<circle cx="{ex}" cy="{ey}" r="5.4" fill="{SKIN}"/>'
        over = max(0, sleeve-46)
        g += line(x+d*(w-3), sh+7, round(x+d*(w-3)+t*d*22, 1), round(sh+7+t*41+over, 1), INK, 14.5)+line(x+d*(w-3), sh+7, round(x+d*(w-3)+t*d*22, 1), round(sh+7+t*41+over, 1), c, 12)
    g += f'<path d="M{x-w+3} {sh} Q{x} {sh-9} {x+w-3} {sh} L{x+w+7} {y-hem} H{x-w-7} Z" fill="{c}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/>'+line(x, sh+4, x, y-hem-3, INK, 1.2)
    g += ''.join(f'<circle cx="{x+5}" cy="{sh+16+i*17}" r="2.4" fill="{PAPER}" stroke="{INK}" stroke-width=".8"/>' for i in range(int((y-hem-sh-20)//17)+1))
    g += f'<circle cx="{x}" cy="{hy}" r="15" fill="{SKIN}"/><path d="M{x-16} {hy} C{x-18} {hy-23} {x+18} {hy-23} {x+16} {hy} C{x+8} {hy-9} {x-8} {hy-9} {x-16} {hy} Z" fill="{hair}"/>'
    if beard: g += f'<path d="M{x-13} {hy+5} C{x-10} {hy+30} {x+10} {hy+30} {x+13} {hy+5} C{x+6} {hy+10} {x-6} {hy+10} {x-13} {hy+5} Z" fill="{hair}"/>'
    return g+f'<circle cx="{x-5}" cy="{hy+1}" r="1.8" fill="{INK}"/><circle cx="{x+5}" cy="{hy+1}" r="1.8" fill="{INK}"/>'+line(x-4, hy+9, x+4, hy+9, INK, 1.5)


# ---- 1: the wrong coats
b = [f'<rect width="760" height="360" fill="{WALL}"/><rect y="306" width="760" height="54" fill="{FLOOR}"/>', line(0, 306, 760, 306, '#8a7656', 2)]
b += [f'<rect x="150" y="70" width="590" height="16" rx="4" fill="{WOOD}" stroke="{INK}"/>']
for h in range(12):
    x = 175+h*49
    b += [f'<path d="M{x} 78 v12 q0 7 -7 7" fill="none" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/>', text(x, 60, h, 17, '#6b675e')]
b += [f'<path d="M22 306 V96 a44 44 0 0 1 88 0 V306 Z" fill="#cfe0e6" stroke="{WOOD}" stroke-width="8"/>', '<path d="M26 250 Q62 214 106 246 V306 H26 Z" fill="#8fa888"/>']
b += [man(196, 334, 132, 10, 6, 60, hair='#a3632f'), man(290, 334, 172, 2, 84, 18, w=18, hair='#26211f'), man(392, 334, 146, 8, 34, 58, w=27, hair='#8a7a66', beard=True), man(492, 334, 168, 4, 66, 26, w=18, hair='#d9b25a')]
b += [person(KARR, 594, 338, 1.05, -1, -40), belt(594, 338, 1.05), person(GRUN, 694, 338, 1, -1, 14), cat(120, 340, .8)]
b += [f'<circle cx="640" cy="236" r="15" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>', line(640, 236, 640, 226, INK, 2), line(640, 236, 633, 240, INK, 2)]
save('1-wrong.svg', 760, 360, b, 'A passage with twelve hooks; one runner has a coat down to the floor with sleeves that hide the hands, the next one has a coat that ends at the hips with sleeves to the elbows; two more have coats that are too wide or too short; beside them stand Karrdom and Mistress Domgrun, who holds a clock')


# ---- 2: three nights
def coat(x, y, k, s=1.0):
    g = f'<path d="M{x-5*s:.1f} {y} L{x+5*s:.1f} {y} L{x+16*s:.1f} {y+8*s:.1f} L{x+18*s:.1f} {y+40*s:.1f} L{x+11*s:.1f} {y+40*s:.1f} L{x+12*s:.1f} {y+58*s:.1f} L{x-12*s:.1f} {y+58*s:.1f} L{x-11*s:.1f} {y+40*s:.1f} L{x-18*s:.1f} {y+40*s:.1f} L{x-16*s:.1f} {y+8*s:.1f} Z" fill="{WOOL[k]}" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/>'
    return g+text(x, y+33*s, k, 18*s, PAPER, 'middle', 'font-weight="700"')


b = [f'<rect width="740" height="392" fill="{WALL}"/>']
for r, (m, k) in enumerate(((5, 5), (7, 35), (11, 385))):
    y0 = 40+r*124
    b += [text(48, y0+44, f'× {m}', 25, RED, 'middle', 'font-weight="700"'), f'<rect x="92" y="{y0-9}" width="636" height="18" rx="4" fill="{WOOD}" stroke="{INK}"/>']
    if r: b.append(arrow(48, y0-60, 48, y0+8, SOFT, 3, 11))
    for h in range(12):
        x = 120+h*52.6
        c = next(c for c in range(12) if k*c % 12 == h)
        b += [f'<path d="M{x:.1f} {y0-3} v10 q0 6 -6 6" fill="none" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/>', text(round(x, 1), y0-14, h, 15, '#6b675e'), coat(round(x, 1), y0+11, c)]
save('2-nights.svg', 740, 392, b, 'Three rows of twelve hooks; in the first row, times 5, the coats are 0, 5, 10, 3, 8, 1, 6, 11, 4, 9, 2, 7; in the second row, times 7, they are 0, 11, 10 and so on down to 1; in the third row, times 11, each hook has the coat with its own number')

# ---- 3: the two clubs
b = []
for x0, n, U in ((70, 12, [1, 5, 7, 11]), (430, 10, [1, 3, 9, 7])):
    c = 62
    b += [text(x0-34, 46, '×', 26, '#6b675e', 'middle')]
    for i, a in enumerate(U):
        b += [text(x0+i*c+c/2, 46, a, 24, INK, 'middle', 'font-weight="700"'), text(x0-34, 64+i*c+c/2+8, a, 24, INK, 'middle', 'font-weight="700"')]
        for j, d in enumerate(U):
            v = a*d % n
            b += [f'<rect x="{x0+j*c+1.5}" y="{64+i*c+1.5}" width="{c-3}" height="{c-3}" rx="6" fill="{SHADE[U.index(v)]}" stroke="{INK}" stroke-width="1.4"/>', text(x0+j*c+c/2, 64+i*c+c/2+9, v, 25, INK, 'middle')]
save('3-clubs.svg', 710, 328, b, 'Two tables with four rows; left the numbers 1, 5, 7, 11 on twelve chairs, with 1 on the whole diagonal; right the numbers 1, 3, 9, 7 on ten chairs, where the four colours run in slanting stripes')

# ---- 4: the night
W, H = 760, 400
b = [f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>', '<circle cx="96" cy="70" r="26" fill="#f6e7a8"/>', *(f'<circle cx="{(i*137) % 760}" cy="{(i*71) % 190+10}" r="{1.3+i % 3*.5}" fill="#f6e7a8"/>' for i in range(34) if (i*137) % 760 > 150 or (i*71) % 190 > 100)]
b += ['<path d="M0 300 Q180 170 380 262 T760 232 V400 H0 Z" fill="#4d6156"/>', f'<rect y="318" width="{W}" height="82" fill="#46574a"/>']
x, y, s = 640, 318, 1.9
b += [f'<path d="M{x-24*s} {y} L{x-20*s} {y-104*s} H{x+20*s} L{x+24*s} {y} Z" fill="#8f897e" stroke="{INK}" stroke-width="2"/><path d="M{x-29*s} {y-102*s} L{x} {y-146*s} L{x+29*s} {y-102*s} Z" fill="#6d3a2f" stroke="{INK}" stroke-width="2"/>']
b += [f'<path d="M{x-11*s} {y-62*s} v{-16*s} a{11*s} {11*s} 0 0 1 {22*s} 0 v{16*s} Z" fill="#22252f"/><path d="M{x-8*s} {y-65*s} c{3*s} {-3*s} {1*s} {-15*s} {8*s} {-15*s} s{5*s} {12*s} {8*s} {15*s} Z" fill="{GOLD}" stroke="{INK}"/>']
b += [f'<path d="M{x-18*s} {y+6} v{-34*s} a{16*s} {16*s} 0 0 1 {32*s} 0 v{34*s} Z" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>', person(KARR, x-6, y+22, .72, -1, -10), belt(x-6, y+22, .72), f'<rect x="{x-46}" y="{y-38}" width="13" height="19" rx="3" fill="#f6e7a8" stroke="{INK}" stroke-width="1.6"/>']
b += [f'<path d="M190 330 H452 L440 386 H202 Z" fill="{STONE}" stroke="{INK}" stroke-width="2.4"/><ellipse cx="321" cy="330" rx="131" ry="21" fill="#5f7f94" stroke="{INK}" stroke-width="2.4"/>']
b += [f'<ellipse cx="321" cy="330" rx="{rx}" ry="{ry}" fill="none" stroke="#dfe9ee" stroke-width="{w}"/>' for rx, ry, w in ((18, 3.4, 2.6), (48, 8, 2.2), (80, 13, 1.8), (110, 17.5, 1.4))]
b += [person('abel', 150, 392, 1.05, 1, 8), line(196, 288, 322, 262, '#c9a66b', 3), line(322, 262, 321, 328, PAPER, 1.1), person('oliver', 482, 392, 1.02, -1, -30), person('alice', 542, 394, 1.02, -1, -8)]
b += [f'<g transform="rotate(-8 505 334)"><rect x="488" y="322" width="32" height="24" rx="2" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>'+text(504, 341, 1, 19, INK, 'middle', 'font-weight="700"')+'</g>']
b += [cat(60, 372, .95, c='#14151c')]
save('4-night.svg', W, H, b, 'Night at the stone trough; rings run over the water from the middle to the edge; the professor holds the fishing rod, Oliver looks at the water, Alice holds a notebook with the number 1; Karrdom stands with a lantern in the bright door of the tower, and the bell above him hangs still')

# ---- the still picture of the play
b = []
U, inn = [1, 5, 7, 11], [1, 5]
for i in range(12):
    x, y = 88+68*sin(2*pi*i/12), 92-68*cos(2*pi*i/12)
    b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="15" fill="{SHADE[0] if i == 1 else SHADE[1] if i == 5 else PAPER}" stroke="{INK if i in U else SOFT}" stroke-width="{2.4 if i in U else 1.2}"/>', text(round(x, 1), round(y+6, 1), i, 16, INK if i in U else '#a49c8a', 'middle', 'font-weight="700"')]
for r in range(2):
    for q in range(2):
        v = inn[r]*inn[q] % 12
        b += [f'<rect x="{208+q*62}" y="{32+r*62}" width="58" height="58" rx="6" fill="{SHADE[inn.index(v)]}" stroke="{INK}"/>', text(237+q*62, 70+r*62, v, 24)]
save('play-still.svg', 360, 184, b, 'A ring with the numbers 0 to 11, in which 1 and 5 are coloured; beside it a table with two rows: 1, 5 and 5, 1')
