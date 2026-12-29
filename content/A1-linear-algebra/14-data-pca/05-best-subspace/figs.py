"""The pictures of A1 14.5: two poles, the curtain rings, three times ten, forty in every direction, and what a photograph loses."""
import runpy
from math import cos, degrees, radians, sin
from pathlib import Path

from kit import GOLD, GREEN, INK, PAPER, RED, WOOD, arrow, cat, line, person, save, text

S = runpy.run_path(str(Path(__file__).with_name('sums.py')))
C, FLAT = S['C'], S['FLAT']
LAWN, LAWN2, BRICK, WATER = '#cfe0b8', '#c2d6a8', '#c98f6f', '#bcd3e6'


def margaret(x, y, s=1.0, look=1, arm=None, hair='#b9b4a8'):
    """The gardener: a green coat with pockets, grey hair, a straw hat and thick spectacles."""
    g = person(('clara', dict(coat='#4d7448', hair=hair)), x, y, s, look, arm)
    g += f'<g transform="translate({x} {y}) scale({s*look} {s})"><ellipse cx="0" cy="-119" rx="27" ry="5.5" fill="#e2c37a" stroke="{INK}" stroke-width="1.2"/><path d="M-14 -120 C-13 -137 13 -137 14 -120 Z" fill="#e2c37a" stroke="{INK}" stroke-width="1.2"/><path d="M-14 -122 L14 -122" stroke="{RED}" stroke-width="3"/>'
    g += f'<circle cx="3.5" cy="-108" r="5.2" fill="#fff" fill-opacity=".75" stroke="{INK}" stroke-width="2"/><circle cx="13" cy="-108" r="5.2" fill="#fff" fill-opacity=".75" stroke="{INK}" stroke-width="2"/><circle cx="4" cy="-108" r="2.4" fill="{INK}"/><circle cx="13" cy="-108" r="2.4" fill="{INK}"/>'
    return g+'<rect x="-11" y="-52" width="10" height="11" rx="2" fill="none" stroke="#2f4a2c" stroke-width="1.6"/><rect x="-12" y="-34" width="11" height="12" rx="2" fill="none" stroke="#2f4a2c" stroke-width="1.6"/></g>'


def pump_top(x, y, r=9):
    return f'<rect x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" fill="#fffdf7" stroke="{INK}" stroke-width="2"/><path d="M{x-r} {y-r} L{x+r} {y+r} M{x+r} {y-r} L{x-r} {y+r}" stroke="{WOOD}" stroke-width="2"/>'


def pump(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-9" y="-78" width="18" height="78" fill="#fffdf7" stroke="{INK}" stroke-width="1.8"/><path d="M-13 -78 L0 -92 L13 -78 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/><path d="M9 -60 h17 v10" fill="none" stroke="{INK}" stroke-width="4"/><path d="M-9 -68 q-24 4 -26 36" fill="none" stroke="{INK}" stroke-width="3.4"/></g>'


def pebble(x, y, r=8, c='#8f8b80'):
    return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r}" ry="{r*.8:.1f}" fill="{c}" stroke="{INK}" stroke-width="1.4"/>'


def lawn(w, h, X, Y, x0=0):
    """The lawn from above with the two mown paths."""
    b = [f'<rect x="{x0}" width="{w}" height="{h}" fill="{LAWN}"/>']+[f'<rect x="{x0+x}" width="{min(38, w-x)}" height="{h}" fill="{LAWN2}"/>' for x in range(0, w, 76)]
    return b+[f'<rect x="{x0}" y="{Y-8}" width="{w}" height="16" fill="#ecf1dc"/>', f'<rect x="{X-8}" y="0" width="16" height="{h}" fill="#ecf1dc"/>']


def pole(X, Y, u, deg, a, c=WOOD, w=7):
    x, y = u*a*cos(radians(deg)), u*a*sin(radians(deg))
    return line(X-x, Y+y, X+x, Y-y, INK, w+2.4)+line(X-x, Y+y, X+x, Y-y, c, w)


