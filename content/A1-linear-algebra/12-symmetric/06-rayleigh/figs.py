"""The pictures of A1 12.6: the plate on its tile, the swing of the numbers, the slide, the quarter turn and the page."""
from kit import *

UMBER = ('clara', dict(coat='#a8492e', hair='#2f2320'))
FRED = ('bernard', dict(coat='#5f7480', hair='#8d8a86'))
CLAY, CLAY2, TILE, GREY = '#d2a57c', '#a9643f', '#e6dcc6', '#a59d8c'


def at(cx, cy, k, x, y):
    """A place in fingers, x to the right and y up, on the paper."""
    return round(cx + k * x, 2), round(cy - k * y, 2)


def fired(t, r=10):
    """Where the fire puts the mark that was r fingers out at the angle t (degrees)."""
    x, y = r * round(cos(radians(t)), 9), r * round(sin(radians(t)), 9)
    return .8 * x + .1 * y, .1 * x + .8 * y


def egg(cx, cy, k, a, b, tilt, fill=CLAY, stroke=INK, w=2.6, more=''):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{a*k:.1f}" ry="{b*k:.1f}" transform="rotate({-tilt} {cx} {cy})" fill="{fill}" stroke="{stroke}" stroke-width="{w}" {more}/>'


def ring(cx, cy, k, step=15, c=INK):
    """The circle on the tile with its marks."""
    b = [f'<circle cx="{cx}" cy="{cy}" r="{10*k}" fill="none" stroke="{GREY}" stroke-width="1.8" stroke-dasharray="6 6"/>']
    for t in range(0, 360, step):
        x, y = round(cos(radians(t)), 9), round(sin(radians(t)), 9)
        b += [line(*at(cx, cy, k, 9.75 * x, 9.75 * y), *at(cx, cy, k, 10.45 * x, 10.45 * y), c, 3)]
    return b


def plate(cx, cy, k):
    b = [egg(cx, cy, k, 9, 7, 45), egg(cx, cy, k, 7.6, 5.8, 45, 'none', CLAY2, 1.6)]
    for t in range(0, 360, 15): b += [line(*at(cx, cy, k, *fired(t, 9.3)), *at(cx, cy, k, *fired(t, 10)), RED, 3)]
    return b


# ---- 1. the plate on its tile
b = ['<rect width="760" height="450" fill="#f1e6d2"/><rect y="404" width="760" height="46" fill="#cdb48d"/>', f'<rect x="184" y="14" width="392" height="392" rx="6" fill="{TILE}" stroke="{INK}" stroke-width="2.5"/>']
b += ring(380, 210, 17.4) + plate(380, 210, 17.4) + [f'<circle cx="380" cy="210" r="4" fill="{INK}"/>']
b += [person('alice', 92, 432, 1.15, 1, 30), person(FRED, 672, 432, 1.25, -1, -8)]
save('1-tile.svg', 760, 450, b, 'A square tile with a circle of twenty-four black marks. On it lies a plate of clay that is shaped like an egg, long from the lower left to the upper right. Its red marks are all nearer to the middle than the black ones. Alice points to it, and Frederick looks at it')

# ---- 2. the numbers of Oliver
X, Y = (lambda k: 70 + 26 * k), (lambda v: 330 - 88 * (v - 6))
b = [line(56, 330, 712, 330, INK, 2), line(56, Y(9), 712, Y(9), GREEN, 1.6, 'stroke-dasharray="7 6"'), line(56, Y(7), 712, Y(7), BLUE, 1.6, 'stroke-dasharray="7 6"')]
b += [f'<rect x="{X(2.4):.1f}" y="40" width="{26*1.2:.1f}" height="290" fill="{GOLD}" fill-opacity=".28"/>', f'<rect x="{X(14.4):.1f}" y="40" width="{26*1.2:.1f}" height="290" fill="{GOLD}" fill-opacity=".28"/>']
for k in range(24):
    v = 8 + round(sin(radians(30 * k)), 9)
    b += [line(X(k), 330, X(k), Y(v), '#cfc6b2', 3), f'<circle cx="{X(k)}" cy="{Y(v):.1f}" r="6" fill="{GREEN if v == 9 else BLUE if v == 7 else INK}"/>']
