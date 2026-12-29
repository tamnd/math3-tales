"""The pictures of F1 5.4: two small rooms, the hole that goes for a walk, the brown coat on M24, and the three rooms with their smiles."""
from kit import GOLD, INK, PAPER, RED, arrow, cat, line, person, save, text

RAIL, WALL, FLOOR = '#8a5a33', '#e9dcc3', '#b08a5b'
COLS = ['#7a4a3a', '#5b6b4a', '#8a8d92', '#3f5f8f', '#a5562f', '#6b5b8c', '#4a4a55', '#b9975b', '#2f6b5e', '#9b2f3f']


def hook(x, y, c=INK, s=1.0): return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 v7 q0 7 6 7 q6 0 5 -6" fill="none" stroke="{c}" stroke-width="2.6" stroke-linecap="round"/><circle r="2.6" fill="{c}"/></g>'


def coat(x, y, s=1.0, c='#7a4a3a', turn=0, pin=False, ink=False, fur=False):
    """A coat; (x, y) is the loop at its collar, from which it hangs. It is about 60 wide and 100 high."""
    g = f'<path d="M-9 4 L-24 12 L-31 58 L-20 61 L-15 34 L-19 100 H19 L15 34 L20 61 L31 58 L24 12 L9 4 Q0 12 -9 4 Z" fill="{c}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><path d="M0 10 V100 M-15 34 L-14 26 M15 34 L14 26" stroke="{INK}" stroke-width="1.2" fill="none"/>'
    g += ''.join(f'<circle cx="5" cy="{v}" r="2.3" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/>' for v in (30, 46, 62, 78))
    if fur: g += f'<path d="M-13 6 Q-18 16 -9 20 Q-3 24 0 16 Q3 24 9 20 Q18 16 13 6 Q0 18 -13 6 Z" fill="#efe6d2" stroke="{INK}" stroke-width="1.4"/>'
    if pin: g += f'<path d="M-9 13 l2 5 l5 .4 l-4 3.4 l1.4 5 l-4.4 -2.8 l-4.4 2.8 l1.4 -5 l-4 -3.4 l5 -.4 Z" fill="#f4f1e8" stroke="{INK}" stroke-width="1"/>'
    if ink: g += '<path d="M22 49 q5 -4 7 1 q3 3 -1 5 q-4 4 -6 0 q-4 -3 0 -6 Z" fill="#14161c"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({s})">{g}</g>'


