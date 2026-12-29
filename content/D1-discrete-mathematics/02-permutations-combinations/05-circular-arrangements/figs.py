"""The pictures of D1 2.5. The turns of the table and the sixteen rings are computed."""
from itertools import product
from math import cos, pi, sin

from kit import GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text

SEA, SKY = '#a9cfdd', '#e6f1f5'
OIL, HEMP = '#8f9a3c', '#c9a66b'
COAT = dict(B=OIL, D='#4a6a8a', Y='#f3ecd9', W='#b8372e', R='#6b5b4a', C='#4a6a78', P='#1f7a70', K='#2b2a2e', E='#4a5560', O='#2f6f8f')
NAVY, BLUE, YELLOW, BLACK, BROWN = '#26365e', '#1d4ed8', '#e3b21c', '#2b2a2e', '#8a5a2b'


def fendrisk(x, y, s=1.0, look=1, arm=-50):
    """The officer of the flags: a thin man in a long blue coat with a flat cap."""
    return person(('officer', dict(h=146, coat=NAVY, hair='#d9d4c8', legs='#3b3a36')), x, y, s, look, arm)


def waves(spots):
    return [f'<path d="M{x} {y} q7 -6 14 0 t14 0" fill="none" stroke="#fff" stroke-width="2"/>' for x, y in spots]


def flag(x, y, w, h, k, edge=1.4):
    """Flag number k of the drawer; (x, y) is the corner at the top left."""
    g = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{(RED, BLUE, YELLOW, "#fff", BLACK, GREEN)[k]}" stroke="{INK}" stroke-width="{edge}"/>'
    if k == 5: g += f'<rect x="{x+edge/2:.1f}" y="{y+h*.3:.1f}" width="{w-edge:.1f}" height="{h*.4:.1f}" fill="#6fa8dc"/><rect x="{x+w*.42:.1f}" y="{y+h*.2:.1f}" width="{w*.16:.1f}" height="{h*.6:.1f}" fill="{BROWN}"/>'
    return g


# The six captains, clockwise from the window: coat, hair and height.
CAPS = dict(coal=('#4b4b52', '#2b2a2e', 132), flowers=('#c2588a', '#a8692e', 126), banana=('#c98a1b', '#4a3426', 132), bread=('#9a6a3a', '#8a8580', 128), thread=('#2f6fa8', '#d9c9a0', 130), herring=('#6f9a9a', '#5a4632', 136))
CREW = tuple(CAPS)


def captain(k, x, y, s=1.0, look=1, arm=None):
    """A captain with a cap in the colour of the coat."""
    c, hair, h = CAPS[k]
    base = 'clara' if k in ('flowers', 'banana', 'thread') else 'edmund'
    top = -h+3
    cap = f'<path d="M-17 {top+10} C-20 {top-8} 14 {top-10} 15 {top+9} Z" fill="{c}" stroke="{INK}" stroke-width="1.3"/><path d="M-17 {top+10} L22 {top+12}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    return person((base, dict(h=h, coat=c, hair=hair)), x, y, s, look, arm) + f'<g transform="translate({x} {y}) scale({s*look} {s})">{cap}</g>'


