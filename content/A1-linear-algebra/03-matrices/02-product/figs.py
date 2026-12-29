"""The pictures of A1 3.2. Each strip of the bridge is computed with the plates of the machines."""
from math import cos, radians, sin

from kit import BLUE, GOLD, INK, PAPER, RED, SOFT, WOOD, arrow, cat, line, person, save, text

BRASS, FLOOR, WATER = '#d2ad55', '#9b958a', '#9cc3d8'
STRETCH, TURN, LEAN, WORN = (2, 0, 0, 1), (0, -1, 1, 0), (1, 1, 0, 1), (2, 1, 1, 3)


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


def plate(x, y, nums, s=1.0, cs=(INK,)*4):
    """A brass plate; (x, y) is its middle."""
    b = [f'<rect x="{x-33*s:.1f}" y="{y-26*s:.1f}" width="{66*s:.1f}" height="{52*s:.1f}" rx="3" fill="{BRASS}" stroke="{INK}" stroke-width="1.6"/>']
    return ''.join([*b, *(text(x+(-15+30*(i % 2))*s, y+(-4+22*(i//2))*s, str(n).replace('-', '−'), 20*s, cs[i]) for i, n in enumerate(nums))])


def machine(x, y, nums, s=1.0, c='#5f7f86'):
    """A machine of the shed; (x, y) is the middle of its foot."""
    b = [f'<g transform="translate({x} {y}) scale({s})">', f'<path d="M-46 0 L-42 -22 H42 L46 0 Z" fill="#4b4f55"/><rect x="-54" y="-92" width="108" height="72" rx="6" fill="{c}" stroke="{INK}" stroke-width="1.6"/>']
    b += [f'<rect x="-60" y="-64" width="12" height="26" rx="2" fill="{INK}"/><rect x="48" y="-64" width="12" height="26" rx="2" fill="{INK}"/>']
    b += [f'<circle cx="0" cy="-44" r="15" fill="#4b4f55"/><circle cx="0" cy="-44" r="5" fill="{BRASS}"/>', line(0, -44, 20, -26, BRASS, 5), f'<circle cx="21" cy="-25" r="5.5" fill="{RED}"/>']
    return ''.join([*b, plate(0, -120, nums), '</g>'])


BRIDGE = ((0, 0), (0, 4), (-.5, 4), (-.5, 0))


def bridge(ms, ox, oy, u):
    """The strip after the machines ms, with its four brass pieces and its arrow."""
    def f(p):
        for m in ms: p = go(m, p)
        return p
    b = [shape([f(p) for p in BRIDGE], ox, oy, u, '#e2bd6b', INK, 1.8)]
    for k in (1, 2, 3):
        (x1, y1), (x2, y2) = f((0, k)), f((-.5, k))
        b.append(line(ox+u*x1, oy-u*y1, ox+u*x2, oy-u*y2, '#8d6f2c', 1.6))
    x, y = f((0, 4))
    return [*b, arrow(ox, oy, ox+u*x, oy-u*y, RED, 3.4, 11)]


def matchbox(x, y, a=0, wet=False):
    """The coach; (x, y) is the middle below the wheels."""
    b = [f'<g transform="translate({x} {y}) rotate({a})"><rect x="-21" y="-27" width="42" height="20" rx="2" fill="#c9553d" stroke="{INK}" stroke-width="1.6"/><rect x="-21" y="-27" width="42" height="6" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>']
    b += [f'<circle cx="{k}" cy="-6" r="6" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/><circle cx="{k-1.6}" cy="-6" r="1" fill="{INK}"/><circle cx="{k+1.6}" cy="-6" r="1" fill="{INK}"/>' for k in (-12, 12)]
    if not wet: b.append('<ellipse cx="-7" cy="-31" rx="5" ry="6" fill="#4a2f3f"/><ellipse cx="7" cy="-31" rx="5" ry="5.4" fill="#5b3a4c"/>')
    return ''.join([*b, '</g>'])


# ---- 1: the raisins
u, gx, gy = 38, 556, 250
b = ['<rect width="760" height="400" fill="#e9dfca"/>', f'<rect y="306" width="760" height="94" fill="{FLOOR}"/>', f'<rect x="150" y="276" width="560" height="18" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>', *(f'<rect x="{x}" y="294" width="18" height="86" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/>' for x in (176, 666))]
b += [f'<path d="M{gx-8*u-10} 240 L{gx-8*u+4} 276 H{gx-4} L{gx+4} 240 Z" fill="{WATER}"/><path d="M{gx-8*u-16} 232 L{gx-8*u+2} 278 H{gx-2} L{gx+4} 240" fill="none" stroke="#5b6066" stroke-width="5" stroke-linejoin="round"/>']
b += [f'<path d="M{gx-8*u-6} 248 q19 -7 38 0 t38 0 t38 0 t38 0 t38 0 t38 0 t38 0" fill="none" stroke="#fff" stroke-width="2"/>']
b += [f'<rect x="{gx}" y="126" width="112" height="150" fill="#c7d3a8" stroke="{INK}" stroke-width="2"/>', *(f'<rect x="{gx+k}" y="106" width="22" height="22" fill="#c7d3a8" stroke="{INK}" stroke-width="2"/>' for k in (0, 45, 90)), f'<path d="M{gx+30} 276 V206 q26 -34 52 0 V276 Z" fill="#6b5a4a" stroke="{INK}" stroke-width="1.6"/>', cat(gx+58, 104, .62)]
b += [f'<rect x="{gx-4*u}" y="222" width="{4*u}" height="16" fill="#e2bd6b" stroke="{INK}" stroke-width="2"/>', *(line(gx-k*u, 222, gx-k*u, 238, '#8d6f2c', 1.6) for k in (1, 2, 3))]
b += [matchbox(gx-4*u-26, 256, -38, True), f'<path d="M{gx-4*u-52} 214 q-8 -14 -16 -18 M{gx-4*u-40} 206 q-2 -14 -6 -24" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linecap="round"/>', f'<ellipse cx="{gx-4*u-72}" cy="186" rx="6" ry="7" fill="#4a2f3f"/><ellipse cx="{gx-4*u-46}" cy="170" rx="6" ry="6" fill="#5b3a4c"/>']
b += [person('oliver', 62, 392, 1.2, 1, 10), person('alice', 150, 394, 1.2, 1, 24), person('abel', 716, 394, 1.12, -1, 10)]
b += [f'<path d="M664 312 h30 v44 q-15 8 -30 0 Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>', line(666, 322, 692, 322, RED, 3), line(666, 330, 692, 330, RED, 3)]
save('1-tin.svg', 760, 400, b, 'A paper bridge reaches only to the middle of a roasting tin full of water; the matchbox coach falls over the end and two raisins fly out, and the professor holds a towel')

# ---- 2: both orders
b, u = [], 17
for r, (first, second) in enumerate(((STRETCH, TURN), (TURN, STRETCH))):
    oy = 128+190*r
    for k, (ox, ms, x0, x1) in enumerate(((54, (), -2, 1), (268, (first,), -5, 1), (560, (first, second), -9, 1))):
        b += [*paper(ox, oy, u, x0, x1, -2, 5), *bridge(ms, ox, oy, u)]
        if k: b += [plate((128, 352)[k-1], oy-26, (first, second)[k-1], .92), arrow((80, 306)[k-1], oy+14, (172, 396)[k-1], oy+14, INK, 3, 10)]
b += [line(20, 184, 590, 184, SOFT, 1.5)]
save('2-orders.svg', 600, 372, b, 'Upper row: the standing bridge gets twice as thick and then lies down, four squares long. Lower row: it lies down first and then gets eight squares long')

# ---- 3: one plate out of two
b, u = [], 40
b += [machine(238, 236, TURN, .95), machine(476, 236, STRETCH, .95, '#7a6f58')]
for ox, x0, x1, pq in ((60, -1, 1, ((1, 0), (0, 1))), (360, -1, 1, ((0, 1), (-1, 0))), (660, -2, 1, ((0, 1), (-2, 0)))):
    b += [*paper(ox, 200, u, x0, x1, -1, 2)]
    b += [arrow(ox, 200, ox+u*p[0], 200-u*p[1], c, 5, 13) for p, c in zip(pq, (BLUE, RED), strict=True)]
b += [arrow(x, 172, x+18, 172, INK, 3, 9) for x in (108, 298, 408, 540)]
b += [plate(640, 60, (0, -2, 1, 0), 1.25, (BLUE, RED, BLUE, RED)), text(100, 192, '(1, 0)', 0.1)]
save('3-one-plate.svg', 710, 250, b[:-1], 'A blue arrow to the right and a red arrow up go through the turner and then through the stretcher; they land at (0, 1) and (−2, 0), and these are the columns of the new plate 0 −2 over 1 0')

# ---- 4: a row meets a column
b = [f'<rect x="{x}" y="50" width="150" height="150" rx="8" fill="{BRASS}" stroke="{INK}" stroke-width="2.2"/>' for x in (30, 220, 440)]
b += [f'<rect x="40" y="132" width="130" height="56" rx="12" fill="{BLUE}" opacity=".25"/>', f'<rect x="302" y="60" width="56" height="130" rx="12" fill="{RED}" opacity=".25"/>', f'<circle cx="550" cy="160" r="29" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>']
b += [text(x+40+70*(i % 2), 107+68*(i//2), n, 42, INK) for x, m in ((30, WORN), (220, LEAN), (440, (2, 3, 1, 4))) for i, n in enumerate(m)]
b += [text(405, 138, '=', 40)]
b += [f'<path d="M106 206 C130 250 270 250 326 206" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="5 5"/>', text(300, 262, '1 · 1 + 3 · 1 = 4', 24)]
save('4-row-column.svg', 620, 280, b, 'The lower row 1 3 of the left plate and the right column 1 1 of the right plate make the lower right number 4 of the product')


# ---- 5: the book. x to the right, y away, z up
def stand(p): return p[0], -p[2], p[1]
def turn(p): return -p[1], p[0], p[2]


def book(moves, cx, cy, u=1.0):
    """The book after the moves, seen a little from above and from the right."""
    def f(p):
        for m in moves: p = m(p)
        return p

    def see(p):
        a, e = radians(28), radians(28)
        x, y = p[0]*cos(a)+p[1]*sin(a), -p[0]*sin(a)+p[1]*cos(a)
        return cx+u*x, cy-u*(p[2]*cos(e)+y*sin(e)), y*cos(e)-p[2]*sin(e)
    w, h, d = 30, 42, 7
    low = min(f((sx*w, sy*h, sz*d))[2] for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1))
    def g(p): q = f(p); return see((q[0], q[1], q[2]-low))
    faces = [('#b8503f', [(-w, -h, d), (w, -h, d), (w, h, d), (-w, h, d)]), ('#8f3b2e', [(-w, -h, -d), (w, -h, -d), (w, h, -d), (-w, h, -d)]), ('#8f3b2e', [(-w, -h, -d), (-w, h, -d), (-w, h, d), (-w, -h, d)])]
    faces += [('#f4eedd', [(w, -h, -d), (w, h, -d), (w, h, d), (w, -h, d)]), ('#f4eedd', [(-w, -h, -d), (w, -h, -d), (w, -h, d), (-w, -h, d)]), ('#f4eedd', [(-w, h, -d), (w, h, -d), (w, h, d), (-w, h, d)])]
    b = [f'<ellipse cx="{cx}" cy="{cy}" rx="{50*u}" ry="{24*u}" fill="#000" opacity=".10"/>']
    for c, q in sorted(faces, key=lambda t: -sum(g(p)[2] for p in t[1])):
        b.append(f'<polygon points="{" ".join(f"{g(p)[0]:.1f},{g(p)[1]:.1f}" for p in q)}" fill="{c}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>')
        if c == '#b8503f':
            o, e1, e2 = g((0, -14, d)), g((1, -14, d)), g((0, -15, d))
            m = (e1[0]-o[0], e1[1]-o[1], e2[0]-o[0], e2[1]-o[1])
            t = f'<g transform="matrix({m[0]:.3f} {m[1]:.3f} {m[2]:.3f} {m[3]:.3f} {o[0]:.1f} {o[1]:.1f})">{text(0, 0, "R", 40, "#f6dc9b")}</g>'
            k = [g(p) for p in ((-w, -h, d), (w, -h, d), (-w, h, d))]
            seen = (k[1][0]-k[0][0])*(k[2][1]-k[0][1])-(k[1][1]-k[0][1])*(k[2][0]-k[0][0]) < 0
            b.append(t if seen else '')
    return ''.join(b)


b = []
for r, ms in enumerate(((stand, turn), (turn, stand))):
    y = 116+150*r
    b += [book(ms[:k], 80+200*k, y, 1.05) for k in range(3)]
    for k in (0, 1):
        x = 180+200*k
        if ms[k] is stand: b.append(f'<path d="M{x-22} {y-6} A 34 34 0 0 1 {x+18} {y-44}" fill="none" stroke="{BLUE}" stroke-width="4"/>'+arrow(x+10, y-43, x+22, y-45, BLUE, 4, 11))
        else: b.append(f'<path d="M{x-24} {y-16} A 26 11 0 1 0 {x+22} {y-20}" fill="none" stroke="{GOLD}" stroke-width="4"/>'+arrow(x+24, y-15, x+18, y-27, GOLD, 4, 11))
b += [line(20, 142, 540, 142, SOFT, 1.5)]
save('5-book.svg', 560, 292, b, 'A book that is stood up and then turned looks to the right; a book that is turned and then stood up looks at you with its title on its side')

# ---- the play, standing still
HOOK = ((0, 0), (0, 4), (-1, 4), (-1, 3), (-.5, 3), (-.5, 0))
b, u = [*paper(224, 150, 22, -10, 5, -2, 6)], 22
b += [shape([go(STRETCH, go(TURN, p)) for p in HOOK], 224, 150, u, 'none', INK, 2.4, 'stroke-dasharray="6 5"'), shape(HOOK, 224, 150, u, '#e2bd6b', INK, 2)]
save('play-still.svg', 340, 200, b, 'A standing strip with a hook at its tip, and the dashed outline of the same strip lying to the left and twice as long')
