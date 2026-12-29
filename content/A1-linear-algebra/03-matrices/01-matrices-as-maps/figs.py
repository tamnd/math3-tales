"""The pictures of A1 3.1. Each changed picture is computed with the four numbers on the plate."""
from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

BRICK, BRASS = '#a9553f', '#d2ad55'
STRETCH, WORN = (2, 0, 0, 1), (2, 1, 1, 3)
HOUSE = ((0, 0), (2, 0), (2, 2), (1, 3), (0, 2))
DOOR = ((.75, 0), (1.25, 0), (1.25, 1), (.75, 1))
WINDOW = ((.3, 1.2), (.8, 1.2), (.8, 1.7), (.3, 1.7))


def go(m, p):
    """Send the point p through the machine with the plate m."""
    return m[0]*p[0]+m[1]*p[1], m[2]*p[0]+m[3]*p[1]


def shape(pts, ox, oy, u, fill, stroke=INK, w=2, extra=''):
    p = ' '.join(f'{ox+u*x:.1f},{oy-u*y:.1f}' for x, y in pts)
    return f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" {extra}/>'


def paper(ox, oy, u, x0, x1, y0, y1):
    """Squared paper with its two axes."""
    b = [f'<rect x="{ox+u*x0:.1f}" y="{oy-u*y1:.1f}" width="{u*(x1-x0):.1f}" height="{u*(y1-y0):.1f}" fill="#fff" stroke="{SOFT}"/>']
    b += [line(ox+u*x, oy-u*y0, ox+u*x, oy-u*y1, '#ddd8cb', 1) for x in range(x0, x1+1)]
    b += [line(ox+u*x0, oy-u*y, ox+u*x1, oy-u*y, '#ddd8cb', 1) for y in range(y0, y1+1)]
    return [*b, line(ox+u*x0, oy, ox+u*x1, oy, '#9a958a', 1.6), line(ox, oy-u*y0, ox, oy-u*y1, '#9a958a', 1.6)]


def house(m, ox, oy, u):
    return [shape([go(m, p) for p in q], ox, oy, u, c) for q, c in ((HOUSE, '#f1cf8a'), (DOOR, '#8a5a3a'), (WINDOW, '#9cc3d8'))]


