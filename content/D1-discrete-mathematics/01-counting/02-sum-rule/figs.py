"""The pictures of D1 1.2. The ropes are the sets of sums.py: 12 on the left, 9 on the right, 3 on both, and a belt."""
from itertools import product

from kit import GREEN, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text

OIL, HEMP, LONG = '#8f9a3c', '#c9a66b', '#c2410c'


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


def coil(x, y, c=HEMP, seal=False, s=1.0):
    """A coil of rope that lies on a shelf, seen from the front."""
    g = ''.join(f'<ellipse cx="0" cy="{-6-7*i}" rx="21" ry="6.5" fill="{c}" stroke="#6d4f30" stroke-width="1.2"/>' for i in range(3))
    g += '<ellipse cx="0" cy="-21" rx="9" ry="2.6" fill="#5a4632"/>' + seal*f'<circle cx="19" cy="-12" r="5.5" fill="{RED}" stroke="{INK}"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def dallisk(x, y, s=1.0, look=1):
    """The ropemaker: large, calm, in a blue smock, on a coil of rope."""
    seat = ''.join(f'<ellipse cx="0" cy="{-8-9*i}" rx="40" ry="11" fill="{HEMP}" stroke="#6d4f30" stroke-width="1.3"/>' for i in range(3))
    g = person(('clara', dict(h=134, coat='#4a6a8a', hair='#8d5a35')), 0, 0, 1.12, 1, -48)
    bulk = '<path d="M-20 -106 C-46 -88 -48 -44 -40 -16 H44 C50 -48 42 -90 20 -106 Z" fill="#4a6a8a"/>'
    front = g[g.index('<line x1="7"'):]
    front = front[:front.index('<circle cx="0"')]
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{seat}{g}{bulk}<g transform="scale(1.12)">{front}</g></g>'


def room(w=760, h=350):
    return [f'<rect width="{w}" height="{h}" fill="#efe3cd"/><rect y="{h-46}" width="{w}" height="46" fill="#b9966b"/>', *(line(0, y, w, y, '#dfcfb2', 1.5) for y in range(60, h-50, 60))]


LEFT = list(product((92, 162), (48, 98, 148, 198, 248, 296)))            # twelve places
RIGHT = [(92, 470), (92, 526), (92, 582), (92, 638), (92, 694), (162, 470), (162, 526), (162, 582), (162, 638)]
BOTH = [(LEFT[9], RIGHT[5]), (LEFT[10], RIGHT[6]), (LEFT[11], RIGHT[7])]  # the three long ropes


def store(show):
    """The two shelves and the wall. With show, the three long ropes are red and one sees how they go through the hole."""
    b = room()
    for x, w in ((12, 318), (440, 286)):
        b += [f'<rect x="{x}" y="{y}" width="{w}" height="9" fill="{WOOD}" stroke="#6d4f30"/>' for y in (92, 162)]
        b += [f'<rect x="{x+d}" y="52" width="8" height="252" fill="{WOOD}" stroke="#6d4f30"/>' for d in (0, w-8)]
    b += ['<path d="M364 0 H396 V304 H394 C394 262 366 262 366 304 H364 Z" fill="#a8845a" stroke="#6d4f30" stroke-width="1.5"/>', *(line(365, y, 395, y, '#8a6a48', 1.2) for y in range(30, 260, 38))]
    reds = {p for pair in BOTH for p in pair} if show else set()
    if show:
        for k, ((_, x1), (_, x2)) in enumerate(BOTH):
            y = 288+7*k
            b += [f'<path d="M{x1} 150 V{y-14} Q{x1} {y} {x1+14} {y} H{x2-14} Q{x2} {y} {x2} {y-14} V150" fill="none" stroke="{LONG}" stroke-width="4"/>']
    b += [coil(x, y, '#e8a184' if (y, x) in reds else HEMP) for y, x in LEFT + RIGHT]
    return b


SLEEPER = (f'<path d="M414 296 C442 300 446 286 462 292" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/><ellipse cx="380" cy="293" rx="42" ry="12" fill="{INK}"/>'
           f'<circle cx="336" cy="291" r="13" fill="{INK}"/><path d="M325 284 L324 270 L334 279 Z M338 279 L346 269 L348 285 Z" fill="{INK}"/><path d="M326 291 q3 3 6 0" fill="none" stroke="{PAPER}" stroke-width="1.6"/>')
