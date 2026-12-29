"""The pictures of A1 6.3: the page of the account book, the gate with three slots, the two boxes, the far wall and the potato."""
from math import cos, pi, sin, sqrt

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, WOOD, arrow, line, person, save, text

STONE, JOINT, WALL, BRASS, SHADE, CLOAK = '#f4f0e4', '#d9d2bf', '#e3dcc9', '#b98d3c', '#55524b', '#8d8c88'


def path(pts, c, o=1.0, extra=''):
    return '<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)+f' Z" fill="{c}" opacity="{o}" {extra}/>'


def body(n=20):
    """The shadow of Oliver as flat pieces, in steps: feet at (0, 0), head up to (0, 3), the raised hand at (1, 2)."""
    head = [(.34*cos(2*pi*k/n), 2.64+.36*sin(2*pi*k/n)) for k in range(n)]
    return [head, [(-.09, 2.05), (.09, 2.05), (.09, 2.4), (-.09, 2.4)], [(-.36, 2.12), (.36, 2.12), (.3, .95), (-.3, .95)],
            [(-.29, 1.0), (-.03, 1.0), (-.06, 0), (-.27, 0)], [(.03, 1.0), (.29, 1.0), (.27, 0), (.06, 0)],
            [(.25, 2.12), (.3, 1.88), (1.0, 1.92), (1.0, 2.08)], [(-.36, 2.12), (-.2, 2.0), (-.44, 1.1), (-.58, 1.14)]]


def shade(to, f=lambda x, y: (x, y), c=SHADE, o=.8, extra=''):
    """The shadow after the gate f, drawn with the view to, which takes steps to places in the picture."""
    d = ' '.join('M'+' L'.join('{:.1f} {:.1f}'.format(*to(*f(*p))) for p in part)+' Z' for part in body())
    return f'<path d="{d}" fill="{c}" opacity="{o}" {extra}/>'


def tiles(to, x0, x1, y0, y1):
    return [line(*to(i, y0), *to(i, y1), JOINT, 1.4) for i in range(x0, x1+1)]+[line(*to(x0, j), *to(x1, j), JOINT, 1.4) for j in range(y0, y1+1)]


def lantern(x, y):
    return f'<path d="M{x-7} {y+6} q7 -12 14 0" fill="none" stroke="{INK}" stroke-width="2"/><rect x="{x-9}" y="{y+6}" width="18" height="22" rx="3" fill="#ffd95e" stroke="{INK}" stroke-width="2"/><path d="M{x-11} {y+6} h22 M{x-11} {y+28} h22" stroke="{INK}" stroke-width="3"/>'


def keeper(x, y, s=1.0, look=1, glow=0, book=True):
    """The keeper of the hall: a grey cloak with a hood, a book under one arm and the lantern in the other hand."""
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})">'
    g += f'<circle cx="46" cy="-74" r="{glow}" fill="#ffe9a8" opacity=".35"/><circle cx="46" cy="-74" r="{glow*.55:.0f}" fill="#ffe9a8" opacity=".45"/>' if glow else ''
    g += '<path d="M-7 -8 V-2 h7 M8 -8 V-2 h7" fill="none" stroke="#4a4a55" stroke-width="7" stroke-linecap="round"/>'
    g += f'<path d="M-13 -100 C-22 -70 -26 -30 -27 -9 H25 C24 -36 20 -72 13 -100 Z" fill="{CLOAK}" stroke="{INK}" stroke-width="1.4"/><path d="M3 -98 C5 -64 6 -34 6 -9" fill="none" stroke="{INK}" stroke-width="1.2" opacity=".5"/>'
    g += f'<circle cx="1" cy="-118" r="15.5" fill="{SKIN}"/><path d="M9 -130 C2 -124 -4 -112 -8 -104 C-14 -108 -14 -128 -4 -133 Z" fill="#f2efe6"/>'
    g += f'<path d="M13 -132 C2 -146 -24 -140 -23 -112 C-22 -100 -18 -96 -14 -92 L12 -96 C4 -99 -8 -102 -9 -114 C-9 -126 2 -132 13 -132 Z" fill="{CLOAK}" stroke="{INK}" stroke-width="1.4"/>'
    g += f'<circle cx="6" cy="-119" r="1.7" fill="{INK}"/><circle cx="12.5" cy="-119" r="1.7" fill="{INK}"/><path d="M5 -110 h7" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
    if book:
        g += f'<path d="M-24 -72 L4 -78 L9 -42 L-19 -36 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.4"/><path d="M-10 -92 C-20 -70 -14 -58 -4 -56" fill="none" stroke="{INK}" stroke-width="11.5" stroke-linecap="round"/><path d="M-10 -92 C-20 -70 -14 -58 -4 -56" fill="none" stroke="{CLOAK}" stroke-width="9" stroke-linecap="round"/>'
    g += f'<path d="M8 -90 L40 -92" stroke="{INK}" stroke-width="11.5" stroke-linecap="round"/><path d="M8 -90 L40 -92" stroke="{CLOAK}" stroke-width="9" stroke-linecap="round"/><circle cx="45" cy="-92" r="4.6" fill="{SKIN}"/>'
    return g+lantern(46, -90)+'</g>'


