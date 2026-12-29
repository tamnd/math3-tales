"""The pictures of N1 8.6: the starting line, the two ways under the glass, the grey sledge that looks sideways, and two holes at the height two."""
from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SOFT, WOOD, cat, line, person, save, text
from sums import MARE, PONY, at, down

GREY, HORSE, COFFEE = '#8d8a86', '#7b5b45', '#5a3d28'


def pony(x, y, s=1.0, c='#8d6a48', look=1):    # a small pony, x is its middle and y the ground
    b = f'<g transform="translate({x} {y}) scale({s*look} {s})">'
    b += ''.join(f'<path d="M{a} -40 L{a+d} -20 L{a+d} -3 L{a+d+5} -3" fill="none" stroke="{k}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>' for a, d, k in ((-24, -5, '#6f5236'), (24, 6, '#6f5236'), (-30, 2, c), (30, -3, c)))
    b += '<path d="M-42 -66 C-58 -62 -56 -36 -50 -22" fill="none" stroke="#4a3626" stroke-width="8" stroke-linecap="round"/>'
    b += f'<path d="M-42 -62 C-40 -78 20 -76 30 -72 L48 -100 C52 -108 62 -106 66 -100 L82 -84 C86 -78 80 -70 72 -72 L60 -76 L46 -48 C40 -32 -30 -28 -40 -42 C-44 -48 -44 -56 -42 -62 Z" fill="{c}"/>'
    b += '<path d="M24 -76 C30 -92 40 -104 54 -110 L62 -102 L52 -98 C46 -90 40 -80 36 -72 Z" fill="#4a3626"/>'+f'<path d="M50 -103 L51 -116 L59 -106 Z" fill="{c}"/><circle cx="64" cy="-94" r="2.3" fill="{INK}"/><path d="M75 -75 q-5 1 -7 -2" fill="none" stroke="{INK}" stroke-width="1.4"/>'
    return b+'<path d="M30 -73 C26 -60 30 -46 40 -40" fill="none" stroke="#9b2f3f" stroke-width="5"/></g>'


def horse(x, y, s=1.0, coat=HORSE):
    """A horse that looks to the right; (x, y) is the ground below its middle."""
    legs = ''.join(f'<path d="M{a} -58 L{b} -30 L{c} 0" fill="none" stroke="{coat}" stroke-width="11" stroke-linejoin="round"/><rect x="{c-7}" y="-7" width="15" height="8" fill="{INK}"/>' for a, b, c in ((-42, -48, -44), (-30, -28, -30), (34, 36, 34), (46, 50, 48)))
    return f"""<g transform="translate({x} {y}) scale({s})"><path d="M-54 -84 Q-78 -78 -72 -36" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>{legs}
<path d="M-56 -78 Q-54 -98 -26 -96 Q4 -88 28 -98 Q46 -120 62 -140 L66 -154 L74 -143 Q86 -138 104 -112 Q106 -100 94 -100 Q82 -108 74 -112 Q66 -96 58 -72 Q46 -48 20 -50 Q-10 -46 -34 -50 Q-56 -54 -56 -78 Z" fill="{coat}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>
<path d="M64 -144 Q42 -130 28 -98" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/><circle cx="80" cy="-128" r="2.6" fill="{INK}"/><path d="M89 -136 L82 -108 M24 -98 Q34 -72 24 -50" stroke="{RED}" stroke-width="3.4" fill="none"/></g>"""


def sledge(x, y, s=1.0, seal=True, c='#8f3d2c', edge=INK, dash=''):
    """The sledge of the miller; (x, y) is the ground below its middle."""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-62 -4 H44 C62 -4 66 -18 56 -26" fill="none" stroke="{edge}" stroke-width="5" stroke-linecap="round"/>'
    g += line(-44, -4, -44, -24, edge, 4)+line(28, -4, 28, -24, edge, 4)+f'<path d="M-62 -24 H46 L40 -46 H-58 Z" fill="{c}" stroke="{edge}" {dash} stroke-width="2"/><path d="M-58 -46 L-66 -72 L-52 -72 L-44 -46 Z" fill="{c}" stroke="{edge}" {dash} stroke-width="2"/>'
    if seal: g += f'<circle cx="-8" cy="-6" r="9" fill="{RED}" stroke="{INK}" stroke-width="1.4"/><circle cx="-8" cy="-6" r="4.6" fill="none" stroke="{PAPER}" stroke-width="1.4"/>'
    return g+'</g>'


