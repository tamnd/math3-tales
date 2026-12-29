"""The pictures of A1 1.3. Light is computed as in sums.py: a colour is a list of red, green and blue slats."""
from math import cos, hypot, pi, sin, sqrt

from kit import INK, PAPER, WOOD, arrow, line, person, save, text

NIGHT, WALL, UNLIT, CLOSED = '#26304a', '#414c69', '#4d5774', '#2f3850'


def light(r, g, b, full=5):
    """The screen colour of a light, by the sRGB rule."""
    out = []
    for c in (r, g, b):
        x = min(1, c/full)
        out.append(round(255*(12.92*x if x <= .0031308 else 1.055*x**(1/2.4)-.055)))
    return '#{:02x}{:02x}{:02x}'.format(*out)


R, G, B, Y, W = light(5, 0, 0), light(0, 5, 0), light(0, 0, 5), light(5, 5, 0), light(5, 5, 5)


def common(discs, c):
    """The part that all the discs share, as one path around the middle of the discs."""
    mx, my = sum(d[0] for d in discs)/len(discs), sum(d[1] for d in discs)/len(discs)
    p = []
    for i in range(120):
        ux, uy = cos(pi*i/60), sin(pi*i/60)
        t = min(-(ux*(mx-x)+uy*(my-y))+sqrt((ux*(mx-x)+uy*(my-y))**2-(mx-x)**2-(my-y)**2+r*r) for x, y, r in discs)
        p.append(f'{mx+t*ux:.1f},{my+t*uy:.1f}')
    return f'<polygon points="{" ".join(p)}" fill="{c}"/>'


def disc(x, y, r, c, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" {extra}/>'


def lamp(x, y, c, s=1.0):
    """A ship's lamp; (x, y) is the middle of its base."""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-9 -46 C-9 -60 9 -60 9 -46" fill="none" stroke="#c9b06a" stroke-width="2.5"/><rect x="-13" y="-46" width="26" height="8" rx="2" fill="#a88a3c"/>'
            f'<rect x="-11" y="-38" width="22" height="30" fill="{c}" stroke="{INK}" stroke-width="1.2"/><rect x="-14" y="-9" width="28" height="9" rx="2" fill="#a88a3c"/></g>')


def beam(x, y, cx, cy, r, c):
    """A cone of light from the point (x, y) to a disc."""
    d = hypot(cx-x, cy-y); nx, ny = -(cy-y)/d, (cx-x)/d
    return f'<polygon points="{x:.1f},{y:.1f} {cx+r*nx:.1f},{cy+r*ny:.1f} {cx-r*nx:.1f},{cy-r*ny:.1f}" fill="{c}" opacity=".2"/>'


def slats(x, y, c, n, w=38, h=9, gap=3):
    """A shutter with ten slats, the lowest n of them open; (x, y) is the middle of its base."""
    H = 10*(h+gap)+gap
    g = f'<rect x="{x-w/2-4}" y="{y-H-3}" width="{w+8}" height="{H+6}" rx="4" fill="#a88a3c" stroke="{INK}" stroke-width="1.2"/>'
    for i in range(10): g += f'<rect x="{x-w/2}" y="{y-gap-h-i*(h+gap)}" width="{w}" height="{h}" rx="1.5" fill="{c if i < n else CLOSED}"/>'
    return g


# ---- 1: the attic
b = [f'<rect width="760" height="400" fill="{WALL}"/>', '<path d="M0 0 H760 V60 L610 0 H150 L0 60 Z" fill="#343e58"/>', line(0, 62, 152, 0, '#6b5a48', 9), line(760, 62, 608, 0, '#6b5a48', 9)]
b += ['<rect y="330" width="760" height="70" fill="#5b4c3f"/>', *(line(0, y, 760, y, '#4c3f35', 1.6) for y in (350, 374))]
b += [line(170, 58, 590, 58, '#d8d2c2', 2), f'<path d="M196 58 H566 V300 C500 308 440 294 380 302 C320 308 260 294 196 302 Z" fill="{UNLIT}"/>', '<rect x="222" y="50" width="6" height="16" fill="#d9b98a"/><rect x="534" y="50" width="6" height="16" fill="#d9b98a"/>']
P, Q = (330, 172, 88), (432, 172, 88)
b += [beam(300, 338, *P, R), beam(462, 338, *Q, G), disc(*P, R), disc(*Q, G), common([P, Q], Y)]
b += [f'<rect x="258" y="352" width="246" height="34" fill="{WOOD}" stroke="{INK}"/>', lamp(300, 353, R), lamp(462, 353, G)]
b += [line(24, y, 134, y, '#8a6a48', 7) for y in (150, 206, 262)]
jars = ['#c2410c', '#1d4ed8', '#c79a2b', '#4d7c5a', '#7c3aed', '#be185d', '#e9e6de', '#2f6f8f', '#8a5a2b', '#d97757', '#9dbb7f', '#53607e']
b += [f'<rect x="{30+26*(i%4)}" y="{123+56*(i//4)}" width="19" height="24" rx="3" fill="{c}" stroke="{INK}"/><rect x="{29+26*(i%4)}" y="{119+56*(i//4)}" width="21" height="6" fill="#ded6c2" stroke="{INK}"/>' for i, c in enumerate(jars)]
b += [f'<path d="M636 320 L630 392 M724 320 L730 392" stroke="#6d4f30" stroke-width="7"/><rect x="618" y="310" width="124" height="12" fill="{WOOD}" stroke="{INK}"/>', f'<ellipse cx="672" cy="305" rx="36" ry="8" fill="#f3efe4" stroke="{INK}"/><ellipse cx="672" cy="303" rx="22" ry="5" fill="#6b4a2b"/>']
b += [f'<rect x="{x}" y="286" width="17" height="23" rx="3" fill="{c}" stroke="{INK}"/>' for x, c in ((716, '#c2410c'), (620, '#3f8a4f'))]
b += [person('alice', 196, 392, 1.05, 1, 8), person('oliver', 560, 392, 1.1, -1, 62)]
save('1-attic.svg', 760, 400, b, 'A dark attic with a sheet on a line: a red and a green lamp throw two circles on it, and where the circles overlap the sheet is yellow; Oliver holds up his hand; on a table stands a plate with brown paint')