def nail(x, y):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{GOLD}" stroke="{INK}" stroke-width="1.4"/>'


def slab(x, y, w, h, c, o=1.0, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" fill="{c}" opacity="{o}" {extra}/>'


def icon(k, x, y):
    """A small sign for one line of the book, 44 wide."""
    g = f'<g transform="translate({x} {y})" fill="none" stroke="{BRASS}" stroke-width="3.4">'
    if k == 0:
        g += '<path d="M-13 14 V-16 H13 V14 M0 -16 V14 M-13 -4 H13"/>'
    elif k == 1:
        g += f'<path d="M0 14 V-15 M-19 -11 H19 M-19 -11 l-6 15 h12 Z M19 -11 l-6 15 h12 Z" stroke-width="2.6"/><circle cy="-15" r="3" fill="{BRASS}"/>'
    elif k == 2:
        g += '<path d="M-20 14 L-6 -14 H20 L6 14 Z"/>'
    elif k == 3:
        g += '<rect x="-14" y="-15" width="28" height="29"/><path d="M-24 -8 H-14 M-24 0 H-14 M-24 8 H-14 M14 -5 H24 M14 5 H24"/>'
    else:
        g += f'<g stroke-width="1.6"><rect x="-19" y="-15" width="38" height="29" fill="#cf8f6f"/><path d="M-19 -5 H19 M-19 4 H19 M-6 -15 V-5 M9 -15 V-5 M-12 -5 V4 M3 -5 V4 M-6 4 V14 M9 4 V14" stroke="{PAPER}"/></g>'
    return g+'</g>'


def slots(x, y, s=1.0):
    """The gate with three slots on the left and two on the right. The middle of its foot is at (x, y)."""
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-58" y="-168" width="116" height="168" rx="12" fill="{BRASS}" stroke="{INK}" stroke-width="2"/><rect x="-44" y="-154" width="88" height="140" rx="8" fill="#e7cf97" stroke="{INK}" stroke-width="1"/>'
    g += ''.join(f'<rect x="-70" y="{v-9}" width="20" height="18" rx="4" fill="{INK}"/>' for v in (-132, -84, -36))+''.join(f'<rect x="50" y="{v-9}" width="20" height="18" rx="4" fill="{INK}"/>' for v in (-108, -36))
    return g+f'<path d="M-46 -132 C-10 -132 -10 -108 46 -108 M-46 -84 C-10 -84 -10 -108 46 -108 M-46 -36 H46" fill="none" stroke="{RED}" stroke-width="5" stroke-linecap="round"/></g>'


def chip(x, y, s, c, r=17):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PAPER}" stroke="{c}" stroke-width="2.6"/>'+text(x, y+6, s, 17, c)


def hollow(x, y, s, c):
    """One place in the box, with a rod for three numbers in it."""
    return f'<rect x="{x}" y="{y}" width="112" height="44" rx="10" fill="#fff" stroke="{SOFT}" stroke-width="2" stroke-dasharray="6 4"/>'+text(x+56, y+29, s, 17, c)