def sign(k, x, y, r=26):
    """The sign of a boat on a plate: coal, a flower, a banana, a loaf, a reel of thread or a fish."""
    g = dict(coal=f'<path d="M-13 6 L-9 -8 L3 -12 L13 -3 L10 10 L-4 13 Z" fill="{BLACK}"/><path d="M-6 -3 L3 -6" stroke="#8c8794" stroke-width="2.4"/>',
             flowers=''.join(f'<circle cx="{8*cos(2*pi*i/5-pi/2):.1f}" cy="{8*sin(2*pi*i/5-pi/2):.1f}" r="6.2" fill="#d9679c"/>' for i in range(5))+f'<circle r="4.6" fill="{GOLD}"/>',
             banana=f'<path d="M-14 -7 C-8 8 6 10 14 -2 C12 15 -14 18 -14 -7 Z" fill="{YELLOW}" stroke="{INK}" stroke-width="1.6"/>',
             bread=f'<path d="M-15 8 C-19 -12 19 -12 15 8 Z" fill="#c98a4a" stroke="{INK}" stroke-width="1.6"/><path d="M-7 -5 l4 7 M1 -6 l4 7" stroke="{INK}" stroke-width="1.8"/>',
             thread=f'<path d="M-8 -8 H8 V8 H-8 Z" fill="{BLUE}"/><path d="M-11 -10 H11 M-11 10 H11" stroke="{BROWN}" stroke-width="5" stroke-linecap="round"/><path d="M-8 -3 H8 M-8 3 H8" stroke="#fff" stroke-width="1.3"/>',
             herring=f'<path d="M-15 0 C-8 -10 4 -9 9 0 L16 -7 V7 L9 0 C4 9 -8 10 -15 0 Z" fill="#7fa9b5" stroke="{INK}" stroke-width="1.6"/><circle cx="-8" cy="-1.5" r="1.7" fill="{INK}"/>')[k]
    return f'<g transform="translate({x:.1f} {y:.1f})"><circle r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/><g transform="scale({r/22:.2f})">{g}</g></g>'


def table(x, y, order, r=66, seat=25):
    """A round table from above; the first one sits at the window, and the others follow clockwise."""
    g = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#c79a63" stroke="#6d4f30" stroke-width="3"/><circle cx="{x}" cy="{y}" r="{r-15}" fill="none" stroke="#a5774a" stroke-width="1.6"/>'
    return g + ''.join(sign(k, x+(r+18)*sin(2*pi*i/6), y-(r+18)*cos(2*pi*i/6), seat) for i, k in enumerate(order))


def knotted(x, y, w, h, k=0):
    """A flag with a knot in the middle; (x, y) is the corner at the top left."""
    c, m = (RED, BLUE, YELLOW, '#fff', BLACK, GREEN)[k], x+w*.5
    g = f'<path d="M{x} {y} C{x+w*.2:.1f} {y+h*.1:.1f} {m-w*.12:.1f} {y+h*.34:.1f} {m} {y+h*.42:.1f} L{m} {y+h*.62:.1f} C{m-w*.12:.1f} {y+h*.68:.1f} {x+w*.2:.1f} {y+h*.92:.1f} {x} {y+h} Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
    g += f'<path d="M{m} {y+h*.42:.1f} C{m+w*.16:.1f} {y+h*.4:.1f} {x+w*.8:.1f} {y+h*.3:.1f} {x+w*.86:.1f} {y+h*.36:.1f} L{x+w*.78:.1f} {y+h*1.02:.1f} C{m+w*.16:.1f} {y+h*.8:.1f} {m+w*.1:.1f} {y+h*.66:.1f} {m} {y+h*.62:.1f} Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
    return g + f'<ellipse cx="{m:.1f}" cy="{y+h*.52:.1f}" rx="{w*.1:.1f}" ry="{h*.2:.1f}" fill="{c}" stroke="{INK}" stroke-width="2.2"/><path d="M{m-w*.06:.1f} {y+h*.42:.1f} q{w*.06:.1f} {h*.1:.1f} {w*.11:.1f} {h*.18:.1f}" fill="none" stroke="{INK}" stroke-width="1.8"/>'


