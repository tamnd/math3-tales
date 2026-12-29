"""The pictures of N2 1.5. The angle of the slope, both poles and the arrow are the numbers of sums.py."""
from math import acos, cos, pi, radians, sin, tan

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, WOOD, arrow, cat, line, person, save, text

FUR, FROST = '#8a7768', '#c3c8cc'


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


def clearer(x, y, s=1.0, look=1, up=False):
    """A snow clearer of the railway: flat cap, sash, and a shovel that he holds level or upright."""
    hair = '<path d="M-15 -4 C-14 -20 12 -20 15 -5 Z" fill="#26365e"/><path d="M8 -5 H22" stroke="#26365e" stroke-width="4" stroke-linecap="round"/>' + f'<path d="M3 7 H11" stroke="{INK}" stroke-width="1.4"/>'
    front = f'<path d="M-9 -84 L13 -30" stroke="{GOLD}" stroke-width="6"/>'
    shovel = '<g transform="translate(26 -58)">' + ('<path d="M0 34 V-40" stroke="#8a6a48" stroke-width="5" stroke-linecap="round"/><path d="M-11 -68 H11 V-46 Q0 -34 -11 -46 Z" fill="#7d8790"/>' if up else '<path d="M-24 4 L30 -2" stroke="#8a6a48" stroke-width="5" stroke-linecap="round"/><path d="M28 -14 L54 -16 V10 L30 10 Q24 -2 28 -14 Z" fill="#7d8790"/>') + '</g>'
    return folk(x, y, s, look, 124, 14, '#36508a' if up else '#5b6f9a', (26, -58), hair) + f'<g transform="translate({x} {y}) scale({s*look} {s})">{front}{shovel}</g>'



SNOW, SKY, DEEP = '#f7fafb', '#cfe3ee', '#dbe7ee'
W = acos(8/9)
def bold(x, y, s, size=18, c=INK, anchor='middle'): return text(x, y, s, size, c, anchor, 'font-weight="bold"')
def note(x, y, s, size=16, c=INK, anchor='middle'): return text(x, y, s, size, c, anchor)
def sit(x, y, s=1.0): return cat(x, y, s)


# ---- 1: the empty slope
X0, Y0 = 210, 404
def snow(x): return Y0-(x-X0)*tan(W)
b = [f'<rect width="800" height="450" fill="{SKY}"/>', '<path d="M0 214 Q60 176 120 196 Q190 160 262 190 Q330 172 380 214 L470 262 V300 H0 Z" fill="#fff"/><path d="M0 262 L70 224 L150 246 L232 218 L330 262 L420 300 V410 H0 Z" fill="#b9c6cf"/>']
b += [f'<path d="M0 {Y0} H{X0} L800 {snow(800):.1f} V450 H0 Z" fill="{SNOW}" stroke="#b9c6cf" stroke-width="2.5"/>']
b += [f'<path d="M{x} {snow(x)+30:.1f} l{26*cos(W):.1f} {-26*sin(W):.1f}" stroke="#dfe8ed" stroke-width="4" stroke-linecap="round"/>' for x in (330, 420, 505, 585, 660, 735)]
b += [f'<g transform="translate(300 {snow(300):.1f}) rotate({-W*180/pi:.1f})"><path d="M-17 -3 Q-8 -9 0 -4 T18 -5 V5 Q8 9 0 4 T-17 6 Z" fill="{RED}"/></g>']
ox = 478
for dx in (-44, -30, -16, 16, 30): b += [f'<ellipse cx="{ox+dx}" cy="{snow(ox+dx)+1:.1f}" rx="4.5" ry="3" fill="#7f95a3" transform="rotate({-W*180/pi:.1f} {ox+dx} {snow(ox+dx)+1:.1f})"/>']
b += [line(ox, snow(ox)+3, ox, snow(ox)-108, WOOD, 6), f'<rect x="{ox-14}" y="{snow(ox)-74:.1f}" width="8" height="34" rx="4" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/><circle cx="{ox-10}" cy="{snow(ox)-57:.1f}" r="2.6" fill="{PAPER}"/>']
b += [person('oliver', 532, snow(532)+3, 1.1, -1, 14), person('alice', 626, snow(626)+3, 1.1, -1, 20), cat(722, snow(722)+4, .9)]
b += [f'<ellipse cx="596" cy="{snow(626)-46:.1f}" rx="17" ry="10" fill="#e3b778" stroke="#8d6a45" stroke-width="2.4" transform="rotate(-24 596 {snow(626)-46:.1f})"/>']
b += [person('abel', 178, Y0+18, 1.1, 1, 10), sevlumma(116, Y0+18, 1.1), clearer(34, Y0+18, 1.0)]
save('5-slope.svg', 800, 450, b, 'A smooth white slope with a red rag on it. A boy holds a pole upright, a girl beside him holds a slice of bread')

