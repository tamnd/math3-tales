"""The pictures of D1 5.3: the stairs, the twenty-four ways, the chance, and the lantern."""
from itertools import permutations
from math import factorial

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, line, person, save, text

OAK, DARK, WALL, HEMP, FLOOR = '#c49a6a', '#3a2c20', '#efe4cc', '#c9a66b', '#c9a473'
GREYS = ['#8e99a8', '#a9b1ba', '#7c8796', '#b8a99a', '#96a0ad', '#c3c7cb', '#858f9b', '#a39488', '#9aa6b5', '#707b8a']
TALL = f'<g transform="translate(0 -119)"><path d="M-13 -8 L-15 -46 H15 L13 -8 Z" fill="#2b2a2e" stroke="{INK}"/><path d="M-13 -13 H13" stroke="#8c8794" stroke-width="4"/><path d="M-23 -7 H23" stroke="#2b2a2e" stroke-width="5" stroke-linecap="round"/></g>'
NAVY, OIL = '#26365e', '#8f9a3c'
COAT = dict(Y='#f3ecd9', P='#1f7a70')
KIDS = dict(T=('alice', dict(h=118, coat='#8d4a6a', hair='#a8692e')), M=('oliver', dict(h=98, coat='#4d7c5a', hair='#2f2320')), S=('alice', dict(h=80, coat='#c2410c', hair='#5a4632')))


def pigeon(x, y, s=1.0, c='#8e99a8', look=1, legs=True):
    """A pigeon; (x, y) is the point between its feet."""
    g = (f'<path d="M-3 -9 L-5 0 H-1 M5 -9 L5 0 H9" fill="none" stroke="{RED}" stroke-width="2" stroke-linecap="round"/>' if legs else '')
    g += f'<path d="M-14 -18 L-36 -11 L-34 -5 L-12 -8 Z" fill="{c}" stroke="{INK}" stroke-width="1"/><path d="M-20 -14 C-14 -30 6 -32 13 -44 C20 -48 26 -42 24 -34 C22 -18 12 -6 -4 -7 C-12 -7 -18 -9 -20 -14 Z" fill="{c}" stroke="{INK}" stroke-width="1.1"/>'
    g += f'<path d="M-24 -12 C-14 -25 0 -25 6 -20 C2 -11 -10 -9 -24 -12 Z" fill="#fff" opacity=".38"/><path d="M12 -36 C16 -30 21 -30 24 -33 C22 -24 18 -20 14 -18 C10 -24 10 -30 12 -36 Z" fill="#4d7c5a" opacity=".55"/><path d="M24 -41 L32 -38 L24 -36 Z" fill="{GOLD}" stroke="{INK}" stroke-width=".8"/><circle cx="19" cy="-41" r="1.9" fill="{INK}"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look} {s})">{g}</g>'


def gurrisk(x, y, s=1.0, look=1, arm=-40):
    """The postmaster: small, in a grey coat and a flat cap."""
    return person(('officer', dict(h=112, coat='#7b7f77', hair='#d5d2ca', legs='#4a4a45')), x, y, s, look, arm)


def watch(x, y, s=1.0, look=1, arm=(24, -62), c='#b8372e', hat=True):
    """The night watch in one of his coats."""
    ax, ay = arm
    g = '<path d="M-7 -26 V-3 H0 M7 -26 V-3 H14" fill="none" stroke="#3b3a36" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M-10 -100 H10 L19 -22 H-19 Z" fill="{c}" stroke="{c}" stroke-width="6" stroke-linejoin="round"/><path d="M4 -98 L6 -24" stroke="#fff" stroke-width="1.4" opacity=".7"/>'
    g += ''.join(f'<circle cx="{9+d/40}" cy="{-90+d}" r="1.8" fill="{PAPER}"/>' for d in (0, 16, 32))
    g += f'<path d="M8 -92 L{ax} {ay}" stroke="{PAPER}" stroke-width="11" stroke-linecap="round"/><path d="M8 -92 L{ax} {ay}" stroke="{c}" stroke-width="8" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="4.5" fill="{SKIN}"/>'
    g += f'<circle cx="0" cy="-119" r="14" fill="{SKIN}"/><path d="M13 -121 l6 5 l-6 2 Z" fill="{SKIN}"/><path d="M-14 -120 C-14 -108 -10 -106 -7 -106 L-9 -122 Z" fill="#6f6a63"/>'
    g += f'<circle cx="4" cy="-120" r="1.7" fill="{INK}"/><circle cx="10" cy="-120" r="1.7" fill="{INK}"/><path d="M3 -111 q4 3 8 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}{TALL if hat else ""}</g>'


