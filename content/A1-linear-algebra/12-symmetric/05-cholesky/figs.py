"""The pictures of A1 12.5: the kiln with three floors, the mould and the table, the two staircases, the chain of hands."""
from kit import *

UMBER = ('clara', dict(coat='#a8492e', hair='#2f2320'))
FRED = ('bernard', dict(coat='#5f7480', hair='#8d8a86'))
CLAY, CLAY2, BRICK, IRON = '#c9825b', '#a9643f', '#b5674a', '#4a4a50'


def pot(x, y, s=1.0):
    """A flower pot; (x, y) is the middle of its foot."""
    return f'<path d="M{x-8*s:.1f} {y:.1f} L{x-12*s:.1f} {y-18*s:.1f} L{x+12*s:.1f} {y-18*s:.1f} L{x+8*s:.1f} {y:.1f} Z M{x-14*s:.1f} {y-18*s:.1f} h{28*s:.1f} v{-6*s:.1f} h{-28*s:.1f} Z" fill="{CLAY}" stroke="{INK}" stroke-width="{1.5*s:.2f}" stroke-linejoin="round"/>'


def stack(x, y, n, s=1.0):
    return ''.join(pot(x, y - 8 * s * i, s) for i in range(n))


def spring(x, y1, y2, c=IRON, n=9, w=6):
    p = [(x, y1)] + [(x + (w if i % 2 else -w), y1 + (y2 - y1) * (i + .5) / n) for i in range(n)] + [(x, y2)]
    return f'<polyline points="{" ".join(f"{u:.1f},{v:.1f}" for u, v in p)}" fill="none" stroke="{c}" stroke-width="2.2" stroke-linejoin="round"/>'


