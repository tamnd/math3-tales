"""The pictures of A1 9.4: the Twin Teapot, the difference that halves, the rope across the channel, the paths in the plane, the still of the play."""
from math import exp, log

from kit import BLUE, GOLD, INK, PAPER, RED, arrow, cat, cos, line, person, radians, save, sin, text

ROWAN = ('oliver', dict(coat='#d08a2e', hair='#8c3f22', h=128))
GOATHERD = ('nell', dict(coat='#6d7a4a', hair='#d9d2c0'))
HOT, COLD = '#c2410c', '#2f6fae'


def blend(t):
    """The colour of tea at t degrees, from blue at 20 to red at 80."""
    s = max(0, min(1, (t-20)/60)); a, b = (74, 134, 184), (205, 78, 36)
    return '#' + ''.join(f'{round(p+(q-p)*s):02x}' for p, q in zip(a, b, strict=True))


def pot(x, y, s, t, look=1):
    """A brass teapot whose front is cut open, so that the tea shows its colour, with a long thermometer in the lid."""
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})">'
    g += f'<path d="M58 -66 C92 -70 88 -112 112 -116 L122 -106 C104 -100 104 -48 58 -34 Z" fill="{GOLD}" stroke="{INK}" stroke-width="3"/><path d="M-58 -84 C-112 -96 -112 -22 -56 -28" fill="none" stroke="{INK}" stroke-width="13"/><path d="M-58 -84 C-112 -96 -112 -22 -56 -28" fill="none" stroke="{GOLD}" stroke-width="7"/>'
    g += f'<path d="M-46 -112 C-78 -92 -78 -18 -44 0 H44 C78 -18 78 -92 46 -112 Z" fill="{GOLD}" stroke="{INK}" stroke-width="3"/><path d="M-39 -92 C-60 -76 -60 -26 -36 -10 H36 C60 -26 60 -76 39 -92 Z" fill="{blend(t)}" stroke="{INK}" stroke-width="2"/>'
    g += f'<path d="M-38 -112 Q0 -136 38 -112 Z" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>'
    g += f'<rect x="-6" y="-230" width="12" height="176" rx="6" fill="#fff" stroke="{INK}" stroke-width="2.2"/><rect x="-3" y="{-62-(t-10)*2.1:.1f}" width="6" height="{(t-10)*2.1+6:.1f}" fill="{RED}"/><circle cx="0" cy="-50" r="10" fill="{RED}" stroke="{INK}" stroke-width="2.2"/>'
    return g + ''.join(line(6, -62-(m-10)*2.1, 14 if m % 20 == 0 else 10, -62-(m-10)*2.1, INK, 1.6) for m in range(40, 90, 10)) + '</g>'


def rod(x1, x2, y, w=16): return f'<rect x="{x1}" y="{y-w/2}" width="{x2-x1}" height="{w}" rx="4" fill="#c97b4a" stroke="{INK}" stroke-width="2.4"/>'


# ---- 1. the Twin Teapot
W, H = 760, 420
b = [f'<rect width="{W}" height="{H}" fill="#efe3cd"/>', '<path d="M20 40 h110 v120 h-110 Z" fill="#aab8bf" stroke="#6f5a41" stroke-width="9"/>', line(75, 42, 75, 158, '#6f5a41', 6), *(line(x, y, x-6, y+18, '#dfe8ec', 2.4) for x, y in ((45, 60), (62, 96), (40, 124), (98, 58), (112, 100), (92, 128)))]
b += [f'<rect y="330" width="{W}" height="90" fill="#cda877"/>', line(0, 330, W, 330, '#a88553', 4)]
b += [rod(262, 478, 262, 18), pot(222, 330, 1.05, 80, -1), pot(518, 330, 1.05, 20), arrow(318, 228, 424, 228, HOT, 8, 24)]
b += [text(222, 366, '80', 30, HOT), text(518, 366, '20', 30, COLD), f'<path d="M370 271 q-10 24 -4 42 l44 6 l7 -36 l-38 -6 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>', *(line(378, y, 404, y+3, '#8c8674', 2) for y in (290, 298, 306))]
b += [person('clara', 684, 412, 1.55, -1, 40), person('abel', 66, 412, 1.35, 1, 20), cat(372, 412, 1.1, '#22211f', 1)]
save('1-pots.svg', W, H, b, 'Two brass teapots with long thermometers, joined by a copper rod. The left pot has 80 degrees and red tea, the right one 20 degrees and blue tea, and an arrow points from left to right along the rod. Clara and the professor stand beside it, and rain runs down the skylight')

