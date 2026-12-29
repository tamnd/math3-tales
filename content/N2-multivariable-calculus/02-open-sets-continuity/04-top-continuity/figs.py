"""The pictures of N2 2.4. The snow is x*x*y/(x**4+y*y) metres high, and the lines of equal height are parabolas."""
from math import sqrt

from kit import BLUE, GREEN, INK, PAPER, RED, SOFT, WOOD, arrow, line, person, save, text

SKY, MEADOW = '#e4ebee', '#dcebd0'


def bold(x, y, s, size, c, anchor='middle'): return text(x, y, s, size, c, anchor, 'font-weight="bold"')
def dot(x, y, c, r=6): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{PAPER}" stroke-width="1.5"/>'


def goat(x, y, s=1.0, look=1, up=False):
    """Certainly, the lead goat: brown and white, horns, a beard and a bell. With up she stretches her neck."""
    g = ''.join(f'<path d="M{a} -28 L{a+d} -2" stroke="#7a5638" stroke-width="5.5" stroke-linecap="round"/>' for a, d in ((-20, -3), (-13, 2), (14, -2), (20, 3)))
    g += '<path d="M-26 -34 C-24 -48 14 -48 24 -44 C28 -34 22 -24 4 -24 C-14 -22 -26 -24 -26 -34 Z" fill="#fff" stroke="#7a5638" stroke-width="2"/><path d="M2 -46 C12 -48 26 -46 25 -36 C22 -26 10 -24 4 -24 Z" fill="#7a5638"/><path d="M-26 -38 L-33 -48" stroke="#7a5638" stroke-width="5" stroke-linecap="round"/>'
    hx, hy, r = (30, -76, -28) if up else (32, -62, 0)
    g += f'<path d="M14 -42 L{hx-5} {hy-2} L{hx+6} {hy+6} L26 -34 Z" fill="#7a5638"/><path d="M{hx-6} {(hy-40)//2+4} l10 5 l-3 11 h-10 z" fill="#d6a531" stroke="#3b3a36" stroke-width="1"/>'
    g += f'<g transform="translate({hx} {hy}) rotate({r})"><path d="M-6 -7 C0 -12 10 -8 20 2 C20 8 12 9 4 7 C-4 6 -8 0 -6 -7 Z" fill="#fff" stroke="#7a5638" stroke-width="1.8"/><path d="M-2 -9 C-8 -24 -18 -28 -24 -26 M3 -9 C0 -24 -8 -32 -14 -32" fill="none" stroke="#5c5248" stroke-width="4" stroke-linecap="round"/><path d="M-6 -3 L-16 1 L-6 4 Z" fill="#7a5638"/><path d="M8 7 l1 12 l5 -11 Z" fill="#fff" stroke="#7a5638" stroke-width="1.2"/><circle cx="6" cy="-2" r="1.9" fill="#3b3a36"/></g>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s*look} {s})">{g}</g>'


def mist(x, y, w, h, o=.75):
    """A soft band of fog."""
    return ''.join(f'<ellipse cx="{x+a*w:.0f}" cy="{y+b*h:.0f}" rx="{w*r:.0f}" ry="{h*r:.0f}" fill="#fff" opacity="{o}"/>' for a, b, r in ((.2, .5, .3), (.45, .35, .34), (.72, .5, .32), (.5, .7, .4)))


DARK = ('#e9f0f3', '#cfdfe7', '#adc7d5', '#86a9bc', '#5f879d')
S, X, Y = 330, 380, 400
def at(x, y): return X+S*x, Y-S*y  # noqa: E302


def level(h, s=S, cx=X, cy=Y, top=1.0, wide=1.0):
    """The part of the snow that is higher than h: it lies between two parabolas."""
    lo, hi = ((1-sqrt(1-4*h*h))/(2*h), (1+sqrt(1-4*h*h))/(2*h))
    out = ''
    for side in (1, -1):
        a = [(k/60*wide, min(top, lo*(k/60*wide)**2)) for k in range(61)]
        b = [(k/60*wide, min(top, hi*(k/60*wide)**2)) for k in range(60, -1, -1)]
        out += '<path d="M' + ' L'.join(f'{cx+side*s*x:.1f} {cy-s*y:.1f}' for x, y in a+b) + ' Z" fill="{}"/>'
    return out