def ring(x, y, nuts, r=34):
    """A ring of bread with four places; W is a walnut and C is a cherry."""
    g = f'<circle cx="{x}" cy="{y}" r="{r*.72:.1f}" fill="none" stroke="{INK}" stroke-width="{r*.56+3:.1f}"/><circle cx="{x}" cy="{y}" r="{r*.72:.1f}" fill="none" stroke="#dba45c" stroke-width="{r*.56:.1f}"/>'
    for i, k in enumerate(nuts):
        u, v, q = x+r*.72*sin(pi*i/2), y-r*.72*cos(pi*i/2), r*.25
        g += f'<circle cx="{u:.1f}" cy="{v:.1f}" r="{q:.1f}" fill="#c8102e" stroke="{INK}" stroke-width="1.4"/><circle cx="{u-q*.3:.1f}" cy="{v-q*.35:.1f}" r="{q*.24:.1f}" fill="#fff"/>' if k == 'C' else f'<circle cx="{u:.1f}" cy="{v:.1f}" r="{q:.1f}" fill="#6b4423" stroke="{INK}" stroke-width="1.4"/><path d="M{u:.1f} {v-q:.1f} V{v+q:.1f} M{u-q*.6:.1f} {v-q*.3:.1f} q{q*.3:.1f} {q*.4:.1f} 0 {q*.7:.1f} M{u+q*.6:.1f} {v-q*.3:.1f} q{-q*.3:.1f} {q*.4:.1f} 0 {q*.7:.1f}" stroke="#d9b48a" stroke-width="1.3" fill="none"/>'
    return g


def heaps():
    """All sixteen rings, sorted into heaps: two rings are in the same heap if a turn makes one into the other."""
    out = {}
    for w in (''.join(p) for p in product('WC', repeat=4)): out.setdefault(min(w[i:]+w[:i] for i in range(4)), []).append(w)
    return sorted(out.values(), key=len)


