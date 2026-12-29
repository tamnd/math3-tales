"""The pictures of N2 4.4. The post, the rope and the teeth are those of sums.py."""
from math import atan2, cos, pi, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, WOOD, arrow, cat, line, person, save, text

FROST = '#c3c8cc'


def folk(x, y, s, look, h, w, coat, arm, hair, back='', front=''):
    """A person of this chapter in a winter coat: h is the height, w the half width, arm the place of the hand."""
    top, (ax, ay) = -h + 17, arm
    g = back + '<path d="M-7 -20 V-4 H1 M7 -20 V-4 H15" fill="none" stroke="#4b3a2e" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M{-w*.75:.0f} {top+21} H{w*.75:.0f} L{w} -18 H{-w} Z" fill="{coat}" stroke="{coat}" stroke-width="8" stroke-linejoin="round"/>' + front
    g += f'<path d="M6 {top+27} L{ax} {ay}" stroke="{PAPER}" stroke-width="12" stroke-linecap="round"/><path d="M6 {top+27} L{ax} {ay}" stroke="{coat}" stroke-width="9" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="5" fill="{SKIN}"/>'
    g += f'<circle cx="0" cy="{top}" r="15" fill="{SKIN}"/><g transform="translate(0 {top})">{hair}</g><circle cx="5" cy="{top-1}" r="1.7" fill="{INK}"/><circle cx="11" cy="{top-1}" r="1.7" fill="{INK}"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def sevlumma(x, y, s=1.0, look=1, arm=(30, -52)):
    """The mapmaker: small, frost in her hair, and a roll of paper on her back like a quiver."""
    back = f'<g transform="translate(-13 -48) rotate(-24)"><rect x="-7" y="-52" width="14" height="74" rx="3" fill="#fff" stroke="{INK}" stroke-width="1.3"/><ellipse cx="0" cy="-52" rx="7" ry="3" fill="{SOFT}" stroke="{INK}"/></g>'
    hair = f'<path d="M-14 7 C-22 -8 -12 -20 0 -18 C10 -20 16 -12 14 -6 C6 -8 -4 -9 -9 -6 C-9 2 -10 6 -14 7 Z" fill="{FROST}"/><circle cx="-13" cy="-12" r="8" fill="{FROST}"/>'
    hair += ''.join(f'<circle cx="{a}" cy="{b}" r="1.5" fill="#fff"/>' for a, b in ((-15, -15), (-10, -9), (-3, -14), (4, -14), (9, -11), (-12, 1))) + f'<path d="M4 6 q4 3 8 0" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    front = f'<path d="M-12 -70 H11" stroke="{RED}" stroke-width="7" stroke-linecap="round"/><path d="M-10 -68 L-14 -46" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>'
    return folk(x, y, s, look, 106, 13, '#2f6b63', arm, hair, back, front)


SNOW, SKY, ROCK, IRON, NIGHT = '#f7fafb', '#cfe3ee', '#b9c6cf', '#6d7780', '#22344a'
def bold(x, y, s, size=18, c=INK, anchor='middle'): return text(x, y, s, size, c, anchor, 'font-weight="bold"')
def note(x, y, s, size=16, c=INK, anchor='middle'): return text(x, y, s, size, c, anchor)
def stake(x, y, h, w=12): return f'<rect x="{x-w/2:.1f}" y="{y-h:.1f}" width="{w}" height="{h+14:.1f}" rx="3" fill="{RED}" stroke="{INK}" stroke-width="1.4"/>'
def poly(pts, fill, c='none', w=1.0, extra=''): return '<path d="M'+' L'.join(f'{x+1e-6:.1f} {y+1e-6:.1f}' for x, y in pts)+f' Z" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" {extra}/>'
def tube(x, y, s=1.0): return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><rect x="-44" y="-15" width="88" height="15" rx="7" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><rect x="-18" y="-12" width="36" height="9" rx="4" fill="#dff0e4" stroke="{INK}"/><ellipse cx="0" cy="-8" rx="7" ry="3.4" fill="#fff" stroke="{INK}"/></g>'