def fendrisk(x, y, s=1.0, look=1, arm=-50):
    """The officer of the flags: a thin man in a long blue coat with a flat cap."""
    return person(('officer', dict(h=146, coat=NAVY, hair='#d9d4c8', legs='#3b3a36')), x, y, s, look, arm)


def dallisk(x, y, s=1.0, look=1):
    """The ropemaker, standing, with a roll of ropes under her arm."""
    g = person(('clara', dict(h=134, coat='#4a6a8a', hair='#8d5a35')), 0, 0, 1.08, 1, -52)
    bulk = '<path d="M-19 -102 C-42 -86 -42 -44 -34 -16 H36 C42 -48 38 -86 19 -102 Z" fill="#4a6a8a"/>'
    roll = ''.join(f'<ellipse cx="{24+3*i}" cy="{-62+3*i}" rx="17" ry="11" fill="{HEMP}" stroke="#6d4f30" stroke-width="1.3"/>' for i in range(3)) + '<ellipse cx="30" cy="-56" rx="7" ry="4" fill="#5a4632"/>'
    front = g[g.index('<line x1="7"'):]
    front = front[:front.index('<circle cx="0"')]
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}{bulk}{roll}<g transform="scale(1.08)">{front}</g></g>'


def baker(x, y, s=1.0, look=1, arm=None):
    """The baker: a white coat and a soft white hat."""
    hat = f'<path d="M-15 -120 C-30 -128 -22 -146 -8 -142 C-2 -154 14 -150 14 -140 C26 -140 26 -124 14 -120 Z" fill="#fff" stroke="{INK}" stroke-width="1.4"/><path d="M-15 -120 H14" stroke="{INK}" stroke-width="3"/>'
    return person(('edmund', dict(h=130, coat=COAT['Y'], hair='#5a4632')), x, y, s, look, arm) + f'<g transform="translate({x} {y}) scale({s*look} {s})">{hat}</g>'


def pilot(x, y, s=1.0, look=1, arm=None):
    """The pilot of the harbour: a green coat, a white cap and a telescope under her arm."""
    cap = f'<path d="M-17 -115 C-20 -132 14 -134 15 -116 Z" fill="#fff" stroke="{INK}" stroke-width="1.3"/><path d="M-17 -115 L21 -113" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    g = person(('clara', dict(h=126, coat=COAT['P'], hair='#5a4632')), x, y, s, look, arm)
    return g + f'<g transform="translate({x} {y}) scale({s*look} {s})">{cap}</g>'


def kid(k, x, y, s=1.0, look=1, arm=None):
    """One of the three carriers: T is tall, M is the middle one and S is small."""
    return person(KIDS[k], x, y, s, look, arm)