def drift(s=S, cx=X, cy=Y, top=1.0, wide=1.0):
    g = f'<rect x="{cx-s*wide:.0f}" y="{cy-s*top:.0f}" width="{2*s*wide:.0f}" height="{s*top:.0f}" fill="{DARK[0]}"/>'
    return g + ''.join(level(h, s, cx, cy, top, wide).format(c, c) for h, c in zip((.1, .2, .3, .4), DARK[1:], strict=True))


def post(x, y): return f'<circle cx="{x}" cy="{y}" r="11" fill="{WOOD}" stroke="{INK}" stroke-width="2.5"/>'


# ---- 1: eight straight ways over the snow
b = [f'<rect width="760" height="530" fill="{MEADOW}"/>', drift()]
for m in (.5, 1, 2):
    for side in (1, -1):
        b += [line(X, Y, *at(side*min(1, 1/m), min(1, m)), RED, 4)]
b += [line(X-S, Y, X+S, Y, RED, 4), post(X, Y)]
b += [text(X, Y+34, 'the post', 18), text(X+S, Y+30, '10 m', 18, INK, 'end'), text(X-S, Y+30, '10 m', 18, INK, 'start'), bold(X, 52, 'north', 18, INK), arrow(X, 100, X, 62, INK, 4, 13)]
b += [person('oliver', 610, 512, .82, -1, -60), person('alice', 200, 512, .82, 1, 0)]
b += [f'<rect x="{262+i*50}" y="470" width="50" height="22" fill="{c}" stroke="{INK}" stroke-width="1"/>' + text(262+i*50, 512, str(10*i), 15) for i, c in enumerate(DARK)] + [text(512, 512, '50 cm', 15)]
save('4-ways.svg', 760, 530, b, 'Old snow from above. Around a post eight straight ropes run out over it. The dark part of the snow is a bent strip on each side')

