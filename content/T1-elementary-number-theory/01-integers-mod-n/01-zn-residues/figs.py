"""The pictures of T1 1.1. The chairs, the corner of the rectangle and the holes are computed as in sums.py."""
from math import cos, pi, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

SKY, HILL, HILL2, FLOOR, WALL, CLOTH = '#dcebf1', '#a9c48a', '#c3d6a6', '#c9ae84', '#efe6d2', '#f7efe0'
KARR = ('boris', dict(coat='#6a5136', hair='#8a7a66'))
GRUN = ('clara', dict(coat='#3f6b6b', hair='#5a4030', h=136))
BELLS = (3, 4, 5, 7, 11, 13, 17, 19, 23, 29, 31)


def belt(x, y, s=1.0):
    """The belt of Karrdom with its eleven knots, over a person who stands at (x, y)."""
    g = line(x-23*s, y-66*s, x+23*s, y-66*s, '#d9c08a', 5*s)
    return g+''.join(f'<circle cx="{x+(i-5)*4.3*s:.1f}" cy="{y-66*s:.1f}" r="{2.7*s:.1f}" fill="#f3e3b8" stroke="{INK}" stroke-width=".8"/>' for i in range(11))


def bun(x, y, w, h, c=HILL):
    return f'<path d="M{x-w} {y} C{x-w*.8} {y-h*1.3} {x+w*.8} {y-h*1.3} {x+w} {y} Z" fill="{c}" stroke="#6f8f57" stroke-width="1.6"/>'


def carriage(x, y, w=196):
    g = f'<rect x="{x}" y="{y-96}" width="{w}" height="76" rx="8" fill="#8c3b2e" stroke="{INK}" stroke-width="2"/><rect x="{x-6}" y="{y-104}" width="{w+12}" height="12" rx="5" fill="#5b2a22"/>'
    g += ''.join(f'<rect x="{x+16+i*44}" y="{y-82}" width="30" height="28" rx="3" fill="#f5e6b8" stroke="{INK}" stroke-width="1.4"/>' for i in range(4))
    return g+''.join(f'<circle cx="{x+u}" cy="{y-14}" r="13" fill="#4a4a55" stroke="{INK}" stroke-width="2"/><circle cx="{x+u}" cy="{y-14}" r="4" fill="{SOFT}"/>' for u in (32, 68, w-68, w-32))


def tower(x, y, s=1.0):
    g = f'<path d="M{x-20*s} {y} L{x-17*s} {y-78*s} H{x+17*s} L{x+20*s} {y} Z" fill="#d8cfbd" stroke="{INK}" stroke-width="1.6"/><path d="M{x-25*s} {y-76*s} L{x} {y-112*s} L{x+25*s} {y-76*s} Z" fill="#a4472f" stroke="{INK}" stroke-width="1.6"/>'
    g += f'<path d="M{x-7*s} {y} v{-20*s} a{7*s} {7*s} 0 0 1 {14*s} 0 v{20*s} Z" fill="#6d4f30"/><path d="M{x-9*s} {y-50*s} v{-10*s} a{9*s} {9*s} 0 0 1 {18*s} 0 v{10*s} Z" fill="#4a4a55"/>'
    return g+f'<path d="M{x-7*s} {y-50*s} c{2*s} {-3*s} {1*s} {-12*s} {7*s} {-12*s} s{5*s} {9*s} {7*s} {12*s} Z" fill="{GOLD}" stroke="{INK}"/>'


