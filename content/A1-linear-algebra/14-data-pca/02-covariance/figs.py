"""The pictures of A1 14.2: sticks and pots, four fields, five rectangles, and sixteen of twenty."""
import runpy
from pathlib import Path

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

S = runpy.run_path(str(Path(__file__).with_name('sums.py')))
C = S['C']
GLASS, LAWN, LAWN2, BRICK, VIOLET, WATER = '#e4eee6', '#cfe0b8', '#c2d6a8', '#c98f6f', '#6a62b7', '#bcd3e6'


def margaret(x, y, s=1.0, look=1, arm=None):
    """The gardener: a green coat with pockets, grey hair, a straw hat and thick spectacles."""
    g = person(('clara', dict(coat='#4d7448', hair='#b9b4a8')), x, y, s, look, arm)
    g += f'<g transform="translate({x} {y}) scale({s*look} {s})"><ellipse cx="0" cy="-119" rx="27" ry="5.5" fill="#e2c37a" stroke="{INK}" stroke-width="1.2"/><path d="M-14 -120 C-13 -137 13 -137 14 -120 Z" fill="#e2c37a" stroke="{INK}" stroke-width="1.2"/><path d="M-14 -122 L14 -122" stroke="{RED}" stroke-width="3"/>'
    g += f'<circle cx="3.5" cy="-108" r="5.2" fill="#fff" fill-opacity=".75" stroke="{INK}" stroke-width="2"/><circle cx="13" cy="-108" r="5.2" fill="#fff" fill-opacity=".75" stroke="{INK}" stroke-width="2"/><circle cx="4" cy="-108" r="2.4" fill="{INK}"/><circle cx="13" cy="-108" r="2.4" fill="{INK}"/>'
    return g+'<rect x="-11" y="-52" width="10" height="11" rx="2" fill="none" stroke="#2f4a2c" stroke-width="1.6"/><rect x="-12" y="-34" width="11" height="12" rx="2" fill="none" stroke="#2f4a2c" stroke-width="1.6"/></g>'


def pot(x, y, s=1.0):
    return f'<path d="M{x-12*s} {y-20*s} L{x-8*s} {y} L{x+8*s} {y} L{x+12*s} {y-20*s} Z" fill="#c8703f" stroke="{INK}" stroke-width="1.3"/><rect x="{x-14*s}" y="{y-25*s}" width="{28*s}" height="{6*s}" rx="1.5" fill="#d98352" stroke="{INK}" stroke-width="1.3"/>'


def tomato(x, top):
    g = line(x, 318, x, top, '#8a6a3a', 3)+f'<path d="M{x} 318 C{x-7} 270 {x+8} 220 {x} {top}" fill="none" stroke="{GREEN}" stroke-width="4"/>'
    for k, y in enumerate(range(int(top)+10, 300, 26)):
        d = 1 if k % 2 else -1
        g += f'<path d="M{x} {y} q{d*16} -12 {d*28} 3 q{-d*14} 10 {-d*28} -3" fill="{GREEN}"/>'
        if k % 2 == 0: g += f'<circle cx="{x+d*11}" cy="{y+15}" r="8" fill="#cf3f2b"/>'
    return g


def pump_top(x, y, r=9):
    return f'<rect x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" fill="#fffdf7" stroke="{INK}" stroke-width="2"/><path d="M{x-r} {y-r} L{x+r} {y+r} M{x+r} {y-r} L{x-r} {y+r}" stroke="{WOOD}" stroke-width="2"/>'


def pebble(x, y, r=8, c='#8f8b80'):
    return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r}" ry="{r*.8:.1f}" fill="{c}" stroke="{INK}" stroke-width="1.4"/>'


def seedling(x, y, wide, tall, s=9.0):
    """A plant with its foot at (x, y): the stem is as wide and the plant as tall as the numbers say."""
    w, h = 1.1*wide+1.5, s*tall
    g = f'<path d="M{x-w} {y} L{x-w*.6} {y-h} L{x+w*.6} {y-h} L{x+w} {y} Z" fill="#7da35f" stroke="{INK}" stroke-width="1"/>'
    for k in range(int(tall/1.6)+1):
        d, t = (1 if k % 2 else -1), y-h+6+k*13
        if t < y-4: g += f'<path d="M{x} {t} q{d*13} -13 {d*25} -2 q{-d*12} 10 {-d*25} 2" fill="{GREEN}" stroke="{INK}" stroke-width=".7"/>'
    return g+f'<path d="M{x} {y-h} q-9 -9 -3 -17 q9 5 3 17 q2 -13 11 -13 q1 10 -11 13" fill="{GREEN}" stroke="{INK}" stroke-width=".7"/>'


def lawn(w, h, X, Y):
    """The lawn from above with the two mown paths."""
    b = [f'<rect width="{w}" height="{h}" fill="{LAWN}"/>']+[f'<rect x="{x}" width="38" height="{h}" fill="{LAWN2}"/>' for x in range(0, w, 76)]
    return b+[f'<rect x="0" y="{Y-9}" width="{w}" height="18" fill="#ecf1dc"/>', f'<rect x="{X-9}" y="0" width="18" height="{h}" fill="#ecf1dc"/>']