if __name__ == '__main__':
    # ---- 1: the round table in the town hall
    b = ['<rect width="800" height="460" fill="#efe3cd"/><rect y="296" width="800" height="164" fill="#b9966b"/>', *(line(0, y, 800, y, '#dfcfb2', 1.5) for y in range(50, 296, 50))]
    for x in (246, 456): b += [f'<path d="M{x} 124 V52 C{x} 14 {x+98} 14 {x+98} 52 V124 Z" fill="#cfe3ee" stroke="{WOOD}" stroke-width="7"/><path d="M{x+49} 24 V124 M{x} 72 H{x+98}" stroke="{WOOD}" stroke-width="4"/>']
    b += [f'<path d="M20 330 V90 H112 V330 Z" fill="#9a7448" stroke="{INK}" stroke-width="3"/><circle cx="100" cy="216" r="5" fill="{GOLD}"/>', fendrisk(762, 330, 1.12, -1, -30)]
    b += [captain('flowers', 288, 330, 1.16, 1), captain('bread', 394, 326, 1.16, -1), captain('thread', 500, 330, 1.16, 1, -56)]
    b += ['<path d="M388 372 H412 L424 440 H376 Z" fill="#a5774a" stroke="#6d4f30" stroke-width="2.4"/><ellipse cx="400" cy="342" rx="196" ry="50" fill="#a5774a" stroke="#6d4f30" stroke-width="2.6"/><ellipse cx="400" cy="332" rx="196" ry="50" fill="#c79a63" stroke="#6d4f30" stroke-width="2.6"/>']
    b += [f'<ellipse cx="{400+146*cos(pi*i/3):.0f}" cy="{332+35*sin(pi*i/3):.0f}" rx="25" ry="8.5" fill="#fff" stroke="{SOFT}" stroke-width="2"/>' for i in range(6)]
    b += [captain('coal', 180, 424, 1.2, 1, 6), captain('banana', 616, 424, 1.2, -1, 10), captain('herring', 700, 432, 1.2, -1), person('oliver', 66, 412, 1.2, 1), cat(300, 446, 1)]
    save('5-table.svg', 800, 460, b, 'In a hall with two windows stands a round table with six plates. Six captains in coats of different colours stand round it and look at it. Oliver stands at the door on the left')

    # ---- 2: six turns of one seating
    b = []
    for n in range(6):
        x, y = 134+266*(n % 3), 150+276*(n//3)
        b += [f'<path d="M{x-40} {y-134} H{x+40}" stroke="#8fc1da" stroke-width="12" stroke-linecap="round"/>', table(x, y, CREW[-n:]+CREW[:-n] if n else CREW)]
    save('5-turns.svg', 800, 540, b, 'Six round tables from above, and a window is at the top of each. The same six signs lie round each table in the same order: coal, flower, banana, bread, thread and fish. From table to table each sign is one chair further on')

    # ---- 3: two boats and one knot
    b = [f'<rect width="760" height="400" fill="{SKY}"/><rect y="290" width="760" height="110" fill="{SEA}"/>', *waves(((60, 366), (350, 344), (690, 370), (380, 316), (200, 384), (540, 386)))]
    for x, c, tied in ((60, '#4b4b52', False), (430, '#c2588a', True)):
        b += [f'<path d="M{x+76} 300 V14" stroke="#7a5a3a" stroke-width="10"/><path d="M{x+76} 26 H{x+128}" stroke="#7a5a3a" stroke-width="6"/>', line(x+124, 26, x+124, 300, '#8a6a3c', 3)]
        b += [knotted(x+124, 40, 118, 68) if tied else flag(x+124, 40, 118, 68, 0), flag(x+124, 118, 118, 68, 1), flag(x+124, 196, 118, 68, 4)]
        b += [f'<path d="M{x-24} 292 H{x+294} L{x+262} 352 H{x+14} Z" fill="{c}" stroke="{INK}" stroke-width="2.4"/>']
        b += [''.join(f'<circle cx="{x+i}" cy="{j}" r="13" fill="{BLACK}" stroke="#8c8794" stroke-width="1.4"/>' for i, j in ((8, 282), (32, 282), (20, 264)))] if not tied else [''.join(f'<path d="M{x+i} 292 V{j}" stroke="{GREEN}" stroke-width="4"/>'+''.join(f'<circle cx="{x+i+8*cos(2*pi*q/5):.1f}" cy="{j+8*sin(2*pi*q/5):.1f}" r="6" fill="#fff" stroke="{INK}" stroke-width="1"/>' for q in range(5))+f'<circle cx="{x+i}" cy="{j}" r="5" fill="{GOLD}"/>' for i, j in ((-2, 262), (24, 248), (48, 264)))]
    save('5-knot.svg', 760, 400, b, 'Two boats with three flags each. On both of them red is over blue and blue over black. On the right boat the red flag has a knot in the middle. On the left boat lies coal, and on the right boat stand white flowers')

    # ---- 4: sixteen rings
    b = []
    boxes = ((8, 8, 1), (8, 122, 1), (8, 236, 2), (256, 8, 4), (256, 122, 4), (256, 236, 4))
    for (x, y, n), heap in zip(boxes, heaps(), strict=True):
        w = 96*n+8 if n > 2 else 192
        b += [f'<rect x="{x}" y="{y}" width="{w}" height="104" rx="12" fill="{PAPER}" stroke="{SOFT}" stroke-width="1.6"/>', *(ring(x+(w-94*n)/2+47+94*i, y+52, k, 40) for i, k in enumerate(heap))]
        b += [text(x+w+26, y+68, n, 44)]
    save('5-rings.svg', 704, 348, b, 'All sixteen rings with four places in six boxes. One ring has four walnuts, one has four cherries, two have walnuts and cherries in turn, and three boxes have four rings each')

    # ---- the play, before it starts
    b = [f'<rect width="418" height="250" fill="{PAPER}"/>', ring(120, 125, 'WCCW', 100)]
    b += [f'<circle cx="{x}" cy="{y}" r="32" fill="none" stroke="{SOFT}" stroke-width="2.4" stroke-dasharray="6 6"/>' for x in (290, 370) for y in (48, 125, 202)] + [ring(290, 48, 'WWWW', 29)]
    save('play-still.svg', 418, 250, b, 'A big ring of bread with two walnuts and two cherries. Beside it are six places for small rings, and in the first one lies a ring with four walnuts')