def derangements(n):
    """The number of orders of n things with nothing in its own place."""
    return sum((-1)**k*factorial(n)//factorial(k) for k in range(n+1))


def order(x, y, p, s=1.0):
    """Four letters on a shelf: a letter in its own place is green."""
    g = f'<rect x="-46" y="-21" width="92" height="42" fill="{"#fff" if any(v == i for i, v in enumerate(p)) else "#ffe58a"}" stroke="{INK}" stroke-width="1.2"/>'
    for i, v in enumerate(p):
        g += f'<rect x="{-42+i*21.5}" y="-15" width="19.5" height="30" fill="{"#8fc29b" if v == i else "none"}" stroke="#a89878" stroke-width=".8"/>' + text(-32.2+i*21.5, 7, v+1, 19, INK)
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def lantern(x, y, s=1.0):
    """The lantern of the night watch, not lit; (x, y) is the middle of its foot."""
    g = f'<path d="M-16 -62 C-34 -96 34 -96 16 -62" fill="none" stroke="{INK}" stroke-width="3"/><path d="M-20 0 H20 L16 -8 H-16 Z M-18 -52 H18 L8 -68 H-8 Z" fill="#3b3a36"/>'
    g += f'<rect x="-15" y="-52" width="30" height="44" fill="#c8d2d6" stroke="{INK}" stroke-width="2.5"/><path d="M0 -52 V-8" stroke="{INK}" stroke-width="1.5"/><rect x="-4" y="-24" width="8" height="16" fill="#f3ecd9" stroke="{INK}" stroke-width="1"/><path d="M0 -24 q2 -4 0 -7" fill="none" stroke="{INK}" stroke-width="1.5"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


if __name__ == '__main__':
    # ---- 1: the stairs, seen from below
    b = ['<rect width="800" height="560" fill="#efe4cc"/>', '<path d="M310 118 V40 C310 0 490 0 490 40 V118 Z" fill="#3a2c20"/>']
    b += [gurrisk(438, 124, .78, -1, 20), pigeon(436, 41, .34, '#d8c98a', -1), person('alice', 352, 124, .72, 1, 40)]
    people = {1: [('T', 262), ('P', 530)], 2: [('O', 214), ('M', 292), ('D', 556)], 3: [('A', 172), ('K', 262), ('Q', 598), ('S', 520)]}
    for k in range(5):
        y, half = 120+k*76, 170+k*46
        b += [f'<path d="M{400-half} {y} H{400+half} L{400+half+14} {y+24} H{400-half-14} Z" fill="#dcc7a0" stroke="{INK}" stroke-width="1"/><rect x="{400-half-14}" y="{y+24}" width="{2*half+28}" height="52" fill="#b8966a" stroke="{INK}" stroke-width="1"/>']
        z = .74+k*.07
        for who, x in people.get(k, []):
            look, foot = (1 if x < 400 else -1), y+16
            b += [{'P': lambda: pilot(x, foot, z, look, 25), 'D': lambda: dallisk(x, foot, z, look), 'O': lambda: person('oliver', x, foot, z, look, 55), 'K': lambda: person('clara', x, foot, z, look, 35),
                   'A': lambda: person('bernard', x, foot, z, look, 50), 'Q': lambda: person('nell', x, foot, z, look, 40)}.get(who, lambda: kid(who, x, foot, z, look, 45))()]
        if k == 2: b += [baker(400, y+18, .84, 1, 5), f'<path d="M424 {y-52} h46 l-7 26 h-32 Z" fill="#c49a6a" stroke="{INK}"/>'] + [f'<ellipse cx="{434+i*13}" cy="{y-55}" rx="9" ry="7" fill="#d9a066" stroke="{INK}"/>' for i in range(3)]
    b += ['<rect y="500" width="800" height="60" fill="#8f8a80"/>', fendrisk(742, 540, 1.05, -1, 62)]
    b += [f'<path d="M700 {y0} q-14 {d} -34 {d}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>' for y0, d in ((402, -12), (412, -2), (422, 8))]
    save('3-stairs.svg', 800, 560, b, 'A wide staircase with a dark door at the top, where Gurrisk stands with the chick on his cap beside Alice. Oliver and others stand on the left side of the stairs, others on the right, the baker with his basket is between them, and Fendrisk shouts from the street far below')

    # ---- 2: twenty-four ways
    ways = sorted(permutations(range(4)), key=lambda p: (-sum(v == i for i, v in enumerate(p)), p))
    rows, b = [ways[:1], ways[1:7], ways[7:15], ways[15:]], ['<rect width="800" height="330" fill="#fffdf7"/>']
    for r, row in enumerate(rows):
        y = 44+r*80
        b += [text(30, y+11, len(row), 32, RED if r == 3 else INK)] + [order(98+k*81.5, y, p, .84) for k, p in enumerate(row)]
    b += [line(12, 244, 788, 244, '#a89878', 1.5)]
    save('3-ways.svg', 800, 330, b, 'The twenty-four orders of the numbers 1 to 4 in four rows: one order with four in their places, six with two, eight with one, and nine, marked yellow, with none')

    # ---- 3: the chance for one to ten letters
    X, Y = (lambda n: 60+n*62), (lambda p: 330-p*290)
    b = ['<rect width="800" height="380" fill="#fffdf7"/>', line(80, Y(0), 740, Y(0), INK, 2), line(80, Y(0), 80, Y(1), INK, 2), f'<path d="M80 {Y(.3679):.1f} H740" stroke="{GREEN}" stroke-width="2" stroke-dasharray="7 6"/>']
    b += [text(66, Y(v)+7, v, 20, INK, 'end') for v in (0, .5, 1)] + [line(74, Y(v), 80, Y(v), INK, 2) for v in (0, .5, 1)]
    pts = [(X(n), Y(derangements(n)/factorial(n))) for n in range(1, 11)]
    b += [f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" fill="none" stroke="{BLUE}" stroke-width="2.5"/>']
    b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="{BLUE}"/>' for x, y in pts] + [text(X(n), 358, n, 20) for n in range(1, 11)]
    b += [text(X(8), Y(.3679)-18, '0.368', 26, GREEN)]
    save('3-chance.svg', 800, 380, b, 'Ten dots for one letter to ten letters: 0, then 0.5, 0.333, 0.375, 0.367, and from there on all dots lie on a dashed line at 0.368')

    # ---- 4: the lantern on the lowest step
    b = ['<rect width="800" height="420" fill="#4a4a68"/><path d="M0 0 H800 V190 H0 Z" fill="#5c5674"/><path d="M0 130 H800 V200 H0 Z" fill="#8a6f7c" opacity=".55"/>']
    for x, w, h, lit in ((300, 70, 120, (1, 0)), (372, 58, 92, (1, 1)), (432, 80, 138, (0, 1)), (590, 74, 110, (1, 1)), (666, 60, 132, (1, 0)), (728, 80, 100, (0, 1))):
        b += [f'<path d="M{x} 290 V{290-h} L{x+w/2} {290-h-26} L{x+w} {290-h} V290 Z" fill="#35344a"/>'] + [f'<rect x="{x+w*(.2+.4*i):.0f}" y="{290-h+22}" width="13" height="17" fill="{"#f0c552" if on else "#24233a"}"/>' for i, on in enumerate(lit)]
    b += ['<path d="M518 290 V74 H584 V290 Z" fill="#2c2b40"/><path d="M510 74 L551 26 L592 74 Z" fill="#24233a"/><rect x="536" y="92" width="30" height="40" fill="#14131f" stroke="#6b6885" stroke-width="2"/><path d="M551 92 V132 M536 112 H566" stroke="#6b6885" stroke-width="1.5"/>']
    b += ['<rect y="288" width="800" height="132" fill="#6a6670"/>'] + [f'<path d="M{250+i*70} 290 L{120+i*110} 420" stroke="#59555f" stroke-width="2"/>' for i in range(8)] + ['<path d="M250 330 H800 M210 372 H800" stroke="#59555f" stroke-width="2"/>']
    b += [f'<path d="M0 0 H190 V420 H0 Z" fill="#8f7a5e"/><path d="M0 60 H150 V330 H0 Z" fill="#2a2018"/><path d="M0 330 H226 L256 366 H0 Z" fill="#c9b48e" stroke="{INK}"/><rect y="366" width="256" height="54" fill="#a48c66" stroke="{INK}"/>']
    b += [f'<ellipse cx="188" cy="352" rx="38" ry="7" fill="{INK}" opacity=".25"/>', lantern(180, 352, 1.35), person('oliver', 372, 392, 1.0, 1, 40), person('alice', 322, 396, 1.0, -1, -20)]
    save('3-lantern.svg', 800, 420, b, 'Evening. An unlit lantern stands on the lowest step beside an open door. Oliver and Alice are in the street. Windows are lit in the houses, but the window at the top of the tall tower is dark')

    # ---- the play, before it starts
    b = ['<rect width="420" height="130" fill="#fffdf7"/>']
    for i, v in enumerate((2, 1, 4, 3)):
        x = 60+i*100
        b += [f'<rect x="{x-24}" y="12" width="48" height="62" fill="#fff" stroke="{INK}" stroke-width="1.6"/>', text(x, 46, v, 30, RED), f'<path d="M{x-40} 58 L{x} 82 L{x+40} 58 V114 H{x-40} Z" fill="#efe0c0" stroke="{INK}" stroke-width="1.5"/>', text(x, 108, i+1, 20)]
    save('play-still.svg', 420, 130, b, 'Four envelopes with the numbers 1, 2, 3 and 4. The letters 2, 1, 4 and 3 look out of them, so not one is right')
