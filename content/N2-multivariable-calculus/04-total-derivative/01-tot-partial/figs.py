"""The pictures of N2 4.1. The snow is the shoulder of sums.py."""
from math import cos, pi, sin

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


SNOW, SKY, ROCK, IRON = '#f7fafb', '#cfe3ee', '#b9c6cf', '#6d7780'
def bold(x, y, s, size=18, c=INK, anchor='middle'): return text(x, y, s, size, c, anchor, 'font-weight="bold"')
def note(x, y, s, size=16, c=INK, anchor='middle'): return text(x, y, s, size, c, anchor)
def stake(x, y, h, w=12): return f'<rect x="{x-w/2:.1f}" y="{y-h:.1f}" width="{w}" height="{h+14:.1f}" rx="3" fill="{RED}" stroke="{INK}" stroke-width="1.4"/>'
def tube(x, y, s=1.0): return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><rect x="-44" y="-15" width="88" height="15" rx="7" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/><rect x="-18" y="-12" width="36" height="9" rx="4" fill="#dff0e4" stroke="{INK}"/><ellipse cx="0" cy="-8" rx="7" ry="3.4" fill="#fff" stroke="{INK}"/></g>'


# ---- 1: the stick, held level, to the east and to the north
b = [f'<rect width="800" height="400" fill="{SKY}"/>', f'<rect x="396" width="8" height="400" fill="{PAPER}"/>']
M = 190   # pixels for one metre
x0, y0 = 120, 250
b += [f'<path d="M0 {y0-.4*120:.0f} L396 {y0+.4*276:.0f} V400 H0 Z" fill="{SNOW}" stroke="{ROCK}" stroke-width="3"/>', stake(x0, y0, 130)]
b += [line(x0+M, y0, x0+M, y0+.4*M, RED, 4), f'<rect x="{x0}" y="{y0-9}" width="{M}" height="9" fill="{IRON}" stroke="{INK}"/>', tube(x0+M/2, y0-9), bold(x0+M+10, y0+48, '40 cm', 20, RED, 'start'), bold(x0+M/2, y0-40, '1 m', 19), bold(330, 44, 'east', 22), arrow(290, 60, 372, 60, INK, 2.6, 12)]
b += [person('alice', 52, y0-22, 1.15, 1, -14)]
x0, y0 = 500, 300
b += [f'<path d="M404 {y0+.3*96:.0f} L800 {y0-.3*300:.0f} V400 H404 Z" fill="{SNOW}" stroke="{ROCK}" stroke-width="3"/>', stake(x0, y0, 130), line(x0+9, y0, x0+9, y0-.3*M, GREEN, 4)]
b += [f'<rect x="{x0}" y="{y0-.3*M-9:.0f}" width="{M}" height="9" fill="{IRON}" stroke="{INK}"/>', tube(x0+M/2, y0-.3*M-9), bold(x0+18, y0-22, '30 cm', 20, GREEN, 'start'), bold(x0+M/2, y0-.3*M-40, '1 m', 19), bold(676, 44, 'north', 22), arrow(630, 60, 722, 60, INK, 2.6, 12)]
b += [person('oliver', 756, y0-76, 1.1, -1, -20)]
save('1-stick.svg', 800, 400, b, 'Twice an iron stick of one metre is held level with a bubble tube. To the east there are 40 centimetres of air under its end, and to the north the snow is 30 centimetres higher after one metre')

# ---- 2: two cuts through the shoulder
K, ox, oy = 66, 21, 290
def h(x, y): return 19.5-(x*x+2*y*y)/40
def P(x, y): return ox+K*(x+.55*y)+60, oy-K*(.42*y+1.35*(h(x, y)-16))+20
def path(pts, c, w, extra=''): return '<path d="M'+' L'.join('{:.1f} {:.1f}'.format(*p) for p in pts)+f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
X0, X1, Y0, Y1 = 4, 10, -6, 0
fx = [X0+(X1-X0)*i/40 for i in range(41)]; fy = [Y0+(Y1-Y0)*i/40 for i in range(41)]
edge = [P(x, Y0) for x in fx]+[P(X1, y) for y in fy]+[P(x, Y1) for x in fx[::-1]]+[P(X0, y) for y in fy[::-1]]
b = [f'<rect width="800" height="470" fill="{SKY}"/>', '<path d="M'+' L'.join('{:.1f} {:.1f}'.format(*p) for p in edge)+f' Z" fill="{SNOW}" stroke="{ROCK}" stroke-width="2"/>']
b += [path([P(x, y) for x in fx], '#d3dfe6', 1.6) for y in range(-5, 0)]+[path([P(x, y) for y in fy], '#d3dfe6', 1.6) for x in range(5, 10)]
b += [path([P(x, -3) for x in fx], RED, 5), path([P(8, y) for y in fy], BLUE, 5)]
sx, sy = P(8, -3)
b += [stake(sx, sy, 60, 9)]
x, y = P(10, -3); b += [bold(x+12, y+6, 'east', 20, RED, 'start'), note(x+12, y+28, '−0.4', 18, RED, 'start')]
x, y = P(8, 0); b += [bold(x+4, y-34, 'north', 20, BLUE), note(x+4, y-12, '+0.3', 18, BLUE)]
save('2-cuts.svg', 800, 470, b, 'A white shoulder of a mountain with a net of lines on it. A red line runs to the east through the stake and falls, and a blue line runs to the north through the stake and rises')

