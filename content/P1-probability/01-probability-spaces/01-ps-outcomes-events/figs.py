"""The pictures of P1 1.1: the ship in the fog, the 36 squares, four questions and the list for tonight."""
from kit import BLUE, GREEN, INK, RED, SOFT, WOOD, arrow, cat, line, person, save, text
from sums import ALL, seven, six

VIOLET, GREY, LAMP, FOG = '#7c3aed', '#8b8f98', '#f5cf5b', '#d9dbe0'
PIPS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, 1), (-1, 1), (1, -1)],
        5: [(-1, -1), (1, 1), (-1, 1), (1, -1), (0, 0)], 6: [(-1, -1), (1, 1), (-1, 1), (1, -1), (-1, 0), (1, 0)]}


def die(x, y, n, c, s=30):
    """A die with its middle at (x, y)."""
    return f'<rect x="{x-s/2:.1f}" y="{y-s/2:.1f}" width="{s}" height="{s}" rx="{s*.18:.1f}" fill="{c}" stroke="{INK}" stroke-width="1.2"/>' + \
        ''.join(f'<circle cx="{x+u*s*.26:.1f}" cy="{y+v*s*.26:.1f}" r="{s*.085:.1f}" fill="#fff"/>' for u, v in PIPS[n])


def fog(x, y, w, h, o=.8):
    return ''.join(f'<ellipse cx="{x+u*w:.1f}" cy="{y+v*h:.1f}" rx="{r*w:.1f}" ry="{.32*h:.1f}" fill="{FOG}" opacity="{o}"/>'
                   for u, v, r in ((.12, .5, .2), (.36, .32, .24), (.62, .6, .28), (.88, .4, .2), (.3, .75, .3), (.75, .8, .3)))


def lamp(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><circle r="46" fill="{LAMP}" opacity=".22"/><circle r="28" fill="{LAMP}" opacity=".35"/>'
            f'<path d="M-9 -14 H9 L12 12 H-12 Z" fill="{LAMP}" stroke="{INK}" stroke-width="2"/><path d="M-6 -14 C-6 -26 6 -26 6 -14 M-14 13 H14" fill="none" stroke="{INK}" stroke-width="2.4"/></g>')


def place(k, x, y, s=1.0):
    """The small sign of a place: garden, tea house, kite loft, orchard, ferry."""
    g = {'G': f'<ellipse cx="0" cy="12" rx="22" ry="7" fill="{GREEN}"/>' + ''.join(f'<path d="M{u} 10 V{v}" stroke="{GREEN}" stroke-width="2.4"/><circle cx="{u}" cy="{v}" r="5" fill="{c}"/>'
                                                                                 for u, v, c in ((-12, -4, VIOLET), (0, -12, LAMP), (12, -3, RED))),
         'T': f'<path d="M-15 -6 H13 C13 10 8 16 -1 16 C-10 16 -15 10 -15 -6 Z" fill="#fff" stroke="{INK}" stroke-width="2"/><path d="M13 -2 C23 -3 21 9 10 8" fill="none" stroke="{INK}" stroke-width="2.4"/>'
              f'<path d="M-6 -11 q-4 -5 0 -9 M4 -11 q-4 -5 0 -9" fill="none" stroke="{GREY}" stroke-width="2"/>',
         'K': f'<path d="M4 -20 L18 -4 L4 14 L-10 -4 Z" fill="{VIOLET}" stroke="{INK}" stroke-width="1.6"/><path d="M4 -20 V14 M-10 -4 H18" stroke="#fff" stroke-width="1.4"/><path d="M4 14 q-10 2 -8 8 t-12 2" fill="none" stroke="{INK}" stroke-width="1.6"/>',
         'O': f'<path d="M0 18 V2" stroke="{WOOD}" stroke-width="6"/><circle cx="0" cy="-5" r="15" fill="{GREEN}"/>' + ''.join(f'<circle cx="{u}" cy="{v}" r="3.6" fill="{RED}"/>' for u, v in ((-7, -7), (3, -12), (7, 0), (-3, 3))),
         'F': f'<path d="M-22 4 H22 L14 15 H-14 Z" fill="{BLUE}" stroke="{INK}" stroke-width="1.4"/><rect x="-9" y="-8" width="18" height="12" fill="#fff" stroke="{INK}" stroke-width="1.4"/><path d="M-24 20 q6 -5 12 0 t12 0 t12 0 t12 0" fill="none" stroke="{GREY}" stroke-width="2"/>'}[k]
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def grid(x, y, s, colour, w=1):
    """The 36 squares: the grey die gives the row and the violet one the column. colour(square) is the fill."""
    return [f'<rect x="{x+(v-1)*s:.1f}" y="{y+(g-1)*s:.1f}" width="{s}" height="{s}" fill="{colour((g, v))}" stroke="{INK}" stroke-width="{w}"/>' for g, v in sorted(ALL)]


