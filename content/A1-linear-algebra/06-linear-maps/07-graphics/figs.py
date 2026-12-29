"""The pictures of A1 6.7: the village in the glass, the pack of cards, the boy one square too high, the last gate, and the sheet with the dots."""
from math import cos, pi, sin

from kit import BLUE, GOLD, INK, PAPER, RED, SKIN, SOFT, WOOD, arrow, line, person, save, text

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


GLASS, SEA, ROOF = '#e9f1fb', '#9cc3dd', '#c8553d'


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" fill="{c}" {extra}/>'


def poly(pts, c, extra=''):
    return '<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)+f' Z" fill="{c}" {extra}/>'


def church(to, o=1.0):
    """The church from above: the nave from (1, 0) to (3, 1), a ridge, and the tower with its door on the left side. It is drawn through the view to."""
    e = f'stroke="{INK}" stroke-width="2" stroke-linejoin="round"'
    g = poly([to(1, 0), to(3, 0), to(3, 1), to(1, 1)], '#d98b5f', e)+line(*to(1.7, .5), *to(3, .5), INK, 1.6)
    g += poly([to(1, .15), to(1.7, .15), to(1.7, .85), to(1, .85)], '#8d94a3', e)+line(*to(1, .15), *to(1.7, .85), INK, 1.4)+line(*to(1, .85), *to(1.7, .15), INK, 1.4)
    g += poly([to(.94, .36), to(1.04, .36), to(1.04, .64), to(.94, .64)], GOLD, f'stroke="{INK}" stroke-width="1.4"')
    return f'<g opacity="{o}">{g}</g>'


def roof(x, y, w, h, c=ROOF):
    """A house from above, with its ridge."""
    r = min(w, h)/2
    a, b = ((x+r, y+h/2), (x+w-r, y+h/2)) if w > h else ((x+w/2, y+r), (x+w/2, y+h-r))
    g = rect(x, y, w, h, c, f'stroke="{INK}" stroke-width="1.4"')+line(*a, *b, INK, 1.2)
    return g+''.join(line(*p, *q, INK, 1.2) for p, q in (((x, y), a), ((x, y+h), a if w > h else b), ((x+w, y), b if w > h else a), ((x+w, y+h), b)))


