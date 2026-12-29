"""The pictures of N2 2.1. The meadow is a circle of three lengths around a post, and the distances are the numbers of sums.py."""
from math import cos, pi, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, WOOD, cat, line, person, save, text

SKY, GRASS, MEADOW, SNOW = '#e4ebee', '#b9cfa0', '#dcebd0', '#f7fafb'


def folk(x, y, s, look, h, w, coat, arm, hair, back='', front=''):
    """A person of this chapter in a winter coat: h is the height, w the half width, arm the place of the hand."""
    top, (ax, ay) = -h + 17, arm
    g = back + '<path d="M-7 -20 V-4 H1 M7 -20 V-4 H15" fill="none" stroke="#4b3a2e" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M{-w*.75:.0f} {top+21} H{w*.75:.0f} L{w} -18 H{-w} Z" fill="{coat}" stroke="{coat}" stroke-width="8" stroke-linejoin="round"/>' + front
    g += f'<path d="M6 {top+27} L{ax} {ay}" stroke="{PAPER}" stroke-width="12" stroke-linecap="round"/><path d="M6 {top+27} L{ax} {ay}" stroke="{coat}" stroke-width="9" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="5" fill="{SKIN}"/>'
    g += f'<circle cx="0" cy="{top}" r="15" fill="{SKIN}"/><g transform="translate(0 {top})">{hair}</g><circle cx="5" cy="{top-1}" r="1.7" fill="{INK}"/><circle cx="11" cy="{top-1}" r="1.7" fill="{INK}"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def bold(x, y, s, size, c, anchor='middle'): return text(x, y, s, size, c, anchor, 'font-weight="bold"')
def dot(x, y, c, r=6): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{PAPER}" stroke-width="1.5"/>'