def curve(f, a, b, X, Y, n=80):
    return 'M'+' L'.join(f'{X(a+(b-a)*i/n):.1f} {Y(f(a+(b-a)*i/n)):.1f}' for i in range(n+1))


def roll(x, y, s, c):
    """A roll of paper on a sledge, with its strip on the snow."""
    return f'<path d="M{x} {y} L{x-70*s} {y+30*s}" stroke="{PAPER}" stroke-width="{9*s}"/><path d="M{x} {y} L{x-70*s} {y+30*s}" stroke="{c}" stroke-width="1.6" stroke-dasharray="3 3"/><circle cx="{x}" cy="{y}" r="{11*s}" fill="{PAPER}" stroke="{INK}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="{3*s}" fill="{INK}"/>'


# 1: the line of coffee grounds
W, H = 640, 330
body = [f'<rect width="{W}" height="{H}" fill="#e9eef2"/>', '<path d="M0 118 Q140 74 300 108 T640 84 V330 H0 Z" fill="#f8f9f8"/>', '<path d="M0 150 Q200 128 640 146" fill="none" stroke="#dfe4e8" stroke-width="3"/>']
body += [f'<path d="M462 92 L520 330" stroke="{COFFEE}" stroke-width="9" stroke-dasharray="2 5"/><path d="M462 92 L520 330" stroke="{COFFEE}" stroke-width="4"/>']
body += [horse(372, 178, .8, '#8b8f96'), sledge(228, 180, .8, False, '#5b6f8f'), roll(178, 148, 1, BLUE), line(268, 158, 334, 122, INK, 2)]
body += [pony(400, 296, .95), sledge(248, 298, .8, False), roll(198, 266, 1, RED), line(286, 276, 362, 238, INK, 2)]
body += [cat(496, 240, .8, look=-1), person('oliver', 592, 312, .9, -1, 30), person(('bernard', dict(coat='#26365e', hair='#8d8a86', h=128)), 72, 312, .98, 1, 60)]
save('1-line.svg', W, H, body, 'A dark line lies across the snow. A big round mare and a small pony stand with their noses at it, each before a sledge with a roll of paper. A cat sits exactly on the line')

# 2: under the strong glass
W, H = 640, 300
body = []
for i, (end, name) in enumerate(((1, '1'), (.1, '1/10'), (.01, '1/100'))):
    x0, y0 = 26+i*208, 226
    X, Y = lambda t, x0=x0, end=end: x0+t/end*150, lambda s, end=end: 226-s/at(PONY, end)*170   # noqa: E731
    a, b = Y(at(PONY, end)), Y(at(MARE, end))
    body += [f'<rect x="{x0-12}" y="30" width="196" height="238" rx="14" fill="none" stroke="{SOFT}" stroke-width="2"/>', line(x0, y0, x0+168, y0, INK, 1.8)]
    body += [f'<path d="{curve(lambda t, p=p: at(p, t), 0, end, X, Y)}" fill="none" stroke="{c}" stroke-width="4.5"/>' for p, c in ((MARE, BLUE), (PONY, RED))]
    body += [line(x0+150, y0, x0+150, b, BLUE, 7), line(x0+162, y0, x0+162, a, RED, 7), line(x0+134, Y(2*at(MARE, end)), x0+172, Y(2*at(MARE, end)), GOLD, 3, 'stroke-dasharray="5 4"') if i else '']
    body += [text(x0+150, y0+26, name, 20), text(x0+2, y0+26, '0', 20)]
