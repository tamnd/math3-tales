"""The pictures of D1 2.6. The numbers in the cabinet are computed."""
from math import comb, perm

from kit import GOLD, GREEN, INK, PAPER, RED, SKIN, WOOD, cat, line, person, save, text

SEA, SKY = '#a9cfdd', '#e6f1f5'
OIL, HEMP = '#8f9a3c', '#c9a66b'
COAT = dict(B=OIL, D='#4a6a8a', Y='#f3ecd9', W='#b8372e', R='#6b5b4a', C='#4a6a78', P='#1f7a70', K='#2b2a2e', E='#4a5560', O='#2f6f8f')
NAVY, BLUE, YELLOW, BLACK, BROWN = '#26365e', '#1d4ed8', '#e3b21c', '#2b2a2e', '#8a5a2b'
TALL = f'<g transform="translate(0 -119)"><path d="M-13 -8 L-15 -46 H15 L13 -8 Z" fill="#2b2a2e" stroke="{INK}"/><path d="M-13 -13 H13" stroke="#8c8794" stroke-width="4"/><path d="M-23 -7 H23" stroke="#2b2a2e" stroke-width="5" stroke-linecap="round"/></g>'
KIDS = dict(T=('alice', dict(h=118, coat='#8d4a6a', hair='#a8692e')), M=('oliver', dict(h=98, coat='#4d7c5a', hair='#2f2320')), S=('alice', dict(h=80, coat='#c2410c', hair='#5a4632')))
HAND = ('#8d4a6a', '#4d7c5a', '#c2410c')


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


def kid(k, x, y, s=1.0, look=1, arm=None):
    """One of the three carriers: T is tall, M is the middle one and S is small."""
    return person(KIDS[k], x, y, s, look, arm)


def flag(x, y, w, h, k, edge=1.4):
    """Flag number k of the drawer; (x, y) is the corner at the top left."""
    g = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{(RED, BLUE, YELLOW, "#fff", BLACK, GREEN)[k]}" stroke="{INK}" stroke-width="{edge}"/>'
    if k == 5: g += f'<rect x="{x+edge/2:.1f}" y="{y+h*.3:.1f}" width="{w-edge:.1f}" height="{h*.4:.1f}" fill="#6fa8dc"/><rect x="{x+w*.42:.1f}" y="{y+h*.2:.1f}" width="{w*.16:.1f}" height="{h*.6:.1f}" fill="{BROWN}"/>'
    return g


def hoist(x, y, ks, w=66, h=44, gap=8, top=20, tail=16):
    """A rope with flags, one under the other."""
    end = y+top+len(ks)*(h+gap)+tail
    return line(x, y, x, end, '#8a6a3c', 3) + ''.join(flag(x, y+top+i*(h+gap), w, h, k) for i, k in enumerate(ks))


def knotted(x, y, w, h, k=0):
    """A flag with a knot in the middle; (x, y) is the corner at the top left."""
    c, m = (RED, BLUE, YELLOW, '#fff', BLACK, GREEN)[k], x+w*.5
    g = f'<path d="M{x} {y} C{x+w*.2:.1f} {y+h*.1:.1f} {m-w*.12:.1f} {y+h*.34:.1f} {m} {y+h*.42:.1f} L{m} {y+h*.62:.1f} C{m-w*.12:.1f} {y+h*.68:.1f} {x+w*.2:.1f} {y+h*.92:.1f} {x} {y+h} Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
    g += f'<path d="M{m} {y+h*.42:.1f} C{m+w*.16:.1f} {y+h*.4:.1f} {x+w*.8:.1f} {y+h*.3:.1f} {x+w*.86:.1f} {y+h*.36:.1f} L{x+w*.78:.1f} {y+h*1.02:.1f} C{m+w*.16:.1f} {y+h*.8:.1f} {m+w*.1:.1f} {y+h*.66:.1f} {m} {y+h*.62:.1f} Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
    return g + f'<ellipse cx="{m:.1f}" cy="{y+h*.52:.1f}" rx="{w*.1:.1f}" ry="{h*.2:.1f}" fill="{c}" stroke="{INK}" stroke-width="2.2"/><path d="M{m-w*.06:.1f} {y+h*.42:.1f} q{w*.06:.1f} {h*.1:.1f} {w*.11:.1f} {h*.18:.1f}" fill="none" stroke="{INK}" stroke-width="1.8"/>'


FRAME, DRAW, SHUT = '#6d4f30', '#e9d3a8', '#b08655'
THING = (RED, BLUE, YELLOW)