# ---- 2: three lamps and two lamps make the same light
b = [f'<rect width="620" height="330" fill="{NIGHT}"/>']
PEAR = light(5, 4, 0)
for x0, lamps in ((155, ((R, 2), (G, 1), (Y, 3))), (465, ((R, 5), (G, 4)))):
    b += [disc(x0, 74, 56, PEAR)]
    for i, (c, n) in enumerate(lamps):
        x = x0+(i-(len(lamps)-1)/2)*66
        b += [slats(x, 288, c, n), text(x, 316, n, 20, PAPER)]
b.append(text(310, 86, '=', 44, PAPER))
save('2-pears.svg', 620, 330, b, 'On the left a red lamp with two open slats, a green lamp with one and a yellow lamp with three; on the right a red lamp with five and a green lamp with four; above both the same yellow circle')

# ---- 3: the floor of the colours
ox, oy, k = 78, 268, 50


def at(r, g, u=0):
    return ox+k*.85*(r+g), oy+k*.42*(r-g)-k*u


def cell(i, j):
    return ' '.join('{:.1f},{:.1f}'.format(*at(r, g)) for r, g in ((i, j), (i+1, j), (i+1, j+1), (i, j+1)))


b = [f'<polygon points="{cell(i, j)}" fill="{light(i+.5, j+.5, 0)}" stroke="{PAPER}" stroke-width="1"/>' for i in range(5) for j in range(5)]
for tip, c in (((5, 0, 0), R), ((0, 5, 0), G), ((5, 5, 0), Y), ((0, 0, 4), B)):
    x, y = at(*tip); d = hypot(x-ox, y-oy); ux, uy = (x-ox)/d, (y-oy)/d
    b += [arrow(ox, oy, x+2.6*ux, y+2.6*uy, INK, 9, 22), arrow(ox, oy, x-1.5*ux, y-1.5*uy, c, 5.5, 16)]
b += [disc(ox, oy, 7, PAPER, f'stroke="{INK}" stroke-width="3"'), text(ox-8, oy+32, '(0, 0, 0)', 16)]
for tip, dx, dy in (((5, 0, 0), 12, 24), ((0, 5, 0), 12, -12), ((5, 5, 0), 14, 6)): b.append(text(at(*tip)[0]+dx, at(*tip)[1]+dy, '({}, {}, {})'.format(*tip), 16, INK, 'start'))
b.append(text(at(0, 0, 4)[0]+18, at(0, 0, 4)[1]+10, '(0, 0, 4)', 16, INK, 'start'))
save('3-floor.svg', 610, 400, b, 'A flat sheet of coloured squares lies between a red and a green arrow; the yellow arrow runs across the middle of the sheet; a blue arrow stands upright on the corner')

# ---- 4: the platform at night
FLOOR = '#5a5f72'
b = [f'<rect width="760" height="400" fill="{NIGHT}"/>', '<path d="M0 96 C150 70 380 88 530 74 C650 66 720 74 760 70 V130 H0 Z" fill="#2c3a48"/>']
b += [disc(x, y, 1.3, '#f3efe4') for x, y in ((40, 22), (96, 48), (171, 16), (250, 34), (600, 20), (668, 44), (726, 14), (560, 40))]
for i in range(30):
    x = 13+26*i
    if x//26 != 5: b.append(f'<path d="M{x} 126 C{x-13} 106 {x-9} 62 {x} {44+5*sin(i*2.1):.0f} C{x+9} 62 {x+13} 106 {x} 126 Z" fill="{"#22323a" if i%2 else "#1d2b33"}"/>')
