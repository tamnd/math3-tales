"""The pictures of A1 14.4: four evenings, the average cat, the gate with two wheels, the long table, the map and four wheels."""
import runpy
from math import cos, pi, sin, sqrt
from pathlib import Path

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, line, save, text

S = runpy.run_path(str(Path(__file__).with_name('sums.py')))
PAGES, MEAN, XC, T, E, COV, VAR, W = (S[k] for k in ('PAGES', 'MEAN', 'XC', 'T', 'E', 'S', 'VAR', 'W'))
GLASS, BROWN = '#e4eee6', '#d9bf94'


def grey(v):
    """White is 0 and ink is 1; a half is pencil."""
    a, b = (255, 253, 247), (47, 46, 43)
    v = min(1, max(0, v))
    return '#'+''.join(f'{round(p+(q-p)*v):02x}' for p, q in zip(a, b, strict=True))


def sheet(x, y, u, fill, frame=INK, grid='#c9c1ac'):
    """Ten rows of ten squares; fill(i) is the colour of the square i or None."""
    g = f'<rect x="{x-u*.5}" y="{y-u*.5}" width="{11*u}" height="{11*u}" fill="{PAPER}" stroke="{frame}" stroke-width="1.6"/>'
    for i in range(100):
        g += f'<rect x="{x+u*(i%10):.1f}" y="{y+u*(i//10):.1f}" width="{u}" height="{u}" fill="{fill(i) or PAPER}" stroke="{grid}" stroke-width=".8"/>'
    return g


def ink(page): return lambda i: grey(page[i])
def left(row): return lambda i: GREEN if row[i] > .01 else RED if row[i] < -.01 else None


def wheel(x, y, r, c, w=4, spokes=8, turn=0.2):
    g = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f2dfae" stroke="{c}" stroke-width="{w}"/>'
    g += ''.join(line(x, y, x+r*cos(turn+k*2*pi/spokes), y+r*sin(turn+k*2*pi/spokes), c, w*.6) for k in range(spokes))
    return g+f'<circle cx="{x}" cy="{y}" r="{max(3, r*.16):.1f}" fill="{GOLD}" stroke="{c}" stroke-width="1.5"/>'


# ---- 1: four evenings
b = [f'<rect width="760" height="236" fill="{GLASS}"/>', f'<rect y="214" width="760" height="22" fill="{WOOD}"/>']
for k, p in enumerate(PAGES): b += [sheet(27+185*k, 34, 15, ink(p)), f'<circle cx="{102+185*k}" cy="24" r="5" fill="{RED}" stroke="{INK}"/>']
save('1-evenings.svg', 760, 236, b, 'Four sheets of squared paper with a sitting cat. Monday: tail on the left, both eyes open. Tuesday: tail on the right, one eye shut. Wednesday: tail on the right, both eyes open. Thursday: tail on the left, one eye shut')