# ---- 2. the difference that halves
x0, y0, sx, sy = 392, 350, 8.6, 5
b = [line(-10, y0, 720, y0, INK, 2.4), line(x0, 24, x0, y0, INK, 2.4)]
b += ['<path d="M' + ' L'.join(f'{x0+t*sx:.1f} {y0-60*.5**(t/10)*sy:.1f}' for t in [i/2 for i in range(0, 73)]) + f'" fill="none" stroke="{BLUE}" stroke-width="5"/>']
for i in range(4):
    t, d = i*10, 60/2**i
    b += [f'<rect x="{x0+t*sx-13}" y="{y0-d*sy:.1f}" width="26" height="{d*sy:.1f}" fill="{blend(20+d)}" opacity=".85" stroke="{INK}" stroke-width="1.6"/>', text(x0+t*sx+(26 if i else 30), y0-d*sy-9, ('60', '30', '15', '7½')[i], 24)]
b += [f'<path d="M{x0-40*sx:.1f} {y0-60*sy:.1f} L{x0+34*sx:.1f} {y0-4.5*sy:.1f}" stroke="{RED}" stroke-width="4" stroke-dasharray="3 11" stroke-linecap="round" fill="none"/>', f'<path d="M{x0-40*sx:.1f} {y0-60*sy:.1f} H{x0-16}" stroke="#b9b2a2" stroke-width="2" stroke-dasharray="6 6"/>']


def dial(x, y, m, r=21, c=INK):
    """A small clock face, m minutes after three."""
    a, h = radians(m*6), radians(90+m/2)
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{c}" stroke-width="3"/>' + line(x, y, x+r*.78*sin(a), y-r*.78*cos(a), c, 2.8) + line(x, y, x+r*.5*sin(h), y-r*.5*cos(h), c, 3.6)


b += [dial(x0+m*sx, y0+32, m) for m in (0, 10, 20, 30)] + [dial(x0-40*sx+6, y0+32, -40, 21, RED)]
save('2-halves.svg', 720, 410, b, 'Four columns of heights 60, 30, 15 and 7½ above clock faces that show three o\'clock, ten past, twenty past and half past three. A smooth curve touches the tops. A dotted straight line through the last two tops goes back to the height 60 much too early, at twenty past two')


# ---- 3. the rope across the channel
def goat(x, y, s=1, c='#f3efe4', look=1):
    legs = ''.join(line(d, -16, d, 0, INK, 3.4) for d in (-13, -7, 8, 14))
    return (f'<g transform="translate({x} {y}) scale({s*look} {s})">{legs}<rect x="-19" y="-32" width="38" height="19" rx="9" fill="{c}" stroke="{INK}" stroke-width="1.8"/><path d="M-19 -28 l-6 -7" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M14 -30 L22 -46 L36 -40 L34 -34 L24 -30 L20 -22 Z" fill="{c}" stroke="{INK}" stroke-width="1.8"/><path d="M22 -46 q-3 -11 -10 -11 M26 -45 q0 -12 -6 -14" fill="none" stroke="{INK}" stroke-width="2.4"/><path d="M31 -34 l0 9" stroke="{INK}" stroke-width="2"/><circle cx="27" cy="-40" r="1.6" fill="{INK}"/></g>')


W, H = 760, 420
b = [f'<rect width="{W}" height="{H}" fill="#aeb9bd"/>', '<path d="M0 150 h40 v-40 l24 -22 l24 22 v40 h30 v-58 l30 -26 l30 26 v58 h40 v-34 l22 -20 l22 20 v34 h60 v30 H0 Z" fill="#6f7a80"/>', '<path d="M52 126 L760 40 V150 L52 134 Z" fill="#fff3b8" opacity=".45"/>', '<rect x="44" y="118" width="20" height="22" fill="#fff0a0" stroke="#4b4538" stroke-width="3"/>']
b += [f'<rect y="180" width="{W}" height="240" fill="#93a9b0"/>', '<path d="M430 180 Q500 162 760 160 V200 Q560 208 430 180 Z" fill="#7f9a72"/>', '<path d="M560 420 Q540 330 640 300 T760 262 V420 Z" fill="#8fae7d"/>', '<path d="M0 262 H190 Q214 268 210 300 L196 420 H0 Z" fill="#b9ae98"/>']
b += [f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.32:.1f}" fill="none" stroke="#c9d8dc" stroke-width="2"/>' for x, y, r in ((300, 250, 16), (380, 330, 20), (470, 260, 14), (260, 350, 14), (440, 380, 18), (340, 210, 10), (520, 310, 12), (300, 400, 16))]
b += ['<path d="M197 258 C236 400 330 262 430 306 C480 334 520 330 556 316" fill="none" stroke="#6b5230" stroke-width="13" stroke-linecap="round"/>', '<path d="M197 258 C236 400 330 262 430 306 C480 334 520 330 556 316" fill="none" stroke="#c9a46a" stroke-width="8" stroke-dasharray="7 4"/>']
b += [f'<ellipse cx="566" cy="312" rx="17" ry="12" fill="#a9743f" stroke="{INK}" stroke-width="2"/>', line(566, 302, 566, 270, INK, 2.4), f'<path d="M566 270 l20 7 l-20 7 Z" fill="{RED}"/>']
b += [person('boris', 120, 400, 1.3, 1, -8), person(ROWAN, 44, 402, 1.05, 1, 150), person(GOATHERD, 662, 398, 1.05, -1, 22), line(660, 248, 582, 313, '#7b5a34', 5), goat(724, 392, 1.1, '#f3efe4', -1), goat(706, 296, .7, '#bfb6a4', -1)]
b += [line(x, y, x-7, y+22, '#d7e0e3', 1.8) for x, y in ((90, 30), (200, 60), (300, 30), (380, 90), (470, 40), (560, 90), (650, 30), (720, 100), (260, 130), (420, 150), (620, 220), (240, 230), (350, 280), (500, 210))]
save('3-rope.svg', W, H, b, 'The channel lies flat in the rain, with rings on the water. Boris stands on the quay and holds a thick rope, which lies in a long curve across the water. At its end swims a small barrel with a red flag, and the goatherd catches it with a hooked stick. Rowan stands beside him. Behind the roofs a window throws a road of light')

