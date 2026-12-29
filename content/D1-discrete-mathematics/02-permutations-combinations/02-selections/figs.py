"""The pictures of D1 2.2. The 24 seatings of one crew and the crews of the small case are computed."""
from itertools import combinations, permutations

from kit import GOLD, INK, PAPER, RED, SKIN, SOFT, line, person, save, text

NAVY, BLUE = '#26365e', '#1d4ed8'
SEA, SKY = '#a9cfdd', '#e6f1f5'
OIL, HEMP = '#8f9a3c', '#c9a66b'
COAT = dict(B=OIL, D='#4a6a8a', Y='#f3ecd9', W='#b8372e', R='#6b5b4a', C='#4a6a78', P='#1f7a70', K='#2b2a2e', E='#4a5560', O='#2f6f8f')


def fendrisk(x, y, s=1.0, look=1, arm=-50):
    """The officer of the flags: a thin man in a long blue coat with a flat cap."""
    return person(('officer', dict(h=146, coat=NAVY, hair='#d9d4c8', legs='#3b3a36')), x, y, s, look, arm)


def waves(spots):
    return [f'<path d="M{x} {y} q7 -6 14 0 t14 0" fill="none" stroke="#fff" stroke-width="2"/>' for x, y in spots]


def brennisk(x, y, s=1.0, look=1, arm=None):
    """The bridge master in oilskins, with a rope as a belt, the hammer in it and the seal of the ropemaker at the end."""
    g = person(('clara', dict(h=112, coat=OIL, hair='#7b4b2a')), x, y, s, look, arm)
    hat = f'<path d="M-19 -100 C-22 -132 15 -130 16 -101 L25 -96 C10 -99 -14 -98 -27 -91 Z" fill="{OIL}" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/>'
    coat = f'<path d="M-2 -62 L13 -62 L16 -16 L-7 -16 Z" fill="{OIL}"/><path d="M3 -74 L4 -17" stroke="{INK}" stroke-width="1.1"/>'
    hammer = '<path d="M-10 -52 L-14 -24" stroke="#8a6a48" stroke-width="4" stroke-linecap="round"/><rect x="-18" y="-58" width="17" height="8" rx="2" fill="#6b7280"/>'
    belt = f'<path d="M-14 -44 H15 M9 -44 C12 -36 9 -32 12 -26" stroke="{HEMP}" stroke-width="5" fill="none"/><path d="M-14 -44 H15" stroke="#8a6a3c" stroke-width="5" stroke-dasharray="1.5 4"/><circle cx="12" cy="-22" r="6" fill="{RED}" stroke="{INK}"/>'
    front = person(('clara', dict(h=112, coat=OIL, hair='#7b4b2a')), 0, 0, 1, 1, arm)
    a = front[front.index('<line x1="7" y1="-70.0"'):front.index('<circle cx="0"')]
    return g + f'<g transform="translate({x} {y}) scale({s*look} {s})">{coat}{hammer}{belt}{a}{hat}</g>'


def dallisk(x, y, s=1.0, look=1):
    """The ropemaker, standing, with a roll of ropes under her arm."""
    g = person(('clara', dict(h=134, coat='#4a6a8a', hair='#8d5a35')), 0, 0, 1.08, 1, -52)
    bulk = '<path d="M-19 -102 C-42 -86 -42 -44 -34 -16 H36 C42 -48 38 -86 19 -102 Z" fill="#4a6a8a"/>'
    roll = ''.join(f'<ellipse cx="{24+3*i}" cy="{-62+3*i}" rx="17" ry="11" fill="{HEMP}" stroke="#6d4f30" stroke-width="1.3"/>' for i in range(3)) + '<ellipse cx="30" cy="-56" rx="7" ry="4" fill="#5a4632"/>'
    front = g[g.index('<line x1="7"'):]
    front = front[:front.index('<circle cx="0"')]
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}{bulk}{roll}<g transform="scale(1.08)">{front}</g></g>'


