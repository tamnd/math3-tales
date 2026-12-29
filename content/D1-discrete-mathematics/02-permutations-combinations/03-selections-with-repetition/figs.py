"""The pictures of D1 2.3. All 36 rows of seven sweets and two matchsticks are computed."""
from itertools import combinations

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


def side(x, y, w=300):
    """The hull of the golden boat from the side; it hides the legs of the crew."""
    g = f'<path d="M{x-w/2} {y} C{x-w/2+6} {y+44} {x-w/2+34} {y+56} {x-w/2+60} {y+56} H{x+w/2-70} C{x+w/2-30} {y+56} {x+w/2} {y+30} {x+w/2+16} {y-14} C{x+w/2-20} {y+2} {x+w/2-60} {y+4} {x+w/2-90} {y+4} H{x-w/2+30} Z" fill="{GOLD}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
    return g + f'<path d="M{x-w/2+6} {y+16} C{x} {y+30} {x+w/4} {y+24} {x+w/2-6} {y+8}" fill="none" stroke="#fff" stroke-width="3" opacity=".7"/>'


LEMON, MATCH = '#f2cf3a', '#8a5a2b'
KIDS = dict(T=('alice', dict(h=118, coat='#8d4a6a', hair='#a8692e')), M=('oliver', dict(h=98, coat='#4d7c5a', hair='#2f2320')), S=('alice', dict(h=80, coat='#c2410c', hair='#5a4632')))
HAND = ('#8d4a6a', '#4d7c5a', '#c2410c')


def kid(k, x, y, s=1.0, look=1, arm=None):
    """One of the three carriers: T is tall, M is the middle one and S is small."""
    return person(KIDS[k], x, y, s, look, arm)


def sweet(x, y, s=1.0):
    """A lemon sweet in yellow paper with a twist at both ends."""
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M-10 0 L-20 -8 V8 Z M10 0 L20 -8 V8 Z" fill="{LEMON}" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/><circle r="11.5" fill="{LEMON}" stroke="{INK}" stroke-width="1.8"/><path d="M-5 -5 q5 -4 9 0" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/></g>'


def match(x, y, s=1.0):
    """A matchstick that stands between two sweets."""
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M0 26 V-20" stroke="{MATCH}" stroke-width="6" stroke-linecap="round"/><ellipse cy="-23" rx="5.5" ry="8" fill="{RED}" stroke="{INK}" stroke-width="1.2"/></g>'


def row(x, y, sticks, step=46, s=1.0):
    """Nine places; sticks are the places of the two matchsticks, counted from 0."""
    return ''.join(match(x+step*i, y, s) if i in sticks else sweet(x+step*i, y, s) for i in range(9))


def both(x, y, s=1.0):
    """Fendrisk with both arms up."""
    arm = f'<g transform="translate({x} {y}) scale({s})"><path d="M-7 -104 L-34 -136" stroke="{NAVY}" stroke-width="8" stroke-linecap="round"/><circle cx="-34" cy="-136" r="4.6" fill="{SKIN}"/></g>'
    return arm + fendrisk(x, y, s, 1, 50)


