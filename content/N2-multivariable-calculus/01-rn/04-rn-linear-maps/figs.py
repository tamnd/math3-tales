"""The pictures of N2 1.4. Each arrow and each number comes from the box of sums.py, and down on the page is down at the hook."""
from math import cos, hypot, radians, sin

from kit import BLUE, GREEN, INK, PAPER, RED, SKIN, SOFT, WOOD, arrow, line, person, save, text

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


SNOW, IRON, ALONG = '#f7fafb', '#8b939b', '#dfe8fb'


def bold(x, y, s, size=18, color=INK, anchor='middle'): return text(x, y, s, size, color, anchor, extra='font-weight="bold"')
def note(x, y, s, size=16, color=INK, anchor='middle'): return text(x, y, s, size, color, anchor)
def pull(d): return cos(radians(d)), sin(radians(d))
def rope(p): return p[0]+2*p[1], 2*p[0]+p[1]


def iron(x, y, s=1.0):
    """The iron box on its rail, seen from the side, with the four numbers on it."""
    g = [f'<circle cx="{a}" cy="-52" r="11" fill="{SOFT}" stroke="{INK}" stroke-width="2.5"/>' for a in (-34, 34)]
    g += [f'<rect x="-58" y="-41" width="116" height="82" rx="6" fill="{IRON}" stroke="{INK}" stroke-width="2.6"/><rect x="-36" y="-30" width="72" height="60" rx="4" fill="{PAPER}" stroke="{INK}"/>']
    g += [bold(a, b, t, 24) for a, b, t in ((-16, -4, '1'), (16, -4, '2'), (-16, 23, '2'), (16, 23, '1'))]
    return f'<g transform="translate({x} {y}) scale({s})">'+''.join(g)+'</g>'


# ---- 1: what comes in and what goes out, for along and for down
b = [f'<rect width="800" height="380" fill="{SNOW}"/>']
for X, (px, py), name in ((0, (1, 0), 'along: 1'), (400, (0, 1), 'down: 1')):
    q, k, y0 = rope((px, py)), 52, 118
    b += [line(X+14, 58, X+386, 58, INK, 7), iron(X+110, y0)]
    b += [arrow(X+110, y0+50, X+110+px*k, y0+50+py*k, GREEN, 6, 20), line(X+110, y0+41, X+110, y0+50, INK, 4)]
    b += [bold(X+(178 if px else 124), y0+(56 if px else 92), name, 18, GREEN, 'start')]
    x1, y1 = X+240, y0
    b += [line(X+168, y0, x1, y0, WOOD, 6), line(x1, y1, x1+q[0]*k, y1, SOFT, 2.4, 'stroke-dasharray="5 5"'), line(x1+q[0]*k, y1, x1+q[0]*k, y1+q[1]*k, SOFT, 2.4, 'stroke-dasharray="5 5"')]
    b += [arrow(x1, y1, x1+q[0]*k, y1+q[1]*k, BLUE, 6, 20), note(x1+q[0]*k/2, y1-10, str(q[0])), note(x1+q[0]*k+15, y1+q[1]*k/2+6, str(q[1])), bold(X+200, 268, 'the rope feels 2.24', 20, BLUE)]
b += [line(400, 80, 400, 290, SOFT, 1.5, 'stroke-dasharray="3 7"'), note(400, 330, 'Two directions, and the same number twice. Is that the most?', 18)]
save('4-box.svg', 800, 352, b, 'An iron box on a rail. A pull along at the hook and a pull down each make 2.24 at the rope')