TALL = f'<g transform="translate(0 -119)"><path d="M-13 -8 L-15 -46 H15 L13 -8 Z" fill="#2b2a2e" stroke="{INK}"/><path d="M-13 -13 H13" stroke="#8c8794" stroke-width="4"/><path d="M-23 -7 H23" stroke="#2b2a2e" stroke-width="5" stroke-linecap="round"/></g>'


def watch(x, y, s=1.0, look=1, arm=(24, -62)):
    """The night watch in the red coat and the tall hat."""
    c, (ax, ay) = COAT['W'], arm
    g = '<path d="M-7 -26 V-3 H0 M7 -26 V-3 H14" fill="none" stroke="#3b3a36" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M-10 -100 H10 L19 -22 H-19 Z" fill="{c}" stroke="{c}" stroke-width="6" stroke-linejoin="round"/><path d="M4 -98 L6 -24" stroke="#fff" stroke-width="1.4" opacity=".7"/>'
    g += ''.join(f'<circle cx="{9+d/40}" cy="{-90+d}" r="1.8" fill="{PAPER}"/>' for d in (0, 16, 32))
    g += f'<path d="M8 -92 L{ax} {ay}" stroke="{PAPER}" stroke-width="11" stroke-linecap="round"/><path d="M8 -92 L{ax} {ay}" stroke="{c}" stroke-width="8" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="4.5" fill="{SKIN}"/>'
    g += f'<circle cx="0" cy="-119" r="14" fill="{SKIN}"/><path d="M13 -121 l6 5 l-6 2 Z" fill="{SKIN}"/><path d="M-14 -120 C-14 -108 -10 -106 -7 -106 L-9 -122 Z" fill="#6f6a63"/>'
    g += f'<circle cx="4" cy="-120" r="1.7" fill="{INK}"/><circle cx="10" cy="-120" r="1.7" fill="{INK}"/><path d="M3 -111 q4 3 8 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}{TALL}</g>'


def clerk(kind, x, y, s=1.0, look=1, arm=(32, -66)):
    """A clerk of the town hall, standing: 'R' is broad, 'C' is tall, and 'K' signs for the mayor."""
    h, w = dict(R=(120, 21), C=(144, 12), K=(128, 13))[kind]
    c, top, (ax, ay) = COAT[kind], -h+17, arm
    g = f'<path d="M-7 -20 V-3 H0 M7 -20 V-3 H14" fill="none" stroke="#3b3a36" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M-{w*.75:.0f} {top+22} H{w*.75:.0f} L{w} -18 H-{w} Z" fill="{c}" stroke="{c}" stroke-width="8" stroke-linejoin="round"/>'
    if kind == 'K': g += f'<path d="M2 {top+17} L10 {top+17} L6 {top+34} Z" fill="#fff"/><path d="M-13 {top+26} L12 -34" stroke="{GOLD}" stroke-width="4"/>'
    g += f'<path d="M6 {top+27} L{ax} {ay}" stroke="{PAPER}" stroke-width="12" stroke-linecap="round"/><path d="M6 {top+27} L{ax} {ay}" stroke="{c}" stroke-width="9" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="5" fill="{SKIN}"/><circle cx="0" cy="{top}" r="15" fill="{SKIN}"/>'
    g += {'R': f'<path d="M-15 {top+4} C-20 {top-14} -8 {top-18} -3 {top-16} C-8 {top-6} -8 {top} -15 {top+4} Z" fill="#8d8a86"/><path d="M6 {top+7} q8 -4 14 2 q-8 3 -14 -2" fill="#8d8a86"/>',
          'C': f'<path d="M-15 {top+5} C-20 {top-18} 10 {top-24} 15 {top-5} C4 {top-8} -6 {top-8} -15 {top+5} Z" fill="#8d4a2a"/><circle cx="-11" cy="{top-13}" r="8" fill="#8d4a2a"/>',
          'K': f'<path d="M-15 {top+5} C-19 {top-4} -16 {top-10} -9 {top-10} C-8 {top-4} -9 {top+2} -15 {top+5} Z" fill="#b9a27a"/><path d="M-9 {top-12} q8 -5 16 -1" fill="none" stroke="#b9a27a" stroke-width="2"/>'}[kind]
    g += f'<circle cx="5" cy="{top-1}" r="1.7" fill="{INK}"/><circle cx="11" cy="{top-1}" r="1.7" fill="{INK}"/>'
    if kind != 'R': g += f'<path d="M4 {top+6} q4 {3 if kind == "C" else 1} 7 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def baker(x, y, s=1.0, look=1, arm=None):
    """The baker: a white coat and a soft white hat."""
    hat = f'<path d="M-15 -120 C-30 -128 -22 -146 -8 -142 C-2 -154 14 -150 14 -140 C26 -140 26 -124 14 -120 Z" fill="#fff" stroke="{INK}" stroke-width="1.4"/><path d="M-15 -120 H14" stroke="{INK}" stroke-width="3"/>'
    return person(('edmund', dict(h=130, coat=COAT['Y'], hair='#5a4632')), x, y, s, look, arm) + f'<g transform="translate({x} {y}) scale({s*look} {s})">{hat}</g>'