def thing(k, x, y, s=1.0):
    """A chalk drawing on a drawer: bun, hat, herring, umbrella, cat, trousers, cup, key, letter, coin or boot."""
    g = dict(bun='<path d="M-14 7 C-16 -11 16 -11 14 7 Z" fill="#dba45c"/><path d="M-6 -4 q6 -5 12 0"/>',
             hat='<path d="M-9 5 V-10 H9 V5 Z" fill="#4b4b52"/><path d="M-16 6 H16"/>',
             herring='<path d="M-15 0 C-8 -9 4 -8 9 0 L16 -7 V7 L9 0 C4 8 -8 9 -15 0 Z" fill="#7fa9b5"/>',
             umbrella=f'<path d="M-15 1 C-13 -15 13 -15 15 1 Z" fill="{RED}"/><path d="M0 1 V11 q0 4 -5 3"/>',
             cat='<path d="M-9 9 C-14 -4 -10 -8 -9 -13 L-3 -8 H3 L9 -13 C10 -8 14 -4 9 9 Z" fill="#3b3a36"/><path d="M-4 -2 h1 M3 -2 h1" stroke="#fff"/>',
             trousers=f'<path d="M-10 -12 H10 L12 12 H3 L0 -3 L-3 12 H-12 Z" fill="{BLUE}"/>',
             cup='<path d="M-9 -8 H7 V4 q0 6 -6 6 h-4 q-6 0 -6 -6 Z" fill="#fff"/><path d="M7 -5 q8 0 6 6 q-2 4 -6 3"/>',
             key=f'<circle cx="-8" cy="0" r="6" fill="{GOLD}"/><path d="M-2 0 H14 V6 M8 0 V5"/>',
             letter='<path d="M-14 -9 H14 V9 H-14 Z" fill="#fff"/><path d="M-14 -9 L0 3 L14 -9"/>',
             coin=f'<circle r="11" fill="{GOLD}"/><path d="M0 -5 V5"/>',
             boot='<path d="M-8 -12 H3 V2 H12 q3 0 3 8 H-8 Z" fill="#8a5a2b"/>')[k]
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})" stroke="{INK}" stroke-width="1.8" fill="none" stroke-linejoin="round" stroke-linecap="round">{g}</g>'


