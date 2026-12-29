"""The pictures of A1 6.2: the window gate, the ten balloons, the streets, and the line that is not a shadow."""
from math import cos, hypot, pi, sin

from kit import BLUE, GOLD, GREEN, INK, PAPER, RED, SKIN, SOFT, WOOD, arrow, line, person, save, text

STONE, JOINT, WALL, BRASS, SHADE, CLOAK = '#f4f0e4', '#d9d2bf', '#e3dcc9', '#b98d3c', '#55524b', '#8d8c88'


def path(pts, c, o=1.0, extra=''):
    return '<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)+f' Z" fill="{c}" opacity="{o}" {extra}/>'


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


def window(x, y, s=1.0):
    """The window gate: a tall frame with a cross and a shining curtain. At s = 1 it is 190 high."""
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-52" y="-190" width="104" height="190" fill="#f6fbfd" stroke="{BRASS}" stroke-width="11"/>'
    g += ''.join(f'<path d="M{-44+11*k} -183 q{4 if k % 2 else -4} 46 0 92 q{-4 if k % 2 else 4} 46 0 92" fill="none" stroke="#bcd9e4" stroke-width="{3 if k % 2 else 5}" opacity=".7"/>' for k in range(9))
    return g+f'<path d="M0 -190 V0 M-52 -128 H52" stroke="{BRASS}" stroke-width="5"/><path d="M-66 0 H66" stroke="{INK}" stroke-width="5" stroke-linecap="round"/></g>'


def balloon(x, y, c, tx, ty):
    return line(x, y+15, tx, ty, INK, 1)+f'<ellipse cx="{x}" cy="{y}" rx="13" ry="16" fill="{c}" stroke="{INK}" stroke-width="1.2"/><path d="M{x-3} {y+19} h6 l-3 -4 Z" fill="{c}"/>'


def pencil(a, b, w=7):
    """A pencil from a to b, with its point at b."""
    n = hypot(b[0]-a[0], b[1]-a[1]); u = ((b[0]-a[0])/n, (b[1]-a[1])/n); m = (b[0]-16*u[0], b[1]-16*u[1]); v = (-u[1]*w/2, u[0]*w/2)
    return line(*a, *m, GOLD, w)+path([(m[0]+v[0], m[1]+v[1]), b, (m[0]-v[0], m[1]-v[1])], INK)