# ---- 3: the pegs from above
c, R = (250, 240), 150
b = [f'<rect width="760" height="480" fill="{SNOW}"/>', f'<circle cx="{c[0]}" cy="{c[1]}" r="{R}" fill="#fff" stroke="{ROCK}" stroke-width="3"/>']
b += [line(*c, c[0]+R, c[1], ROCK, 2.4), line(c[0]+R, c[1], c[0]+R, c[1]-R, ROCK, 2.4, 'stroke-dasharray="6 6"')]
for d, lab, anchor in ((0, '−0.40', 'start'), (45, '−0.07', 'start'), (90, '+0.30', 'middle'), (135, '+0.49', 'end'), (180, '+0.40', 'end'), (225, '+0.07', 'end'), (270, '−0.30', 'middle'), (315, '−0.50', 'start')):
    x, y = c[0]+R*cos(d*pi/180), c[1]-R*sin(d*pi/180); f = d in (0, 45, 90, 180, 225, 270)
    dx, dy = {'start': 14, 'end': -14, 'middle': 0}[anchor], {90: -16, 270: 32}.get(d, 6)
    if d == 45: dx, dy = 8, 30
    b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="{WOOD if f else "#fff"}" stroke="{INK}" stroke-width="1.6"/>', bold(x+dx, y+dy, lab, 19, (RED if lab[0] == '−' else GREEN), anchor)] if f else [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="#fff" stroke="{ROCK}" stroke-width="2"/>', note(x+dx, y+dy, '?', 20, INK, anchor)]
q = (c[0]+R, c[1]-R)
b += [line(*c, *q, BLUE, 3), f'<circle cx="{q[0]}" cy="{q[1]}" r="9" fill="{BLUE}" stroke="{INK}" stroke-width="1.6"/>', bold(q[0]+18, q[1]+2, '1.41 m', 20, BLUE, 'start'), note(q[0]+18, q[1]+26, 'the corner peg, 10 cm lower', 16, INK, 'start')]
b += [f'<circle cx="{c[0]}" cy="{c[1]}" r="10" fill="{RED}" stroke="{INK}" stroke-width="1.6"/>', arrow(690, 440, 690, 380, INK, 2.6, 12), bold(690, 370, 'N', 18)]
b += [person('oliver', 600, 440, 1.25, -1, 10), cat(500, 440, .8, look=-1)]
save('3-pegs.svg', 760, 480, b, 'Pegs on a circle of one metre around the red stake, each with its slope. One blue peg stands outside the circle at a distance of 1.41 metres')

# ---- 4: one minute past nine
b = [f'<rect width="800" height="440" fill="{SKY}"/>', '<path d="M0 60 L260 0 H800 V440 H0 Z" fill="#fff6d8"/>', '<circle cx="690" cy="66" r="34" fill="#f3c44b"/>']
b += [''.join(line(690+46*cos(a*pi/6), 66-46*sin(a*pi/6), 690+62*cos(a*pi/6), 66-62*sin(a*pi/6), '#f3c44b', 5) for a in range(12))]
b += [f'<path d="M0 170 Q300 220 800 352 V440 H0 Z" fill="{SNOW}" stroke="{ROCK}" stroke-width="2"/>', stake(170, 206, 84, 13)]
b += [person('oliver', 392, 316, 1.25, -1, 50), f'<path d="M300 250 Q352 268 390 262 Q440 272 486 290 L520 330 L300 330 Z" fill="{SNOW}"/><path d="M322 252 Q352 270 392 264 Q438 268 470 286" fill="none" stroke="{ROCK}" stroke-width="3"/>']
b += [person('alice', 288, 238, 1.15, 1, 8), person('abel', 74, 184, 1.1, 1, 20), sevlumma(560, 306, 1.2, -1), cat(640, 326, .85, look=-1)]
b += [f'<circle cx="{x}" cy="{y}" r="5" fill="{WOOD}" stroke="{INK}"/>' for x, y in ((214, 214), (232, 222), (206, 228), (150, 218))]
save('4-hip.svg', 800, 440, b, 'The sun has come over the ridge. A boy stands in the snow up to the hip and lifts one arm, a girl reaches for him, and a professor, a small woman and a cat look on')

# ---- the play
b = [f'<rect width="418" height="230" fill="{SNOW}"/>', f'<circle cx="110" cy="112" r="78" fill="#fff" stroke="{ROCK}" stroke-width="3"/>', line(110, 112, 176, 74, BLUE, 8), f'<circle cx="110" cy="112" r="8" fill="{RED}" stroke="{INK}"/>']
b += [bold(110+94*cos(d*pi/2), 118-94*sin(d*pi/2), s, 16) for d, s in enumerate('ENWS')]
b += [f'<path d="M226 90 Q310 112 408 170 V230 H226 Z" fill="#dde8ee" stroke="{ROCK}" stroke-width="3"/>', stake(300, 113, 46, 8), line(300, 113, 370, 113, BLUE, 6), line(370, 113, 370, 146, RED, 5), bold(330, 50, '?', 30)]
save('play-still.svg', 418, 230, b, 'A stick turns around a red stake like the hand of a clock, and beside it is a cut through the snow')
