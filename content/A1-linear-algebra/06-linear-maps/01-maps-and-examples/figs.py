"""The pictures of A1 6.1: the hall, the rule of the sum, the red gate, and the shadow that stands one step beside its feet."""
from math import cos, pi, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, WOOD, arrow, line, person, save, text

STONE, JOINT, WALL, BRASS, SHADE = '#f4f0e4', '#d9d2bf', '#e3dcc9', '#b98d3c', '#55524b'
CLOAK = '#8d8c88'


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


def arch(x, y, s=1.0, c=BRASS, inner='#fbf8ee'):
    """A gate that stands at (x, y). At s = 1 it is 170 high."""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-58 0 V-112 A58 58 0 0 1 58 -112 V0 H44 V-112 A44 44 0 0 0 -44 -112 V0 Z" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'
    g += f'<path d="M-44 0 V-112 A44 44 0 0 1 44 -112 V0 Z" fill="{inner}" opacity=".75"/><rect x="-64" y="-8" width="26" height="9" rx="2" fill="{c}" stroke="{INK}" stroke-width="1.4"/><rect x="38" y="-8" width="26" height="9" rx="2" fill="{c}" stroke="{INK}" stroke-width="1.4"/>'
    return g+''.join(f'<path d="M{-30+20*k} -150 q5 -7 0 -14 q-5 -7 0 -14" fill="none" stroke="{c}" stroke-width="2"/>' for k in range(4))+'</g>'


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