body += [text(96, 128, '50', 22, RED), text(156, 196, '40', 22, BLUE)]
save('2-glass.svg', W, H, body, 'Three panels, one for a minute, one for a tenth and one for a hundredth. In each a red curve and a blue curve start together. In the last one the red bar is just twice as high as the blue one')

# 3: the grey sledge looks sideways
W, H = 640, 360
END = .9
X, Y = lambda s: 70+s*16.4, lambda s: 312-s*6.7                                # noqa: E731
pts = [(at(MARE, END*i/90), at(PONY, END*i/90)) for i in range(91)]
k = pts[-1][1]/pts[-1][0]
c = (120-60*k)/(30+30*k)
mc, pc = at(MARE, c), at(PONY, c)
body = [line(70, 312, 616, 312, BLUE, 3), line(70, 312, 70, 20, RED, 3), line(X(0), Y(0), X(pts[-1][0]), Y(pts[-1][1]), GREY, 5)]
body += [line(X(mc-7.6), Y(pc-7.6*k), X(mc+7.6), Y(pc+7.6*k), WOOD, 9), '<path d="M'+' L'.join(f'{X(a):.1f} {Y(b):.1f}' for a, b in pts)+f'" fill="none" stroke="{RED}" stroke-width="5"/>']
body += [f'<circle cx="{X(mc):.1f}" cy="{Y(pc):.1f}" r="8" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>', f'<circle cx="{X(pts[-1][0]):.1f}" cy="{Y(pts[-1][1]):.1f}" r="7" fill="{INK}"/>', f'<circle cx="70" cy="312" r="7" fill="{INK}"/>']
body += [sledge(X(14.4)+30, Y(14.4*k)+58, .5, False, '#d8d5cc', GREY), horse(568, 304, .38, '#8b8f96'), pony(116, 78, .5)]
save('3-sideways.svg', W, H, body, 'To the right goes the way of the mare, upward the way of the pony. A straight grey line and a red curve run from the corner to the same point, and a lath on the curve lies parallel to the grey line')

# 4: two holes at the height two
W, H = 640, 330
v, w = down(PONY), down(MARE)
X, Y = lambda t: 70+t*520, lambda q: 292-q*118                                 # noqa: E731
body = [line(70, 292, 616, 292, INK, 1.8), line(70, 292, 70, 18, INK, 1.8), line(70, Y(2), 610, Y(2), GOLD, 2.4, 'stroke-dasharray="7 6"'), line(64, Y(1), 76, Y(1), INK, 1.8)]
body += [f'<path d="{curve(lambda t, p=p, q=q: at(p, t)/at(q, t), .0005, 1, X, Y)}" fill="none" stroke="{c}" stroke-width="{b}"/>' for p, q, c, b in ((v, w, GREEN, 4.5), (PONY, MARE, BLUE, 5))]
body += [f'<circle cx="70" cy="{Y(2)}" r="9" fill="{PAPER}" stroke="{RED}" stroke-width="3.4"/>', text(48, Y(2)+8, '2', 24, RED), text(48, Y(1)+8, '1', 22), text(48, 300, '0', 22), text(590, 318, '1', 22)]
body += [pony(520, Y(1.36)-10, .42), horse(596, Y(1.36)-10, .34, '#8b8f96')]
save('4-hole.svg', W, H, body, 'Two curves over the time from nought to one. Both come from the right and climb to the height two, and there, over the nought, is an open ring')

# the play without a program
W, H = 420, 240
body = [line(60, 20, 60, 150, COFFEE, 5), horse(120, 88, .4, '#8b8f96'), pony(150, 146, .46), line(60, 90, 390, 90, SOFT, 2), line(60, 148, 390, 148, SOFT, 2)]
body += [line(40, 196, 380, 196, INK, 3), f'<circle cx="96" cy="196" r="10" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>', text(40, 224, '0', 17), text(380, 224, '1', 17), text(300, 126, '? : ?', 28, RED)]
save('play-still.svg', W, H, body, 'A mare and a pony just behind a dark line, and below them a slide for the time between nought and one')