def pilot(x, y, s=1.0, look=1, arm=None):
    """The pilot of the harbour: a green coat, a white cap and a telescope under her arm."""
    cap = f'<path d="M-17 -115 C-20 -132 14 -134 15 -116 Z" fill="#fff" stroke="{INK}" stroke-width="1.3"/><path d="M-17 -115 L21 -113" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    g = person(('clara', dict(h=126, coat=COAT['P'], hair='#5a4632')), x, y, s, look, arm)
    return g + f'<g transform="translate({x} {y}) scale({s*look} {s})">{cap}</g>'


def sort(k, x, y, s=1.0, look=1):
    """One of the ten people of the notice."""
    if k == 'B': return brennisk(x, y, s, look)
    if k == 'D': return dallisk(x, y, s, look)
    if k == 'Y': return baker(x, y, s, look)
    if k == 'P': return pilot(x, y, s, look)
    if k == 'W': return watch(x, y, s*.95, look, (22, -52))
    if k in 'RCK': return clerk(k, x, y, s*.96, look, (22, -48))
    return person(dict(E='edmund', O='oliver')[k], x, y, s, look)


def shell(x, y, ks, s=1.0, n=4, w=150, gap=30):
    """A rowing boat from above, bow to the right; ks are the coats of the people, and None is a free seat."""
    h = 21
    g = ''.join(line(-w/2+34+gap*i, -44, -w/2+34+gap*i, 44, '#8a6a48', 3.4) for i in range(n))
    g += f'<path d="M{-w/2} {-h+4} C{-w/4} {-h-4} {w/4} {-h-4} {w/2+12} 0 C{w/4} {h+4} {-w/4} {h+4} {-w/2} {h-4} Z" fill="{GOLD}" stroke="{INK}" stroke-width="2.4"/>'
    for i, k in enumerate(ks):
        u = -w/2+34+gap*i
        g += f'<circle cx="{u}" cy="0" r="12" fill="{COAT.get(k, k)}" stroke="{INK}" stroke-width="2"/>' if k else f'<circle cx="{u}" cy="0" r="11" fill="{PAPER}" stroke="{SOFT}" stroke-width="2" stroke-dasharray="4 4"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def side(x, y, w=300):
    """The hull of the golden boat from the side; it hides the legs of the crew."""
    g = f'<path d="M{x-w/2} {y} C{x-w/2+6} {y+44} {x-w/2+34} {y+56} {x-w/2+60} {y+56} H{x+w/2-70} C{x+w/2-30} {y+56} {x+w/2} {y+30} {x+w/2+16} {y-14} C{x+w/2-20} {y+2} {x+w/2-60} {y+4} {x+w/2-90} {y+4} H{x-w/2+30} Z" fill="{GOLD}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
    return g + f'<path d="M{x-w/2+6} {y+16} C{x} {y+30} {x+w/4} {y+24} {x+w/2-6} {y+8}" fill="none" stroke="#fff" stroke-width="3" opacity=".7"/>'