# ---- 1: two poles
u, X, Y = 46, 370, 214
b = lawn(760, 430, X, Y)
b += [arrow(640, Y, 742, Y, '#7a8a62', 2.4, 12), arrow(X, 58, X, 12, '#7a8a62', 2.4, 12)]
b += [pole(X, Y, u, FLAT, 5.3, '#9db4c9'), pole(X, Y, u, 45, 5.3, '#d9a36c'), pump_top(X, Y, 13)]
for k, (x, y) in enumerate(C):
    if k != 2: b += [pebble(X+u*x, Y-u*y, 11), text(X+u*x+(-20 if x < 1.5 else 22), Y-u*y+(5 if x < 0 else -8), str(k+1), 19)]
b.append(f'<g transform="translate({X+u*6} {Y+u*4})"><path d="M-17 -14 L-12 12 L12 12 L17 -14 Z" transform="rotate(180)" fill="#c8703f" stroke="{INK}" stroke-width="1.5"/></g>')
b += [person('alice', 186, 170, 1.15, -1, 12), person('oliver', 610, 336, 1.15, 1, 12), cat(500, 402, .8, INK, 1)]
save('1-two-poles.svg', 760, 430, b, 'The lawn from above with five pebbles and two poles that cross at the pump. One rises a little more steeply than the other. Alice and Oliver stand on two sides and turn their backs to each other. A flower pot stands upside down at the bottom right')

# ---- 2: along the path, and with rings
b = []
u = 37
for x0, deg, ring in ((0, FLAT, False), (384, 45, True)):
    X, Y = x0+176, 200
    b += lawn(376, 400, X, Y, x0)+[pole(X, Y, u, deg, 5.4, '#d9a36c' if ring else '#9db4c9', 6)]
    c, s = cos(radians(deg)), sin(radians(deg))
    for k, (x, y) in enumerate(C):
        if k == 2: continue
        z = x*c+y*s
        fx, fy = (z*c, z*s) if ring else (x, .8*x)
        if abs(x-fx)+abs(y-fy) > .01:
            p, q = (X+u*x, Y-u*y), (X+u*fx, Y-u*fy)
            if ring:
                n = 14
                pts = [(p[0]+(q[0]-p[0])*i/n+(4 if i % 2 else -4)*(0 < i < n)*c, p[1]+(q[1]-p[1])*i/n+(4 if i % 2 else -4)*(0 < i < n)*(-s)) for i in range(n+1)]
                b.append('<path d="M'+' L'.join(f'{a:.1f} {d:.1f}' for a, d in pts)+f'" fill="none" stroke="{RED}" stroke-width="2.4"/>')
            else: b.append(line(*p, *q, RED, 3, 'stroke-dasharray="6 4"'))
        if ring: b.append(f'<ellipse cx="{X+u*fx:.1f}" cy="{Y-u*fy:.1f}" rx="4.5" ry="10" transform="rotate({-deg} {X+u*fx:.1f} {Y-u*fy:.1f})" fill="none" stroke="{INK}" stroke-width="5"/><ellipse cx="{X+u*fx:.1f}" cy="{Y-u*fy:.1f}" rx="4.5" ry="10" transform="rotate({-deg} {X+u*fx:.1f} {Y-u*fy:.1f})" fill="none" stroke="{GOLD}" stroke-width="2.6"/>')
        b += [pebble(X+u*x, Y-u*y, 10), text(X+u*x+(-19 if k < 3 else 20), Y-u*y+(-8 if k < 3 else 6), str(k+1), 18)]
    b += [pump_top(X, Y, 11)]
    if ring: b.append(f'<circle cx="{X}" cy="{Y}" r="4.5" fill="{INK}"/>')
b.append(f'<rect x="376" width="8" height="400" fill="{PAPER}"/>')
save('2-rings.svg', 760, 400, b, 'The lawn twice. On the left dashed lines go from the pebbles straight up or down to a flatter pole. On the right pieces of elastic go from the pebbles to rings on the steeper pole and meet it at a right angle')