def director(x, y, s=1.0, look=1, arm=None):
    """The director of the opera: large, in black, with a red scarf."""
    g = person(('bernard', dict(h=140, coat='#33343c', hair='#5a4632')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-13 -108 Q0 -98 13 -107 L14 -99 Q0 -90 -13 -100 Z M-10 -101 L-17 -62 L-8 -61 L-3 -98 Z" fill="{RED}" stroke="{INK}" stroke-width="1"/></g>'


def rail(x, y, w, n, letter=None):
    g = f'<rect x="{x}" y="{y-7}" width="{w}" height="12" rx="3" fill="{RAIL}" stroke="{INK}" stroke-width="1.6"/>'
    if letter: g += f'<circle cx="{x-15}" cy="{y}" r="13" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>'+text(x-15, y+6, letter, 17)
    return g+''.join(hook(x+w*(i+.5)/n, y+3) for i in range(n))


def fireman(x, y, s=1.0, look=1, arm=None):
    """The officer of the fire brigade: a dark blue coat, a brass helmet, a whistle on a cord."""
    g = person(('bernard', dict(h=128, coat='#2f4168', hair='#5a4632')), x, y, s, look, arm)
    return g+f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-17 -112 Q-17 -132 3 -132 Q21 -132 21 -112 L26 -108 H-20 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><path d="M-12 -128 Q2 -142 18 -126" fill="none" stroke="{INK}" stroke-width="3"/><circle cx="4" cy="-119" r="4" fill="{RED}" stroke="{INK}" stroke-width="1"/></g>'


def face(x, y, who, glad, s=1.0):
    """The officer (helmet) or the director (scarf), glad or not."""
    g = f'<circle r="17" fill="#f3d2b0" stroke="{INK}" stroke-width="1.8"/><circle cx="-6" cy="-1" r="2" fill="{INK}"/><circle cx="6" cy="-1" r="2" fill="{INK}"/><path d="{"M-7 5 q7 8 14 0" if glad else "M-7 10 q7 -8 14 0"}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>'
    if who == 'o': g += f'<path d="M-19 -6 Q-19 -26 0 -26 Q19 -26 19 -6 L23 -4 H-23 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.8"/>'
    else: g += f'<path d="M-17 -6 Q-15 -22 0 -21 Q15 -22 17 -6 Q8 -14 -2 -13 Q-12 -13 -17 -6 Z" fill="#5a4632" stroke="{INK}" stroke-width="1.4"/><path d="M-16 14 Q0 26 16 14 L17 22 Q0 34 -17 22 Z M8 24 L12 42 L20 40 L15 21 Z" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


if __name__ == '__main__':
    # ---- 1: the two rooms
    b = [f'<rect width="760" height="420" fill="{WALL}"/><rect y="372" width="760" height="48" fill="{FLOOR}"/>']
    b += [rail(24, 62, 322, 12), rail(414, 62, 322, 8)]
    for i in range(12):
        x = 24+322*(i+.5)/12+3
        if i in (1, 2, 4, 5, 7, 8, 10, 11): b.append(coat(x+9, 74, .56, COLS[(i+4) % 10], -9))
        b.append(coat(x, 74, .56, COLS[i % 10], 3))
    b += [coat(414+322*(i+.5)/8+3, 74, .74, c, 0, fur=f) for i, c, f in ((0, '#3f5f8f', True), (3, '#9b2f3f', False), (6, '#5b6b4a', False))]
    b.append(f'<rect x="368" y="0" width="24" height="420" fill="#c9b48c" stroke="{INK}" stroke-width="2"/>')
    b += [fireman(96, 402, 1.45, 1, 95), f'<g stroke="{RED}" stroke-width="3" stroke-linecap="round">{line(150, 236, 164, 226, RED, 3)}{line(152, 250, 170, 250, RED, 3)}{line(150, 264, 164, 274, RED, 3)}</g>', director(266, 402, 1.45, -1, 130)]
    b += [fireman(492, 402, 1.45, 1, 40), director(660, 402, 1.45, -1, 125)]
    b += [f'<circle cx="{x}" cy="{y}" r="33" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>' for x, y in ((330, 200), (38, 196), (428, 196), (718, 200))]
    b += [face(330, 200, 'd', True), face(38, 200, 'o', False), face(428, 200, 'o', True), face(718, 200, 'd', False)]
    save('1-rooms.svg', 760, 420, b, 'Two rooms. On the left twelve hooks are all taken, and many have two coats; the officer frowns and the director smiles. On the right three coats hang on eight hooks; the officer smiles and the director frowns')

    # ---- 2: the hole goes for a walk
    X = {'A9': 150, 'F2': 310, 'K15': 470, 'M24': 630}; C = {'A9': '#9b2f3f', 'F2': '#2f6b5e', 'K15': '#b9975b'}
    b = [f'<rect width="760" height="480" fill="{WALL}"/>']+[text(x, 34, k, 26) for k, x in X.items()]
    state = [dict(C), {'A9': 'A9', 'F2': 'F2', 'M24': 'K15'}, {'A9': 'A9', 'K15': 'F2', 'M24': 'K15'}, {'F2': 'A9', 'K15': 'F2', 'M24': 'K15'}]
    state[0] = {k: k for k in C}; moves = [('K15', 'M24'), ('F2', 'K15'), ('A9', 'F2')]
    for i, st in enumerate(state):
        y = 62+i*106
        b.append(f'<rect x="70" y="{y-6}" width="640" height="10" rx="3" fill="{RAIL}" stroke="{INK}" stroke-width="1.4"/>')
        for k, x in X.items():
            b.append(hook(x-3, y+3))
            if k in st: b.append(coat(x, y+13, .74, C[st[k]]))
            else: b.append(f'<circle cx="{x}" cy="{y+48}" r="25" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="7 6"/>')
        if i < 3: b.append(arrow(X[moves[i][0]]+32, y+60, X[moves[i][1]]-34, y+128, INK, 3.4, 14))
    save('2-hole.svg', 760, 480, b, 'Four hooks, A9, F2, K15 and M24, at four moments. First M24 is empty. A coat moves from K15 to M24, then one from F2 to K15, then one from A9 to F2, and the empty place moves from M24 to A9')

    # ---- 3: the brown coat on the last hook
    b = ['<rect width="760" height="430" fill="#5a5148"/><path d="M0 0 H760 V430 H0 Z M470 40 Q240 60 210 392 H760 V60 Q620 20 470 40 Z" fill="#4a4139" fill-rule="evenodd"/><rect y="388" width="760" height="42" fill="#6e5335"/>']
    b.append('<circle cx="330" cy="190" r="190" fill="#f6e3ae" opacity=".34"/>')
    b += [f'<rect x="250" y="51" width="450" height="16" rx="4" fill="{RAIL}" stroke="{INK}" stroke-width="1.8"/>', f'<rect x="596" y="6" width="86" height="36" rx="5" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>', text(639, 33, 'M 24', 24)]
    b += [hook(x, 66, INK, 1.9) for x in (320, 480, 630)]
    b += [coat(326, 88, 2.5, '#4a4a55', 2), coat(486, 88, 2.4, '#6b5b8c', -2), coat(638, 88, 1.6, '#8a5a33')]
    b.append('<g stroke="#3f9a55" stroke-width="3" stroke-linecap="round" fill="none"><path d="M615 180 L629 184 M614 189 L631 191 M616 197 L629 202 M615 206 L632 208"/></g>')
    b.append(f'<rect x="613" y="176" width="20" height="34" fill="none" stroke="{INK}" stroke-width="1.4"/>')
    b += [person('abel', 126, 400, 1.6, 1, 40), person('alice', 214, 406, 1.35, 1, 60), cat(568, 404, 1.0, '#17171a', 1)]
    b.append(f'<path d="M252 246 h20 l5 30 h-30 Z" fill="#ffe9a8" stroke="{INK}" stroke-width="2"/><path d="M255 246 q7 -14 14 0" fill="none" stroke="{INK}" stroke-width="2"/>')
    save('3-coat.svg', 760, 430, b, 'In lamplight the last three hooks of rail M. On the hook M 24 hangs a small brown coat between the large ones, and its pocket is mended with green thread. The professor and Alice stand in front of it with a lamp')

    # ---- 4: the three cases
    b = [f'<rect width="760" height="330" fill="{WALL}"/>']
    for x0, n, m, f, o, d in ((10, 3, 4, (1, 0, 3), 1, 0), (260, 4, 3, (0, 0, 2, 1), 0, 1), (510, 4, 4, (2, 0, 1, 3), 1, 1)):
        b.append(f'<rect x="{x0}" y="10" width="240" height="310" rx="8" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>')
        ya = [40+(i+.5)*190/n for i in range(n)]; yb = [40+(i+.5)*190/m for i in range(m)]
        for i, j in enumerate(f): b.append(arrow(x0+72, ya[i], x0+158, yb[j], COLS[(i*3) % 10], 3, 12))
        for i, y in enumerate(ya): b.append(coat(x0+44, y-20, .42, COLS[(i*3) % 10]))
        for j, y in enumerate(yb): b.append(f'<circle cx="{x0+184}" cy="{y}" r="19" fill="{"#f7dcd3" if j not in f or f.count(j) > 1 else "#dfe9dc"}" stroke="{INK}" stroke-width="1.6"/>'+hook(x0+180, y-8, INK, 1.2))
        b += [face(x0+76, 272, 'o', o, 1.1), face(x0+164, 268, 'd', d, 1.1)]
    save('4-both.svg', 760, 330, b, 'Three rooms with arrows from coats to hooks. First, no hook is shared and one is empty: the officer smiles. Second, one hook is shared and none is empty: the director smiles. Third, each hook has one coat: both smile')

    # ---- the play, standing still
    b = [f'<rect width="420" height="236" fill="{WALL}"/>', rail(16, 40, 268, 4)]
    b += [coat(x, 50, .9, COLS[i]) for i, x in ((1, 66), (0, 52), (3, 119), (4, 186))]
    b += [face(350, 62, 'o', False, 1.25), face(350, 160, 'd', False, 1.25)]
    b += [f'<circle cx="253" cy="92" r="24" fill="none" stroke="{RED}" stroke-width="2.6" stroke-dasharray="6 5"/>']
    save('play-still.svg', 420, 236, b, 'Four hooks. One has two coats and one has none. The officer and the director both frown')