# ---- 1: the store; 2: the three long ropes
b = store(False) + [person('alice', 90, 332, 1.05, -1, 40), person('oliver', 670, 332, 1.05, 1, 46), SLEEPER]
save('2-store.svg', 760, 350, b, 'A store with a wall in the middle. On the left are twelve coils of rope and Alice, on the right nine coils and Oliver. A black cat sleeps in a hole at the bottom of the wall, with its head on the left and its tail on the right')
b = store(True) + [person('alice', 90, 332, 1.05, 1, 30), person('oliver', 690, 332, 1.05, -1, 8), cat(236, 336, .7)]
save('2-hole.svg', 760, 350, b, 'The same store. Three coils on the left and three coils on the right are red, and three red ropes go from the left ones through the hole in the wall to the right ones')

# ---- 3: two rings
b = ['<circle cx="225" cy="150" r="134" fill="#d9a41c" fill-opacity=".16" stroke="#a87c10" stroke-width="3"/>', '<circle cx="405" cy="150" r="118" fill="#2f6f8f" fill-opacity=".16" stroke="#2f6f8f" stroke-width="3"/>']
b += [coil(x, y, s=.86) for x, y in product((142, 188, 234), (104, 162, 220))]
b += [coil(x, y, '#e8a184', s=.86) for x, y in ((323, 118), (323, 162), (323, 206))]
b += [coil(x, y, s=.86) for x, y in product((424, 470), (104, 162, 220))]
b += [text(130, 40, 12, 24, '#8a6408'), text(500, 46, 9, 24, '#2f6f8f'), text(188, 330, 9, 24), text(323, 330, 3, 24, RED), text(447, 330, 6, 24), text(250, 330, '+', 22), text(385, 330, '+', 22), text(535, 330, '= 18', 24)]
b += [line(188, 246, 188, 306, SOFT, 1.2, 'stroke-dasharray="3 4"'), line(323, 246, 323, 306, SOFT, 1.2, 'stroke-dasharray="3 4"'), line(447, 246, 447, 306, SOFT, 1.2, 'stroke-dasharray="3 4"')]
save('2-rings.svg', 600, 348, b, 'Two rings that overlap. Nine ropes lie only in the left ring, three lie in both and six only in the right one. Below stands 9 + 3 + 6 = 18')

# ---- 4: the seals and the belt
b = room(760, 330) + [f'<rect x="20" y="76" width="720" height="9" fill="{WOOD}" stroke="#6d4f30"/>']
b += [coil(48+39*i, 76, '#e8a184' if i in (9, 10, 11) else HEMP, True, .78) for i in range(18)]
b += [dallisk(120, 312, .96), person('oliver', 390, 312, 1.08, 1, 24), brennisk(520, 312, 1.3, 1, -30), cat(590, 312, .9, look=-1), person('alice', 280, 312, 1.08, 1, -40), person('abel', 690, 312, 1.0, -1)]
save('2-belt.svg', 760, 330, b, 'A long shelf with eighteen coils, each with one red seal. Brennisk wears a rope as a belt, and a red seal hangs from its end. The cat looks at it. Oliver points; Dallisk sits on a coil')

# ---- the still picture of the play
X, Y, D = 104, 24, 70
b = [f'<rect x="{X-14}" y="{Y-14}" width="{3*D+28}" height="{3*D+28}" rx="4" fill="{WOOD}"/>', *(f'<rect x="{X+D*i}" y="{Y+D*j}" width="{D}" height="{D}" fill="#dcebf0" stroke="#6d4f30" stroke-width="4"/>' for i, j in product(range(3), range(3)))]
b += [f'<path d="M{X+D} {Y} L{X+3*D} {Y+D} L{X+2*D} {Y+3*D} L{X} {Y+2*D} Z" fill="{RED}" fill-opacity=".16" stroke="{RED}" stroke-width="4"/>', f'<rect x="{X}" y="{Y+D}" width="{2*D}" height="{2*D}" fill="{GREEN}" fill-opacity=".16" stroke="{GREEN}" stroke-width="4"/>']
b += [f'<circle cx="{X+D*i}" cy="{Y+D*j}" r="6" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>' for i, j in product(range(4), range(4))]
save('play-still.svg', 418, 260, b, 'A window with nine panes and a dot on each of its sixteen corners. One square with upright sides and one tilted square are drawn on it')