def machine(x, y, nums, s=1.0, c='#5f7f86'):
    """A machine of the shed; (x, y) is the middle of its foot. Without numbers the plate is blank."""
    b = [f'<g transform="translate({x} {y}) scale({s})">', f'<path d="M-46 0 L-42 -22 H42 L46 0 Z" fill="#4b4f55"/><rect x="-54" y="-92" width="108" height="72" rx="6" fill="{c}" stroke="{INK}" stroke-width="1.6"/>']
    b += [f'<rect x="-60" y="-64" width="12" height="26" rx="2" fill="{INK}"/><rect x="48" y="-64" width="12" height="26" rx="2" fill="{INK}"/>']
    b += [f'<circle cx="0" cy="-44" r="15" fill="#4b4f55"/><circle cx="0" cy="-44" r="5" fill="{BRASS}"/>', line(0, -44, 20, -26, BRASS, 5), f'<circle cx="21" cy="-25" r="5.5" fill="{RED}"/>']
    b += [f'<rect x="-33" y="-146" width="66" height="52" rx="3" fill="{BRASS if nums else "#f3e7bd"}" stroke="{INK}" stroke-width="1.6"/>']
    for i, n in enumerate(nums or ()): b.append(text(-15+30*(i % 2), -124+22*(i//2), str(n).replace('-', '−'), 20, INK))
    return ''.join([*b, '</g>'])


# ---- 1: the house for a long cow
b = [*paper(52, 236, 40, 0, 3, 0, 4), *house((1, 0, 0, 1), 52, 236, 40), machine(272, 256, STRETCH, 1.1)]
b += [arrow(182, 196, 200, 196, INK, 3, 10), arrow(344, 196, 366, 196, INK, 3, 10), *paper(386, 236, 40, 0, 5, 0, 4), *house(STRETCH, 386, 236, 40)]
save('1-house.svg', 620, 280, b, 'A small house on squared paper goes into a machine with the plate 2 0 over 0 1 and comes out twice as wide and just as high')

# ---- 2: four of the one and two of the other
b, u = [*paper(40, 330, 28, 0, 5, 0, 3)], 28
for i in range(4): b.append(arrow(40+u*i, 330, 40+u*(i+1), 330, BLUE, 4, 10))
for i in range(2): b.append(arrow(40+u*4, 330-u*i, 40+u*4, 330-u*(i+1), RED, 4, 10))
b += [arrow(40, 330, 40+4*u, 330-2*u, INK, 2.5, 11), text(40+2.5*u, 330-3*u-12, '(4, 2)', 18)]
b += [machine(264, 336, WORN, .92), arrow(194, 282, 206, 282, INK, 3, 9)]
ox, oy, v = 352, 330, 28
b += paper(ox, oy, v, 0, 11, 0, 11)
for i in range(4): b.append(arrow(ox+v*2*i, oy-v*i, ox+v*2*(i+1), oy-v*(i+1), BLUE, 4, 10))
for i in range(2): b.append(arrow(ox+v*(8+i), oy-v*(4+3*i), ox+v*(9+i), oy-v*(7+3*i), RED, 4, 10))
b += [arrow(ox, oy, ox+10*v, oy-10*v, INK, 2.5, 11), text(ox+8.4*v, oy-10*v, '(10, 10)', 18), text(ox+2.8*v, oy-.5*v, '(2, 1)', 16, BLUE), text(ox+9.9*v, oy-5*v, '(1, 3)', 16, RED)]
save('2-steps.svg', 690, 350, b, 'Four blue steps to the right and two red steps up lead to (4, 2); behind the machine four blue arrows (2, 1) and two red arrows (1, 3) lead to (10, 10)')

# ---- 3: how to read a plate
b = [f'<rect x="60" y="60" width="180" height="170" rx="8" fill="{BRASS}" stroke="{INK}" stroke-width="2.4"/>', *(f'<circle cx="{x}" cy="{y}" r="4.5" fill="#8d6f2c"/>' for x in (74, 226) for y in (74, 216))]
b += [f'<rect x="84" y="82" width="56" height="126" rx="10" fill="{BLUE}" opacity=".18"/><rect x="160" y="82" width="56" height="126" rx="10" fill="{RED}" opacity=".18"/>']
b += [text(x, y, n, 46, c) for x, y, n, c in ((112, 132, 2, BLUE), (112, 194, 1, BLUE), (188, 132, 1, RED), (188, 194, 3, RED))]
b += [*paper(330, 236, 52, 0, 4, 0, 4), arrow(330, 236, 330+52, 236, '#9db4ea', 5, 12), arrow(330, 236, 330, 236-52, '#eab394', 5, 12)]
b += [arrow(330, 236, 330+104, 236-52, BLUE, 5, 14), arrow(330, 236, 330+52, 236-156, RED, 5, 14), text(330+132, 236-56, '(2, 1)', 18, BLUE), text(330+82, 236-160, '(1, 3)', 18, RED)]
save('3-plate.svg', 580, 270, b, 'A brass plate with 2 1 over 1 3; its left column is blue and belongs to the blue arrow (2, 1), its right column is red and belongs to the red arrow (1, 3)')

# ---- 4: the crooked fish
LEAN = (1, .55, 0, 1)
body = [(.5, 2), (.9, 2.7), (1.7, 3.2), (2.6, 3.3), (3.5, 2.9), (4.3, 2.3), (5.3, 3.1), (5.1, 2), (5.3, .9), (4.3, 1.7), (3.5, 1.1), (2.6, .7), (1.7, .8), (.9, 1.3)]
fin = [(2, 3.24), (2.5, 3.8), (3.3, 3.7), (3.2, 3.05)]


def fish(m, ox, oy, u):
    b = [line(*(v for q in ((x, 0), (x, 4)) for v in (ox+u*go(m, q)[0], oy-u*go(m, q)[1])), '#a9c0d6', 1.2) for x in range(7)]
    b += [line(*(v for q in ((0, y), (6, y)) for v in (ox+u*go(m, q)[0], oy-u*go(m, q)[1])), '#a9c0d6', 1.2) for y in range(5)]
    b += [shape([go(m, p) for p in fin], ox, oy, u, '#7fa3b8'), shape([go(m, p) for p in body], ox, oy, u, '#9cc3d8')]
    e, g = go(m, (1.35, 2.35)), [go(m, p) for p in ((2, 2.8), (2.25, 2), (2, 1.2))]
    b += [f'<circle cx="{ox+u*e[0]:.1f}" cy="{oy-u*e[1]:.1f}" r="6" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/><circle cx="{ox+u*e[0]:.1f}" cy="{oy-u*e[1]:.1f}" r="2.4" fill="{INK}"/>']
    return [*b, *(line(ox+u*p[0], oy-u*p[1], ox+u*q[0], oy-u*q[1], INK, 1.8) for p, q in ((g[0], g[1]), (g[1], g[2])))]


b = [*fish((1, 0, 0, 1), 24, 196, 42), *fish(LEAN, 312, 196, 42)]
save('4-fish.svg', 680, 216, b, 'A fish on a net of squares, and the same fish on a net whose upright lines lean to the right')

# ---- 5: the clean square
b = [f'<rect width="760" height="380" fill="{BRICK}"/>']
for r in range(14):
    b.append(line(0, 20*r, 760, 20*r, '#8f4534', 1.4))
    b += [line(38*k+(19 if r % 2 else 0), 20*r, 38*k+(19 if r % 2 else 0), 20*r+20, '#8f4534', 1.4) for k in range(21)]
b += ['<rect y="270" width="760" height="110" fill="#9b958a"/>', f'<rect x="560" y="36" width="120" height="104" fill="#dfeef2" stroke="{WOOD}" stroke-width="9"/>', line(620, 40, 620, 136, WOOD, 5), line(564, 88, 676, 88, WOOD, 5)]
b += [f'<rect x="96" y="58" width="150" height="9" fill="{WOOD}"/><rect x="140" y="18" width="62" height="40" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/>', *(f'<circle cx="{x}" cy="{y}" r="5" fill="{BRASS}" stroke="{INK}"/>' for x in (160, 182) for y in (30, 46))]
b += [machine(80, 292, (1, 0, 0, -1), 1.05, '#7a6f58'), machine(238, 292, (1, 1, 0, 1), 1.05), machine(620, 292, None, 1.05, '#6b5b8c')]
b += ['<polygon points="352,262 508,262 534,346 326,346" fill="#c9c3b6"/>', *(f'<ellipse cx="{x}" cy="{y}" rx="6" ry="3.4" fill="#2b2a27"/>' for x, y in ((366, 271), (494, 271), (516, 336), (344, 336)))]
b += [cat(430, 322, 1.1), '<path d="M468 326 C476 312 492 314 498 324 C488 332 476 334 468 326 Z" fill="#6f7fc4" stroke="#4a5796"/>']
b += [person('alice', 292, 372, 1.05, 1, 4), person('oliver', 716, 374, 1.05, -1, 20), person('abel', 562, 374, 1.02, -1, -20)]
b += [line(690, 372, 676, 250, WOOD, 5)]
save('5-square.svg', 760, 380, b, 'Inside the brick shed: between two machines there is a clean square on the dusty floor with four bolt holes; the cat sits in it beside a blue petal, and Alice, Oliver and the professor look at it')

# ---- the play, standing still
b = [*paper(210, 200, 30, -7, 7, -2, 6), shape([go((1, 1, 0, 1), p) for p in ((0, 0), (2, 0), (2, 1), (1, 2), (0, 1))], 210, 200, 30, 'none', INK, 2.4, 'stroke-dasharray="6 5"')]
b += [shape(((0, 0), (2, 0), (2, 1), (1, 2), (0, 1)), 210, 200, 30, GOLD, INK, 2, 'fill-opacity=".45"'), arrow(210, 200, 240, 200, BLUE, 4, 11), arrow(210, 200, 210, 170, RED, 4, 11)]
save('play-still.svg', 420, 270, b, 'Squared paper with a small house in the corner of the axes and the dashed outline of a leaning house; a blue arrow points to the right and a red one up')