# ---- 1: pots, sticks, seedlings
b = [f'<rect width="760" height="380" fill="{GLASS}"/>']+[line(x, 0, x, 300, '#fff', 5) for x in range(40, 760, 97)]+[line(0, 60, 760, 60, '#fff', 5)]
b += [f'<rect y="300" width="760" height="12" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>', '<rect y="312" width="760" height="68" fill="#cdb78f"/>']
for k, (w, _) in enumerate(S['SEEDLINGS']):
    x, s = 76+100*k, .62+.17*w
    stick = (34, 78, 110, 140, 182)[k]
    b += [line(x+13*s+3, 298, x+13*s+3, 298-stick, '#a9854e', 5), pot(x, 300, s), f'<path d="M{x+13*s-4} {300-16*s} q8 -7 14 0 q-7 7 -14 0" fill="none" stroke="{RED}" stroke-width="2.4"/>']
for k, (w, t) in enumerate(S['SEEDLINGS']):
    x = 82+100*k
    b += [seedling(x, 368, w, t, 5.2), text(x+34, 372, f'{k+1}', 17, INK)]
b += [cat(276, 270, .62), margaret(700, 366, 1.25, -1, 30), person('oliver', 600, 370, 1.2, -1, -12)]
save('1-sticks.svg', 760, 380, b, 'Five pots in a row, from a tiny one to a wide one, and a stick tied to each: the wider the pot, the longer the stick. In front of them five seedlings. The fourth is the tallest, the fifth is the thickest. Oliver and Margaret look at them, and the cat sleeps in a pot')

# ---- 2: four fields
U, X, Y = 52, 330, 200
b = lawn(760, 400, X, Y)
for x, y, w, h, c in ((X+9, 0, 760-X-9, Y-9, GREEN), (0, Y+9, X-9, 400-Y-9, GREEN), (0, 0, X-9, Y-9, '#d9603a'), (X+9, Y+9, 760-X-9, 400-Y-9, '#d9603a')):
    b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" opacity="{.2 if c == GREEN else .36}"/>')
b += [f'<rect x="716" y="0" width="20" height="400" fill="{BRICK}" stroke="{INK}" stroke-width="1.2"/>', f'<rect x="736" y="0" width="24" height="400" fill="{WATER}"/>']+[line(716, y, 736, y, '#a96f50', 1.2) for y in range(14, 400, 14)]
b += [arrow(500, Y, 706, Y, '#7a8a62', 2.6, 13), arrow(X, 130, X, 6, '#7a8a62', 2.6, 13)]
b += [seedling(596, Y-16, 1, 2.4, 9), seedling(664, Y-16, 7, 2.4, 9), seedling(X-34, 176, 2, 2, 9), seedling(X-34, 90, 2, 6, 9)]
for k, (x, y) in enumerate(C):
    px, py = X+U*x, Y-U*y
    if k != 2: b += [pebble(px, py, 11), text(px+19, py-9, f'{k+1}', 18)]
b += [pump_top(X, Y, 15), pebble(X, Y, 9), text(X+24, Y-14, '3', 18)]
for sx, sy, x, y in ((1, 1, 480, 40), (-1, -1, 290, 350), (-1, 1, 56, 60), (1, -1, 520, 350)):
    c = GREEN if sx == sy else RED
    b += [arrow(x, y, x+34*sx, y, c, 4, 12), arrow(x, y, x, y-(30*sy), c, 4, 12)]
b += [person('oliver', 610, 388, 1, -1, 40), person('alice', 70, 330, .9, 1, 8)]
save('2-fields.svg', 760, 400, b, 'The lawn from above. Two mown paths cross at the pump and cut it into four fields. The field at the top right and the one at the bottom left are green, the other two are red. Pebbles 1 and 2 lie in one green field, 4 and 5 in the other, and 3 lies on the pump')

# ---- 3: the rectangles
U, X, Y = 56, 380, 205
b = lawn(760, 410, X, Y)
for k in (3, 4, 0, 1):
    x, y = C[k]; px, py = X+U*x, Y-U*y
    b.append(f'<rect x="{min(px, X)}" y="{min(py, Y)}" width="{abs(px-X)}" height="{abs(py-Y)}" fill="{GREEN}" fill-opacity=".3" stroke="{GREEN}" stroke-width="2.6"/>')
for x, y, s, n in ((-2.3, -2.2, '9', 40), (-.5, -.62, '1', 24), (.5, 2.1, '3', 30), (2.15, .42, '3', 30)):
    b.append(text(X+U*x, Y-U*y+8, s, n, INK))
for k, (x, y) in enumerate(C):
    if k != 2: b += [pebble(X+U*x, Y-U*y, 11), text(X+U*x+(20 if x > 0 else -20), Y-U*y+6, f'{k+1}', 17, INK)]
b += [pump_top(X, Y, 14), person('alice', 150, 350, 1.05, 1, 6), person('oliver', 640, 372, 1.05, -1, -10)]
save('3-rectangles.svg', 760, 410, b, 'The same lawn. From each pebble a rectangle goes to the two paths, with the pump in one corner. The areas are 9, 1, 3 and 3, and the pebble on the pump has none')

