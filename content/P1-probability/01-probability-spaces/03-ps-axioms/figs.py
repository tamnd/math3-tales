"""The pictures of P1 1.3: the scales, the cabinet with sixteen drawers, and the form of the gentleman."""
from kit import GOLD, INK, RED, SOFT, WOOD, arrow, cat, line, person, save, text

VIOLET, GREY, LAMP, FOG = '#7c3aed', '#8b8f98', '#f5cf5b', '#d9dbe0'


def officer(x, y, s=1.0, look=1, arm=None):
    return person(('officer', dict(coat='#74757f', hair='#5b3f2c')), x, y, s, look, arm)


def brass(x, y, w, h, s=''):
    """A brass weight that stands on (x, y)."""
    return (f'<rect x="{x-w*.18:.1f}" y="{y-h-7:.1f}" width="{w*.36:.1f}" height="9" rx="3" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/>'
            f'<rect x="{x-w/2:.1f}" y="{y-h:.1f}" width="{w}" height="{h}" rx="4" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>' + (text(x, y - h * .3, s, h * .5, '#fff') if s else ''))


def bell(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -26 V-18 M-20 14 C-14 6 -15 -18 0 -18 C15 -18 14 6 20 14 Z" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><circle cy="18" r="5" fill="{INK}"/></g>'


def ship(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-20 4 H20 L13 15 H-13 Z" fill="#5a4a42" stroke="{INK}" stroke-width="1.4"/><path d="M0 4 V-18 L14 0 H0 M-3 0 H-13 L-3 -14 Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/></g>'


def bread(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-20 10 C-24 -12 24 -12 20 10 Z" fill="#c98f4a" stroke="{INK}" stroke-width="1.6"/><path d="M-9 -4 l4 7 M0 -6 l4 8 M9 -4 l4 7" stroke="{INK}" stroke-width="1.4"/></g>'


def fields(x, y, s, on, w=1.2):
    """Four fields in a square: the bit 1 is ship and bread, 2 only the bread, 4 only the ship, 8 no bell."""
    return ''.join(f'<rect x="{x+(k%2)*s:.1f}" y="{y+(k//2)*s:.1f}" width="{s}" height="{s}" fill="{VIOLET if on >> k & 1 else "#fff"}" stroke="{INK}" stroke-width="{w}"/>' for k in range(4))


ORDER = sorted(range(16), key=lambda m: (bin(m).count('1'), m))

# ---- 1: the scales
b = ['<rect width="720" height="380" fill="#ece6d8"/>', '<rect y="316" width="720" height="64" fill="#a98a66"/>', f'<path d="M0 316 H720" stroke="{INK}" stroke-width="2"/>']
b += [f'<rect x="392" y="22" width="150" height="104" fill="#fff" stroke="{WOOD}" stroke-width="7"/>'] + [line(410, y, u, y, GREY, 3) for y, u in ((48, 500), (74, 490), (98, 524), (110, 470))]
b += [f'<path d="M300 316 L306 120 H314 L320 316 Z" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><path d="M270 316 H350 V304 H270 Z" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', line(180, 176, 440, 84, INK, 7), f'<circle cx="310" cy="130" r="9" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>']
b += [line(180, 176, 116, 292, GREY, 2), line(180, 176, 244, 292, GREY, 2), line(440, 84, 380, 200, GREY, 2), line(440, 84, 500, 200, GREY, 2)]
b += [f'<path d="M100 292 H260 C250 314 110 314 100 292 Z" fill="{SOFT}" stroke="{INK}" stroke-width="2"/><path d="M366 200 H514 C504 222 376 222 366 200 Z" fill="{SOFT}" stroke="{INK}" stroke-width="2"/>']
b += [brass(122, 292, 26, 24, '3'), brass(156, 292, 30, 30, '4'), brass(194, 292, 36, 38, '5'), brass(232, 292, 30, 30, '4'), brass(440, 200, 60, 62, '1')]
b += [officer(570, 316, 1.25, -1, 30), person('oliver', 668, 366, 1.12, -1), cat(50, 316, .9)]
save('3-scales.svg', 720, 380, b, 'A pair of scales: four heaps of weights with 3, 4, 5 and 4 tenths go down, and one weight with a 1 goes up')

# ---- 2: the bells and the cabinet
b = ['<rect width="720" height="400" fill="#e4dccb"/>', '<rect y="362" width="720" height="38" fill="#b9a786"/>']
b += [bell(120, 60, 1.35), bell(230, 64, .85), ship(120, 118), bread(230, 118, .8), line(120, 25, 120, 6, INK, 2), line(230, 42, 230, 6, INK, 2)]
b += [ship(150, 160, .7), f'<g opacity=".28">{ship(212, 160, .7)}</g>', line(196, 174, 228, 144, RED, 3), bread(98, 204, .6), f'<g opacity=".28">{bread(98, 262, .6)}</g>', line(84, 274, 112, 246, RED, 3), fields(122, 178, 59, 1, 2)]
b += [person('oliver', 60, 384, .84, 1, 40), person('alice', 268, 384, .84, 1, 34)]
b += [f'<rect x="330" y="20" width="366" height="346" fill="{WOOD}" stroke="{INK}" stroke-width="3"/>']
for i, m in enumerate(ORDER):
    x, y = 342 + (i % 4) * 87, 32 + (i // 4) * 82
    b += [f'<rect x="{x}" y="{y}" width="81" height="75" rx="3" fill="#caa777" stroke="{INK}" stroke-width="1.6"/>', fields(x + 20.5, y + 8, 20, m), f'<circle cx="{x+40.5}" cy="{y+61}" r="5" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/>']
save('3-cabinet.svg', 720, 400, b, 'Two bells, one for a ship and one for bread, four fields, and a cabinet with sixteen drawers')

# ---- 3: the form of the gentleman
b = ['<rect width="720" height="340" fill="#ece6d8"/>', '<rect y="290" width="720" height="50" fill="#cdbfa6"/>']
G = ('edmund', dict(coat='#39424e', hair='#b9b5ab', legs='#2d2d33', h=142))
b += [f'<rect x="30" y="238" width="170" height="13" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', line(48, 251, 48, 300, WOOD, 9), line(182, 251, 182, 300, WOOD, 9), text(116, 282, '3', 30, GREY)]
b += [person(G, 250, 312, 1.2, 1, 12), '<ellipse cx="308" cy="196" rx="25" ry="6" fill="#2d2d33"/><path d="M292 194 C292 172 324 172 324 194 Z" fill="#2d2d33"/>']
b += ['<rect x="372" y="16" width="190" height="290" fill="#fff" stroke="#b9b2a2" stroke-width="2" transform="rotate(1.5 467 160)"/>', line(470, 30, 470, 292, INK, 1.6)]
for i, u in enumerate(('1', '2', '3')): b += [text(422, 52 + i * 32, u, 21), text(516, 52 + i * 32, '0', 21)]
b += [f'<circle cx="{x}" cy="{y}" r="2.6" fill="{INK}"/>' for x in (422, 516) for y in (138, 150, 162)] + [text(422, 194, '4017', 21), text(516, 194, '0', 21)]
b += [f'<circle cx="{x}" cy="{y}" r="2.6" fill="{INK}"/>' for x in (422, 516) for y in (212, 224, 236)] + [line(384, 250, 552, 250, INK, 2), text(516, 280, '1', 24, RED)]
b += [f'<path d="M534 44 C548 80 548 150 534 190" fill="none" stroke="{VIOLET}" stroke-width="2.6"/>', text(566, 126, '0', 24, VIOLET, 'start'), person('oliver', 650, 312, 1.15, -1, 40), arrow(582, 234, 548, 268, RED, 2.6)]
save('3-gentleman.svg', 720, 340, b, 'The gentleman and his form: each line has a nought, the first 4017 lines have the sum nought, and at the end stands a one')

# ---- the still of the play
b = [ship(112, 28, .8), f'<g opacity=".28">{ship(188, 28, .8)}</g>', line(170, 42, 206, 10, RED, 3), bread(44, 92, .8), f'<g opacity=".28">{bread(44, 164, .8)}</g>', line(26, 178, 62, 146, RED, 3), fields(76, 56, 72, 6, 2)]
for i, m in enumerate(ORDER):
    x, y = 270 + (i % 4) * 58, 14 + (i // 4) * 50
    b += [f'<rect x="{x}" y="{y}" width="52" height="44" rx="3" fill="{LAMP if m == 6 else "#caa777"}" stroke="{INK}" stroke-width="{2.6 if m == 6 else 1.2}"/>', fields(x + 12, y + 8, 14, m, .9)]
save('play-still.svg', 520, 222, b, 'Four fields of which two are violet, and the drawer in the cabinet that belongs to them')