if __name__ == '__main__':
    # ---- 1: the bag on the barrel
    b = [f'<rect width="800" height="440" fill="{SKY}"/><rect y="150" width="800" height="290" fill="{SEA}"/>', '<path d="M560 150 C630 122 720 126 800 150 Z" fill="#bcd0a4"/>']
    b += [f'<path d="M682 134 L688 54 H716 L722 134 Z" fill="#d8ccb4" stroke="{INK}" stroke-width="1.8"/><path d="M680 54 H724 V44 H680 Z" fill="#b9a98a" stroke="{INK}" stroke-width="1.8"/><path d="M702 44 V8" stroke="#7a5a3a" stroke-width="4"/>']
    b += ['<path d="M120 62 q6 -22 28 -16 q14 -20 34 -4 q24 -4 24 20 Z" fill="#fff"/><path d="M420 84 q5 -16 21 -12 q11 -15 26 -3 q18 -3 18 15 Z" fill="#fff"/>']
    b += [f'<g transform="translate(250 176) scale(.42)">{"".join(sort(k, -100+62*i, 26, .9, 1) for i, k in enumerate("WCRP"))}{side(0, 0, 326)}</g>']
    b += waves(((40, 180), (420, 190), (560, 178), (130, 216), (740, 200)))
    b += ['<path d="M0 330 H800 V440 H0 Z" fill="#c79a63" stroke="#6d4f30" stroke-width="2.5"/>', *(line(x, 330, x-26+x/16, 440, '#a5774a', 1.8) for x in range(20, 830, 54))]
    b += [brennisk(66, 352, 1.12, 1), baker(150, 350, 1.12, 1), kid('T', 246, 380, 1.16, 1, 20), kid('M', 326, 388, 1.16, 1)]
    b += [f'<path d="M382 316 C372 346 372 376 382 402 H448 C458 376 458 346 448 316 Z" fill="#9a7448" stroke="{INK}" stroke-width="2.2"/><path d="M376 338 H454 M376 380 H454" stroke="#5a4632" stroke-width="5"/><ellipse cx="415" cy="316" rx="33" ry="7" fill="#c79a63" stroke="{INK}" stroke-width="2"/>']
    b += [f'<path d="M396 314 L391 270 L400 276 L408 268 L416 276 L424 268 L432 276 L439 270 L434 314 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>', sweet(415, 294, .8)]
    b += [kid('S', 496, 390, 1.16, -1, 40), person('oliver', 560, 376, 1.14, -1, 30), person('alice', 622, 380, 1.14, -1), clerk('K', 688, 352, 1.1, -1, (30, -60)), fendrisk(762, 350, 1.1, -1, -30)]
    save('3-bag.svg', 800, 440, b, 'On a landing stands a barrel with a paper bag. Three children of different heights stand round it, and six grown-ups and Alice and Oliver look at them. A golden boat with four people rows past')

    # ---- 2: two movements
    b = [f'<rect width="760" height="440" fill="{SKY}"/>']
    for x in (190, 570): b += [f'<path d="M{x-120} 268 H{x+120} V292 H{x-120} Z" fill="#b9a98a" stroke="{INK}" stroke-width="2"/><path d="M{x-96} 292 H{x+96} V318 H{x-96} Z" fill="#d8ccb4" stroke="{INK}" stroke-width="2"/>', line(x-84, 200, x-84, 268, '#7a5a3a', 5), line(x+84, 200, x+84, 268, '#7a5a3a', 5), line(x-112, 204, x+112, 204, '#7a5a3a', 5)]
    b += [fendrisk(176, 268, 1.36, 1, 50), both(566, 268, 1.36), sweet(290, 90, 1.7), match(686, 90, 1.5)]
    b += [f'<rect y="318" width="760" height="122" fill="{PAPER}"/>', line(0, 318, 760, 318, INK, 2), row(152, 380, (1, 4), 57, 1.3)]
    save('3-arms.svg', 760, 440, b, 'A thin man in a blue coat on a tower, two times. On the left he lifts one arm, and beside him is a sweet. On the right he lifts both arms, and beside him is a matchstick. Below lies a row: one sweet, a matchstick, two sweets, a matchstick, four sweets')

    # ---- 3: all rows
    b = []
    for n, (i, j) in enumerate(combinations(range(9), 2)):
        x, y, fair = 14+198*(n//9), 10+46*(n % 9), 0 < i and i+1 < j < 8
        b += [f'<rect x="{x}" y="{y}" width="180" height="38" rx="8" fill="{LEMON if fair else PAPER}" stroke="{INK if fair else SOFT}" stroke-width="{1.8 if fair else 1.2}"/>']
        b += [line(x+18+18*q, y+7, x+18+18*q, y+31, INK, 5) if q in (i, j) else f'<circle cx="{x+18+18*q}" cy="{y+19}" r="6.6" fill="#fff" stroke="{INK}" stroke-width="1.8"/>' for q in range(9)]
    save('3-all.svg', 800, 426, b, 'All 36 rows with seven circles and two strokes. Fifteen of them are yellow: there the strokes do not touch each other and do not stand at an end')

    # ---- 4: three rows and three hands
    b = []
    for n, st in enumerate(((1, 4), (4, 5), (2, 6))):
        y = 62+120*n
        b += [f'<rect x="6" y="{y-52}" width="788" height="104" rx="12" fill="{PAPER}" stroke="{SOFT}" stroke-width="1.6"/>', row(36, y, st, 45, .95)]
        for m, c in enumerate((st[0], st[1]-st[0]-1, 8-st[1])):
            x = 492+118*m
            b += [f'<circle cx="{x}" cy="{y}" r="45" fill="#fff" stroke="{HAND[m]}" stroke-width="6"/>']
            spots = [(0, 0)] if c == 1 else [(-17, 0), (17, 0)] if c == 2 else [(-17, -11), (17, -11), (0, 14)] if c == 3 else [(-17, -13), (17, -13), (-17, 14), (17, 14)]
            b += [sweet(x+u, y+v, .72) for u, v in spots[:c]]
    save('3-hands.svg', 800, 364, b, 'Three rows of sweets and matchsticks. Beside each row are three plates, and on them are one, two and four sweets, then four, none and three, and then two, three and two')

    # ---- the play, before it starts
    b = [f'<rect width="418" height="250" fill="{PAPER}"/>', row(29, 60, (2, 6), 45, 1)]
    for m, (k, c) in enumerate((('T', 2), ('M', 3), ('S', 2))):
        x = 74+135*m
        b += [f'<rect x="{x-60}" y="112" width="120" height="126" rx="12" fill="#fff" stroke="{HAND[m]}" stroke-width="5"/>', kid(k, x-28, 230, .92, 1), text(x+26, 192, c, 46)]
    save('play-still.svg', 418, 250, b, 'A row of seven sweets and two matchsticks. Below stand a tall, a middle and a small child, with the numbers two, three and two')