# ---- 3: pebble 4 and three poles
b = [f'<rect width="760" height="330" fill="{PAPER}"/>']
u = 41
for X, deg in ((66, 0), (316, 45), (566, degrees(1.2490457723982544))):
    Y = 196
    c, s = cos(radians(deg)), sin(radians(deg))
    z, h = c+3*s, 3*c-s
    P = lambda a, d, X=X, Y=Y, c=c, s=s: (X+u*(a*c-d*s), Y-u*(a*s+d*c))
    sq = lambda pts, col: '<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)+f' Z" fill="{col}" fill-opacity=".3" stroke="{col}" stroke-width="1.8"/>'
    b.append(sq([P(0, 0), P(z, 0), P(z, -z), P(0, -z)], GREEN))
    if h > .01: b.append(sq([P(z, 0), P(z, h), P(z+h, h), P(z+h, 0)], RED))
    far = z+(h if h > .01 else 0)+.35
    b += [line(*P(-.9, 0), *P(far, 0), INK, 8), line(*P(-.9, 0), *P(far, 0), '#d9a36c', 5.6), line(*P(0, 0), *P(z, h), INK, 2, 'stroke-dasharray="5 5"')]
    if h > .01: b += [line(*P(z, 0), *P(z, h), RED, 4)]
    q = P(z/2, -z/2)
    b.append(text(q[0], q[1]+9, str(round(z*z)), 26, GREEN))
    if h > .01:
        q = P(z+h/2, h/2)
        b.append(text(q[0], q[1]+9, str(round(h*h)), 26, RED))
    b += [pump_top(X, Y, 10), pebble(*P(z, h), 11)]
save('3-ten.svg', 760, 330, b, 'Three pictures of the pump, pebble 4 and a pole through the pump. With the pole along the path the green square is 1 and the red one 9. With the slanting pole they are 8 and 2. When the pole points at the pebble, the green square is 10 and there is no red one')

# ---- 4: forty, all the way round
b = [f'<rect width="760" height="400" fill="{PAPER}"/>']
x0, w, top, u = 56, 34, 24, 7
for k, t in enumerate(range(0, 180, 15)):
    x = x0+58*k
    a = sum(S['kept'](t))
    b += [f'<rect x="{x}" y="{top}" width="{w}" height="{u*(40-a):.1f}" fill="{RED}" fill-opacity=".75" stroke="{INK}" stroke-width="1.2"/>', f'<rect x="{x}" y="{top+u*(40-a):.1f}" width="{w}" height="{u*a:.1f}" fill="{GREEN}" fill-opacity=".8" stroke="{INK}" stroke-width="1.2"/>']
    cx, cy, r = x+w/2, 346, 20
    b += [line(cx-r*cos(radians(t)), cy+r*sin(radians(t)), cx+r*cos(radians(t)), cy-r*sin(radians(t)), WOOD, 5), f'<circle cx="{cx}" cy="{cy}" r="3.6" fill="#fffdf7" stroke="{INK}" stroke-width="1.6"/>']
    if t in (0, 45, 90, 135):
        if a < 36.5: b.append(text(cx, top+u*(40-a)+(-8 if t != 45 else 19), f'{40-a:.0f}', 19, '#fff') if t != 45 else text(cx, top+21, '4', 19, '#fff'))
        b.append(text(cx, top+u*40-9, f'{a:.0f}', 19, '#fff'))
b += [line(40, top+280, 740, top+280, INK, 1.8), text(40, top+17, '40', 19, INK, 'end'), text(34, top+285, '0', 19, INK, 'end'), text(x0+58*3+w/2, 390, '*', 26, INK)]
save('4-forty.svg', 760, 400, b, 'Twelve bars of the same length, each for one direction of the pole that is drawn below it. The green part is 20 for the pole along the path, grows to 36 for the slanting pole with the star, and falls to 4 for the pole at a right angle to it. The red part is always the rest of 40')