b += [disc(145, 96, 15, W, 'opacity=".18"'), disc(145, 96, 6, W), '<rect y="112" width="760" height="26" fill="#5b5f6b"/>', line(0, 112, 760, 112, '#484c58', 3), '<rect y="138" width="760" height="80" fill="#2b4258"/>']
b += [f'<path d="M{x} {y} q7 -5 14 0 t14 0" fill="none" stroke="#4d6a80" stroke-width="2"/>' for x, y in ((40, 160), (190, 176), (90, 196), (620, 160), (700, 184), (590, 200))]
b += [f'<rect y="218" width="760" height="182" fill="{FLOOR}"/>', '<rect y="212" width="760" height="8" fill="#484c58"/>', *(line(0, y, 760, y, '#4c5163', 2) for y in (240, 270, 310))]
b += [line(222, 372, 222, 22, WOOD, 8), line(538, 372, 538, 22, WOOD, 8), '<path d="M214 22 h16 v-18 q-8 -8 -16 0 Z M530 22 h16 v-18 q-8 -8 -16 0 Z" fill="#b08a5b"/>', f'<rect x="224" y="30" width="312" height="260" fill="{UNLIT}"/>']
D = [(340, 126, 74), (420, 126, 74), (380, 196, 74)]
b += [disc(*d, c) for d, c in zip(D, (R, G, B), strict=True)]
b += [common([D[0], D[1]], Y), common([D[0], D[2]], light(5, 0, 5)), common([D[1], D[2]], light(0, 5, 5)), common(D, W)]
b += [f'<rect x="262" y="350" width="236" height="12" fill="{WOOD}" stroke="{INK}"/>', *(line(x, 362, x, 392, WOOD, 8) for x in (280, 480)), lamp(310, 350, R), lamp(380, 350, G)]
b += ['<rect x="436" y="344" width="30" height="7" rx="2" fill="#a88a3c"/>', '<path d="M451 344 C442 334 449 328 451 320 C455 328 460 334 451 344 Z" fill="#ffd36b"/>']
b += [f'<path d="M432 340 L437 310 H465 L470 340 Z" fill="{B}" fill-opacity=".72" stroke="#dfe6ff" stroke-width="1.6"/>', '<path d="M468 318 C482 316 482 334 469 332" fill="none" stroke="#7f93ff" stroke-width="4"/>']
b += [person('oliver', 176, 392, 1.1, 1, 42), person('alice', 96, 394, 1.08, 1, 20), person('clara', 596, 392, 1.12, -1, 6)]
save('4-cup.svg', 760, 400, b, 'Night on the platform: on a sheet between two oars a red, a green and a blue circle overlap, and the middle is white; on the bench stand two lamps and a flame under a blue glass cup; Clara, Oliver and Alice look on, and far away in the garden shines a small white lamp')

# ---- 5: a drop on the screen
b = []
for x0, c, on in ((20, Y, (R, G, '#20242e')), (330, W, (R, G, B))):
    b += [f'<rect x="{x0}" y="40" width="96" height="170" rx="12" fill="#23262e"/><rect x="{x0+7}" y="54" width="82" height="142" fill="{c}"/>', disc(x0+50, 128, 7, '#fff', f'fill-opacity=".55" stroke="{INK}" stroke-width="1.4"')]
    b += [line(x0+53, 121, x0+176, 44, INK, 1.2), line(x0+53, 135, x0+176, 206, INK, 1.2)]
    cx, cy, r = x0+200, 125, 84
    b.append(disc(cx, cy, r, '#0f1218'))
    for i in range(-7, 8):
        for j in range(-3, 4):
            x, y = cx+i*13, cy+j*30
            if all(hypot(x+dx-cx, y+dy-cy) < r-3 for dx in (-5, 5) for dy in (-12, 12)): b.append(f'<rect x="{x-5}" y="{y-12}" width="10" height="24" rx="2" fill="{on[(i+7)%3]}"/>')
    b.append(disc(cx, cy, r, 'none', f'stroke="{INK}" stroke-width="3"'))
save('5-drop.svg', 640, 250, b, 'Two telephones, one with a yellow and one with a white screen, each with a drop of water on it; the enlarged yellow shows bright red and green stripes and dark ones, the enlarged white shows red, green and blue stripes')

# ---- the play, standing still
b = [f'<rect width="420" height="300" fill="{NIGHT}"/>', f'<rect x="60" y="16" width="150" height="100" fill="{light(2, 1, 0, 9)}"/>', f'<rect x="210" y="16" width="150" height="100" fill="{light(6, 2, 0, 9)}"/>', line(60, 12, 60, 120, WOOD, 6), line(360, 12, 360, 120, WOOD, 6)]
for x, c, n in ((110, R, 2), (210, G, 1), (310, Y, 0)): b += [slats(x, 262, c, n, 46), text(x, 288, n, 18, PAPER)]
save('play-still.svg', 420, 300, b, 'A sheet with two halves in different colours; under it a red, a green and a yellow lamp with ten slats each, of which two, one and none are open')
