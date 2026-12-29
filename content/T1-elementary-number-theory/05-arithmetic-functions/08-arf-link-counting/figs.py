"""The pictures of T1 5.8: the queue, the three circles, the box of signs, and the stamp."""
from math import cos, radians, sin

from kit import BLUE, GOLD, INK, PAPER, RED, SKIN, WOOD, cat, line, person, save, text

HILL, HILL2, WALL, STONE = '#7f9a76', '#8fa888', '#efe6d2', '#d9d2c3'


def folk(x, y, h, coat, hair, s=1.0, look=1, arm=-60, style='', legs='#3b3a36'):
    """A person of the office from the side of the reader; style: bun, bald, cap, plait, short; bust cuts the legs off."""
    a, sh = radians(arm), -h+36
    ax, ay, hy = 7+40*cos(a), sh+8-40*sin(a), -h+17
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})">'
    if 'bust' not in style: g += f'<path d="M-6 -24 V-3 H1 M7 -24 V-3 H14" fill="none" stroke="{legs}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    if 'skirt' in style: g += f'<path d="M-10 {sh+2} H10 L20 -12 H-19 Z" fill="{coat}" stroke="{coat}" stroke-width="5" stroke-linejoin="round"/>'
    else: g += f'<path d="M-11 {sh} H11 L15 -20 H-15 Z" fill="{coat}" stroke="{coat}" stroke-width="6" stroke-linejoin="round"/>'
    g += f'<path d="M-2 {sh-2} L4 {sh+12} L10 {sh-2} Z" fill="{PAPER}"/>'
    g += f'<line x1="7" y1="{sh+8}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{PAPER}" stroke-width="11" stroke-linecap="round"/><line x1="7" y1="{sh+8}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{coat}" stroke-width="8" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="4.6" fill="{SKIN}"/>'
    if 'bun' in style: g += f'<circle cx="-13" cy="{hy-13}" r="8" fill="{hair}"/>'
    if 'plait' in style: g += f'<path d="M-12 {hy} q-9 16 -5 32" fill="none" stroke="{hair}" stroke-width="7" stroke-linecap="round"/>'
    g += f'<circle cx="0" cy="{hy}" r="15.5" fill="{SKIN}"/>'
    if 'bald' in style: g += f'<path d="M-15.5 {hy+6} C-22 {hy} -20 {hy-10} -13 {hy-10} C-12 {hy-3} -11 {hy+2} -15.5 {hy+6} Z" fill="{hair}"/>'
    else: g += f'<path d="M-16 {hy+5} C-20 {hy-19} 12 {hy-25} 15.5 {hy-5} C6 {hy-6} -5 {hy-8} -16 {hy+5} Z" fill="{hair}"/>'
    if 'pencil' in style: g += f'<path d="M-14 {hy-9} L10 {hy-3}" stroke="{GOLD}" stroke-width="3.4" stroke-linecap="round"/><path d="M10 {hy-3} l4 1" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>'
    if 'beard' in style: g += f'<path d="M7 {hy+4} C2 {hy+3} -2 {hy+7} -4 {hy+12} C2 {hy+12} 6 {hy+9} 8 {hy+7} C11 {hy+9} 16 {hy+12} 19 {hy+11} C17 {hy+6} 13 {hy+3} 7 {hy+4} Z" fill="{hair}"/>'
    eye = f'<path d="M1 {hy-1} h5 M9 {hy-1} h5" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>' if 'sleep' in style else f'<circle cx="4" cy="{hy-1}" r="1.7" fill="{INK}"/><circle cx="11" cy="{hy-1}" r="1.7" fill="{INK}"/>'
    if 'glass' in style: eye += f'<g fill="none" stroke="{INK}" stroke-width="1.2"><circle cx="3.4" cy="{hy-1}" r="4"/><circle cx="11.6" cy="{hy-1}" r="4"/></g>'
    return g+eye+f'<path d="M4 {hy+7} q4 3 7 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/></g>'


def old360(x, y, s=1.0, look=1, arm=20):
    """The visitor 360: small and round, white whiskers, a red waistcoat with two rows of buttons."""
    g = folk(x, y, 118, '#6d5a43', '#efece4', s, look, arm, 'bald beard')
    b = f'<path d="M-9 -84 L10 -84 L16 -22 L-9 -22 Z" fill="#a33a35" stroke="{INK}" stroke-width="1.2"/>'
    b += ''.join(f'<circle cx="{x0+i*k:.1f}" cy="{-79+i*4.8:.1f}" r="1.9" fill="{GOLD}"/>' for x0, k in ((-3, -.1), (7, .4)) for i in range(12))
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})">{b}</g>'