# ---- 5: the photograph
b = ['<rect width="760" height="380" fill="#dfe9ee"/>', f'<path d="M0 118 C70 96 130 108 196 176 C230 214 262 268 282 300 L282 380 L0 380 Z" fill="#b8cc9c" stroke="{INK}" stroke-width="1.4"/>']
b += [f'<rect x="272" y="306" width="150" height="74" fill="{WATER}"/>', '<path d="M282 316 q14 -7 28 0 t28 0 t28 0 t28 0" fill="none" stroke="#fff" stroke-width="2.4"/><path d="M296 342 q14 -7 28 0 t28 0 t28 0" fill="none" stroke="#fff" stroke-width="2.4"/>']
b += [f'<rect x="418" y="300" width="342" height="80" fill="{LAWN}"/>', f'<rect x="418" y="276" width="13" height="104" fill="{BRICK}" stroke="{INK}" stroke-width="1.3"/>']
E0 = (118, 58)
b += [f'<rect x="722" y="182" width="38" height="118" fill="{BRICK}" stroke="{INK}" stroke-width="1.3"/>', pump(606, 300, 1.0), margaret(518, 306, .8, -1, 30, '#7a4f2e')]
targets = [(518, 214), (606, 212), (723, 186), (723, 292)]
b += [line(*E0, *t, RED, 1.8, 'stroke-dasharray="7 6"') for t in targets]
k = (296-E0[0])/(518-E0[0])
plane = 300
ys = [E0[1]+(t[1]-E0[1])*(plane-E0[0])/(t[0]-E0[0]) for t in targets]
b += [f'<path d="M{plane-11} {min(ys)-34:.1f} L{plane+11} {min(ys)-48:.1f} L{plane+11} {max(ys)+18:.1f} L{plane-11} {max(ys)+32:.1f} Z" fill="#f4efe2" stroke="{INK}" stroke-width="2"/>']
b += [f'<circle cx="{plane}" cy="{y:.1f}" r="4.6" fill="{RED}" stroke="{INK}"/>' for y in ys]
b += [person(('clara', dict(coat='#8a4b63', hair='#3b3a36')), 84, 142, .82, 1, 60)]
b += [f'<path d="M118 66 L104 122 M118 66 L132 124 M118 66 L119 128" stroke="{INK}" stroke-width="2.6"/><rect x="100" y="46" width="27" height="21" rx="2" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/><rect x="127" y="50" width="9" height="13" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/>']
save('5-photograph.svg', 760, 380, b, 'On a hill on the left a young woman with a camera on three legs. On the right, behind a river and a wall, a garden with Margaret and the pump. Dashed lines go from the garden to the camera, and between them stands a flat picture on which each line leaves one dot')

# ---- the play
b = ['<rect width="460" height="270" fill="#33415c"/>']
r, w, _ = S['basis'](0, 0)
m = [sum(c)/len(S['CUP']) for c in zip(*S['CUP'], strict=True)]
for p in S['CUP']:
    d = [i-j for i, j in zip(p, m, strict=True)]
    b.append(f'<circle cx="{230+92*sum(i*j for i, j in zip(d, r, strict=True)):.1f}" cy="{118-92*sum(i*j for i, j in zip(d, w, strict=True)):.1f}" r="5" fill="#ffe9a8"/>')
a = S['share'](S['CUP'], 0, 0)
b += [f'<rect x="60" y="238" width="{340*a:.0f}" height="16" fill="#7fb069"/>', f'<rect x="{60+340*a:.0f}" y="238" width="{340*(1-a):.0f}" height="16" fill="#d9674a"/>', f'<rect x="60" y="238" width="340" height="16" fill="none" stroke="{PAPER}" stroke-width="1.6"/>']
save('play-still.svg', 460, 270, b, 'A cloud of yellow dots on a dark ground, and below it a bar that is about half green and half red')