# ---- 4: sixteen of twenty
b = [f'<rect width="760" height="330" fill="{PAPER}"/>']
u = 30


def row(x0, y0, sizes, c):
    g, x = [], x0
    for w, h, n in sizes:
        g += [f'<rect x="{x}" y="{y0-u*h}" width="{u*w}" height="{u*h}" fill="{c}" fill-opacity=".35" stroke="{c}" stroke-width="2.2"/>']
        g += [line(x+u*i, y0-u*h, x+u*i, y0, c, .7) for i in range(1, w)]+[line(x, y0-u*i, x+u*w, y0-u*i, c, .7) for i in range(1, h)]
        g += [text(x+u*w/2, y0+24, f'{n}', 18)]
        x += u*w+14
    return g


b += row(34, 130, [(3, 3, 9), (1, 1, 1), (1, 3, 3), (3, 1, 3)], GREEN)
b += [text(334, 98, '= 16', 30, GREEN, 'start'), text(334, 252, '= 20', 30, BLUE, 'start')]
b += row(34, 284, [(3, 3, 9), (1, 1, 1), (1, 1, 1), (3, 3, 9)], BLUE)
x0, y0 = 470, 252
for k in range(20):
    b.append(f'<rect x="{x0+50*(k//4)}" y="{y0-50*(k % 4)-50}" width="46" height="46" rx="3" fill="{GREEN if k < 16 else "#fffdf7"}" fill-opacity="{.75 if k < 16 else 1}" stroke="{INK}" stroke-width="1.4"/>')
b += [text(595, 290, '16 : 20', 24)]
save('4-share.svg', 760, 330, b, 'Above, the four rectangles 9, 1, 3 and 3, together 16. Below, the four squares 9, 1, 1 and 9, together 20. On the right twenty tiles, and sixteen of them are green')

# ---- 5: the notebook
T = S['covariance'](S['IRIS'])
b = [f'<rect width="760" height="400" fill="{PAPER}"/>']
X, Y, q = 250, 82, 76


def leaf(x, y, k):
    g = f'<path d="M{x-14} {y-12} q26 0 28 26" fill="none" stroke="{VIOLET}" stroke-width="12" stroke-linecap="round"/>' if k < 2 else f'<path d="M{x} {y+18} q-18 -18 0 -40 q18 22 0 40" fill="#8f88d6" stroke="{INK}" stroke-width="1.2"/>'
    return g+(line(x+22, y-18, x+22, y+18, INK, 2.4)+line(x+17, y-18, x+27, y-18, INK, 2)+line(x+17, y+18, x+27, y+18, INK, 2) if k % 2 == 0 else line(x-13, y+27, x+13, y+27, INK, 2.4)+line(x-13, y+22, x-13, y+32, INK, 2)+line(x+13, y+22, x+13, y+32, INK, 2))


for i in range(4):
    b += [leaf(X+q*i+q/2-6, 40, i), leaf(X-48, Y+q*i+q/2-4, i)]
    for j in range(4):
        x, y, v = X+q*j, Y+q*i, T[i][j]
        c = RED if v < 0 else (GOLD if i == j else GREEN)
        r = max(3, 19.5*abs(v)**.5)
        b += [f'<rect x="{x}" y="{y}" width="{q}" height="{q}" fill="#fffdf7" stroke="#cfc6b2" stroke-width="1.4"/>', f'<circle cx="{x+q/2}" cy="{y+q/2-4}" r="{r:.1f}" fill="{c}" fill-opacity=".6" stroke="{c}" stroke-width="1.6"/>']
        b.append(text(x+q-6, y+q-6, f'{v:.2f}'.replace('-', '−'), 14, INK, 'end'))
b += [f'<rect x="{X+q}" y="{Y}" width="{q}" height="{q}" fill="none" stroke="{RED}" stroke-width="4"/>', margaret(650, 384, 1.35, -1, 40), person('alice', 90, 384, 1.25, 1, 20)]
save('5-notebook.svg', 760, 400, b, 'A table with four rows and four columns, one for each question of the notebook. Green and gold circles show the positive numbers and red ones the negative numbers. The first number beside the corner is −0.04 and has a red frame. Margaret points at it')

# ---- the play
b = lawn(460, 270, 230, 135)
for x, y in ((2, 1.6), (-2.4, -1.8), (-1.3, 1.5), (2.6, -.6), (-.9, -.7)):
    px, py, c = 230+48*x, 135-48*y, GREEN if x*y > 0 else RED
    b += [f'<rect x="{min(px, 230)}" y="{min(py, 135)}" width="{abs(px-230)}" height="{abs(py-135)}" fill="{c}" fill-opacity=".3" stroke="{c}" stroke-width="2"/>', pebble(px, py, 8)]
b += [pump_top(230, 135, 11)]
save('play-still.svg', 460, 270, b, 'A lawn with a pump and two paths. Green rectangles go to pebbles in two of the fields and red ones to pebbles in the other two')