T0 = atan2(-30, 40)
def field(r, n): return r*cos(T0+n/50), r*sin(T0+n/50)                                  # from the post, metres
def goat(x, y, s=1.0, look=1):
    g = f'<path d="M-16 -8 V4 M-9 -8 V4 M8 -8 V4 M15 -8 V4" stroke="{INK}" stroke-width="3" stroke-linecap="round"/><path d="M-22 -26 Q0 -32 18 -26 L24 -40 L38 -34 L36 -26 L27 -24 L20 -8 Q0 -2 -20 -8 Z" fill="#fff" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'
    g += f'<path d="M26 -40 Q20 -54 8 -52 M30 -39 Q28 -52 18 -56" fill="none" stroke="{WOOD}" stroke-width="3" stroke-linecap="round"/><path d="M34 -26 L35 -17 L30 -25 Z" fill="{SOFT}"/><path d="M-22 -26 L-29 -31" stroke="{INK}" stroke-width="3" stroke-linecap="round"/><circle cx="29" cy="-34" r="1.7" fill="{INK}"/>'
    return f'<g transform="translate({x:.0f} {y:.0f}) scale({s*look} {s})">{g}</g>'
def cheese(x, y, s=1.0): return f'<g transform="translate({x+1e-6:.1f} {y+1e-6:.1f}) scale({s})"><circle r="10" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><circle cx="-3" cy="-3" r="1.8" fill="#8f6a1c"/><circle cx="4" cy="1" r="2.2" fill="#8f6a1c"/><circle cx="-2" cy="5" r="1.5" fill="#8f6a1c"/></g>'
def way(pts, c, w=3, extra=''): return '<path d="M'+' L'.join(f'{x+1e-6:.1f} {y+1e-6:.1f}' for x, y in pts)+f'" fill="none" stroke="{c}" stroke-width="{w}" {extra}/>'