def registrar(x, y, s=1.0, look=1, arm=-60):
    """The registrar: a grey dress, a grey bun, pencils behind the ears and slippers of felt."""
    return folk(x, y, 134, '#5d6b78', '#a9a39a', s, look, arm, 'skirt bun pencil', '#9a958a')


def tag(x, y, n, s=1.0, size=20):
    """A tin tag with a number and a hole."""
    n = str(n); w = (len(n)*11+18)*size/20
    g = f'<rect x="{x-w*s/2:.1f}" y="{y-15*s:.1f}" width="{w*s:.1f}" height="{30*s:.1f}" rx="{6*s:.1f}" fill="#e3e0d8" stroke="{INK}" stroke-width="{1.6*s:.1f}"/>'
    return g+text(x, y+size*.35*s, n, size*s, INK, 'middle', 'font-weight="700"')


def table(x, y, w, h=34):
    """A table from the side; (x, y) is the middle of its top."""
    return f'<path d="M{x-w/2+14} {y+6} V{y+h} M{x+w/2-14} {y+6} V{y+h}" stroke="#8a6a45" stroke-width="7"/><rect x="{x-w/2}" y="{y}" width="{w}" height="9" rx="2" fill="{WOOD}" stroke="{INK}" stroke-width="1.2"/>'


def book(x, y, w, h, c, s=''):
    """A closed book that stands, with a sign on its back."""
    return f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="2" fill="{c}" stroke="{INK}" stroke-width="1.3"/>'+line(x+3, y-h+8, x+w-3, y-h+8, GOLD, 2)+line(x+3, y-8, x+w-3, y-8, GOLD, 2)+(text(x+w/2, y-h/2+6, s, 17, PAPER, 'middle', 'font-weight="700"') if s else '')