# ---- 1: the arrival, and the map
b = [f'<rect width="760" height="410" fill="{SKY}"/>', '<circle cx="640" cy="52" r="22" fill="#f6d97a"/>']
b += [bun(120, 300, 210, 130, HILL2), bun(640, 300, 230, 150, HILL2), bun(400, 306, 260, 196)]
b += [tower(400, 116, .82), '<path d="M322 322 C300 280 372 236 350 190 C338 160 384 140 399 118" fill="none" stroke="#7a5a3a" stroke-width="3.4"/>', line(322, 322, 327, 300, RED, 6)]
b += ['<rect y="298" width="760" height="112" fill="#b9cf98"/>', line(0, 318, 250, 318, '#6d6a62', 4), *(line(x, 324, x+14, 324, '#7a5a3a', 5) for x in range(4, 246, 28)), carriage(18, 326, 200)]
b += [f'<rect x="224" y="326" width="70" height="12" fill="{WOOD}" stroke="{INK}"/><rect x="236" y="338" width="70" height="12" fill="{WOOD}" stroke="{INK}"/>']
b += ['<path d="M322 322 C326 332 318 342 330 352" fill="none" stroke="#7a5a3a" stroke-width="3.4"/>', line(322, 318, 323, 330, RED, 7)]
b += [person(KARR, 404, 396, 1.02, -1, 24), belt(404, 396, 1.02), person('abel', 152, 398, .98, 1, -50), cat(104, 398, .8), person('oliver', 236, 400, 1.02, 1, 30), person('alice', 306, 402, 1.02, 1, -30)]
MX, MY = 440, 166
b += [f'<g transform="rotate(2 {MX+150} {MY+110})"><rect x="{MX}" y="{MY}" width="302" height="232" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>', *(line(MX+302*t, MY+4, MX+302*t, MY+228, SOFT, 1) for t in (1/3, 2/3)), line(MX+4, MY+116, MX+298, MY+116, SOFT, 1)]
for i in range(12):
    x, y = MX+42+(i % 4)*73, MY+66+(i//4)*70
    b.append(bun(x, y, 32, 32, '#dbe7c6' if i < 11 else '#c9c5ba'))
    b.append(text(x, y-6, BELLS[i], 20, INK) if i < 11 else text(x, y+15, 2021027, 14, RED))
b.append('</g>')
save('1-arrival.svg', 760, 410, b, 'A train at a wooden step between green hills; a broad man with a belt of eleven knots meets Oliver, Alice, the professor and the cat; on a hill stands a bell tower; a map shows twelve hills, eleven with the numbers 3 to 31 and one with 2021027')


# ---- 2: the table from above
def chairs(cx, cy, r, n, w=46, fills=None):
    out = []
    for i in range(n):
        a = -pi/2+2*pi*i/n
        x, y = cx+r*cos(a), cy+r*sin(a)
        out.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({a*180/pi+90:.1f})"><rect x="{-w/2}" y="{-w*.44}" width="{w}" height="{w*.8}" rx="7" fill="{(fills or {}).get(i, "#d9b98a")}" stroke="{INK}" stroke-width="1.6"/><rect x="{-w/2}" y="{-w*.6}" width="{w}" height="{w*.2}" rx="4" fill="#8a6440" stroke="{INK}" stroke-width="1.2"/></g>')
        out.append(text(x, y+w*.17, i, w*.5, INK, 'middle', 'font-weight="700"'))
    return ''.join(out)


CX, CY = 310, 236
b = [f'<rect width="620" height="462" fill="{WALL}"/>', f'<circle cx="{CX}" cy="{CY}" r="84" fill="{CLOTH}" stroke="{WOOD}" stroke-width="7"/>', chairs(CX, CY, 122, 7, 48, {6: '#f2c94c'})]
b += [f'<circle cx="{CX+dx}" cy="{CY+dy}" r="13" fill="#fff" stroke="#9aa7b0" stroke-width="2"/>' for dx, dy in ((0, -52), (48, 22), (-48, 22))]
b += [f'<ellipse cx="{CX}" cy="{CY+4}" rx="22" ry="15" fill="{WOOD}" stroke="{INK}"/>']
for i in range(7):
    a = -pi/2+2*pi*i/7
    for k in range(3):
        d = i+7*k if i else 7*(k+1)
        b.append(text(CX+(172+31*k)*cos(a)*1.12, CY+(168+21*k)*sin(a)+6, d, 17, '#6b675e'))
a = -pi/2+2*pi*6/7
b.append(text(CX+(172+31*3+30)*cos(a)*1.12, CY+(168+21*3-60)*sin(a)+6, '83', 26, RED, 'middle', 'font-weight="700"'))
b.append(text(CX+(172+31*3-4)*cos(a)*1.12, CY+(168+21*3-52)*sin(a)+4, '...', 20, '#6b675e'))
save('2-table.svg', 620, 462, b, 'A round table from above with seven chairs, 0 to 6; beside each chair stand the days that sit on it; the chair 6 is yellow and has the days 6, 13, 20 and at last 83')

# ---- 3: the rectangle 83 times 26 and its corner
k, x0, y0 = 7.4, 34, 34
b = []
for j in range(11):
    b.append(f'<rect x="{x0+7*k*j:.1f}" y="{y0}" width="{7*k:.1f}" height="{26*k:.1f}" fill="{"#e3ecf3" if j % 2 else "#d3e1ec"}" stroke="#9db3c6"/>')
for j in range(3):
    b.append(f'<rect x="{x0+77*k:.1f}" y="{y0+7*k*j:.1f}" width="{6*k:.1f}" height="{7*k:.1f}" fill="{"#e6eed8" if j % 2 else "#d5e3c0"}" stroke="#9fb585"/>')
b.append(f'<rect x="{x0+77*k:.1f}" y="{y0+21*k:.1f}" width="{6*k:.1f}" height="{5*k:.1f}" fill="#f2b8a0" stroke="{RED}" stroke-width="2.5"/>')
b += [line(x0+77*k+i*k, y0+21*k, x0+77*k+i*k, y0+26*k, RED, .7) for i in range(1, 6)]+[line(x0+77*k, y0+21*k+i*k, x0+83*k, y0+21*k+i*k, RED, .7) for i in range(1, 5)]
b += [text(x0+7*k*(j+.5), y0+13*k+6, 7, 19, '#5a7186') for j in range(11)]+[text(x0+80*k, y0+7*k*(j+.5)+6, 7, 19, '#617a45') for j in range(3)]
b += [f'<rect x="{x0}" y="{y0}" width="{83*k:.1f}" height="{26*k:.1f}" fill="none" stroke="{INK}" stroke-width="2.5"/>', text(x0+41.5*k, y0-10, 83, 22), text(x0-16, y0+13*k+6, 26, 22)]
b += [text(x0+80*k, y0+26*k+26, 6, 22, RED, 'middle', 'font-weight="700"'), text(x0+83*k+16, y0+23.5*k+7, 5, 22, RED, 'middle', 'font-weight="700"')]
save('3-corner.svg', 690, 270, b, 'A rectangle 83 wide and 26 high, cut into eleven strips that are 7 wide and three pieces that are 7 high; a red corner of 6 times 5 is left')

# ---- 4: products on 7 chairs and on 12
b = []
for n, x0, cell in ((7, 48, 33), (12, 356, 24)):
    y0 = 52
    for i in range(n):
        b += [text(x0+cell*(i+.5), y0-9, i, 15, '#6b675e'), text(x0-13, y0+cell*(i+.5)+5, i, 15, '#6b675e')]
        for j in range(n):
            p, hole = i*j % n, i and j and i*j % n == 0
            cx, cy = x0+cell*(i+.5), y0+cell*(j+.5)
            b.append(f'<rect x="{x0+cell*i}" y="{y0+cell*j}" width="{cell}" height="{cell}" fill="{"#e4dfd1" if not i*j else PAPER}" stroke="{SOFT}"/>')
            if hole: b.append(f'<circle cx="{cx}" cy="{cy}" r="{cell*.42}" fill="{RED}"/>')
            b.append(text(cx, cy+cell*.2, p, cell*.52, PAPER if hole else INK, 'middle', 'font-weight="700"' if hole else ''))
    b.append(f'<rect x="{x0}" y="{y0}" width="{cell*n}" height="{cell*n}" fill="none" stroke="{INK}" stroke-width="2"/>')
save('4-holes.svg', 670, 356, b, 'Two tables of products; on 7 chairs a 0 stands only in the first row and column; on 12 chairs there are red dots with 0 in the middle of the table')

# ---- the still picture of the play
b = [f'<circle cx="180" cy="126" r="58" fill="{CLOTH}" stroke="{WOOD}" stroke-width="6"/>', chairs(180, 126, 92, 7, 36, {2: '#e9a58c', 6: '#a9c1ee', 5: '#b5d1b0'})]
b += [text(180, 134, '?', 34, RED, 'middle', 'font-weight="700"'), text(110, 268, 83, 28, BLUE), text(180, 268, '×', 26), text(250, 268, 26, 28, GREEN), arrow(82, 259, 40, 259, BLUE, 3, 10), arrow(278, 259, 320, 259, GREEN, 3, 10), text(56, 250, '−7', 14, BLUE), text(304, 250, '+7', 14, GREEN)]
save('play-still.svg', 360, 288, b, 'A round table with seven chairs; the chairs 6, 5 and 2 are coloured; below stand the numbers 83 and 26 with arrows for 7 less and 7 more')