b += [text(X(3), 26, '9', 26, GREEN), text(X(15), 26, '9', 26, GREEN), text(X(9), Y(7) - 20, '7', 26, BLUE), text(X(21), Y(7) - 20, '7', 26, BLUE)]
b += [text(X(k), 358, str(k + 1), 20, INK) for k in (0, 3, 6, 9, 12, 15, 18, 21)]
save('2-swing.svg', 730, 374, b, 'Twenty-four dots, one for each mark. They go up from 8 to 9 at mark 4, down to 7 at mark 10, up to 9 again at mark 16 and down to 7 at mark 22. Near each top there is a golden strip in which the ruler shows 9')

# ---- 3. the slide
cx, cy, k = 74, 452, 41
b = [f'<path d="M{cx+10*k} {cy} A{10*k} {10*k} 0 0 0 {cx} {cy-10*k}" fill="none" stroke="{GREY}" stroke-width="2" stroke-dasharray="7 7"/>']
p = [at(cx, cy, k, *fired(t)) for t in (-7.125, *range(-6, 97, 3), 97.125)]
b += [f'<polygon points="{cx},{cy} ' + ' '.join(f'{x},{y}' for x, y in p) + f'" fill="{CLAY}" fill-opacity=".55"/>', '<polyline points="' + ' '.join(f'{x},{y}' for x, y in p) + f'" fill="none" stroke="{INK}" stroke-width="2.6"/>']
for i, t in enumerate(range(0, 91, 15)):
    u, v = round(cos(radians(t)), 9), round(sin(radians(t)), 9)
    r = 8 + round(sin(radians(2 * t)), 9)
    c = GREEN if t == 45 else GREY
    b += [line(cx, cy, *at(cx, cy, k, 10 * u, 10 * v), c, 5 if t == 45 else 1.8), f'<circle cx="{at(cx, cy, k, 10*u, 10*v)[0]}" cy="{at(cx, cy, k, 10*u, 10*v)[1]}" r="5" fill="{INK}"/>', text(*[z + d for z, d in zip(at(cx, cy, k, 10.6 * u, 10.6 * v), (0, 8), strict=True)], str(i + 1), 23, INK)]
    if t != 45: b += [arrow(*at(cx, cy, k, r * u, r * v), *at(cx, cy, k, *fired(t)), RED, 4, 11)]
    else: b += [f'<circle cx="{at(cx, cy, k, 9*u, 9*v)[0]}" cy="{at(cx, cy, k, 9*u, 9*v)[1]}" r="7" fill="{GREEN}"/>']
save('3-slide.svg', 560, 480, b, 'A quarter of the plate with the marks 1 to 7. From each spoke a red arrow goes sideways to the place where the fire has put the mark. The arrows of the marks 1, 2 and 3 point up, and those of 5, 6 and 7 point down. All of them point to the green spoke of mark 4, and there is no arrow')