# ---- 1: the ship in the fog
b = ['<rect width="720" height="330" fill="#c9ccd3"/>', '<rect y="236" width="720" height="94" fill="#aeb6c0"/>']
b += ['<path d="M470 330 V252 H720 V330 Z" fill="#9a8f82"/>', f'<path d="M470 252 H720" stroke="{INK}" stroke-width="3"/>']
b += [line(x, 252, x, 330, '#7d7368', 2) for x in (510, 560, 610, 660)]
b += [f'<path d="M560 252 V120 L636 78 L720 112 V252 Z" fill="#8f929c" opacity=".55"/><rect x="600" y="150" width="46" height="60" fill="{LAMP}" opacity=".6"/>', lamp(622, 176, .9)]
b += [f'<path d="M40 214 H438 L400 296 H92 Z" fill="#5a4a42" stroke="{INK}" stroke-width="2"/>', line(60, 180, 440, 180, WOOD, 6)]
b += [line(x, 180, x, 214, WOOD, 5) for x in (70, 150, 230, 310, 390, 434)]
b += [line(250, 214, 250, 20, '#6d5a48', 9), fog(120, -20, 300, 130, .75)]
b += [person(('bernard', dict(coat='#3f4c63')), 128, 236, 1.05, 1, 18), f'<path d="M108 100 C106 80 146 80 148 99 L156 101 L106 103 Z" fill="#3f4c63" stroke="{INK}"/>']
b += [fog(60, 150, 160, 90, .93)]
b += [person('abel', 236, 214, .92, 1), person('oliver', 316, 214, .95, 1, -10), person('alice', 370, 214, .95, 1)]
b += [f'<rect x="272" y="190" width="38" height="25" rx="4" fill="#7a4a2b" stroke="{INK}"/><path d="M284 190 q7 -9 14 0" fill="none" stroke="{INK}" stroke-width="2.4"/>']
b += [f'<path d="M430 214 L506 251" stroke="{WOOD}" stroke-width="7"/>', cat(536, 251, .72)]
b += [fog(20, 240, 480, 90, .7), fog(560, 210, 200, 90, .6), fog(420, 20, 330, 90, .6)]
save('1-ship.svg', 720, 330, b, 'A ship in the fog beside a landing, and a black cat that has already gone ashore')

# ---- 2: the 36 squares
X, Y, S = 232, 62, 42
both = seven & six
fill = {**{p: '#fffdf7' for p in ALL}, **{p: '#c3c6cd' for p in seven}, **{p: '#cdb7f7' for p in six}}
b = grid(X, Y, S, fill.get)
b += [f'<path d="M{X+5*S} {Y} h{S} v{S} Z" fill="#c3c6cd"/>', f'<rect x="{X+5*S}" y="{Y}" width="{S}" height="{S}" fill="none" stroke="{RED}" stroke-width="4"/>']
b += [die(X + S * (n - .5), Y - 24, n, VIOLET, 28) for n in range(1, 7)] + [die(X - 24, Y + S * (n - .5), n, GREY, 28) for n in range(1, 7)]
b += [person('alice', 96, 322, 1.35, 1, 26), person('oliver', 620, 322, 1.3, -1, 12)]
save('1-squares.svg', 700, 336, b, 'Six rows for the grey die, six columns for the violet die, and two questions that share one corner square')

# ---- 3: four questions
b = []
for i, (name, heap) in enumerate((('6', seven), ('6', six), ('11', seven | six), ('25', ALL - seven - six))):
    x = 26 + i * 178
    b += grid(x, 24, 24, lambda p, h=heap: VIOLET if p in h else '#fffdf7', .8) + [text(x + 72, 200, name, 24)]
save('1-questions.svg', 724, 218, b, 'The heaps of four questions with 6, 6, 11 and 25 squares')

# ---- 4: the form
b = ['<rect width="720" height="360" fill="#ece6d8"/>', '<rect x="190" y="18" width="330" height="322" fill="#fff" stroke="#b9b2a2" stroke-width="2"/>']
b += [line(200, 58, 510, 58, INK, 2), line(420, 30, 420, 330, INK, 2), text(464, 48, '?', 20, RED)]
for i, k in enumerate('GTKOF'):
    y = 86 + i * 53
    b += [place(k, 236, y, 1.05), line(276, y + 10, 400, y + 10, SOFT, 2), line(200, y + 27, 510, y + 27, '#c9c2b2', 1)]
    b += [f'<path d="M282 {y+4} q8 -10 14 0 t16 -2 t14 3 t18 -4 t14 3 t20 -2" fill="none" stroke="{BLUE}" stroke-width="2.4"/>']
b += [f'<path d="M548 300 L640 250" stroke="{RED}" stroke-width="9" stroke-linecap="round"/><path d="M548 300 l12 -1 l-6 -9 Z" fill="{INK}"/>']
b += [die(70, 250, 4, GREY, 44), die(126, 286, 3, VIOLET, 44), lamp(94, 96, 1.2), cat(628, 200, 1.0, look=-1), line(590, 201, 666, 201, WOOD, 5)]
save('1-form.svg', 720, 360, b, 'A form with five lines, one for each place, and an empty column at the right')

# ---- the still of the play
b = grid(150, 52, 38, lambda p: '#cdb7f7' if p in seven and p != (3, 4) else '#fffdf7')
b += [die(150 + 38 * (n - .5), 30, n, VIOLET, 26) for n in range(1, 7)] + [die(126, 52 + 38 * (n - .5), n, GREY, 26) for n in range(1, 7)]
b += [arrow(420, 210, 296, 148, RED, 3, 12), die(450, 110, 3, GREY, 48), die(510, 134, 4, VIOLET, 48), cat(470, 280, .8, look=-1)]
save('play-still.svg', 560, 296, b, 'The board of the play with five marked squares, and one that is still missing')