# ---- 2: two ways and the arrow, seen from the south-west and from above
A, H, K = radians(24), radians(24), 40
def see(p, o=(232, 330)):
    e, n, u = p
    return o[0]+K*(e*cos(A)+n*sin(A)), o[1]-K*(u*cos(H)+(n*cos(A)-e*sin(A))*sin(H))
def way(p, q, c, w, h=16): return arrow(*see(p), *see(q), c, w, h)
def path(ps, fill, c='none', w=2.0, extra=''): return '<path d="M'+' L'.join('{:.1f} {:.1f}'.format(*see(p)) for p in ps)+f' Z" fill="{fill}" stroke="{c}" stroke-width="{w}" {extra}/>'
b = [path([(-2, -3, -1.75), (11.6, -3, -.05), (11.6, 4, 3.45), (-2, 4, 1.75)], '#e8f0f4', '#9fb2be', 2.5)]
b += [line(*see((s-1, -3, (s-1)/8-1.5)), *see((s-1, 4, (s-1)/8+2)), '#d9e4ea', 1.6) for s in range(12)]
b += [line(*see((0, 0, 0)), *see((8, 0, 0)), INK, 1.8, 'stroke-dasharray="5 5"'), line(*see((8, 0, 0)), *see((8, 0, 1)), INK, 1.8, 'stroke-dasharray="5 5"')]
b += [way((0, 0, 0), (8, 0, 1), GREEN, 6, 18), way((0, 0, 0), (0, 2, 1), GREEN, 6, 18), way((0, 0, 0), (-1, -4, 8), BLUE, 7, 22)]
for d in ((8/65**.5, 0, 1/65**.5), (0, 2/5**.5, 1/5**.5)):
    n, s = (-1/9, -4/9, 8/9), .62
    p, q, r = tuple(s*x for x in d), tuple(s*(x+y) for x, y in zip(d, n, strict=True)), tuple(s*x for x in n)
    b += ['<path d="M{:.1f} {:.1f} L{:.1f} {:.1f} L{:.1f} {:.1f}" fill="none" stroke="{}" stroke-width="2.6"/>'.format(*see(p), *see(q), *see(r), INK)]
b += [f'<circle cx="232" cy="330" r="7" fill="{RED}"/>', bold(190, 336, 'red rag', 16, RED)]
x, y = see((8, 0, 1)); b += [bold(x+12, y+18, '(8, 0, 1)', 19, GREEN, 'start'), note(see((4, 0, 0))[0]-6, see((4, 0, 0))[1]+24, '8 to the east', 16), note(x+12, y+40, '1 up', 16, INK, 'start')]
x, y = see((0, 2, 1)); b += [bold(x+14, y-8, '(0, 2, 1)', 19, GREEN, 'start'), note(x+14, y-30, '2 to the north, 1 up', 16, INK, 'start')]
x, y = see((-1, -4, 8)); b += [bold(x+26, y+16, '(−1, −4, 8)', 22, BLUE, 'start'), note(x+34, y+40, 'square to both, and 9 long', 16, INK, 'start')]
save('5-arrow.svg', 760, 480, b, 'A slope with two arrows that lie in the snow, one to the east and one to the north, and a long arrow that stands square on both')

# ---- 3: the slope from the side
k, sx, sy = 118, 452, 372
ux, uy, nx, ny = cos(W), -sin(W), -sin(W), -cos(W)       # up the slope and out of the snow
fx, fy = sx+2*k*nx, sy+2*k*ny
def top(t): return fx+t*k*ux, fy+t*k*uy
(l, m), (r, q) = top(-3.6), top(4.2)
b = [f'<rect width="760" height="470" fill="{SKY}"/><path d="M{l:.1f} {m:.1f} L{r:.1f} {q:.1f} V470 H{l:.1f} Z" fill="{SNOW}" stroke="#9fb2be" stroke-width="3"/>']
b += [f'<path d="M{sx-.2*k:.1f} {sy} h{.4*k:.1f} V470 h{-.4*k:.1f} Z" fill="#8b98a3" stroke="{INK}" stroke-width="2.4"/>', bold(sx, sy+50, '1', 30, PAPER)]
b += [line(sx, sy-2.25*k, sx, sy-.15*k, RED, 9), line(fx+.1*k*nx, fy+.1*k*ny, sx, sy, BLUE, 9)]
b += [f'<path d="M{fx+17*ux:.1f} {fy+17*uy:.1f} l{-17*nx:.1f} {-17*ny:.1f} l{-17*ux:.1f} {-17*uy:.1f}" fill="none" stroke="{INK}" stroke-width="2.6"/>']
b += [line(sx+34, sy-.15*k, sx+34, sy, RED, 3), line(sx+27, sy-.15*k, sx+41, sy-.15*k, RED, 3), line(sx+27, sy, sx+41, sy, RED, 3), bold(sx+50, sy-3, '15 cm short', 17, RED, 'start')]
b += [bold(sx+16, sy-1.2*k, 'straight down: 2.25 m', 18, RED, 'start'), bold((fx+sx)/2-20, (fy+sy)/2+18, 'square: 2 m', 18, BLUE, 'end')]
px, py = top(.52); b += [f'<g transform="rotate({-W*180/pi:.1f} {px:.1f} {py:.1f})">'+bold(px+8, py-14, '1.03 m', 17)+'</g>', note(30, 40, 'The pole is 2.10 m long.', 18, INK, 'start')]
save('5-section.svg', 760, 470, b, 'The slope from the side. A pole that goes straight down stops 15 centimetres above the stone, a pole that stands square to the snow reaches it')