# ---- 2: the height along three straight ways
b = [f'<rect width="760" height="400" fill="{PAPER}"/>', line(70, 330, 745, 330, INK, 3), line(70, 330, 70, 40, INK, 3)]
b += [line(64, 330-h*5, 740, 330-h*5, SOFT, 1.5) + text(58, 336-h*5, str(h), 16, INK, 'end') for h in (10, 20, 30, 40, 50)] + [text(80, 34, 'height in cm', 17, INK, 'start')]
for m, c, _name in ((.5, GREEN, 'flat'), (1, BLUE, 'middle'), (2, RED, 'steep')):
    pts = ' '.join(f'{70+x*440/100*1:.1f},{330-500*(m*x/100)/((x/100)**2+m*m):.1f}' for x in range(0, 151, 1))
    b += [f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="4.5"/>']
    if m < 2: b += [dot(70+440*m, 330-250, c, 9), line(70+440*m, 330, 70+440*m, 90, c, 2, 'stroke-dasharray="6 6"')]
b += [bold(150, 104, 'flat', 20, GREEN), bold(560, 74, 'middle', 20, BLUE), bold(690, 196, 'steep', 20, RED)]
b += [text(70+440*x/10, 356, f'{x} m', 17) for x in (2.5, 5, 10)] + [text(66, 356, 'the post', 17), text(740, 386, 'metres to the east of the post', 17, INK, 'end')]
save('4-humps.svg', 760, 400, b, 'Three curves of height. Each starts at nought at the post. The flat way has its hump at five metres and the middle one at ten')

# ---- 3: at the post, on a straight way and on the bent way
b = [f'<rect width="760" height="440" fill="{SKY}"/>', mist(60, 40, 640, 220, .5), f'<rect y="380" width="760" height="60" fill="{MEADOW}"/>']
def cm(h): return 380-h*1.75  # noqa: E302


b += [f'<path d="M560 380 L560 {cm(50):.0f} C620 {cm(51):.0f} 700 {cm(50):.0f} 760 {cm(51):.0f} V380 Z" fill="#dfe9ee" stroke="#86a9bc" stroke-width="3"/>']
for x in (190, 550):
    b += [f'<rect x="{x-10}" y="{cm(185):.0f}" width="20" height="{380-cm(185):.0f}" rx="4" fill="{WOOD}" stroke="{INK}" stroke-width="2.5"/>']
    b += [line(x+10, cm(172), x+46, cm(172), INK, 3)]
    if x < 300: b += [line(x+44, cm(172), x+44, cm(166), INK, 2), f'<path d="M{x+30} {cm(166):.0f} l18 -4 l12 10 l-6 14 l-22 2 l-8 -10 Z" fill="#fff" stroke="#86a9bc" stroke-width="2.4"/>']
b += [goat(318, 380, 2.2, -1, 1), goat(682, cm(50), 2.2, -1, 1), line(570, cm(172), 582, cm(146), INK, 2), f'<path d="M566 {cm(146):.0f} l18 -4 l12 10 l-6 14 l-22 2 l-8 -10 Z" fill="#fff" stroke="#86a9bc" stroke-width="2.4"/>']
b += [line(40, cm(h), 58, cm(h), INK, 2)+text(64, cm(h)+6, t, 16, INK, 'start') for h, t in ((160, '160'), (120, '120'), (50, '50'), (0, '0 cm'))] + [line(40, cm(0), 40, cm(185), INK, 3)]
b += [line(104, cm(120), 400, cm(120), RED, 2.5, 'stroke-dasharray="8 7"'), line(470, cm(170), 745, cm(170), RED, 2.5, 'stroke-dasharray="8 7"'), bold(742, cm(170)-9, '170', 18, RED, 'end')]
b += [bold(265, 420, 'a straight way', 19, INK), bold(640, 420, 'the bent way', 19, INK)]
save('4-salt.svg', 760, 440, b, 'Two goats at a post with a piece of salt. The one in the grass cannot reach it. The other one stands on half a metre of snow and can')

# ---- 4: the humps lie on a bend
b = [f'<rect width="760" height="450" fill="{MEADOW}"/>', drift()]
for m in (.25, .5, 1, 2):
    b += [line(X, Y, *at(min(1, 1/m), min(1, m)), RED, 3, 'stroke-dasharray="9 7"')]
    if m <= 1: b += [dot(*at(m, m*m), INK, 10)]
b += [f'<polyline points="{" ".join(f"{X+S*k/50:.1f},{Y-S*(k/50)**2:.1f}" for k in range(51))}" fill="none" stroke="{INK}" stroke-width="5"/>', line(X-S, Y, X+S, Y, WOOD, 4), post(X, Y)]
b += [f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>'+bold(x+w/2, y+21, t, 17, INK) for x, y, w, t in ((598, 24, 112, '10 m, 10 m'), (420, 300, 104, '5 m, 2.5 m'))] + [text(X, Y+34, 'the post', 18), goat(150, 250, 1.1, 1, 0)]
save('4-bend.svg', 760, 450, b, 'The snow from above. The humps of the straight ways are joined by one bent line, which ends at the post')

# ---- the still picture of the play
b = [f'<rect width="418" height="230" fill="{PAPER}"/>', drift(150, 209, 190, 1.0, 1.2), line(29, 190, 389, 190, WOOD, 3)]
b += [line(209, 190, 359, 100, RED, 3.5), f'<polyline points="{" ".join(f"{209-150*k/40:.1f},{190-150*(k/40)**2:.1f}" for k in range(41))}" fill="none" stroke="{INK}" stroke-width="4"/>', f'<circle cx="209" cy="190" r="8" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>', goat(70, 60, .55, 1, 0), bold(209, 222, '40 cm?', 17, INK)]
save('play-still.svg', 418, 230, b, 'Snow from above with a straight way and a bent way to the post')