def chest(x, y, w, h, put, gap=6, dark=()):
    """A cabinet with four rows of three drawers; put(i, x, y) draws what is on drawer i, around its middle."""
    g = f'<rect x="{x}" y="{y}" width="{3*w+4*gap}" height="{4*h+5*gap}" rx="6" fill="{WOOD}" stroke="{FRAME}" stroke-width="3"/>'
    for i in range(12):
        u, v = x+gap+(w+gap)*(i % 3), y+gap+(h+gap)*(i//3)
        g += f'<rect x="{u}" y="{v}" width="{w}" height="{h}" rx="3" fill="{SHUT if i in dark else DRAW}" stroke="{FRAME}" stroke-width="1.8"/>{put(i, u+w/2, v+h/2)}<circle cx="{u+w/2}" cy="{v+h-7}" r="4" fill="{GOLD}" stroke="{INK}" stroke-width="1"/>'
    return g


def balls(x, y, alike, r=8, step=22):
    """Three things that are handed out, alike or different."""
    return ''.join(f'<circle cx="{x+step*(i-1)}" cy="{y}" r="{r}" fill="{"#8c8794" if alike else THING[i]}" stroke="{INK}" stroke-width="1.6"/>' for i in range(3))


def trays(x, y, alike, w=26, step=32, load=None):
    """Three places that get something; load says how many things lie in each."""
    g = ''
    for i in range(3):
        u = x+step*(i-1)
        if load: g += ''.join(f'<circle cx="{u+(j-(load[i]-1)/2)*w*.36:.1f}" cy="{y+2}" r="{w*.16:.1f}" fill="{INK}"/>' for j in range(load[i]))
        g += f'<path d="M{u-w/2} {y-9} L{u-w/2+4} {y+10} H{u+w/2-4} L{u+w/2} {y-9}" fill="{"none" if load else "#f7edd4" if alike else THING[i]}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>'
    return g


KINDS = ((False, False), (True, False), (False, True), (True, True))
LOADS = ((2, 0, 1), (1, 0, 1), (1, 2, 1))
NUMBER = {0: 6**3, 1: perm(6, 3), 3: comb(9, 7), 4: comb(10, 4), 5: comb(6, 2), 7: 1, 10: 1}


def page(x, y, s=1.0, turn=0):
    """The page of the sixth flag, with one line in an old hand."""
    g = '<path d="M0 0 H92 V124 L0 124 L4 108 L-3 92 L4 74 L-2 56 L5 38 L-3 20 Z" fill="#f0dfae" stroke="#8a6a3c" stroke-width="1.8"/>'+flag(20, 14, 52, 34, 5)
    g += f'<path d="M14 72 q4 -9 8 0 t8 0 t8 -1 m6 1 q4 -9 8 0 t8 0 t8 0 t8 -1 M14 92 q4 -8 8 0 t8 0 m6 0 q4 -9 8 0 t8 0" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({s})">{g}</g>'


if __name__ == '__main__':
    # ---- 1: the queue
    b = [f'<rect width="800" height="480" fill="{SKY}"/><rect y="400" width="800" height="80" fill="{SEA}"/>', *waves(((40, 440), (180, 462), (330, 436), (730, 420)))]
    b += ['<path d="M0 300 H438 V480 H0 Z" fill="#d9c9a8" stroke="#a08c66" stroke-width="2.5"/>', *(line(0, y, 438, y, '#c4b28c', 1.5) for y in (340, 380, 420, 460))]
    steps = [(438+62*i, 326+26*i) for i in range(6)]
    b += [f'<path d="M{x} {y} H{x+62} V480 H{x} Z" fill="#e3d5b8" stroke="#a08c66" stroke-width="2"/>' for x, y in steps]
    names = ('flags', 'bun', 'hat', 'herring', 'umbrella', 'cat', 'cup', 'key', 'letter', 'coin', 'boot', 'trousers')
    b += [chest(26, 38, 76, 56, lambda i, x, y: thing(names[i], x, y-8, 1.05) if i else ''.join(flag(x-33+22*(j % 3), y-23+17*(j//3), 20, 14, j, 1) for j in range(6)))]
    b += [fendrisk(330, 302, 1.18, -1, 24), person('oliver', 396, 302, 1.1, 1, -34), f'<path d="M428 218 l24 -6 l4 21 l-24 6 Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>']
    b += [baker(470, 328, 1.0, -1), pilot(530, 354, .98, -1), kid('S', 592, 380, 1.05, -1), watch(652, 406, .95, -1, (22, -52)), clerk('C', 716, 432, .95, -1, (22, -48)), brennisk(776, 458, .95, -1)]
    b += [f'<path d="M{x} {y} l18 -4 l3 15 l-18 4 Z" fill="#fff" stroke="{INK}" stroke-width="1.4"/>' for x, y in ((496, 292), (562, 326), (614, 350))]
    save('6-queue.svg', 800, 480, b, 'On the tower stands a cabinet with twelve drawers. On the first one are six flags, and on the others are a bun, a hat, a herring, an umbrella, a cat, a cup, a key, a letter, a coin, a boot and trousers. Fendrisk and Oliver stand beside it, and people with slips of paper wait on the stairs')

    # ---- 2: the cabinet with its numbers
    b = [f'<rect width="784" height="470" fill="{PAPER}"/>']
    b += [trays(338+168*c, 34, True, 34, 42, LOADS[c]) for c in range(3)]
    b += [chest(248, 62, 162, 90, lambda i, x, y: text(x, y+10, NUMBER[i], 46) if i in NUMBER else '', dark=[i for i in range(12) if i not in NUMBER])]
    for r, (a, c) in enumerate(KINDS):
        y = 114+96*r
        b += [balls(56, y, a, 11, 28), f'<path d="M100 {y} h22 m-8 -7 l8 7 l-8 7" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>', trays(184, y, c, 30, 38)]
    save('6-cabinet.svg', 784, 470, b, 'A cabinet with four rows of three drawers. In the first row are the numbers 216 and 120 and a dark drawer, in the second row 36, 210 and 15, and in the third and fourth row there is a 1 in the middle and a dark drawer on each side. Small balls and trays at the left are different or alike, and the trays at the top show how many things may lie in one place')

    # ---- 3: boat number 120
    b = [f'<rect width="800" height="460" fill="{SKY}"/><rect y="330" width="800" height="130" fill="{SEA}"/>', *waves(((30, 420), (150, 446), (420, 436), (560, 440), (330, 352), (500, 372)))]
    b += [f'<path d="M590 460 L604 246 H776 L790 460 Z" fill="#d9c9a8" stroke="#a08c66" stroke-width="2.5"/><path d="M668 340 V318 C668 296 706 296 706 318 V340 Z" fill="{NAVY}" stroke="#a08c66" stroke-width="3"/>', *(line(x1, y, x2, y, '#c4b28c', 1.5) for x1, x2, y in ((600, 780, 286), (597, 784, 362), (594, 787, 410)))]
    b += ['<rect x="580" y="230" width="220" height="18" fill="#c4b28c" stroke="#a08c66" stroke-width="2"/>', '<path d="M636 230 V8 M636 16 H672" stroke="#7a5a3a" stroke-width="8" fill="none"/>', hoist(670, 14, (5, 4, 3), 84, 50, 6, 8, 34), fendrisk(604, 231, 1.0, -1, 35)]
    b += [f'<path d="M566 90 l34 9 l-2 8 l-35 -8 Z" fill="{GOLD}" stroke="{INK}" stroke-width="1.5"/>']
    b += ['<path d="M376 372 V60 M376 70 H412" stroke="#7a5a3a" stroke-width="8" fill="none"/>', line(410, 70, 410, 350, '#8a6a3c', 3), flag(410, 82, 90, 54, 5), flag(410, 142, 90, 54, 4), knotted(410, 202, 90, 54, 0)]
    b += [sort(k, 118+78*i, 400, 1.08, 1) for i, k in enumerate('BDY')] + [person('oliver', 430, 404, 1.12, 1, -60)]
    b += [side(290, 356, 400)] + [f'<path d="M{x} 330 L{x-46} 436" stroke="{FRAME}" stroke-width="5" stroke-linecap="round"/><path d="M{x-40} 422 l-14 30 l12 4 l10 -30 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>' for x in (150, 228, 306)]
    save('6-parade.svg', 800, 460, b, 'A golden boat with four people goes past the tower. On her mast hang the striped flag, the black one and a red one with a knot. On the tower Fendrisk stands with a telescope, and there hang the striped flag, the black one and a white one')

    # ---- 4: the last drawer
    b = ['<rect width="800" height="460" fill="#e9cfae"/><rect y="250" width="800" height="70" fill="#8fb0bd"/><circle cx="676" cy="232" r="34" fill="#f2b45c"/><rect y="250" width="800" height="60" fill="#8fb0bd"/>', *waves(((480, 276), (620, 288), (730, 270), (560, 298)))]
    b += ['<rect y="310" width="800" height="150" fill="#cdbb94"/>', *(line(0, y, 800, y, '#b7a47c', 1.5) for y in (350, 400)), *(line(x, 246, x, 312, '#8a7650', 5) for x in range(330, 800, 78)), line(300, 246, 800, 246, '#8a7650', 7)]
    b += [chest(24, 92, 76, 66, lambda i, x, y: '', dark=(2, 6, 8, 9, 11)), f'<path d="M194 330 L214 366 H298 L270 330 Z" fill="#7a5a3a" stroke="{FRAME}" stroke-width="2.4"/><path d="M214 366 H298 V414 H214 Z" fill="{SHUT}" stroke="{FRAME}" stroke-width="2.4"/><circle cx="256" cy="396" r="5" fill="{GOLD}" stroke="{INK}"/>', page(214, 220, 1.0, -8)]
    b += [fendrisk(444, 430, 1.34, 1, -16), person('oliver', 565, 432, 1.36, -1, 15), person('alice', 662, 434, 1.32, -1), person('abel', 746, 428, 1.26, -1), cat(352, 442, 1)]
    save('6-page.svg', 800, 460, b, 'Evening on the tower. The lowest drawer on the right is pulled out, and an old page with the striped flag and a line of writing stands in it. Fendrisk shakes hands with Oliver. Alice, the professor and the cat look on')

    # ---- the play, before it starts
    b = [f'<rect width="418" height="330" fill="{PAPER}"/>', *(trays(185+92*c, 22, True, 24, 29, LOADS[c]) for c in range(3)), chest(133, 42, 86, 62, lambda i, x, y: text(x, y+8, 6, 34) if i == 3 else '', dark=[i for i in range(12) if i not in NUMBER])]
    for r, (a, c) in enumerate(KINDS): b += [balls(28, 79+68*r, a, 6, 15), f'<path d="M52 {79+68*r} h10 m-4 -4 l4 4 l-4 4" fill="none" stroke="{INK}" stroke-width="2"/>', trays(96, 79+68*r, c, 18, 22)]
    save('play-still.svg', 418, 330, b, 'A cabinet with four rows of three drawers. Balls and trays at the left are different or alike, and the trays at the top show how many things may lie in one place. One drawer has a 6 on it')