# ---- 4. the quarter turn
b = [text(130, 34, '1', 26, GREY), text(400, 34, '2', 26, GREY), text(670, 34, '3', 26, GREY)]
for x in (130, 400, 670): b += [line(*at(x, 180, 13, -7.6, -7.6), *at(x, 180, 13, 7.6, 7.6), GREEN, 2, 'stroke-dasharray="8 6"')]
b += [egg(130, 180, 13, 9, 7, 45), egg(400, 180, 13, 9, 7, 135), egg(670, 180, 13, 6.3, 6.3, 0)]
b += [arrow(*at(130, 180, 13, 0, 0), *at(130, 180, 13, 6.36, 6.36), GREEN, 4, 12), arrow(*at(130, 180, 13, 0, 0), *at(130, 180, 13, 4.95, -4.95), BLUE, 4, 12), text(148, 128, '9', 26, GREEN), text(148, 232, '7', 26, BLUE)]
b += [arrow(*at(400, 180, 13, 0, 0), *at(400, 180, 13, 4.95, 4.95), GREEN, 4, 12), arrow(*at(400, 180, 13, 0, 0), *at(400, 180, 13, 6.36, -6.36), BLUE, 4, 12), text(414, 134, '7', 26, GREEN), text(420, 240, '9', 26, BLUE)]
b += [arrow(*at(670, 180, 13, 0, 0), *at(670, 180, 13, 4.45, 4.45), GREEN, 4, 12), arrow(*at(670, 180, 13, 0, 0), *at(670, 180, 13, 4.45, -4.45), BLUE, 4, 12), text(676, 132, '6.3', 24, GREEN), text(676, 238, '6.3', 24, BLUE)]
b += [f'<path d="M212 60 A84 84 0 0 1 312 56" fill="none" stroke="{INK}" stroke-width="3.5"/><path d="M304 46 L322 62 L299 65 Z" fill="{INK}"/>']
b += [arrow(518, 180, 574, 180, INK, 4, 13), f'<path d="M546 158 C526 146 534 126 546 108 C548 122 560 124 562 138 C564 150 556 156 546 158 Z" fill="{GOLD}" stroke="{RED}" stroke-width="2.5"/>']
save('4-quarter.svg', 800, 330, b, 'Three plates. The first is the egg from the fire, 9 along the green line and 7 across. The second is the same egg after a quarter turn, 7 along the green line and 9 across. An arrow with a flame leads to the third, which is round, 6.3 both ways')

# ---- 5. the plate and the page
b = ['<rect width="760" height="430" fill="#f3d9a4"/><circle cx="640" cy="92" r="46" fill="#f6b95a"/><path d="M0 372 C200 346 520 356 760 372 L760 430 L0 430 Z" fill="#a9a06a"/>']
b += plate(380, 196, 17) + [line(*at(380, 196, 17, -6.36, -6.36), *at(380, 196, 17, 6.36, 6.36), INK, 4), line(*at(380, 196, 17, -4.95, 4.95), *at(380, 196, 17, 4.95, -4.95), INK, 4)]
b += [f'<path d="M286 40 L474 40 L474 352 L286 352 Z" fill="{PAPER}" fill-opacity=".62" stroke="{INK}" stroke-width="2"/>']
b += ['<path d="M300 344 L300 110 C300 38 460 38 460 110 L460 344 Z" fill="none" stroke="#6b5a2e" stroke-width="4"/>', line(300, 276, 460, 116, INK, 3), line(300, 116, 460, 276, INK, 3)]
b += [person('alice', 206, 412, 1.35, 1, 46), person('oliver', 560, 412, 1.35, -1, 40), person(FRED, 688, 412, 1.4, -1, -30), cat(84, 410, .9)]
save('5-page.svg', 760, 430, b, 'Evening sun. In the middle the long plate with its two pencil lines, and before it a thin page with a drawing of a tall gate. The two lines on the gate lie on the two lines of the plate. Alice and Oliver hold them, Frederick stands beside them, and a black cat sits in the grass')

# ---- the still picture of the play
b = [f'<rect x="14" y="10" width="360" height="360" rx="6" fill="{TILE}" stroke="{INK}" stroke-width="2.5"/>'] + ring(194, 190, 15.6) + plate(194, 190, 15.6)
b += [f'<rect x="194" y="180" width="176" height="20" fill="#f7e7b0" stroke="{INK}" stroke-width="1.8" transform="rotate(-15 194 190)"/>'] + [line(*at(194, 190, 15.6, *[i * z for z in (round(cos(radians(15)), 9), round(sin(radians(15)), 9))]), *[round(z + d, 2) for z, d in zip(at(194, 190, 15.6, *[i * z for z in (round(cos(radians(15)), 9), round(sin(radians(15)), 9))]), (2, 8), strict=True)], INK, 1.6) for i in range(1, 11)]
b += [text(448, 150, '8.5', 40, INK), text(448, 246, '?', 60, RED)]
save('play-still.svg', 520, 380, b, 'A plate like an egg on a tile with twenty-four marks. A ruler lies from the middle to the second mark, and it shows 8.5')