if __name__ == '__main__':
    # ---- 1: three things in, one thing out
    W, H, K = 760, 330, 34
    left = lambda x, y: (60+K*x, 236-K*y)
    right = lambda x, y: (452+K*x, 236-K*y)
    b = [f'<rect width="{W}" height="{H}" fill="{STONE}"/>']+tiles(left, -1, 5, -2, 6)+tiles(right, -1, 8, -2, 6)
    b += [arrow(*left(0, 0), *left(3, 1), BLUE, 3.4, 11), arrow(*left(0, 0), *left(3, 5), GREEN, 3.4, 11), line(*left(0, 0), *left(2.85, -2.75), WOOD, 2.6, 'stroke-dasharray="9 4"'), nail(*left(0, 0))]
    b += [text(*left(3.2, 1.05), '(3, 1)', 15, BLUE, 'start'), text(*left(3.2, 4.9), '(3, 5)', 15, GREEN, 'start'), text(*left(3.2, -2.2), '(3, −100)', 15, '#7d5c33', 'start')]
    b += [window(325, 262, 1.12), arrow(*right(0, 0), *right(3, 0), INK, 4, 13), nail(*right(0, 0)), text(*right(3.25, .15), '(3, 0)', 15, INK, 'start')]
    b += [person('oliver', 650, 186, 1.05, -1, -42), person('alice', 704, 318, 1.1, -1, 24)]
    save('1-window.svg', W, H, b, 'On the left three arrows go into the window gate: (3, 1), (3, 5) and a string to (3, −100). On the right one arrow comes out, (3, 0). Oliver and Alice look at it')

    # ---- 2: the balance gate with tea and ten balloons
    W, H, cx = 760, 400, 372
    b = [f'<rect width="{W}" height="{H}" fill="{WALL}"/>', f'<rect y="318" width="{W}" height="{H-318}" fill="{STONE}"/>']+[line(x, 318, 380+(x-380)*1.7, H, JOINT, 1.4) for x in range(-40, 820, 60)]+[line(0, 348, W, 348, JOINT, 1.4)]
    b += [arch(cx, 344, 1.86), line(cx-104, 168, cx+104, 168, '#8a6a2c', 7), line(cx, 146, cx, 168, '#8a6a2c', 6)]
    b += [f'<circle cx="{cx}" cy="112" r="38" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>']
    for v in range(-300, 301, 100):
        a = pi/2-v/300*pi*.7
        b += [line(cx+31*cos(a), 112-31*sin(a), cx+36*cos(a), 112-36*sin(a), INK, 1.6), text(cx+22*cos(a), 116-22*sin(a), str(v).replace('-', '−') if v in (0, 100, -100) else '', 10 if v else 13, INK)]
    b += [line(cx, 118, cx, 98, RED, 3.4), f'<circle cx="{cx}" cy="112" r="3.6" fill="{INK}"/>']
    for side in (-1, 1):
        x = cx+side*104
        b += [line(x, 168, x-34, 258, INK, 1.4), line(x, 168, x+34, 258, INK, 1.4), f'<path d="M{x-44} 256 H{x+44} C{x+36} 286 {x-36} 286 {x-44} 256 Z" fill="{BRASS}" stroke="{INK}" stroke-width="1.6"/>']
    b += [f'<rect x="{cx-128}" y="218" width="48" height="38" fill="#c9a77a" stroke="{INK}" stroke-width="1.4"/><rect x="{cx-120}" y="226" width="32" height="18" fill="{PAPER}" stroke="{INK}"/><path d="M{cx-111} 239 q7 -12 14 -8 q-2 10 -14 8" fill="{GREEN}"/>']
    colours = (RED, BLUE, GOLD, GREEN, '#be185d')
    spots = [(560, 70), (596, 58), (534, 96), (628, 80), (572, 104), (608, 112), (545, 132), (640, 116), (584, 142), (618, 150)]
    b += [balloon(x, y, colours[i % 5], cx+104, 254) for i, (x, y) in enumerate(spots)]
    b += [person('edmund', 706, 380, 1.12, -1, 34), person('oliver', 560, 386, 1.12, -1, 30), person('alice', 176, 386, 1.12, 1, 42)]
    save('2-balloons.svg', W, H, b, 'A brass gate that is a pair of scales. In the left bowl is a packet of tea, ten balloons pull at the right bowl, and the hand of the dial points to 0. Alice, Oliver and Edmund look at it')

    # ---- 3: the streets
    W, H, K = 620, 400, 40
    to = lambda x, y: (190+K*x/50, 290-K*y/50)
    b = [f'<rect x="{to(-150, 0)[0]:.0f}" y="{to(0, 300)[1]-10:.0f}" width="{K*10}" height="{K*8+20}" fill="{STONE}"/>']+[line(*to(50*i, -100), *to(50*i, 300), JOINT, 1.2) for i in range(-3, 8)]+[line(*to(-150, 50*j), *to(350, 50*j), JOINT, 1.2) for j in range(-2, 7)]
    b += [line(*to(-150, 0), *to(350, 0), INK, 1.4), line(*to(0, -100), *to(0, 300), INK, 1.4)]
    b += [line(*to(-150, 150), *to(100, -100), GOLD, 8)]+[line(*to(max(-150, v-300), min(300, v+150)), *to(min(350, v+100), max(-100, v-350)), GREEN if v == 300 else SOFT, 5 if v == 300 else 3) for v in (100, 200, 300)]
    b += [f'<circle cx="{to(*p)[0]:.1f}" cy="{to(*p)[1]:.1f}" r="7" fill="{GREEN}" stroke="{INK}" stroke-width="1.5"/>' for p in ((100, 200), (150, 150), (180, 120), (250, 50))]
    b += [arrow(*to(100, 200), *to(247, 53), RED, 3.6, 12), arrow(*to(0, 0), *to(97, -97), RED, 3.6, 12), nail(*to(0, 0))]
    b += [text(*to(108, 208), '(100, 200)', 14, INK, 'start'), text(*to(262, 58), '(250, 50)', 14, INK, 'start')]
    b += [f'<g transform="translate({x:.0f} {y:.0f})"><circle r="15" fill="{PAPER}" stroke="{c}" stroke-width="2.4"/>{text(0, 5, s, 13)}</g>' for (x, y), c, s in ((to(-118, 118), GOLD, '0'), (to(-50, 150), SOFT, '100'), (to(-10, 210), SOFT, '200'), (to(18, 282), GREEN, '300'))]
    b += ['<g transform="translate(560 306)"><rect x="-22" y="-28" width="44" height="34" fill="#c9a77a" stroke="#3b3a36" stroke-width="1.4"/><path d="M-9 -6 q9 -16 18 -10 q-3 12 -18 10" fill="#4d7c5a"/></g>']
    b += [f'<path d="M182 26 q-14 -12 -4 -20 q12 -4 14 10 q10 -10 18 0 q4 12 -12 12 q-2 10 -14 8 Z" transform="translate(-52 8)" fill="#d9b88a" stroke="{INK}" stroke-width="1.4"/>', arrow(500, 290, 528, 290, INK, 2, 8)]
    save('3-streets.svg', W, H, b, 'Squared paper. Tea goes to the right and ginger goes up. The street of 0 runs through the origin, the streets of 100, 200 and 300 run beside it. The step from (100, 200) to (250, 50) is as long and as steep as a step on the street of 0')

    # ---- 4: the line on the floor
    W, H = 760, 380
    to = lambda x, y: (236+100*x+22*y, 296-46*y)
    b = [f'<rect width="{W}" height="{H}" fill="{WALL}"/>', f'<rect y="150" width="{W}" height="{H-150}" fill="{STONE}"/>']+tiles(to, -5, 6, -2, 3)+[f'<rect width="{W}" height="152" fill="{WALL}"/>', arch(690, 158, .62), arch(612, 154, .44)]
    b += [keeper(650, 344, 1.05, -1, 70, False), window(120, 206, .98), line(*to(0, 0), *to(3, 0), '#2c2a26', 3), nail(*to(0, 0))]
    b += [line(*to(.62, -.62), *to(2, -.62), '#fff', 7), line(*to(.62, -.62), *to(2, -.62), BLUE, 2, 'stroke-dasharray="7 4"')]
    b += [line(*to(1, -.62), to(1, -.62)[0]+3, to(1, -.62)[1]-9, BLUE, 2.4), line(*to(2, -.62), to(2, -.62)[0]+3, to(2, -.62)[1]-9, BLUE, 2.4)]
    b += [text(*to(j-.06, .22), str(j), 16, INK) for j in (0, 1, 2, 3)]
    b += [person('oliver', 160, 376, 1.1, 1, -34), person('alice', 356, 218, 1.0, 1, -40)]
    b += [line(700, 226, 722, 340, WOOD, 5), path([(712, 336), (734, 332), (746, 364), (714, 368)], '#c9b27a', 1, f'stroke="{INK}" stroke-width="1.2"')]
    save('4-not-him.svg', W, H, b, 'On the floor behind the window gate lies a thin dark line from 0 to 3. Oliver has drawn a shorter line of chalk from a little before 1 to 2. Alice looks on, and the keeper stands there with a lantern and a broom')

    # ---- 5: pencils in the sun
    W, H = 700, 280
    ray = (-1.15, 1.0)
    b = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>', f'<path d="M30 256 L610 256 L676 176 L96 176 Z" fill="#fff" stroke="{SOFT}" stroke-width="2"/>', '<circle cx="640" cy="40" r="24" fill="#ffd95e"/>']
    b += [line(640+31*cos(k*pi/5), 40+31*sin(k*pi/5), 640+42*cos(k*pi/5), 40+42*sin(k*pi/5), GOLD, 3) for k in range(10)]
    def lit(foot, tip, d):
        end = (tip[0]+ray[0]*d, tip[1]+ray[1]*d)
        return [line(*foot, *end, SHADE, 6, 'opacity=".55"'), line(*tip, *end, GOLD, 1.5, 'stroke-dasharray="5 5"'), pencil(foot, tip)]
    b += [f'<ellipse cx="112" cy="226" rx="6" ry="4" fill="{SHADE}"/>', line(112+100*1.15, 126, 112+142*1.15, 84, GOLD, 1.5, 'stroke-dasharray="5 5"'), pencil((112, 226), (112+100*1.15, 126))]
    for x, d in ((300, 40), (420, 82), (540, 122)):
        foot, end = (x, 236), (x-74, 214)
        b += lit(foot, (end[0]-ray[0]*d, end[1]-ray[1]*d), d)
    save('5-pencils.svg', W, H, b, 'The sun shines on a sheet of paper. A pencil that points at the sun has a dot for a shadow. Three pencils of different length and tilt all have a shadow of the same length and direction')

    # ---- the play
    K = 24
    to = lambda x, y: (230+K*x, 146-K*y)
    b = [f'<rect width="460" height="292" fill="{PAPER}"/><rect x="98" y="14" width="264" height="264" fill="{STONE}"/>']+tiles(to, -5, 5, -5, 5)
    b += [line(*to(-5, 5), *to(5, -5), GOLD, 9, 'opacity=".5"'), line(*to(-2, 5), *to(5, -2), GREEN, 9, 'opacity=".35"')]
    b += [f'<circle cx="{to(x, 3-x)[0]}" cy="{to(x, 3-x)[1]}" r="7" fill="{GREEN}" stroke="{INK}" stroke-width="1.4"/>' for x in (-1, 0, 1, 3, 4)]+[f'<circle cx="{to(*p)[0]}" cy="{to(*p)[1]}" r="5" fill="#fff" stroke="{RED}" stroke-width="2"/>' for p in ((2, 3), (-3, 2))]+[nail(*to(0, 0))]
    save('play-still.svg', 460, 292, b, 'A board with squares. Five green marks lie on one slanting street, and a second street runs beside it through the origin')