if __name__ == '__main__':
    # ---- 1: the book on its table
    W, H = 760, 420
    b = [f'<rect width="{W}" height="{H}" fill="{WALL}"/>', f'<rect y="330" width="{W}" height="90" fill="{STONE}"/>']+[line(x, 330, 380+(x-380)*1.5, H, JOINT, 1.4) for x in range(-40, 820, 70)]
    b += [path([(150, 326), (600, 326), (640, 372), (110, 372)], WOOD, 1, f'stroke="{INK}" stroke-width="1.6"'), slab(134, 372, 14, 48, '#7d5c33'), slab(602, 372, 14, 48, '#7d5c33')]
    b += [f'<path d="M375 332 Q260 312 172 330 V52 Q260 34 375 56 Q490 34 578 52 V330 Q490 312 375 332 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>', line(375, 56, 375, 332, SOFT, 2)]
    b += [arrow(400, 78, 424, 78, BLUE, 3, 8), line(430, 64, 430, 92, BRASS, 5), line(466, 64, 466, 92, BRASS, 5), arrow(472, 78, 496, 78, GREEN, 3, 8), f'<circle cx="542" cy="78" r="12" fill="none" stroke="{GOLD}" stroke-width="3.4"/>']
    rows = [(2, 1, 1), (2, 1, 1), (2, 2, 0), (3, 2, 1), (2, 0, 2)]
    for i, (n, r, k) in enumerate(rows):
        y = 122+44*i
        b += [line(392, y+20, 566, y+20, JOINT, 1.2), line(186, y+20, 358, y+20, JOINT, 1.2), icon(i, 214, y+2)]
        b += [slab(248+30*j, y-10, 26, 22, GREEN if j < r else GOLD, .85, f'stroke="{INK}" stroke-width="1"') for j in range(n)]
        b += [text(412, y+8, str(n), 22, BLUE), text(484, y+8, str(r), 22, GREEN), text(542, y+8, str(k), 22, '#9a7415')]
    b += [person('alice', 100, 408, 1.25, 1, -20), keeper(676, 410, 1.2, -1, 40, False), person('oliver', 34, 414, 1.25, 1, 30)]
    save('1-book.svg', W, H, b, 'A large open book on a table. On five lines stand signs of gates with small green and gold tiles, and the numbers 2 1 1, 2 1 1, 2 2 0, 3 2 1 and 2 0 2. Oliver and Alice read, and the keeper stands beside the table')

    # ---- 2: the gate with three slots
    W, H = 760, 330
    b = [f'<rect width="{W}" height="{H}" fill="{WALL}"/>', f'<rect y="270" width="{W}" height="60" fill="{STONE}"/>', line(0, 270, W, 270, JOINT, 2), slots(380, 296, 1.42)]
    for x0, v, c in ((66, (2, 3, 7), BLUE), (166, (4, 1, 7), RED)):
        b += [chip(x0+38, 296+1.42*q, str(n), c, 19) for n, q in zip(v, (-132, -84, -36), strict=True)]
        b += [f'<rect x="{x0+12}" y="{296-1.42*132-28}" width="52" height="{1.42*96+56:.0f}" rx="26" fill="none" stroke="{c}" stroke-width="1.6" stroke-dasharray="5 5"/>']
    b += [arrow(240, 296+1.42*q, 274, 296+1.42*q, INK, 2.4, 9) for q in (-132, -84, -36)]+[arrow(486, 296+1.42*q, 520, 296+1.42*q, INK, 2.4, 9) for q in (-108, -36)]
    b += [chip(556, 296+1.42*q, s, GREEN, 21) for q, s in ((-108, '5'), (-36, '7'))]
    b += [person('oliver', 656, 316, 1.15, -1, 28), person('alice', 720, 318, 1.15, -1, -30)]
    save('2-slots.svg', W, H, b, 'A brass gate with three slots on the left and two on the right. The numbers 2, 3, 7 and the numbers 4, 1, 7 stand before it. Behind it come out 5 and 7 for both. Oliver and Alice look on')

    # ---- 3: two boxes
    W, H, K = 760, 400, 58
    b = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>', line(20, 200, W-20, 200, JOINT, 2)]
    for y0, who, keys, col in ((0, 'oliver', ('(1, 0, 0)', '(0, 1, 0)', '(0, 0, 1)'), (BLUE, RED, GREEN)), (200, 'alice', ('(1, −1, 0)', '(1, 0, 0)', '(0, 0, 1)'), ('#9a7415', BLUE, GREEN))):
        b += [person(who, 48, y0+182, 1.15, 1, 20), f'<rect x="100" y="{y0+18}" width="136" height="166" rx="12" fill="#b4434a" opacity=".9"/>']
        b += [hollow(112, y0+27+52*i, k, c) for i, (k, c) in enumerate(zip(keys, col, strict=True))]
        b += [slots(340, y0+182, .92), *(arrow(240, y0+49+52*i, 270, y0+49+52*i, c, 2.6, 9) for i, c in enumerate(col))]
        o = (560, y0+150)
        b += [slab(o[0]-K*.6, y0+14, K*3.1, 174, STONE)]+[line(o[0]+K*i, y0+14, o[0]+K*i, y0+188, JOINT, 1.4) for i in (0, 1, 2)]+[line(o[0]-K*.6, o[1]-K*i, o[0]+K*2.5, o[1]-K*i, JOINT, 1.4) for i in (0, 1, 2)]
        b += [arrow(o[0], o[1], o[0], o[1]-K, GREEN, 4.4, 13)]
        if who == 'oliver':
            b += [arrow(o[0], o[1]-5, o[0]+K, o[1]-5, BLUE, 4.4, 13), arrow(o[0], o[1]+5, o[0]+K, o[1]+5, RED, 4.4, 13), chip(456, y0+66, '3', GREEN), chip(456, y0+134, '0', '#9a7415'), f'<path d="M436 {y0+46} L476 {y0+154} M476 {y0+46} L436 {y0+154}" stroke="{RED}" stroke-width="4" stroke-linecap="round" opacity=".75"/>']
        else:
            b += [arrow(o[0], o[1], o[0]+K, o[1], BLUE, 4.4, 13), f'<circle cx="{o[0]}" cy="{o[1]}" r="12" fill="none" stroke="{GOLD}" stroke-width="4"/>', chip(456, y0+66, '2', GREEN), chip(456, y0+134, '1', '#9a7415')]
        b += [nail(*o)]
    save('3-boxes.svg', W, H, b, 'Two boxes with three rods each go through the gate with three slots. From the box of Oliver come three arrows, and two of them are the same. His numbers 3 and 0 are crossed out. From the box of Alice come two different arrows and one nothing. Her numbers are 2 and 1')

    # ---- 4: the far wall
    W, H, K = 760, 420, 52
    to = lambda x, y: (196+K*x, 330-K*y)
    b = [f'<rect width="{W}" height="{H}" fill="#cdc6b4"/>', f'<rect x="118" y="24" width="{K*9.4:.0f}" height="332" fill="#fbf5df"/>']+[line(to(i, 0)[0], 24, to(i, 0)[0], 356, JOINT, 1.4) for i in range(-1, 8)]+[line(118, to(0, j)[1], 118+K*9.4, to(0, j)[1], JOINT, 1.4) for j in range(6)]
    b += [f'<rect y="356" width="{W}" height="64" fill="{STONE}"/>', line(0, 356, W, 356, INK, 1.6), shade(to, lambda x, y: (2*x+y+2, x+y+1), SHADE, .82), nail(*to(0, 0))]
    b += [line(*to(2, 1), *to(5, 4), RED, 2.4, 'stroke-dasharray="7 5"'), line(*to(2, 1), *to(6, 4), BLUE, 2.4, 'stroke-dasharray="7 5"')]
    b += [f'<circle cx="{to(*p)[0]}" cy="{to(*p)[1]}" r="6" fill="{c}" stroke="{PAPER}" stroke-width="2"/>' for p, c in (((2, 1), INK), ((5, 4), RED), ((6, 4), BLUE))]
    b += [text(to(2, 1)[0]-10, to(2, 1)[1]+26, '(2, 1)', 16, INK), text(to(5, 4)[0]-34, to(5, 4)[1]-40, '(5, 4)', 16, RED), text(to(6, 4)[0]+36, to(6, 4)[1]-12, '(6, 4)', 16, BLUE)]
    b += [f'<g transform="translate(58 398) scale(.6)">{lantern(0, 0)}</g>', person('oliver', 690, 408, .62, -1, 40), person('alice', 724, 408, .62, -1, -20)]
    save('4-wall.svg', W, H, b, 'A lit wall with squares. On it stands the bent shadow of a boy with a raised hand. The feet are at (2, 1), the head at (5, 4) and the hand at (6, 4). Two dashed lines from the feet to the head and to the hand go in different directions')

    # ---- 5: a potato with three pencils
    W, H = 760, 370
    b = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>']
    unit = lambda v: tuple(q/sqrt(sum(p*p for p in v)) for q in v)
    cross = lambda u, v: (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
    sun, c0 = unit((.5, .1, 1)), (0, 10, 62)
    for x0, one, two in ((186, sun, unit((-1, 0, .5))), (566, unit((.1, .9, .7)), unit((-1, -.1, .27)))):
        see = lambda p, x0=x0: (x0+p[0]+.42*p[1], 298-p[2]-.42*p[1])
        assert abs(sum(p*q for p, q in zip(one, two, strict=True))) < .01
        three = tuple(-q if cross(one, two)[1] > 0 else q for q in cross(one, two))
        fall = lambda p: (p[0]-sun[0]*p[2]/sun[2], p[1]-sun[1]*p[2]/sun[2], 0)
        tips = [tuple(c+96*q for c, q in zip(c0, u, strict=True)) for u in (one, two, three)]
        b += [path([see((-150, -110, 0)), see((140, -110, 0)), see((140, 120, 0)), see((-150, 120, 0))], '#fff', 1, f'stroke="{SOFT}" stroke-width="2"')]
        b += [line(*see(fall(c0)), *see(fall(t)), SHADE, 6, 'opacity=".5"') for t in tips]+[f'<ellipse cx="{see(fall(c0))[0]:.1f}" cy="{see(fall(c0))[1]:.1f}" rx="22" ry="10" fill="{SHADE}" opacity=".6"/>']
        b += [line(*see(c0), *see(t), c, 7) for t, c in zip(tips, (GOLD, BLUE, GREEN), strict=True) if c != GREEN]+[f'<ellipse cx="{see(c0)[0]:.1f}" cy="{see(c0)[1]:.1f}" rx="21" ry="16" fill="#c9a77a" stroke="{INK}" stroke-width="1.6"/>', line(*see(c0), *see(tips[2]), GREEN, 7)]
        s = see(tuple(c+215*q for c, q in zip(c0, sun, strict=True)))
        b += [f'<circle cx="{s[0]:.1f}" cy="{s[1]:.1f}" r="17" fill="#ffd95e" stroke="{GOLD}" stroke-width="2"/>']
        if one is sun:
            b += [line(*see(tips[0]), *s, GOLD, 1.6, 'stroke-dasharray="5 5"')]
    save('5-potato.svg', W, H, b, 'Two times a potato with three pencils stands in the sun over a sheet of paper. On the left one pencil points at the sun and only two shadows can be seen. On the right there are three shadows')

    # ---- the play
    b = [f'<rect width="460" height="292" fill="{PAPER}"/><rect x="12" y="20" width="120" height="166" rx="12" fill="#b4434a"/>']
    o, K = (344, 170), 42
    b += [slab(o[0]-2.5*K, 20, 5*K, 252, STONE)]+[line(o[0]+K*i, 20, o[0]+K*i, 272, SOFT if i == 0 else JOINT, 1.2) for i in range(-2, 3)]+[line(o[0]-2.5*K, o[1]+K*i, o[0]+2.5*K, o[1]+K*i, SOFT if i == 0 else JOINT, 1.2) for i in range(-3, 3)]
    b += [hollow(16, 30+50*i, k, c) for i, (k, c) in enumerate((('(1, 0, 0)', BLUE), ('(0, 1, 0)', RED), ('(0, 0, 1)', GREEN)))]
    b += [arrow(138, 52+50*i, 168, 52+50*i, c, 2.4, 8) for i, c in enumerate((BLUE, RED, GREEN))]+[text(176, 58+50*i, s, 15, c, 'start') for i, (s, c) in enumerate((('(1, 0)', BLUE), ('(1, 0)', RED), ('(0, 1)', GREEN)))]
    b += [arrow(o[0], o[1]-4, o[0]+K, o[1]-4, BLUE, 4, 11), arrow(o[0], o[1]+4, o[0]+K, o[1]+4, RED, 4, 11), arrow(*o, o[0], o[1]-K, GREEN, 4, 11), nail(*o)]
    save('play-still.svg', 460, 292, b, 'A box with the three rods (1, 0, 0), (0, 1, 0) and (0, 0, 1). Beside it is what comes out, (1, 0), (1, 0) and (0, 1), as arrows on squared paper. Two of the arrows are the same')