FIVE = [OIL, '#b8372e', '#1f7a70', '#2f6f8f', '#6b5b8c']


if __name__ == '__main__':
    # ---- 1: the landing on Tuesday
    b = [f'<rect width="800" height="470" fill="{SKY}"/><rect y="150" width="800" height="320" fill="{SEA}"/>', '<path d="M0 150 C80 118 170 124 240 150 Z" fill="#bcd0a4"/>']
    b += [f'<path d="M92 132 L98 52 H126 L132 132 Z" fill="#d8ccb4" stroke="{INK}" stroke-width="1.8"/><path d="M90 52 H134 V42 H90 Z" fill="#b9a98a" stroke="{INK}" stroke-width="1.8"/><path d="M112 42 V6" stroke="#7a5a3a" stroke-width="4"/><path d="M108 132 V114 q5 -8 10 0 V132 Z" fill="#6d4f30"/><rect x="108" y="72" width="8" height="13" fill="#6d4f30"/>']
    b += ['<path d="M420 58 q6 -22 28 -16 q14 -20 34 -4 q24 -4 24 20 Z" fill="#fff"/><path d="M640 92 q5 -16 21 -12 q11 -15 26 -3 q18 -3 18 15 Z" fill="#fff"/><path d="M300 92 q8 -8 14 0 q6 -8 14 0 M560 40 q8 -8 14 0 q6 -8 14 0" fill="none" stroke="#6b7280" stroke-width="2.4"/>']
    b += waves(((330, 186), (610, 176), (460, 206), (40, 190), (180, 200), (700, 212)))
    b += [f'<g transform="translate(560 172)"><path d="M-15 -26 H15 L17 6 H-17 Z" fill="{RED}" stroke="{INK}" stroke-width="2"/><path d="M-16 -10 H16" stroke="#fff" stroke-width="5"/><path d="M-26 8 q8 -6 16 0 t16 0 t16 0" fill="none" stroke="#fff" stroke-width="2.4"/></g>']
    b += ['<path d="M0 322 H800 V352 H0 Z" fill="#c79a63" stroke="#6d4f30" stroke-width="2.5"/>', *(line(x, 322, x, 352, '#8a6a48', 1.6) for x in range(40, 800, 48)), *(f'<rect x="{x}" y="352" width="16" height="118" fill="#8a6a48" stroke="#6d4f30"/>' for x in (24, 760))]
    b += ['<rect x="664" y="176" width="15" height="148" fill="#8a6a48" stroke="#6d4f30" stroke-width="2"/>', f'<rect x="646" y="184" width="50" height="60" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>', *(line(653, 195+10*i, 689-6*(i % 2), 195+10*i, SOFT, 2) for i in range(5))]
    for i, k in enumerate('BDYWRCPKEO'): b += [sort(k, 40+60*i, 330, .98, 1)]
    b += [fendrisk(742, 330, 1.04, -1, 52), f'<path d="M672 286 C700 304 716 292 730 284 M672 280 C700 298 716 286 730 278" fill="none" stroke="{HEMP}" stroke-width="4.5"/><path d="M727 281 H757" stroke="{HEMP}" stroke-width="7"/>']
    b += [side(400, 392, 420)]
    b += [f'<g transform="translate({250+84*i} 386)"><path d="M0 0 L74 -22" stroke="{PAPER}" stroke-width="9" stroke-linecap="round"/><path d="M10 -8 l5 9 M28 -13 l5 9 M46 -18 l5 9" stroke="{SOFT}" stroke-width="1.8"/></g>' for i in range(4)]
    b += waves(((60, 430), (640, 420), (700, 446), (150, 452), (420, 462)))
    save('2-landing.svg', 800, 470, b, 'Ten people stand in a row on a landing. In front of them lies a golden boat with four oars in paper. A thin man in a blue coat is tied to a post with a rope, and far out in the water floats a red barrel')

    # ---- 2: one crew, 24 times
    b = []
    for i, ks in enumerate(permutations('BDYO')):
        b += [shell(86+126*(i % 6), 46+84*(i//6), [NAVY if k == 'D' else k for k in ks], .72)]
    save('2-same.svg', 800, 344, b, 'Twenty-four golden boats from above, in four rows of six. In each one sit the same four people, a green, a dark blue, a white and a lighter blue one, and the order is different each time')

    # ---- 3: four go and six stay
    b = [f'<rect width="800" height="330" fill="{SKY}"/><rect y="170" width="800" height="160" fill="{SEA}"/>']
    b += [sort(k, 520+66*i, 262, .9, 1) for i, k in enumerate('RCPE')]
    b += [f'<path d="M{505+66*i} 236 L{464+66*i} 304" stroke="#8a6a48" stroke-width="5" stroke-linecap="round"/><ellipse cx="{461+66*i}" cy="309" rx="6" ry="12" fill="#8a6a48" transform="rotate(30 {461+66*i} 309)"/>' for i in range(4)]
    b += [side(616, 236, 326)]
    b += ['<path d="M0 262 H424 V290 H0 Z" fill="#c79a63" stroke="#6d4f30" stroke-width="2.5"/>', *(line(x, 262, x, 290, '#8a6a48', 1.6) for x in range(30, 420, 44)), *(f'<rect x="{x}" y="290" width="14" height="40" fill="#8a6a48"/>' for x in (30, 380))]
    b += [sort(k, 36+68*i, 268, .92, 1) for i, k in enumerate('BDYWKO')]
    b += waves(((440, 200), (760, 196), (446, 322), (740, 318)))
    b += [text(206, 40, 6, 44), text(616, 40, 4, 44)]
    save('2-stay.svg', 800, 330, b, 'Four people have pushed off in the golden boat, and six people stand on the landing')

    # ---- 4: five people, two seats
    b = []
    for i, two in enumerate(combinations(range(5), 2)):
        x, y = 80+160*(i % 5), 20+190*(i//5)
        b += [f'<rect x="{x-70}" y="{y-10}" width="140" height="172" rx="10" fill="{PAPER}" stroke="{SOFT}" stroke-width="2"/>']
        b += [shell(x-4, y+32, [FIVE[j] for j in two], .8, 2, 100, 32), shell(x-4, y+108, [FIVE[j] for j in two[::-1]], .8, 2, 100, 32)]
    save('2-small.svg', 800, 392, b, 'Ten cards with two small boats each. On each card the two boats have the same two people, and only the seats are changed')

    # ---- the play, before it starts
    b = [f'<rect width="418" height="250" fill="{SEA}"/><path d="M0 0 H418 V92 H0 Z" fill="#c79a63"/>', *(line(x, 0, x, 92, '#a5774a', 1.6) for x in range(20, 418, 42)), line(0, 92, 418, 92, '#6d4f30', 4)]
    b += [f'<circle cx="{49+80*i}" cy="46" r="27" fill="{FIVE[i]}" stroke="{INK}" stroke-width="2.4"/>' + text(49+80*i, 56, 'ABCDE'[i], 28, '#fff') for i in (0, 2, 3)]
    b += [f'<circle cx="{49+80*i}" cy="46" r="27" fill="none" stroke="{PAPER}" stroke-width="3" stroke-dasharray="6 6"/>' for i in (1, 4)]
    b += [f'<path d="M66 134 C140 116 300 116 376 170 C300 224 140 224 66 206 Z" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>']
    b += [f'<circle cx="{118+76*i}" cy="170" r="27" fill="{FIVE[j]}" stroke="{INK}" stroke-width="2.4"/>' + text(118+76*i, 180, 'ABCDE'[j], 28, '#fff') for i, j in ((0, 1), (1, 4))]
    b += [f'<circle cx="270" cy="170" r="26" fill="{PAPER}" stroke="{INK}" stroke-width="2.4" stroke-dasharray="6 6"/>']
    save('play-still.svg', 418, 250, b, 'A golden boat with three seats. Two of five people already sit in it, and three stand on the landing')