def stamp(x, y, s=1.0):
    """The stamp of the office; (x, y) is the middle of its face."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-9 -34 C-9 -52 -20 -56 -20 -70 A20 20 0 0 1 20 -70 C20 -56 9 -52 9 -34 Z" fill="#8a5a2b" stroke="{INK}" stroke-width="2"/><rect x="-46" y="-36" width="92" height="24" rx="5" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><rect x="-42" y="-12" width="84" height="12" fill="#4a5a7a" stroke="{INK}" stroke-width="2"/></g>'


def card(x, y, n, s=1.0, c=PAPER):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-19" y="-14" width="38" height="28" rx="3" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'+text(0, 7, n, 20, INK, 'middle', 'font-weight="700"')+'</g>'


def coin(x, y, s, r=15):
    c = {'+': GOLD, '-': BLUE}[s]
    g = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="1.8"/>'+line(x-r*.5, y, x+r*.5, y, PAPER, 3.6)
    return g+(line(x, y-r*.5, x, y+r*.5, PAPER, 3.6) if s == '+' else '')


def lady(x, y, s=1.0, look=1, arm=-30):
    """The visitor 5040: tall, with a coat to the ground and two rows of thirty buttons."""
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-14 -138 H13 L27 -4 H-25 Z" fill="#6a4a6e" stroke="#6a4a6e" stroke-width="7" stroke-linejoin="round"/></g>'+folk(x, y, 176, '#6a4a6e', '#d8d3c8', s, look, arm, 'bust bun')
    b = ''.join(f'<circle cx="{x0+i*k:.1f}" cy="{-134+i*4.4:.1f}" r="1.7" fill="{GOLD}"/>' for x0, k in ((-3, -.1), (8, .3)) for i in range(30))
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})">{b}</g>'


def queue():
    b = [f'<rect width="760" height="420" fill="{WALL}"/><rect y="350" width="760" height="70" fill="{STONE}"/><rect y="0" width="760" height="24" fill="{WOOD}"/>']
    b.append('<path d="M470 116 V34 Q470 28 478 28 H716 Q724 28 724 36 V250" fill="none" stroke="#a8492e" stroke-width="3"/>'+stamp(470, 186, 1.05))
    b.append(f'<rect x="24" y="44" width="172" height="58" rx="6" fill="{PAPER}" stroke="{WOOD}" stroke-width="6"/>'+text(110, 84, 5040, 32, INK, 'middle', 'font-weight="700"'))
    b.append(registrar(646, 404, 1.36, 1, 6)+table(712, 292, 84, 116)+f'<path d="M682 290 l6 -34 h54 l-6 34 Z" fill="#fff6dd" stroke="{INK}" stroke-width="1.8"/>')
    b.append(f'<g>{folk(38, 398, 140, "#4d6b66", "#26211f", 1.1, 1, -50)}{tag(44, 330, 1260, .66)}</g>')
    b.append(lady(112, 402, 1.25, 1, -36)+tag(118, 322, 5040, .74))
    b.append(old360(204, 402, 1.22, -1, 60))
    b.append(folk(272, 400, 136, '#55753a', '#a8492e', 1.12, 1, -50, 'skirt bun')+tag(278, 334, 40, .72))
    b.append(folk(338, 400, 150, '#8f4331', '#3b2f28', 1.1, 1, -50)+tag(344, 326, 7, .72))
    b.append(folk(398, 402, 74, '#c8992b', '#d9b25a', 1.34, 1, -40, 'skirt plait')+tag(402, 366, 4, .66))
    b.append(folk(448, 402, 78, '#44678f', '#3b2f28', 1.34, 1, -30)+tag(452, 364, 2, .66))
    b.append(folk(544, 404, 78, '#5d8a8a', '#8a5a2b', 1.5, -1, 20, 'skirt plait')+tag(544, 372, 1, .7))
    b.append(f'<path d="M478 346 h44" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'+''.join(f'<path d="M{x} 332 h11 q0 11 -5.5 11 q-5.5 0 -5.5 -11 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.3"/>' for x in (481, 495, 509)))
    save('1-queue.svg', 760, 420, b, 'Under a board with 5040 visitors with tags stand in a queue. A tall lady wears a coat with sixty buttons. Above them a large stamp hangs from a cord, and the cord runs down to the book of the registrar.')


C3 = ((290, 156, BLUE), (470, 156, GOLD), (380, 296, RED))


def rings(b, r, cs=C3, op=.2):
    b.append(''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" fill-opacity="{op}" stroke="{c}" stroke-width="4"/>' for x, y, c in cs))


def circles():
    b = ['<rect width="760" height="430" fill="#ded6c2"/>'+''.join(line(i, 0, i, 430, '#cfc6b0', 2) for i in range(10, 760, 54))+''.join(line(0, i, 760, i, '#cfc6b0', 2) for i in range(26, 430, 54))]
    rings(b, 124)
    b.append(''.join(text(x, y, n, 34, c, 'middle', 'font-weight="700"') for x, y, n, c in ((150, 80, 2, BLUE), (610, 80, 3, '#8a6412'), (236, 396, 5, RED))))
    pts = [(222, 116, 2), (268, 78, 4), (210, 168, 8), (262, 146, 14), (538, 116, 3), (492, 78, 9), (550, 168, 21), (352, 370, 5), (410, 382, 25), (380, 338, 35)]
    pts += [(380, 86, 6), (380, 126, 12), (302, 226, 10), (331, 258, 20), (458, 226, 15), (429, 258, 45)]
    pts += [(76, 180, 1), (110, 280, 7), (60, 350, 11), (650, 220, 13), (690, 320, 17), (610, 372, 49)]
    b.append(''.join(card(x, y, n) for x, y, n in pts)+card(380, 196, 30, 1.3, '#ffd76a'))
    save('2-circles.svg', 760, 430, b, 'Three circles for 2, 3 and 5 on the tiles, with cards. 6 and 12 lie in two circles, 10 and 20 in two, 15 and 45 in two, and 30 in all three. The cards 1, 7, 11, 13, 17 and 49 lie outside.')


def box():
    at = {1: (380, 392), 2: (190, 286), 3: (380, 286), 5: (570, 286), 6: (190, 166), 10: (380, 166), 15: (570, 166), 30: (380, 58)}
    b = [f'<rect width="760" height="450" fill="{WALL}"/>']
    for d, (x, y) in at.items():
        for e, (u, v) in at.items():
            if e > d and e % d == 0 and e//d in (2, 3, 5): b.append(line(x, y, u, v, {2: BLUE, 3: GOLD, 5: RED}[e//d], 5))
    for d, (x, y) in at.items():
        s = '+' if d in (1, 6, 10, 15) else '-'
        b.append(f'<rect x="{x-80}" y="{y-25}" width="160" height="50" rx="8" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'+text(x-52, y+8, d, 24, INK, 'middle', 'font-weight="700"')+coin(x-8, y, s, 14)+text(x+68, y+8, 360//d, 24, {'+': '#8a6412', '-': '#44678f'}[s], 'end', 'font-weight="700"'))
    save('3-box.svg', 760, 450, b, 'The numbers 1, 2, 3, 5, 6, 10, 15 and 30 as the corners of a box. Beside each stands plus or minus and the number of cards: 360, 180, 120, 72, 60, 36, 24 and 12.')


def down():
    b = [f'<rect width="760" height="420" fill="{WALL}"/><rect y="350" width="760" height="70" fill="{STONE}"/><rect y="0" width="760" height="22" fill="{WOOD}"/>']
    b.append(f'<clipPath id="w"><rect x="40" y="52" width="250" height="196"/></clipPath><g clip-path="url(#w)"><rect x="40" y="52" width="250" height="196" fill="#fbe3b8"/><circle cx="92" cy="146" r="20" fill="#f6c667"/><path d="M20 248 Q90 150 190 166 T330 226 V260 H20 Z" fill="{HILL2}"/><path d="M20 260 Q110 206 200 226 T330 214 V260 Z" fill="{HILL}"/>')
    b.append(f'<path d="M186 172 V106 H232 V172 Z" fill="{STONE}" stroke="{INK}" stroke-width="2"/><path d="M178 106 L209 74 L240 106 Z" fill="#a8492e" stroke="{INK}" stroke-width="2"/><path d="M196 146 q3 -4 3 -14 q0 -12 10 -12 q10 0 10 12 q0 10 3 14 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.6" transform="rotate(14 209 122)"/><path d="M168 118 q-7 12 0 24 M157 112 q-11 18 0 36 M250 118 q7 12 0 24 M261 112 q11 18 0 36" fill="none" stroke="{RED}" stroke-width="2.6" stroke-linecap="round"/></g>')
    b.append(f'<rect x="40" y="52" width="250" height="196" fill="none" stroke="{WOOD}" stroke-width="9"/><rect x="32" y="248" width="266" height="11" fill="{WOOD}" stroke="{INK}" stroke-width="1"/>')
    for x in (8, 296): b.append(f'<rect x="{x}" y="48" width="26" height="204" fill="#55705f" stroke="{INK}" stroke-width="1.6"/>'+''.join(line(x+4, 60+i*13, x+22, 60+i*13, '#3f5548', 2.2) for i in range(14)))
    b.append(f'<path d="M298 266 q18 40 -6 84 h34 q14 -46 -4 -84 Z" fill="#a9a59b" stroke="{INK}" stroke-width="1.2"/>')
    b.append(person('alice', 372, 404, 1.36, -1, 30)+person('oliver', 706, 404, 1.38, -1, 30))
    b.append(table(552, 300, 220, 104)+f'<path d="M470 298 L488 246 H622 L638 298 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
    b.append('<path d="M506 288 L514 256 H556 L554 288 Z M566 288 L567 270 H588 L590 288 Z" fill="#9db9d9" stroke="#44678f" stroke-width="2.6"/>')
    b.append('<path d="M560 96 V22" stroke="#a8492e" stroke-width="3"/>'+stamp(560, 186, 1.1)+cat(440, 402, .9))
    b.append(f'<circle cx="672" cy="96" r="40" fill="{PAPER}" stroke="{WOOD}" stroke-width="6"/><path d="M672 96 V66 M672 96 V118" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
    save('4-stamp.svg', 760, 420, b, 'The clock shows six. A stamp on a cord hangs just above a paper, and on the paper are a large square and a small square. The window is open, and on the next hill a bell rings. Alice listens, and Oliver looks at the paper.')


def still():
    b = [f'<rect width="360" height="250" fill="{WALL}"/>']
    rings(b, 72, ((112, 88, BLUE), (208, 88, GOLD), (160, 168, RED)), .22)
    for x, y, t, c in ((84, 76, 0, INK), (236, 76, 0, INK), (160, 208, 0, INK), (160, 66, 1, RED), (108, 142, 1, RED), (212, 142, 1, RED), (160, 118, '?', RED), (30, 226, 1, INK)): b.append(text(x, y+9, t, 27, c, 'middle', 'font-weight="700"'))
    b.append('<path d="M310 74 V0" stroke="#a8492e" stroke-width="3"/>'+stamp(310, 150, .84)+f'<rect x="272" y="196" width="76" height="34" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>')
    save('play-still.svg', 360, 250, b, 'Three circles with small numbers in their parts and a question mark in the middle. Beside them a stamp hangs above a paper.')


queue()
circles()
box()
down()
still()