if __name__ == '__main__':
    # ---- 1: the bottom of the stairs
    W, H = 760, 400
    b = [f'<rect width="{W}" height="{H}" fill="{WALL}"/>', f'<path d="M0 300 H{W} V{H} H0 Z" fill="{STONE}"/>']
    b += [line(x, 300, 300+(x-300)*1.9, H, JOINT, 1.4) for x in range(-60, 800, 60)]+[line(0, y, W, y, JOINT, 1.4) for y in (300, 322, 354)]
    b += [f'<rect x="{i*46}" y="{150+i*32}" width="46" height="{H-150-i*32}" fill="{PAPER}" stroke="{SOFT}" stroke-width="1.6"/>' for i in range(5)]
    b += [person('abel', 24, 150, .9, 1, -40), person('oliver', 118, 214, .95, 1, 6), person('alice', 208, 278, .95, 1, -34)]
    b += [arch(742, 300, .3), arch(700, 303, .42), arch(634, 310, .62), arch(520, 330, 1.05)]
    b += [keeper(330, 372, 1.05, 1, 88)]
    b += [f'<rect x="236" y="40" width="150" height="62" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>', line(256, 0, 256, 40, INK, 2), line(366, 0, 366, 40, INK, 2)]
    b += [line(250, y, x, y, PAPER, 3) for y, x in ((56, 372), (66, 340), (80, 372), (90, 318))]
    save('1-hall.svg', W, H, b, 'A hall of white stone with a row of brass gates. An old person in a grey cloak with a lantern and a book waits at the bottom of the stairs, and the professor, Oliver and Alice come down')

    # ---- 2: the rule of the sum at the stretching gate
    def board(x0, y0, k, nx, ny):
        to = lambda x, y: (x0+k*x, y0-k*y)
        return to, [f'<rect x="{x0-k*.6:.0f}" y="{y0-k*(ny+.5):.0f}" width="{k*(nx+1.1):.0f}" height="{k*(ny+1.1):.0f}" fill="{STONE}"/>']+tiles(to, 0, nx, 0, ny)

    def sum_of(to, u, v, whole=True):
        s = (u[0]+v[0], u[1]+v[1])
        g = [arrow(*to(0, 0), *to(*u), BLUE, 3.4, 11), arrow(*to(*u), *to(*s), GREEN, 3.4, 11)]
        return g+([arrow(*to(0, 0), *to(*s), INK, 4, 13)] if whole else [])+[nail(*to(0, 0))]

    K = 34
    left, b = board(34, 160, K, 5, 4)
    right, r = board(396, 160, K, 9, 4)
    b = [f'<rect width="760" height="232" fill="{PAPER}"/>']+b+r+sum_of(left, (1, 2), (3, 1))+sum_of(right, (2, 2), (6, 1))
    b += [arch(300, 176, .66), arrow(240, 128, 262, 128, INK, 2.6, 10), arrow(338, 128, 360, 128, INK, 2.6, 10)]
    b += [text(*left(4.1, 3.25), '(4, 3)', 15, INK), text(*right(8.1, 3.25), '(8, 3)', 15, INK), text(*left(.25, 2.2), '(1, 2)', 14, BLUE), text(*right(1.7, 2.25), '(2, 2)', 14, BLUE)]
    b += [text(*left(2.1, 2.75), '(3, 1)', 14, GREEN), text(*right(4.6, 2.75), '(6, 1)', 14, GREEN)]
    save('2-rules.svg', 760, 200, b, 'Left, before the gate: the arrows (1, 2) and (3, 1), end to end, reach (4, 3). Right, behind the gate that doubles the first number: (2, 2) and (6, 1), end to end, reach (8, 3), and this is where (4, 3) goes')

    # ---- 3: the red gate
    left, b = board(44, 164, 40, 7, 4)
    b = [f'<rect width="760" height="204" fill="{PAPER}"/>']+b
    b += [arrow(*left(0, 0), *left(2, 2), BLUE, 3.4, 11), arrow(*left(2, 2), *left(6, 3), GREEN, 3.4, 11), arrow(*left(0, 0), *left(5, 3), INK, 4, 13), nail(*left(0, 0))]
    b += [text(*left(1.7, 2.25), '(2, 2)', 14, BLUE, 'end'), text(*left(3.6, 2.7), '(4, 1)', 14, GREEN, 'end'), text(*left(5.0, 3.28), '(5, 3)', 15, INK, 'end'), text(*left(6.1, 3.28), '(6, 3)', 15, INK)]
    b += [line(*left(5.12, 3), *left(5.9, 3), RED, 5, 'stroke-dasharray="6 5"')]
    b += [arch(530, 172, .8, RED), nail(430, 164), nail(626, 164), arrow(626, 164, 690, 164, RED, 5, 14), text(430, 142, '(0, 0)', 15, INK, 'middle'), text(664, 142, '(1, 0)', 15, RED, 'middle')]
    save('3-red.svg', 760, 204, b, 'Behind the red gate (2, 2) and (4, 1), end to end, reach (6, 3), but the two arrows together come out at (5, 3), one step short. And where nothing goes in, (1, 0) comes out')

    # ---- 4: the shadow stands one step to the right of the nail
    W, H, ox, oy = 760, 410, 372, 352
    to = lambda x, y: (ox+88*x+16*y, oy-50*y)
    b = [f'<rect width="{W}" height="{H}" fill="{WALL}"/>', f'<rect y="170" width="{W}" height="{H-170}" fill="{STONE}"/>']+tiles(to, -7, 6, -2, 3)
    b += [f'<rect width="{W}" height="152" fill="{WALL}"/>', f'<path d="M0 152 H{W} V202 H0 Z" fill="{STONE}"/>', arch(650, 176, .62), arch(560, 168, .5), arch(716, 190, .84), arch(134, 262, 1.24, RED)]
    b += [f'<path d="M178 96 l44 6 l-4 26 l-44 -6 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>', line(184, 108, 212, 112, INK, 2), line(183, 116, 206, 119, INK, 2)]
    b += [shade(to, o=1, c='none', extra=f'stroke="{SHADE}" stroke-width="1.6" stroke-dasharray="5 5"'), shade(to, lambda x, y: (x+1, y), o=.72)]
    x, y = to(0, 0)
    b += [nail(x, y), person('oliver', x, y+3, 1.12, 1, 38), arrow(x+16, y+26, x+88, y+26, RED, 4, 13), nail(x, y+26)]
    b += [keeper(64, 386, 1.05, 1, 84), person('alice', 222, 392, 1.05, 1, 16)]
    save('4-shadow.svg', W, H, b, 'Oliver stands on the brass nail with one hand raised. A dashed line shows where his shadow should lie. The shadow lies one step further to the right. Behind him is the red gate with its label')

    # ---- 5: two matchsticks in the sun
    W, H = 700, 250
    b = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>', f'<path d="M20 214 L330 214 L372 150 L62 150 Z M384 214 L650 214 L692 150 L426 150 Z" fill="#fff" stroke="{SOFT}" stroke-width="2"/>']
    match = lambda a, c, k=WOOD: line(*a, *c, k, 6)+f'<circle cx="{c[0]}" cy="{c[1]}" r="6" fill="{RED}"/>'
    a, m, t = (96, 196), (120, 126), (176, 74)
    s1, s2 = (a[0]+96, a[1]-14), (a[0]+214, a[1]-26)
    b += [line(*a, *s1, BLUE, 7, 'opacity=".55"'), line(*s1, *s2, GREEN, 7, 'opacity=".55"'), line(*m, *s1, GOLD, 1.6, 'stroke-dasharray="5 5"'), line(*t, *s2, GOLD, 1.6, 'stroke-dasharray="5 5"'), match(a, m), match(m, t), nail(*a)]
    c, d = (452, 160), (476, 90)
    b += [line(510, 196, 606, 182, BLUE, 7, 'opacity=".55"'), line(*c, 510, 196, GOLD, 1.6, 'stroke-dasharray="5 5"'), line(*d, 606, 182, GOLD, 1.6, 'stroke-dasharray="5 5"'), match(c, d), line(452, 166, 452, 194, SOFT, 2, 'stroke-dasharray="3 4"'), nail(452, 196), arrow(460, 204, 506, 204, RED, 3, 10)]
    b += ['<circle cx="40" cy="36" r="20" fill="#ffd95e"/>']+[line(40+27*cos(k*pi/4), 36+27*sin(k*pi/4), 40+36*cos(k*pi/4), 36+36*sin(k*pi/4), GOLD, 3) for k in range(8)]
    save('5-sticks.svg', W, H, b, 'Left, two matchsticks end to end on a sheet of paper, and their two shadows end to end. Right, one matchstick is held above the paper, and its shadow begins beside the place under its foot')

    # ---- the play
    left, b = board(40, 236, 26, 5, 5)
    right, r = board(236, 236, 26, 7, 5)
    b = [f'<rect width="460" height="270" fill="{PAPER}"/>']+b+r+sum_of(left, (1, 2), (3, 1))
    b += [arrow(*right(0, 0), *right(2, 2), BLUE, 3, 10), arrow(*right(2, 2), *right(6, 3), GREEN, 3, 10), arrow(*right(0, 0), *right(5, 3), INK, 3.6, 12), nail(*right(0, 0)), line(*right(5.1, 3), *right(5.9, 3), RED, 4, 'stroke-dasharray="5 4"')]
    b += [f'<rect x="{40+i*78}" y="14" width="68" height="26" rx="6" fill="{c}" stroke="{INK}" stroke-width="1.4"/>' for i, c in enumerate((BRASS, BRASS, BRASS, RED, GREEN))]
    save('play-still.svg', 460, 270, b, 'Two arrows before a gate and the same two arrows behind it. End to end they reach one place, and sent together they reach another')