def herder(x, y, s=1.0, look=1, arm=(30, -74)):
    """The herder: broad, in a coat of several fleeces, with a hood and a long staff."""
    hair = '<path d="M-17 14 C-24 -10 -14 -24 2 -22 C16 -22 20 -8 15 -5 C6 -9 -4 -9 -8 -2 C-10 6 -11 10 -17 14 Z" fill="#6b4a33"/><path d="M4 7 q4 2 8 0" fill="none" stroke="#3b3a36" stroke-width="1.6" stroke-linecap="round"/>'
    wool = ''.join(f'<circle cx="{a}" cy="{b}" r="8" fill="#e9dfc8" stroke="#c4b697" stroke-width="1.2"/>' for b in range(-90, -18, 13) for a in range(-16 - (b+90)//26, 18 + (b+90)//26, 10))
    staff = f'<path d="M{arm[0]} 0 V-138 C{arm[0]} -156 {arm[0]+18} -154 {arm[0]+16} -140" fill="none" stroke="#8a6a48" stroke-width="5" stroke-linecap="round"/>'
    return folk(x, y, s, look, 132, 18, '#d8caa8', arm, hair, staff, wool)


def sheep(x, y, s=1.0, look=1, bell=False, face='#4b423b'):
    """A sheep; (x, y) is on the ground under her middle."""
    g = ''.join(f'<path d="M{a} -16 V-2" stroke="{face}" stroke-width="5" stroke-linecap="round"/>' for a in (-15, -8, 9, 16))
    g += ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#f4efe2" stroke="#b9ad93" stroke-width="1.6"/>' for a, b, r in ((-17, -24, 10), (-9, -34, 11), (4, -36, 11), (15, -30, 10), (16, -20, 9), (2, -18, 10), (-9, -18, 9)))
    g += '<ellipse cx="0" cy="-26" rx="19" ry="12" fill="#f4efe2"/>'
    g += f'<path d="M20 -42 C28 -48 38 -40 40 -30 C40 -24 34 -23 30 -26 L20 -31 Z" fill="{face}"/><path d="M22 -42 L12 -44 L20 -36 Z" fill="{face}"/><circle cx="30" cy="-37" r="1.8" fill="#fff"/>'
    if bell: g += '<path d="M21 -30 l8 4 l-2 9 h-9 z" fill="#d6a531" stroke="#3b3a36" stroke-width="1"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look} {s})">{g}</g>'


def fence(xs, y, h=62, c='#7d6a52', wires=(20, 44)):
    """Posts on the ground at y and wires between them."""
    g = [f'<path d="M{x:.0f} {y} V{y-h}" stroke="{c}" stroke-width="9" stroke-linecap="round"/>' for x in xs]
    return ''.join([f'<path d="M{xs[0]:.0f} {y-h+w} H{xs[-1]:.0f}" stroke="#5d6b75" stroke-width="2.2"/>' for w in wires]+g)


def mist(x, y, w, h, o=.75):
    """A soft band of fog."""
    return ''.join(f'<ellipse cx="{x+a*w:.0f}" cy="{y+b*h:.0f}" rx="{w*r:.0f}" ry="{h*r:.0f}" fill="#fff" opacity="{o}"/>' for a, b, r in ((.2, .5, .3), (.45, .35, .34), (.72, .5, .32), (.5, .7, .4)))


# ---- 1: the wire, the herder inside, the children outside, the cat on the post
b = [f'<rect width="800" height="420" fill="{SKY}"/><path d="M0 250 C200 232 600 232 800 250 V420 H0 Z" fill="{GRASS}"/>']
b += [sheep(92, 238, .5, 1), sheep(700, 232, .4, -1), mist(-60, 90, 460, 170, .7), mist(380, 70, 480, 190, .7)]
b += [herder(250, 330, 1.18, 1, (34, -78)), mist(60, 270, 330, 70, .3)]
b += [fence([20, 150, 400, 560, 780], 372, 96, wires=(18, 48)), f'<path d="M388 296 C404 306 420 300 414 290 M396 300 L382 344 L392 346 M400 300 L402 350 L411 347" fill="none" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>']
b += [cat(400, 280, .82, look=1), person('oliver', 520, 402, 1.12, -1, 12), person('alice', 620, 402, 1.12, -1, -35)]
b += [f'<path d="M{x} {y} q5 -9 11 -2 q9 -3 6 6 q-8 8 -17 -4 Z" fill="#fff" stroke="#b9ad93"/>' for x, y in ((84, 292), (196, 322), (318, 291), (690, 322), (740, 290))]
b += [text(196, 408, 'in', 24, INK, extra='font-weight="bold"'), text(724, 408, 'out', 24, INK, extra='font-weight="bold"'), bold(400, 176, '?', 40, INK)]
save('1-wire.svg', 800, 420, b, 'A wire fence in the fog. A herder stands behind it, two children stand before it, and a cat sits on a post')

# ---- 2: the peg under three glasses
b = [f'<rect width="800" height="330" fill="{PAPER}"/>']
for k, (gap, name) in enumerate((('a hand', '10 centimetres'), ('a finger', '1 centimetre'), ('a hair', '0.1 millimetres'))):
    x, y = 140+260*k, 148
    b += [f'<clipPath id="g{k}"><circle cx="{x}" cy="{y}" r="112"/></clipPath><g clip-path="url(#g{k})"><rect x="{x-120}" y="{y-120}" width="240" height="240" fill="#fff"/><rect x="{x-120}" y="{y+50}" width="172" height="90" fill="{GRASS}"/><rect x="{x+52}" y="{y+50}" width="90" height="90" fill="#dfe3dc"/>']
    b += [f'<path d="M{a} {y+54} q{s} -40 {s*1.6:.0f} -{h}" fill="none" stroke="{GREEN}" stroke-width="5" stroke-linecap="round"/>' for a, s, h in ((x-96, 5, 70), (x-76, -5, 84), (x-14, 4, 76), (x+12, -3, 88), (x+30, 3, 70))]
    b += [f'<path d="M{x-46} {y+66} V{y-40}" stroke="{WOOD}" stroke-width="13" stroke-linecap="round"/><path d="M{x+52} {y+120} V{y-120}" stroke="#5d6b75" stroke-width="5"/>', '</g>', f'<circle cx="{x}" cy="{y}" r="112" fill="none" stroke="{INK}" stroke-width="5"/>']
    b += [f'<path d="M{x-40} {y-58} H{x+48}" stroke="{RED}" stroke-width="2.6"/><path d="M{x-40} {y-65} v14 M{x+48} {y-65} v14" stroke="{RED}" stroke-width="2.6"/>', bold(x+3, y-70, gap, 18, RED), text(x, 294, name, 17)]
    if k < 2: b += [f'<path d="M{x+117} {y} H{x+139}" stroke="{INK}" stroke-width="3"/><path d="M{x+133} {y-6} l9 6 l-9 6 Z" fill="{INK}"/>']
save('1-peg.svg', 800, 330, b, 'Three round glasses. In each of them a peg stands before the wire, and blades of grass stand between them')

# ---- 3: three circles
u, X, Y = 92, 330, 300
P = lambda r, a: (X+r*u*cos(a*pi/180), Y-r*u*sin(a*pi/180))  # noqa: E731
b = [f'<rect width="760" height="600" fill="{SNOW}"/><circle cx="{X}" cy="{Y}" r="{3*u}" fill="{MEADOW}" stroke="#5d6b75" stroke-width="3.5"/>']
b += [f'<circle cx="{P(3, a)[0]:.1f}" cy="{P(3, a)[1]:.1f}" r="4.5" fill="#7d6a52"/>' for a in range(0, 360, 12)]
b += [line(X, Y, *P(3, 200), INK, 2, 'stroke-dasharray="7 6"'), f'<rect x="{X-6}" y="{Y-26}" width="12" height="32" rx="3" fill="{WOOD}" stroke="{INK}"/>', text(P(1.5, 200)[0]+6, P(1.5, 200)[1]-12, '3 lengths', 17), text(X+12, Y+22, 'the post', 17, INK, 'start')]
for r, a, rad, c in ((2, 118, .82, GREEN), (3, 52, .55, GOLD), (3, 52, .3, GOLD), (3, 52, .12, GOLD), (3.75, 14, .6, BLUE)):
    x, y = P(r, a)
    b += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad*u:.1f}" fill="{c}" fill-opacity=".16" stroke="{c}" stroke-width="3.4"/>']
x, y = P(2, 118); b += [sheep(x, y+13, .72, -1)]
x, y = P(3, 52); b += [cat(x, y+4, .5)]
x, y = P(3.75, 14); b += [person('alice', x, y+30, .5, -1)]
b += [bold(P(2, 118)[0]+8, P(2, 118)[1]+.82*u+24, 'in: room on all sides', 18, GREEN), bold(556, 60, 'on the edge:', 19, '#8a6414', 'start'), text(556, 84, 'in and out,', 17, INK, 'start'), text(556, 106, 'however small', 17, INK, 'start'), bold(P(3.75, 14)[0]+18, P(3.75, 14)[1]+.6*u+24, 'out: room too', 18, BLUE)]
save('1-circles.svg', 760, 600, b, 'A round meadow with a post in the middle. One circle lies inside, one outside, and three smaller and smaller ones around a cat on the fence')

# ---- the still picture of the play
b = [f'<rect width="418" height="230" fill="#dfe3dc"/><circle cx="-560" cy="115" r="880" fill="{MEADOW}" stroke="#5d6b75" stroke-width="3.5"/><circle cx="200" cy="115" r="78" fill="{GREEN}" fill-opacity=".18" stroke="{GREEN}" stroke-width="3.4"/>', line(200, 115, 278, 115, GREEN, 3), dot(200, 115, INK, 6)]
b += [bold(238, 105, '9 m', 16, GREEN), text(60, 210, 'the meadow', 15), text(374, 210, 'out', 15)]
save('play-still.svg', 418, 230, b, 'A dot in the meadow with a circle around it. The circle does not reach the fence')