# ---- 2: the average cat, and the rest
b = [f'<rect width="760" height="350" fill="{GLASS}"/>', sheet(38, 50, 25, ink(MEAN))]
for k, r in enumerate(XC): b.append(sheet(368+200*(k % 2), 28+162*(k//2), 13.4, left(r)))
b += [line(326, 164, 344, 164, INK, 4)]
save('2-average.svg', 760, 350, b, 'On the left a large cat with two grey tails and one grey eye. On the right four small sheets that are nearly empty. In each of them only the two tails and one eye have a colour, green or red')

# ---- 3: the gate
b = [f'<rect width="760" height="330" fill="{PAPER}"/>', '<rect x="250" y="18" width="262" height="294" rx="10" fill="#efe3cb" stroke="'+INK+'" stroke-width="2.4"/>']
for k, (v, y, r, c, name) in enumerate(((T, 34, 66, GREEN, '√8'), (E, 194, 66/sqrt(8), BLUE, '1'))):
    cy = y+55
    b += [sheet(30, y, 11, left(v)), arrow(158, cy, 244, cy, INK, 3, 13), wheel(346, cy, r, INK, 4 if k == 0 else 2.6), text(464, cy+11, name, 34, c), arrow(518, cy, 574, cy, INK, 3, 13)]
    z = S['TAIL'] if k == 0 else S['WINK']
    X, Y, u = 664, cy, 46
    b.append(line(X, Y-58, X, Y+58, SOFT, 1.6))
    for j, a in enumerate(z): b += [line(X, Y-42+28*j, X+u*a, Y-42+28*j, GREEN if a > 0 else RED, 13), text(586, Y-37+28*j, str(j+1), 14, '#7d776a')]
save('3-gate.svg', 760, 330, b, 'A gate with two wheels, a large one with the root of eight and a small one with 1. From the left a sheet comes in on which only the two tails have a colour, and another one with only the eye. On the right each gives four bars, one for each evening, to the left or to the right')

# ---- 4: the table that Alice began
u, X, Y = 4.4, 262, 14
b = [f'<rect width="760" height="468" fill="{GLASS}"/>', f'<rect x="{X-12}" y="{Y-8}" width="{100*u+24}" height="{100*u+18}" fill="{BROWN}" stroke="{INK}" stroke-width="1.6"/>', f'<rect x="{X}" y="{Y}" width="{100*u}" height="{100*u}" fill="{PAPER}"/>']
b.append(f'<rect x="{X}" y="{Y}" width="{100*u}" height="{18*u}" fill="#cfc9ba"/>')
b += [line(X, Y+u*k, X+100*u, Y+u*k, '#ded6c3', .8) for k in range(10, 100, 10)]+[line(X+u*k, Y, X+u*k, Y+100*u, '#ded6c3', .8) for k in range(10, 100, 10)]
for i in range(100):
    for j in range(100):
        if abs(COV[i][j]) > 1e-9: b.append(f'<circle cx="{X+u*(j+.5):.1f}" cy="{Y+u*(i+.5):.1f}" r="3.4" fill="{GREEN if COV[i][j] > 0 else RED}"/>')


def clock(x, y, h, m):
    g = f'<circle cx="{x}" cy="{y}" r="27" fill="#fff" stroke="{INK}" stroke-width="2.4"/>'+''.join(line(x+22*sin(k*pi/6), y-22*cos(k*pi/6), x+25*sin(k*pi/6), y-25*cos(k*pi/6), INK, 1.4) for k in range(12))
    a, c = (h % 12+m/60)*pi/6, m*pi/30
    return g+line(x, y, x+12*sin(a), y-12*cos(a), INK, 3.6)+line(x, y, x+19*sin(c), y-19*cos(c), INK, 2)


for row, h, m, s in ((0, 9, 0, '9.00'), (18, 12, 0, '12.00'), (35, 14, 50, '14.50'), (100, 1, 40, '1.40')):
    cy = min(432, max(36, Y+u*row))
    b += [clock(122, cy, h, m), text(90, cy+7, s, 21, INK, 'end'), line(152, cy, X-16, Y+u*row, INK, 1.6, 'stroke-dasharray="5 5"')]
save('4-roll.svg', 760, 468, b, 'A square table with a hundred rows and a hundred columns on brown paper. The top eighteen rows are grey. In the rest there are only sixty-five green and red dots, in nine rows. Four clocks on the left show nine, twelve, ten to three and twenty to two')

# ---- 5: the map
u, X, Y = 150, 380, 152
b = [f'<rect width="760" height="304" fill="{BROWN}"/>', line(16, Y, 744, Y, INK, 1.8), line(X, 12, X, 292, INK, 1.8)]
b += [f'<rect x="{X-u*sqrt(2):.1f}" y="{Y-u/2:.1f}" width="{2*u*sqrt(2):.1f}" height="{u}" fill="none" stroke="{INK}" stroke-width="1.4" stroke-dasharray="6 6"/>']
for a, c, p in zip(S['TAIL'], S['WINK'], PAGES, strict=True): b.append(sheet(X+u*a-55, Y-u*c-55, 11, ink(p)))
b += [sheet(X-55, Y-55, 11, ink(MEAN), '#7d776a')]
save('5-map.svg', 760, 304, b, 'A map with two crossing paths. In the corners of a rectangle sit the four cats: with the tail left or right, and above with a wink, below with open eyes. In the middle, on the crossing, sits the grey cat with two half tails')

# ---- 6: the wheels of the notebook
b = [f'<rect width="760" height="380" fill="{PAPER}"/>', line(14, 196, 746, 196, WOOD, 6)]
share = [100*v/sum(VAR) for v in VAR]
R = [sqrt(149*v)*3.35 for v in VAR]
for k, x in enumerate((112, 312, 492, 662)):
    b += [wheel(x, 193-R[k], R[k], INK, max(1.8, R[k]*.05)), text(x, 230, f'{share[k]:.1f} %', 27, RED if k < 2 else '#7d776a')]
    w = W[k][1]
    b.append(line(x-62, 304, x+62, 304, SOFT, 1.6))
    for j, a in enumerate(w): b.append(f'<rect x="{x-54+28*j}" y="{304-max(a, 0)*54:.1f}" width="22" height="{abs(a)*54:.1f}" fill="{GREEN if a > 0 else RED}" stroke="{INK}" stroke-width="1"/>')
for j, (long, hang) in enumerate(((1, 1), (0, 1), (1, 0), (0, 0))):
    for x in (112, 312, 492, 662):
        cx = x-43+28*j
        rx, ry = (4, 11) if long else (9, 5)
        b.append(f'<ellipse cx="{cx}" cy="361" rx="{rx}" ry="{ry}" fill="{"#6a62b7" if hang else "#fff"}" stroke="{INK}" stroke-width="1.4"/>')
save('6-wheels.svg', 760, 380, b, 'Four wheels in a row, each smaller than the one before: 92.5, 5.3, 1.7 and 0.5 per cent. Below each wheel stand four bars, the four numbers of its arrow. In the first one the third bar is by far the longest')

# ---- the play
b = [f'<rect width="460" height="270" fill="{GLASS}"/>', sheet(36, 30, 21, ink(MEAN)), wheel(362, 92, 60, INK, 4), wheel(362, 200, 60/sqrt(8), INK, 2.6)]
save('play-still.svg', 460, 270, b, 'The average cat with two grey tails, a large wheel and a small one')