if __name__ == '__main__':
    # ---- 1: the village from above, and the church that lands in the harbour
    W, H, K = 760, 430, 74
    to = lambda x, y: (250+K*x, 330-K*y)
    turn = lambda x, y: to(-y, x)
    b = [rect(0, 0, W, H, '#5b5f6b'), rect(24, 20, 712, 390, GLASS, f'rx="10" stroke="{BRASS}" stroke-width="7"')]
    b += [f'<path d="M28 30 V400 Q28 406 34 406 H250 V24 H34 Q28 24 28 30 Z" fill="{SEA}"/>', ''.join(f'<path d="M{x} {y} q8 -7 16 0 q8 7 16 0" fill="none" stroke="#fff" stroke-width="2"/>' for x, y in ((50, 70), (96, 150), (46, 240), (110, 350), (60, 380), (130, 50)))]
    b += [line(*to(i, -.94), *to(i, 4.1), '#c9d6e6', 1.2) for i in range(1, 7)]+[line(*to(0, j), *to(6.5, j), '#c9d6e6', 1.2) for j in range(5)]
    b += [rect(192, 366, 58, 14, WOOD, f'stroke="{INK}" stroke-width="1.2"'), line(250, 24, 250, 406, INK, 3)]
    b += [roof(x, y, w, h) for x, y, w, h in ((268, 44, 60, 40), (346, 40, 38, 58), (404, 52, 66, 38), (268, 118, 40, 62), (330, 128, 56, 36), (500, 116, 40, 60), (560, 40, 60, 38), (500, 286, 62, 40), (590, 270, 40, 60), (280, 356, 64, 36), (376, 352, 40, 48), (450, 356, 60, 38), (646, 44, 46, 60))]
    b += [f'<path d="M730 190 C690 180 640 210 560 206" fill="none" stroke="{SEA}" stroke-width="24"/>', rect(622, 176, 26, 52, '#b9b3a5', f'rx="2" stroke="{INK}" stroke-width="1.6"')]
    b += [church(to, .32), church(turn), nail(*to(0, 0))]
    b += [f'<path d="M{to(2, 1.15)[0]:.1f} {to(2, 1.15)[1]:.1f} A{K*2.3:.1f} {K*2.3:.1f} 0 0 0 {to(.12, 2.3)[0]:.1f} {to(.12, 2.3)[1]:.1f}" fill="none" stroke="{RED}" stroke-width="4" stroke-dasharray="9 7"/>', arrow(*to(.3, 2.28), *to(.02, 2.3), RED, 4, 14)]
    save('1-village.svg', W, H, b, 'The village from above, in a glass top with a brass edge: red roofs, a stone bridge, and the sea on the left. The pale church stands on the land near a brass nail. After the turn about the nail the church lies in the sea')

    # ---- 2: the pack of cards with the nail below
    W, H = 760, 400
    b = [rect(0, 0, W, H, WALL), rect(0, 100, W, 300, STONE)]
    at = lambda x, y, z: (300+62*x+34*y, 352-26*y-112*z)
    b += [line(*at(i, -1.6, 0), *at(i, 9, 0), JOINT, 1.3) for i in range(-10, 9)]+[line(0, 352-26*j, W, 352-26*j, JOINT, 1.3) for j in range(-1, 10)]
    for z, c in ((0, '#fffdf7'), (1, '#fff'), (2, '#fff')):
        q = lambda x, y, z=z: at(x-z, y, z)
        b += [poly([q(-.6, -.6), q(4.6, -.6), q(4.6, 2.6), q(-.6, 2.6)], c, f'opacity="{.95 if z == 0 else .88}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"')]
        b += [line(*q(i, -.6), *q(i, 2.6), '#e2dccb', 1.1) for i in range(5)]+[line(*q(-.6, j), *q(4.6, j), '#e2dccb', 1.1) for j in range(3)]
        if z:
            b += [poly([at(*p, z) for p in ((1, .5), (3, .5), (3, 1.5), (1, 1.5))], 'none', f'stroke="{SOFT}" stroke-width="2" stroke-dasharray="6 5"'), church(lambda x, y, q=q: q(x, y+.5))]
            b += [arrow(at(0, 0, z)[0], at(0, 0, z)[1], at(-z, 0, z)[0]+5, at(0, 0, z)[1], RED, 4.5, 14)]
    b += [line(*at(0, 0, 0), *at(0, 0, 2.3), GOLD, 2, 'stroke-dasharray="4 6"'), nail(*at(0, 0, 0))]
    b += [f'<circle cx="668" cy="{a:.0f}" r="18" fill="#fffdf7" stroke="{INK}" stroke-width="1.6"/>'+text(668, a+7, str(z), 21, INK) for z, a in ((0, 330), (1, 218), (2, 106))]
    save('2-pack.svg', W, H, b, 'Three cards float one above the other over the white floor. The lowest one, number 0, lies on the brass nail and has not moved. The church on card 1 has gone one step to the left, and the church on card 2 two steps')

    # ---- 3: the boy hangs one square above the nail
    W, H, K = 760, 420, 56
    b = [rect(0, 0, W, H, '#5b5f6b'), rect(20, 18, 720, 384, GLASS, f'rx="10" stroke="{BRASS}" stroke-width="7"')]
    to = lambda x, y: (170+K*x, 340-K*y)
    b += [line(to(i, 0)[0], 24, to(i, 0)[0], 396, '#8f9cab' if i == 0 else '#c9d6e6', 1.6) for i in range(-2, 11)]+[line(26, to(0, j)[1], 734, to(0, j)[1], '#8f9cab' if j == 0 else '#c9d6e6', 1.6) for j in range(0, 6)]
    b += [shade(to, lambda x, y: (2*(x+1)+y, x+1+y), SHADE, .35), shade(to, lambda x, y: (x, y), 'none', 1, f'stroke="{INK}" stroke-width="1.6" stroke-dasharray="5 4"'), shade(to, lambda x, y: (x, y+1), SHADE, .85)]
    b += [arrow(to(-.75, 1)[0], to(0, .95)[1], to(-.75, 1)[0], to(0, .06)[1], RED, 4.5, 14), nail(*to(0, 0))]
    b += [f'<circle cx="{to(*p)[0]}" cy="{to(*p)[1]}" r="6.5" fill="{c}" stroke="#fff" stroke-width="1.8"/>' for ps in (((2, 1), (5, 4), (6, 4)), ((0, 1), (0, 4), (1, 3))) for p, c in zip(ps, (INK, BLUE, RED), strict=True)]
    save('3-hover.svg', W, H, b, 'A glass top with squares. On the right lies the long slanted shadow. On the left stands the straight shadow of a boy with one hand up, and it hangs one square above the brass nail. A dashed outline shows where it should be')

    # ---- 4: the last gate
    W, H = 760, 460
    b = [rect(0, 0, W, H, '#cfc7b3'), f'<path d="M0 392 H{W} V{H} H0 Z" fill="{STONE}"/>', line(0, 392, W, 392, SOFT, 1.6)]
    b += [line(x, 392, 400+(x-400)*1.7, H, JOINT, 1.4) for x in range(-40, 820, 62)]
    b += ['<circle cx="206" cy="292" r="190" fill="#ffe9a8" opacity=".28"/><circle cx="206" cy="292" r="110" fill="#ffe9a8" opacity=".35"/>']
    b += [f'<path d="M270 392 V190 A130 130 0 0 1 530 190 V392 Z" fill="{BRASS}" stroke="{INK}" stroke-width="2"/>', f'<path d="M298 392 V190 A102 102 0 0 1 502 190 V392 Z" fill="#d8b76a" stroke="{INK}" stroke-width="1.8"/>']
    ray = lambda a, r: f'{400+r*cos(a):.1f} {190-r*sin(a):.1f}'
    b += [f'<path d="M{ray(a, 110)} L{ray(a+(.03 if k % 3 else 0), 122 if k % 3 else 118)}'+(f' M{ray(a-.03, 115)} L{ray(a+.03, 115)}' if k % 4 == 1 else '')+f'" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>' for k in range(38) for a in [.06+k*(pi-.12)/37]]
    b += [line(330, 116, 502, 288, INK, 2.2), line(470, 116, 298, 288, INK, 2.2), f'<path d="M386 200 L400 214 L414 200" fill="none" stroke="{INK}" stroke-width="1.8"/>']
    b += [rect(586, 54, 58, 74, '#2e2b27', f'rx="5" stroke="{INK}" stroke-width="2"'), '<circle cx="615" cy="63" r="3.2" fill="#77706a"/><circle cx="615" cy="119" r="3.2" fill="#77706a"/><ellipse cx="615" cy="91" rx="14" ry="17" fill="#39352f"/>']
    b += [person('abel', 78, 436, 1.35, 1, -10), keeper(148, 430, 1.3, 1, 60), person('oliver', 582, 436, 1.25, -1, 30), person('alice', 654, 438, 1.2, -1, -36)]
    b += ['<g transform="translate(400 420)"><path d="M-17 0 C-22 -26 -12 -38 0 -40 C12 -38 22 -26 17 0 Z" fill="#3f4048"/><circle cx="0" cy="-48" r="12" fill="#3f4048"/><path d="M-11 -54 L-10 -68 L-2 -59 Z M11 -54 L10 -68 L2 -59 Z" fill="#3f4048"/><path d="M15 -3 q22 2 18 -16" fill="none" stroke="#3f4048" stroke-width="6" stroke-linecap="round"/></g>']
    save('4-last-gate.svg', W, H, b, 'A tall closed gate of brass with two fine lines across it that cross at a square corner, and small signs all round the arch. High on the wall beside it hangs a small black plate. The keeper with the lantern, the professor and the two children look at it, and a cat sits in front of the gate')

    # ---- 5: the dots, turned a little and pushed
    W, H = 760, 380
    b = [rect(0, 0, W, H, PAPER), rect(30, 20, 700, 340, '#fffdf7', f'stroke="{SOFT}" stroke-width="1.6"')]
    n, t, (cx, cy) = 7, .05, (450, 180)
    for i in range(44):
        for j in range(21):
            n = (n*16807) % 2147483647
            x, y = 38+16*(i+(n % 997)/997), 26+16*(j+(n % 1009)/1009)
            u, v = cx+(x-cx)*cos(t)-(y-cy)*sin(t), cy+(x-cx)*sin(t)+(y-cy)*cos(t)
            b += [f'<circle cx="{p:.1f}" cy="{q:.1f}" r="1.9" fill="{c}"/>' for p, q, c in ((x, y, INK), (u, v, BLUE)) if 34 < p < 726 and 24 < q < 356]
    save('5-dots.svg', W, H, b, 'A sheet full of black dots, and the same dots once more in blue, turned a little and pushed. The pairs of dots seem to run in rings round one point to the right of the middle')

    # ---- the play
    W, H, K = 460, 300, 26
    to = lambda x, y: (70+K*x, 200-K*y)
    b = [rect(0, 0, W, H, PAPER), rect(14, 14, 262, 272, GLASS, f'rx="6" stroke="{BRASS}" stroke-width="3"')]
    b += [line(to(i, 0)[0], 16, to(i, 0)[0], 284, '#8f9cab' if i == 0 else '#c9d6e6', 1.2) for i in range(-2, 8)]+[line(16, to(0, j)[1], 274, to(0, j)[1], '#8f9cab' if j == 0 else '#c9d6e6', 1.2) for j in range(-3, 8)]
    b += [shade(to, lambda x, y: (2*(x+1)+y, x+1+y), SHADE, .7), shade(to, lambda x, y: (x, y), 'none', 1, f'stroke="{INK}" stroke-width="1.4" stroke-dasharray="4 3"'), nail(*to(0, 0))]
    b += [rect(296, 74, 148, 148, '#e7cf97', f'rx="8" stroke="{BRASS}" stroke-width="3"')]
    b += [f'<circle cx="{324+46*j}" cy="{102+46*i}" r="17" fill="#fffdf7" stroke="{INK}" stroke-width="1.6"/>'+text(324+46*j, 109+46*i, '001'[j] if i == 2 else '?', 19, INK if i == 2 else RED) for i in range(3) for j in range(3)]
    save('play-still.svg', W, H, b, 'On the left the long slanted shadow on the glass and the dashed outline of a boy above the nail. On the right a plate with nine holes: six question marks, and 0 0 1 in the lowest row')