# ---- 1. the kiln, cut open
b = ['<rect width="760" height="470" fill="#f1e6d2"/><rect y="424" width="760" height="46" fill="#cdb48d"/>']
b += [f'<path d="M130 424 L130 120 C130 46 230 26 310 26 L310 0 L390 0 L390 26 C470 26 570 46 570 120 L570 424 Z" fill="{BRICK}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>', '<path d="M176 424 L176 130 C176 84 260 66 350 66 C440 66 524 84 524 130 L524 424 Z" fill="#5a4038"/>']
for y in range(150, 424, 34): b += [line(132, y, 174, y, '#8f4b34', 1.6), line(526, y, 568, y, '#8f4b34', 1.6)]
b += [f'<rect x="180" y="92" width="340" height="12" fill="{IRON}" stroke="{INK}" stroke-width="1.6"/>']
for i, (y, sink) in enumerate(((360, 24), (274, 12), (188, 12))):
    x = 206 + 22 * i
    b += [spring(x, 104, y + sink - 12, '#c9c5ba'), spring(700 - x, 104, y + sink - 12, '#c9c5ba')]
    b += [f'<rect x="176" y="{y-12}" width="348" height="9" fill="none" stroke="#a89a8e" stroke-width="1.6" stroke-dasharray="5 5"/>', f'<rect x="176" y="{y-12+sink}" width="348" height="9" fill="{IRON}" stroke="{INK}" stroke-width="1.4"/>']
    m = y + 26
    b += [f'<rect x="524" y="{m}" width="46" height="26" fill="#f1e6d2" stroke="{INK}" stroke-width="1.6"/>', line(508, m - 1, 522, m - 1, GOLD, 4)]
    b += [arrow(626, y - 8, 626, y - 8 + sink * 1.5 + 6, RED, 4, 12), text(600, y + 14, str(sink // 6), 28, RED)]
b += [stack(x, 371, 4, .95) for x in (290, 322, 354, 386, 418)]
b += [text(66, 312, '100', 28, CLAY2), arrow(96, 308, 266, 352, CLAY2, 4, 13)]
b += [person(UMBER, 712, 456, 1.1, -1, -30), person('alice', 58, 456, 1.0, 1, 40)]
save('1-kiln.svg', 760, 470, b, 'A brick kiln, cut open. Three iron floors hang on springs from one beam. A hundred pots stand on the lowest floor. The lowest floor has gone down by 4, the middle floor by 2 and the top floor by 2. In the wall beside each floor are a golden mark and a hole for the smoke')

# ---- 2. the mould and the table
b = []
for s, x in ((1, 96), (-1, 224)):
    b += [f'<g transform="translate({x} 40) scale({s} 1)"><path d="M-58 0 H52 V30 H34 V44 L20 150 H52 V180 H-58 Z" fill="#e9e4d8" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/><path d="M52 30 H34 V44 L20 150 H52" fill="none" stroke="{CLAY2}" stroke-width="5"/></g>']
b += [line(160, 20, 160, 240, BLUE, 2, 'stroke-dasharray="7 7"')]
b += [f'<g transform="translate(160 312)">{pot(0, 0, 2.4)}</g>']


def grid(ox, oy, rows, colour, S=52):
    out = []
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            full = v != 0
            out += [f'<rect x="{ox+S*j}" y="{oy+S*i}" width="{S}" height="{S}" fill="{colour(i, j) if full else PAPER}" stroke="{INK if full else SOFT}" stroke-width="{2 if full else 1.2}"/>', text(ox + S * j + S / 2, oy + S * i + 35, str(v), 26, INK if full else '#b5afa0')]
    return out


HALF, MIRROR = '#cfe0f2', '#f3d5c4'
b += grid(470, 26, ((4, 2, 2), (2, 5, 3), (2, 3, 6)), lambda i, j: '#ece3cc' if i == j else HALF if i > j else MIRROR)
b += [line(442, -2, 466, 22, BLUE, 2.4, 'stroke-dasharray="7 7"'), line(630, 186, 656, 212, BLUE, 2.4, 'stroke-dasharray="7 7"')]
b += grid(370, 226, ((2, 0, 0), (1, 2, 0), (1, 1, 2)), lambda i, j: HALF) + grid(570, 226, ((2, 1, 1), (0, 2, 1), (0, 0, 2)), lambda i, j: MIRROR)
save('2-mould.svg', 760, 400, b, 'On the left the plaster mould in two halves, each the mirror picture of the other, and below it a flower pot. On the right the table 4 2 2, 2 5 3, 2 3 6 with a mirror line, and below it its two halves: 2 0 0, 1 2 0, 1 1 2 and the mirror picture of this')

# ---- 3. the two staircases
b = []
for i, y in enumerate((15, 8, 4)):
    x0, top = 40 + 110 * i, 110 + 74 * i
    b += [f'<rect x="{x0}" y="{top}" width="110" height="{370-top}" fill="#cfe0f2" stroke="{INK}" stroke-width="2"/>', f'<circle cx="{x0+55}" cy="{top+34}" r="22" fill="{PAPER}" stroke="{BLUE}" stroke-width="3"/>', text(x0 + 55, top + 42, str(y), 24, BLUE)]
b += [f'<rect x="370" y="332" width="70" height="38" fill="#ece3cc" stroke="{INK}" stroke-width="2"/>']
for i, v in enumerate((2, 3, 5)):
    x0, top = 440 + 110 * i, 258 - 74 * i
    b += [f'<rect x="{x0}" y="{top}" width="110" height="{370-top}" fill="#f3d5c4" stroke="{INK}" stroke-width="2"/>', f'<circle cx="{x0+55}" cy="{top+34}" r="22" fill="{PAPER}" stroke="{RED}" stroke-width="3"/>', text(x0 + 55, top + 42, str(v), 24, RED)]
b += [person('oliver', 95, 110, .72, 1, 20), person('oliver', 715, 110, .72, -1, 60), cat(405, 332, .8)]
b += [arrow(160, 60, 330, 172, BLUE, 4, 14), arrow(480, 172, 650, 60, RED, 4, 14)]
save('3-stairs.svg', 810, 390, b, 'Two staircases side by side, like a picture and its mirror picture. The left one goes down with the numbers 15, 8 and 4. A cat sits on the landing in the middle. The right one goes up with the numbers 2, 3 and 5')

# ---- 4. the chain
b = ['<rect width="800" height="420" fill="#3b4663"/><rect y="350" width="800" height="70" fill="#6d6656"/><circle cx="400" cy="58" r="22" fill="#f3e7c4"/><circle cx="391" cy="52" r="20" fill="#3b4663"/>']
b += [f'<circle cx="{x}" cy="{y}" r="1.8" fill="#f3e7c4"/>' for x, y in ((250, 40), (300, 96), (340, 34), (470, 88), (500, 30), (450, 130))]
b += [f'<path d="M0 350 L0 120 L110 74 L220 120 L220 350 Z" fill="#8d6b43" stroke="{INK}" stroke-width="2.5"/><rect x="34" y="160" width="152" height="190" fill="#f1dfae"/>'] + [line(x, 112, x, 158, '#6f5434', 2) for x in (30, 70, 110, 150, 190)]
b += [stack(60, 350, 9), stack(94, 350, 7)]
b += [f'<path d="M800 350 L800 60 L590 60 C560 80 548 110 548 150 L548 350 Z" fill="{BRICK}" stroke="{INK}" stroke-width="2.5"/><path d="M616 350 L616 170 C616 134 744 134 744 170 L744 350 Z" fill="#f1cf7d" stroke="{INK}" stroke-width="2.5"/>']
b += [f'<rect x="616" y="{y}" width="128" height="7" fill="{IRON}"/>' for y in (216, 284)] + [stack(x, 283, 4, .8) for x in (640, 664)] + [stack(x, 350, 5, .8) for x in (640, 664)]
b += [person('oliver', 150, 372, 1.08, 1, 10), person('alice', 330, 382, 1.08, 1, 14), person(UMBER, 480, 380, 1.12, 1, 20)]
b += [stack(208, 288, 5, .8), stack(388, 308, 5, .8), stack(546, 276, 5, .8)]
b += [line(712, 350, 712, 226, WOOD, 4), line(736, 350, 736, 226, WOOD, 4)] + [line(712, y, 736, y, WOOD, 3) for y in (244, 268, 292, 316, 340)]
b += [person(FRED, 700, 350, .84, -1, 10)]
b += [pot(238, 402, 1.35), f'<circle cx="238" cy="352" r="15" fill="{INK}"/><path d="M227 344 L226 326 L236 338 Z M240 338 L250 326 L249 344 Z" fill="{INK}"/><circle cx="233" cy="351" r="2" fill="{PAPER}"/><circle cx="244" cy="351" r="2" fill="{PAPER}"/><path d="M256 396 C282 398 284 376 272 370" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>']
save('4-chain.svg', 800, 420, b, 'At night. Oliver stands in the door of a shed full of flower pots, then come Alice and Umber, and Frederick stands in the bright kiln. Stacks of pots go from hand to hand. In front sits a black cat in a pot that is too small')

# ---- the still picture of the play
b = [f'<rect x="20" y="16" width="300" height="308" rx="10" fill="#5a4038" stroke="{BRICK}" stroke-width="14"/>']
for y, d, n in ((90, 14, 2), (180, 0, 4), (274, -10, 5)):
    b += [f'<rect x="28" y="{y-d}" width="284" height="8" fill="{IRON}" stroke="#c9c5ba" stroke-width="1.2"/>', line(300, y + 4, 330, y + 4, GOLD, 5)] + [stack(70 + 34 * i, y - d, 3, .9) for i in range(n)]
b += [line(312, 72, 312, 90, RED, 3)]
b += [arrow(352, 60, 412, 160, BLUE, 4, 13), arrow(436, 160, 496, 60, RED, 4, 13), text(424, 214, '?', 46, INK), stack(424, 300, 4, 1.3)]
save('play-still.svg', 520, 340, b, 'A kiln with three floors. The golden marks at the edge show how deep each floor must go. The top floor is still too high and the lowest one is too low')