# ---- 4. the paths in the plane
S, x0, y0 = 4.6, 70, 440
def at(p, q): return x0+p*S, y0-q*S


b = [line(x0, y0, 512, y0, INK, 2.4), line(x0, y0, x0, 14, INK, 2.4)]
for v in (20, 50, 80):
    b += [line(at(v, 0)[0], y0, at(v, 0)[0], y0+7, INK, 2), text(at(v, 0)[0], y0+28, str(v), 19), line(x0-7, at(0, v)[1], x0, at(0, v)[1], INK, 2), text(x0-13, at(0, v)[1]+6, str(v), 19, anchor='end')]
b.append(f'<path d="M{at(4, 4)[0]} {at(4, 4)[1]} L{at(90, 90)[0]} {at(90, 90)[1]}" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"/>')
for p, q in ((60, 0), (90, 30), (0, 60), (30, 90), (20, 80), (0, 24), (30, 2), (90, 66)):
    m, d = (p+q)/2, (p-q)/2
    for i in range(3):
        f, g = .5**i, .5**(i+.72)
        b.append(arrow(*at(m+d*f, m-d*f), *at(m+d*g, m-d*g), '#8fa3ad', 3.4-.7*i, 12-2*i))
for i in range(6):
    f = .5**i; X, Y = at(50+30*f, 50-30*f)
    if i < 3: b.append(arrow(X, Y, *at(50+30*f*.56, 50-30*f*.56), BLUE, 5, 15-3*i))
    b.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{8-i}" fill="{BLUE}" stroke="{PAPER}" stroke-width="1.6"/>')
b += [f'<path d="M{at(80, 20)[0]} {y0} V{at(80, 20)[1]} H{x0}" fill="none" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="5 6"/>']
save('4-plane.svg', 520, 480, b, 'A plane with the temperature of the hot pot to the right and that of the cold pot upwards. Arrows run from both sides at right angles to the slanted line where both are equal, and they become shorter near it. The path from the point 80, 20 is blue and has dots after each ten minutes')

# ---- the still of the play
W, H = 640, 400
b = [f'<rect width="{W}" height="{H}" fill="#f4ecdb"/>', f'<rect y="336" width="{W}" height="64" fill="#cda877"/>', rod(236, 404, 276, 18), pot(200, 340, .95, 58, -1), pot(440, 340, .95, 42), text(200, 380, '57½', 28, HOT), text(440, 380, '42½', 28, COLD)]
b += [dial(320, 88, 0, 56), text(320, 186, '?', 52, RED), f'<path d="M304 232 h32 M304 200 h32" stroke="{INK}" stroke-width="0"/>']
b += [f'<path d="M560 210 h56 M560 326 h56" stroke="#7b5a34" stroke-width="8" stroke-linecap="round"/><path d="M566 214 C566 250 584 256 584 268 C584 280 566 286 566 322 H610 C610 286 592 280 592 268 C592 256 610 250 610 214 Z" fill="#fff" stroke="{INK}" stroke-width="2.4"/><path d="M572 236 h32 c-3 12 -13 18 -16 28 c-3 -10 -13 -16 -16 -28 Z M570 320 c2 -14 12 -18 18 -22 c6 4 16 8 18 22 Z" fill="#e0b65a"/>', line(588, 262, 588, 304, '#e0b65a', 2)]
save('play-still.svg', W, H, b, 'A clock face that stands at three with a question mark below it, two teapots with thermometers at 57½ and 42½, joined by a copper rod, and a sandglass')
assert abs(exp(-log(2))-.5) < 1e-12