# ---- 4: stone one
b = [f'<rect width="800" height="440" fill="{SKY}"/><path d="M0 150 Q90 96 190 128 Q300 84 420 122 Q520 92 640 126 Q720 104 800 132 V210 H0 Z" fill="#fff"/><path d="M0 206 L110 172 L240 198 L380 168 L520 200 L660 174 L800 204 V300 H0 Z" fill="#b9c6cf"/>']
b += [f'<path d="M0 262 Q200 236 400 246 T800 236 V440 H0 Z" fill="{SNOW}"/>', '<path d="M640 238 Q650 270 700 290 Q760 312 800 316 V356 Q730 350 676 318 Q622 288 614 240 Z" fill="#9cc7de" stroke="#5b9dbd" stroke-width="2.5"/><path d="M646 262 q12 18 34 28 M700 306 q26 14 52 18" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round"/>']
b += ['<path d="M176 262 L520 262 L488 412 H212 Z" fill="#c4dbe8" stroke="#8fb2c6" stroke-width="3"/><path d="M190 326 H506 M200 370 H498" stroke="#aecbdb" stroke-width="2.4"/>']
b += [f'<path d="M330 296 h58 v116 h-58 Z" fill="#8b98a3" stroke="{INK}" stroke-width="2.6"/><path d="M330 296 l12 -12 h58 l-12 12 Z" fill="#aab6bf" stroke="{INK}" stroke-width="2.4"/><path d="M388 296 l12 -12 v116 l-12 12 Z" fill="#74818c" stroke="{INK}" stroke-width="2.4"/>', bold(359, 364, '1', 40, PAPER)]
b += [line(424, 412, 424, 206, WOOD, 7), sevlumma(276, 410, 1.12, 1, (34, -72)), person('oliver', 580, 330, 1.12, 1, 24), person('alice', 112, 340, 1.12, 1, 20), cat(486, 256, .85)]
b += ['<g transform="translate(150 280) rotate(-8)"><rect x="-17" y="-13" width="34" height="25" rx="2" fill="#7a5230" stroke="#3b3a36" stroke-width="2"/><path d="M-13 -9 H13 V8 H-13 Z" fill="#fff"/><path d="M0 -9 V8 M-10 -4 H-3" stroke="#3b3a36" stroke-width="1.4"/></g>']
b += [f'<path d="M{x} {y} q22 -9 44 0 t44 0" fill="none" stroke="#6f93a8" stroke-width="3.4" stroke-linecap="round"/>' for x, y in ((440, 60), (520, 84), (560, 44))]
b += [arrow(650, 64, 730, 64, '#6f93a8', 5, 18), note(690, 96, 'east', 17)]
save('5-stone.svg', 800, 440, b, 'A square grey stone with a one on it stands in a pit in the snow. The mapmaker stands beside it, a girl holds a brown book, and a stream runs away on the right')

# ---- the play
b, k, sx, sy = [f'<rect width="400" height="190" fill="{SKY}"/>'], 56, 214, 164
fx, fy = sx+2*k*nx, sy+2*k*ny
(l, m), (r, q) = top(-4.5), top(5.5)
b += [f'<path d="M{l:.1f} {m:.1f} L{r:.1f} {q:.1f} V190 H{l:.1f} Z" fill="{SNOW}" stroke="#9fb2be" stroke-width="2.4"/>', line(*top(1.6), sx, sy, RED, 5, 'stroke-dasharray="7 6"'), line(fx+.3*k*nx, fy+.3*k*ny, sx, sy, BLUE, 6)]
b += [f'<rect x="{sx-12}" y="{sy}" width="24" height="26" fill="#8b98a3" stroke="{INK}" stroke-width="2"/>', bold(sx+66, sy-14, 'clack?', 18)]
save('play-still.svg', 400, 190, b, 'A slope of snow from the side, a stone below it and two poles that point at the stone')