# ---- 1: the field twice. Rope 0 to 60 metres in six steps, the ring in twelve
X0, Y0, U, V = 70, 440, 44, 31
cx, cy, R = 590, 250, 184
b = [f'<rect width="800" height="520" fill="{PAPER}"/>', f'<rect x="{X0}" y="{Y0-12*V}" width="{6*U}" height="{12*V}" fill="{SNOW}"/>', f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{SNOW}"/>']
def ring(r, k): t = T0+k*pi/6; return cx+R*r/6*cos(t), cy-R*r/6*sin(t)
for (i, k), c in {(0, 6): '#e9b9a4', (5, 6): '#e9b9a4', (2, 9): '#bcd6c2', (4, 3): '#bcd6e6'}.items():
    b += [f'<rect x="{X0+i*U}" y="{Y0-(k+1)*V}" width="{U}" height="{V}" fill="{c}"/>', poly([ring(i, k+j/8) for j in range(9)]+[ring(i+1, k+1-j/8) for j in range(9)], c)]
b += [line(X0+i*U, Y0-12*V, X0+i*U, Y0, IRON, 1.4) for i in range(7)]+[line(X0, Y0-k*V, X0+6*U, Y0-k*V, IRON, 1.4) for k in range(13)]
b += [f'<circle cx="{cx}" cy="{cy}" r="{R*i/6:.1f}" fill="none" stroke="{IRON}" stroke-width="1.4"/>' for i in range(1, 7)]+[line(cx, cy, *(round(v+1e-6, 1) for v in ring(6, k)), IRON, 1.4) for k in range(12)]
b += [stake(cx, cy+6, 40, 9).replace(RED, WOOD), goat(cx+58, cy-116, 1.0, 1)]
for r, n, f in ((50, 0, 's'), (40, 32, 'c')):
    p, q = field(r, n); mx, my, wx, wy = X0+r/10*U, Y0-n*12*V/314, cx+p*R/60, cy-q*R/60
    b += [f'<circle cx="{u+1e-6:.1f}" cy="{v+1e-6:.1f}" r="8" fill="{RED}" stroke="{INK}" stroke-width="1.5"/>' if f == 's' else cheese(u, v, .95) for u, v in ((mx, my), (wx, wy))]
b += [bold(X0+3*U, 40, 'the map', 22), bold(cx, 40, 'the field', 22), arrow(X0, Y0+26, X0+6*U, Y0+26, INK, 2.4, 11), bold(X0+3*U, Y0+52, 'rope', 19), arrow(X0-24, Y0, X0-24, Y0-12*V, INK, 2.4, 11), f'<g transform="translate({X0-36} {Y0-6*V}) rotate(-90)">{bold(0, 0, "teeth", 19)}</g>', arrow(764, 500, 764, 460, INK, 2.6, 12), bold(764, 452, 'N', 18)]
save('1-map.svg', 800, 520, b, 'On the left a rectangle of equal squares, on the right a round field with a post in the middle, cut into rings and slices. Four coloured squares of the map have quite different sizes and shapes in the field')

# ---- 2: the four numbers at the stake
b = [f'<rect width="800" height="470" fill="{SNOW}"/>', f'<rect x="28" y="96" width="250" height="270" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>']
b += [line(28+50*i, 96, 28+50*i, 366, SOFT, 1.2) for i in range(1, 5)]+[line(28, 366-54*i, 278, 366-54*i, SOFT, 1.2) for i in range(1, 5)]
b += [arrow(128, 258, 178, 258, BLUE, 5, 14), arrow(128, 258, 128, 204, GREEN, 5, 14), f'<circle cx="128" cy="258" r="7" fill="{RED}" stroke="{INK}"/>', bold(196, 284, 'rope +1', 19, BLUE), bold(118, 190, 'tooth +1', 19, GREEN), bold(153, 72, 'on the map', 21)]
sx, sy, K = 520, 250, 170
b += [line(sx-.8*280, sy-.6*280, sx, sy, IRON, 2.5, 'stroke-dasharray="9 7"'), way([(sx-.8*K*3+3*K*cos(T0+t/50), sy-.6*K*3-3*K*sin(T0+t/50)) for t in range(-14, 22)], ROCK, 2.5)]
for (e, n), c in (((.8, -.6), BLUE), ((.6, .8), GREEN)):
    x, y = sx+K*e, sy-K*n
    b += [line(sx, sy, x, sy, c, 2, 'stroke-dasharray="5 5"'), line(x, sy, x, y, c, 2, 'stroke-dasharray="5 5"'), arrow(sx, sy, x, y, c, 6, 17)]
b += [bold(sx+K*.8+12, sy+62, '−0.6', 21, BLUE, 'start'), bold(sx+K*.62, sy+27, '0.8', 21, BLUE), bold(sx+K*.6+12, sy-70, '0.8', 21, GREEN, 'start'), bold(sx+K*.36, sy-12, '0.6', 21, GREEN), f'<circle cx="{sx}" cy="{sy}" r="10" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>']
b += [bold(520, 40, 'on the snow', 21), note(318, 74, 'to the post', 17, INK, 'start'), arrow(740, 428, 740, 388, INK, 2.6, 12), bold(740, 380, 'N', 18), person('alice', 420, 450, 1.15, 1, 24)]
save('2-four.svg', 800, 470, b, 'On the map one short arrow to the right and one upwards. On the snow the first becomes an arrow to the southeast, away from the post, and the second an arrow to the northeast, around the post')

# ---- 3: the edge of the hole
b = ['<defs><radialGradient id="glow"><stop offset="0" stop-color="#fbeec0"/><stop offset=".45" stop-color="#b9c0b4" stop-opacity=".75"/><stop offset="1" stop-color="#22344a" stop-opacity="0"/></radialGradient></defs>', f'<rect width="800" height="470" fill="{NIGHT}"/>']
b += [f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dfe8ee"/>' for x, y, r in ((60, 40, 1.5), (150, 84, 1.2), (330, 30, 1.8), (470, 66, 1.2), (560, 28, 1.5), (650, 96, 1.4), (742, 44, 1.8), (238, 56, 1.1))]
b += ['<path d="M0 190 Q240 214 420 292 Q600 372 800 420 V470 H0 Z" fill="#5d7488"/>', '<ellipse cx="236" cy="220" rx="270" ry="210" fill="url(#glow)"/>']
b += ['<path d="M204 238 Q216 300 240 330 H310 Q330 306 336 262 Z" fill="#c9d6dd"/>', f'<path d="M204 238 Q216 300 240 330 H310 Q330 306 336 262" fill="none" stroke="{IRON}" stroke-width="2.4"/>']
b += [person('oliver', 268, 326, 1.15, 1, 40), f'<path d="M96 214 Q138 164 196 236 Z" fill="{SNOW}" stroke="{IRON}" stroke-width="1.6"/>', person('alice', 60, 212, 1.05, 1, 10), person('abel', 134, 196, 1.05, 1, 20)]
b += [f'<g transform="translate(362 276) rotate(112)">{sevlumma(0, 0, 1.1, -1, (30, -96))}</g>']
b += [way([(478, 322), (560, 354), (640, 384), (700, 402)], '#dfe8ee', 2.6), way([(700, 402), (740, 412)], '#dfe8ee', 1.6, 'stroke-dasharray="4 6"'), f'<g transform="rotate(20 660 388)">{tube(660, 392, .62)}</g>']
b += [note(560+i*46, 300+i*24, '♪', 24-3*i, '#dfe8ee') for i in range(4)]
b = [q.replace('q4 3.5 7 0', 'q4 -4 7 0').replace('q4 3 8 0', 'q4 -4 8 0') for q in b]   # nobody smiles here
save('3-gone.svg', 800, 470, b, 'Night on a slope. In the light of a lamp a boy stands in a hole in the snow, a small woman lies on her stomach and stretches out her hand, and a brass tube slides away down into the dark')

# ---- 4: the straight way and the way of the goat
Z, ax, ay = 11.4, 500, 430
def W(e, n): return ax+Z*e+1e-6, ay-Z*n+1e-6
def G(r, n): p, q = field(r, n); return W(p-40, q+30)
b = [f'<rect width="800" height="520" fill="{SNOW}"/>']
b += [way([G(40, n) for n in range(-20, 70, 2)], ROCK, 2, 'stroke-dasharray="3 6"'), line(*W(-40, 30), *W(0, 0), ROCK, 2, 'stroke-dasharray="3 6"'), line(*W(-40, 30), *W(0, 30), ROCK, 2, 'stroke-dasharray="3 6"')]
b += [arrow(*W(0, 0), *W(-8, 6), BLUE, 4, 13), line(*W(-8, 6), *W(11.2, 31.6), RED, 4, 'stroke-dasharray="11 7"')]
for n in range(0, 32, 8):
    t = T0+n/50; x, y = G(40, n); b += [arrow(x, y, x-6.4*Z*sin(t), y-6.4*Z*cos(t), GREEN, 5, 14)]
hx, hy = W(11.2, 31.6)
b += [f'<ellipse cx="{hx:.0f}" cy="{hy:.0f}" rx="17" ry="11" fill="{NIGHT}" stroke="{INK}" stroke-width="2"/>', bold(hx+26, hy+7, 'hole', 20, RED, 'start'), line(ax, ay+14, ax, ay-34, RED, 11), bold(ax+16, ay+18, 'stake', 20, INK, 'start')]
b += [cat(480, 96, .95, look=1), cheese(ax, ay-30*Z, 1.1), line(ax+16, ay-30*Z, hx-20, hy+2, INK, 1.8, 'stroke-dasharray="4 5"'), bold(ax+64, ay-30*Z+24, '11 m', 19)]
b += [stake(44, 92, 46, 11).replace(RED, WOOD), bold(70, 64, 'post', 20, INK, 'start'), bold(222, 78, '40 m', 19), goat(330, 330, 1.1, 1), arrow(740, 490, 740, 446, INK, 2.6, 12), bold(740, 438, 'N', 18)]
save('4-goat.svg', 800, 520, b, 'The way seen from above. From the stake ten metres towards the post, then a dashed straight line to a hole in the wrong place, and four green arrows which turn further and further to the north and end at a cat and a cheese')

# ---- the play
b = [f'<rect width="418" height="230" fill="{PAPER}"/>', f'<rect x="20" y="30" width="170" height="180" fill="{SNOW}" stroke="{INK}" stroke-width="2"/>', f'<rect x="228" y="30" width="170" height="180" fill="{SNOW}" stroke="{INK}" stroke-width="2"/>']
b += [line(20+34*i, 30, 20+34*i, 210, SOFT, 1.2) for i in range(1, 5)]+[line(20, 30+36*i, 190, 30+36*i, SOFT, 1.2) for i in range(1, 5)]
b += [way([(156, 192), (122, 192), (122, 60)], GREEN, 4), f'<circle cx="156" cy="192" r="7" fill="{RED}" stroke="{INK}"/>', cheese(122, 60, 1)]
q = [(320+4.6*(field(40, n)[0]-40), 190-4.6*(field(40, n)[1]+30)) for n in range(0, 33, 8)]
b += [way([(320, 190), *q], GREEN, 4), f'<circle cx="320" cy="190" r="7" fill="{RED}" stroke="{INK}"/>', cheese(*q[-1], 1), bold(105, 22, 'map', 17), bold(313, 22, 'snow', 17)]
save('play-still.svg', 418, 230, b, 'On the left a way with a corner on a map with squares, on the right the same way on the snow, where it is bent')