# ---- 2: the sugar, the stick and the clock
b = ['<rect width="800" height="440" fill="#d9c3a0"/>']+[line(0, y, 800, y, '#c4aa82', 2) for y in range(44, 400, 44)]+['<rect y="396" width="800" height="44" fill="#a98a62"/>']
cx, cy, R = 330, 214, 104
b += [f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{PAPER}" stroke-width="4"/>']
for h in range(24): ux, uy = pull(15*h); w = 12 if h % 2 == 0 else 6; b += [line(cx+ux*R, cy+uy*R, cx+ux*(R-w), cy+uy*(R-w), PAPER, 4 if h % 2 == 0 else 2)]
b += [bold(cx+R-26, cy+6, '3', 17, PAPER), bold(cx, cy+R-18, '6', 17, PAPER), bold(cx-R+26, cy+6, '9', 17, PAPER)]
b += [line(0, 62, 800, 62, INK, 8), iron(cx, 122), line(cx, 163, cx, cy, INK, 4), f'<circle cx="{cx}" cy="{cy}" r="7" fill="{INK}"/>']
b += [line(cx+58, 122, 470, 122, WOOD, 6), f'<circle cx="512" cy="122" r="40" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>', line(552, 122, 640, 122, WOOD, 6), '<path d="M640 122 l20 -9 M640 122 l24 -2 M640 122 l22 6 M640 122 l16 12" stroke="#a56a35" stroke-width="3" stroke-linecap="round"/>']
b += [bold(512-24, 118, '1', 15), bold(512, 104, '2', 15), bold(512+25, 118, '3', 15), arrow(502, 132, 530, 121, RED, 3, 12)]
sx, sy = cx+150*cos(radians(45)), cy+150*sin(radians(45))
b += [line(cx, cy, sx, sy, RED, 3.4), line(sx+2, sy, sx+2, 356, RED, 3.4), f'<path d="M{sx-16:.1f} 352 H{sx+20:.1f} L{sx+24:.1f} 392 H{sx-20:.1f} Z" fill="#fff" stroke="{INK}" stroke-width="2"/>', note(sx+2, 380, '1 kg', 15)]
b += [line(sx-6, sy+3, 541, 342, '#6b4a2b', 7), person('oliver', 566, 420, 1.25, -1, -8), person('alice', 700, 420, 1.2, -1, 30), sevlumma(120, 420, 1.2, 1)]
save('4-sugar.svg', 800, 440, b, 'A boy holds a stick. A string runs from the hook over the stick to a bag of sugar, and a scale shows what the rope feels')

# ---- 3: the circle of pulls and the egg
b, k = [], 62
for X, Y, f, c, title in ((150, 236, lambda p: p, GREEN, 'pull at the hook'), (520, 236, rope, BLUE, 'pull at the rope')):
    pts = [f(pull(d)) for d in range(0, 361, 3)]
    b += ['<path d="M'+' L'.join(f'{X+p*k:.1f} {Y+q*k:.1f}' for p, q in pts)+f'" fill="{"#dcebdf" if c == GREEN else ALONG}" stroke="{c}" stroke-width="3"/>']
    b += [line(X, Y, X+f(pull(d))[0]*k, Y+f(pull(d))[1]*k, c, 1.2) for d in range(0, 360, 15) if d not in (0, 45, 90, 135)]
    b += [bold(X, 26, title, 19, c)]
    for d, w in ((0, 4), (90, 4), (45, 7)): p, q = f(pull(d)); b += [arrow(X, Y, X+p*k, Y+q*k, RED if d == 45 else INK, w, 20 if d == 45 else 14)]
b += [note(222, 241, '3 o’clock', 16, INK, 'start'), note(150, 322, '6 o’clock'), bold(206, 304, 'half past 4', 16, RED, 'start')]
b += [bold(520+2.12*k+10, 236+2.12*k+18, '3', 24, RED), note(520+k-8, 236+2*k+22, '3 o’clock', 16, INK, 'end'), note(520+2*k+10, 236+k+2, '6 o’clock', 16, INK, 'start'), note(604, 418, 'along and down meet the egg on its shoulder', 15, INK, 'middle')]
p, q = rope(pull(135)); b += [arrow(520, 236, 520+p*k, 236+q*k, GREEN, 4, 13), bold(520+p*k+12, 236+q*k-4, '1', 20, GREEN)]
save('4-clock.svg', 760, 434, b, 'On the left a circle of arrows of one kilo, on the right the slanting egg of the pulls at the rope')

# ---- 4: the curve over the directions
X0, Y0, kx, ky = 80, 330, 3.5, 88
def at(d, v): return X0+d*kx, Y0-v*ky
b = [line(X0, Y0, X0+185*kx, Y0, INK, 2), line(X0, Y0, X0, Y0-3.45*ky, INK, 2)]
for v, s, c, dash in ((3.1, 'rope for 310', GREEN, 'none'), (2.5, 'rope for 250', RED, '12 7'), (2, 'rope for 200', RED, '3 7')): b += [line(X0, Y0-v*ky, X0+180*kx, Y0-v*ky, c, 2.6, f'stroke-dasharray="{dash}"'), bold(X0+135*kx, Y0-v*ky-7, s, 16, c)]
b += ['<path d="M'+' L'.join(f'{at(d, hypot(*rope(pull(d))))[0]:.1f} {at(d, hypot(*rope(pull(d))))[1]:.1f}' for d in range(0, 181, 2))+f'" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linejoin="round"/>']
for d, s in ((0, '3'), (45, 'half past 4'), (90, '6'), (135, 'half past 7'), (180, '9')):
    v = hypot(*rope(pull(d))); x, y = at(d, v)
    b += [line(x, Y0, x, y, SOFT, 1.3, 'stroke-dasharray="4 5"'), f'<circle cx="{x}" cy="{y:.1f}" r="7" fill="{INK}"/>', note(x, Y0+24, s, 16)]
b += [note(X0-12, Y0-v*ky+6, str(v), 16, INK, 'end') for v in (1, 2, 3)]
b += [bold(at(135, 1)[0], at(135, 1)[1]+26, '1', 18, BLUE), bold(at(45, 3)[0], at(45, 3)[1]+28, '3', 20, BLUE), note(X0+90*kx, Y0+52, 'direction of the pull at the hook, on the clock', 16)]
save('4-curve.svg', 760, 396, b, 'A curve between 3 and 1. It goes above the rope for 250 between three and six o clock and stays below the rope for 310')

# ---- the play
b, X, Y, k = [], 118, 86, 30
b += [f'<circle cx="{X-60}" cy="{Y}" r="{k}" fill="#dcebdf" stroke="{GREEN}" stroke-width="2.4"/>', arrow(X-60, Y, X-60+k*pull(60)[0], Y+k*pull(60)[1], GREEN, 4, 13)]
pts = [rope(pull(d)) for d in range(0, 361, 5)]
b += ['<path d="M'+' L'.join(f'{270+p*k*.8:.1f} {Y+q*k*.8:.1f}' for p, q in pts)+f'" fill="{ALONG}" stroke="{BLUE}" stroke-width="2.4"/>', arrow(270, Y, 270+rope(pull(60))[0]*k*.8, Y+rope(pull(60))[1]*k*.8, BLUE, 4, 14), bold(158, Y+7, '→', 26)]
save('play-still.svg', 400, 172, b, 'A pull at the hook in a circle, and the pull at the rope in a slanting egg')
