"""The pictures of D11 3.1. The frames, the sums and the marks on the wall are the ones of sums.py."""
from kit import GOLD, INK, PAPER, RED, SKIN, SOFT, arrow, cat, line, person, save, text
from sums import START, lines, sizes, states, total

CORAL, WOOD, DARK = '#a8202e', '#b98a55', '#6b4526'
BALLS = ('#4f7f9b', '#d9a41c', '#8c5a78', '#5f8f6b', '#c26a3a', '#6b6aa0', '#b04a5a')


def m(v): return f'−{-v}' if v < 0 else str(v)


def talbrisk(x, y, s=1.0, look=1, arm=(40, -128)):
    """The host: long and thin, a red coat with brass buttons, and a hat that is too large."""
    (ax, ay), g = arm, ''
    g += '<path d="M-6 -40 V-3 H1 M7 -40 V-3 H14" fill="none" stroke="#3b3a36" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M-9 -128 H9 L14 -42 H-14 Z" fill="{CORAL}" stroke="{CORAL}" stroke-width="6" stroke-linejoin="round"/>' + ''.join(f'<circle cx="{5+i*.8}" cy="{-120+15*i}" r="2.3" fill="{GOLD}"/>' for i in range(5))
    g += f'<path d="M6 -122 L{ax} {ay}" stroke="{PAPER}" stroke-width="11" stroke-linecap="round"/><path d="M6 -122 L{ax} {ay}" stroke="{CORAL}" stroke-width="8" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="4.6" fill="{SKIN}"/>'
    g += f'<ellipse cx="0" cy="-148" rx="12" ry="16" fill="{SKIN}"/><path d="M11 -150 l8 5 l-8 2 Z" fill="{SKIN}"/><circle cx="3" cy="-149" r="1.7" fill="{INK}"/><circle cx="9" cy="-149" r="1.7" fill="{INK}"/><ellipse cx="7" cy="-138" rx="3" ry="2.4" fill="#7a2a22"/>'
    g += f'<path d="M-22 -156 L-25 -198 C-10 -205 14 -205 28 -198 L24 -156 Z" fill="#2b2a2e" stroke="{INK}"/><path d="M-22 -162 H24" stroke="{CORAL}" stroke-width="6"/><path d="M-36 -154 H38" stroke="#2b2a2e" stroke-width="6" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def champion(x, y, s=1.0, look=1):
    """The champion, seen from behind: slim, a white suit, gloves and a stick."""
    g = '<path d="M-6 -46 V-3 H0 M6 -46 V-3 H12" fill="none" stroke="#e4e3e8" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><path d="M-10 -2 H1 M3 -2 H14" stroke="#8c8a93" stroke-width="5" stroke-linecap="round"/>'
    g += f'<path d="M-24 -62 V-2" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/><path d="M-9 -104 L-23 -66" stroke="#c9c7d0" stroke-width="10" stroke-linecap="round"/><path d="M-9 -104 L-23 -66" stroke="#fff" stroke-width="7.6" stroke-linecap="round"/><circle cx="-23" cy="-64" r="4.6" fill="#fff" stroke="#8c8a93" stroke-width="1.4"/>'
    g += '<path d="M-11 -108 H11 L13 -44 H-13 Z" fill="#fff" stroke="#c9c7d0" stroke-width="2.4" stroke-linejoin="round"/><path d="M0 -70 V-46" stroke="#c9c7d0" stroke-width="1.6"/><path d="M10 -103 L20 -62" stroke="#c9c7d0" stroke-width="10" stroke-linecap="round"/><path d="M10 -103 L20 -62" stroke="#fff" stroke-width="7.6" stroke-linecap="round"/>'
    g += f'<path d="M-4 -116 V-106 H4 V-116 Z" fill="{SKIN}"/><circle cx="0" cy="-124" r="13" fill="#4a4038"/><path d="M-13 -119 a3 4 0 0 0 0 7 M13 -119 a3 4 0 0 1 0 7" fill="{SKIN}" stroke="{SKIN}" stroke-width="2"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def sweeper(x, y, s=1.0, look=1):
    """The woman who sweeps up: broad, in an apron and felt slippers, with a broom that is taller than she is."""
    g = f'<path d="M34 4 V-168" stroke="{DARK}" stroke-width="5" stroke-linecap="round"/><path d="M20 -2 L26 -30 H42 L50 -2 Z" fill="{GOLD}" stroke="{DARK}" stroke-width="2"/><path d="M29 -4 L31 -26 M36 -4 V-26 M43 -4 L39 -26" stroke="{DARK}" stroke-width="1.6"/>'
    g += '<path d="M-22 -2 H-2 M4 -2 H24" stroke="#8a8f8a" stroke-width="9" stroke-linecap="round"/>'
    g += f'<path d="M-20 -98 H20 C34 -70 34 -34 30 -12 H-30 C-34 -34 -34 -70 -20 -98 Z" fill="#6f7f5a" stroke="{INK}" stroke-width="1.6"/><path d="M-6 -92 H20 L26 -22 H-8 Z" fill="#f3ecd9"/>'
    g += f'<path d="M10 -86 L34 -72" stroke="{PAPER}" stroke-width="14" stroke-linecap="round"/><path d="M10 -86 L34 -72" stroke="#6f7f5a" stroke-width="11" stroke-linecap="round"/><circle cx="35" cy="-72" r="5.4" fill="{SKIN}"/>'
    g += f'<circle cx="2" cy="-116" r="18" fill="{SKIN}" stroke="{INK}" stroke-width="1.2"/><path d="M-17 -112 C-22 -140 16 -146 21 -122 C8 -128 -6 -128 -17 -112 Z" fill="#b9b3a8"/><circle cx="-8" cy="-138" r="8" fill="#b9b3a8"/><circle cx="7" cy="-116" r="1.9" fill="{INK}"/><circle cx="15" cy="-116" r="1.9" fill="{INK}"/><path d="M7 -106 h8" stroke="{INK}" stroke-width="1.5"/>'
    return f'<g transform="translate({x} {y}) scale({s*look} {s})">{g}</g>'


def gutter(x1, y1, x2, y2):
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{DARK}" stroke-width="13" stroke-linecap="round"/><path d="M{x1} {y1} L{x2} {y2}" stroke="#d9b27a" stroke-width="8" stroke-linecap="round"/>'


def ball(x, y, r, c): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="1.6"/><circle cx="{x-r*.3:.1f}" cy="{y-r*.35:.1f}" r="{r*.25:.1f}" fill="#fff" opacity=".8"/>'


def bag(x, y, s=1.0):
    """The leather bag on its hook, with a hole in the bottom."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -76 V-60" stroke="{INK}" stroke-width="4"/><path d="M-22 -56 C-44 -20 -34 26 -8 34 H8 C34 26 44 -20 22 -56 Z" fill="#a0693a" stroke="{INK}" stroke-width="2.6"/><path d="M-26 -56 C-14 -46 14 -46 26 -56 C14 -66 -14 -66 -26 -56 Z" fill="#5a3a22" stroke="{INK}" stroke-width="2.2"/><path d="M-20 -34 C-8 -28 8 -28 20 -34" fill="none" stroke="#5a3a22" stroke-width="3"/><ellipse cx="0" cy="34" rx="9" ry="4" fill="{INK}"/></g>'


def disc(x, y, v, r):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{"#f1b9a6" if v < 0 else "#fff8ea"}" stroke="{INK}" stroke-width="2"/>'+text(x, y+r*.38, m(v), round(r*1.06), INK)


def grumbler(x, y, u, t, sums=True):
    """The frame with its discs; the sum of each row stands at the right and of each column below, red below nought."""
    w, h = len(t[0]), len(t); s = lines(t)
    g = f'<rect x="{x-10}" y="{y-10}" width="{w*u+20}" height="{h*u+20}" rx="10" fill="{WOOD}" stroke="{DARK}" stroke-width="4"/>'
    for i, row in enumerate(t):
        g += ''.join(disc(x+u*(j+.5), y+u*(i+.5), v, u*.4) for j, v in enumerate(row))
    if not sums: return g
    for i in range(h):
        v = s['r', i]; g += line(x+w*u+10, y+u*(i+.5), x+w*u+24, y+u*(i+.5), DARK, 5)+tag(x+w*u+24+u*.36, y+u*(i+.5), v, u)
    for j in range(w):
        v = s['c', j]; g += line(x+u*(j+.5), y+h*u+10, x+u*(j+.5), y+h*u+24, DARK, 5)+tag(x+u*(j+.5), y+h*u+24+u*.36, v, u)
    return g


def tag(x, y, v, u):
    r = u*.36
    return f'<rect x="{x-r:.1f}" y="{y-r:.1f}" width="{2*r:.1f}" height="{2*r:.1f}" rx="6" fill="{RED if v < 0 else "#e6efe2"}" stroke="{INK}" stroke-width="1.6"/>'+text(x, y+u*.14, m(v), round(u*.4), '#fff' if v < 0 else INK)


if __name__ == '__main__':
    # ---- 1: the hall of the marbles
    b = ['<rect width="800" height="480" fill="#e9dcc4"/><path d="M0 372 H800 V480 H0 Z" fill="#9a7450"/>', *(line(0, y, 800, y, '#7d5c3e', 1.8) for y in (404, 440)), *(line(0, 20+y, 800, 8+y, '#8a6a48', 9) for y in (0,))]
    b += [gutter(150, 44, 460, 78), gutter(520, 96, 250, 132), gutter(214, 152, 470, 190), gutter(560, 60, 760, 96), gutter(770, 122, 600, 158)]
    b += [f'<circle cx="528" cy="222" r="36" fill="none" stroke="{DARK}" stroke-width="12"/><circle cx="528" cy="222" r="36" fill="none" stroke="#d9b27a" stroke-width="7"/>', gutter(560, 246, 690, 268)]
    for i, (x, y, r) in enumerate(((190, 34, 13), (300, 50, 9), (330, 56, 6), (426, 62, 14), (440, 92, 8), (372, 102, 12), (290, 116, 5), (306, 113, 5), (258, 148, 9), (400, 166, 13), (610, 58, 8), (700, 72, 13), (700, 126, 7), (640, 138, 11), (528, 196, 8), (620, 244, 10), (648, 252, 5), (660, 255, 5))): b += [ball(x, y, r, BALLS[i % 7])]
    b += [f'<path d="M716 380 V270 M738 380 V270 M716 292 H738 M716 318 H738 M716 344 H738" stroke="{DARK}" stroke-width="5"/>', talbrisk(727, 272, .78, -1, (34, -150))]
    b += [f'<rect x="18" y="150" width="92" height="222" fill="#7c5a3a" stroke="{INK}" stroke-width="2.4"/><rect x="27" y="160" width="74" height="212" fill="#22304d"/><circle cx="50" cy="200" r="3" fill="#fff"/><circle cx="82" cy="184" r="2" fill="#fff"/><path d="M27 300 C50 292 80 308 101 300 V372 H27 Z" fill="#3f5a7a"/>']
    b += [f'<path transform="translate(-92 4)" d="M124 392 c0 -9 10 -12 14 -6 l12 5 c6 3 4 8 -2 8 h-22 Z M124 408 c0 -9 10 -12 14 -6 l12 5 c6 3 4 8 -2 8 h-22 Z" fill="#7a3b2e" stroke="{INK}" stroke-width="1.8"/>']
    b += ['<g transform="translate(60 -30)">', f'<rect x="130" y="196" width="120" height="100" rx="4" fill="#33403c" stroke="{WOOD}" stroke-width="7"/>', *(line(142, y, 206, y, '#dfe6dd', 3) for y in (222, 248, 274)), text(228, 229, 3, 22, '#fff'), text(228, 281, 2, 22, '#fff'), f'<path d="M218 248 h20" stroke="{GOLD}" stroke-width="3" stroke-dasharray="4 4"/>', '</g>']
    b += [bag(356, 262, 1.0), champion(430, 440, 1.42), sweeper(150, 462, 1.2, 1), person('alice', 518, 456, 1.4, -1, 24), person('oliver', 598, 456, 1.38, -1, 30), person('abel', 676, 450, 1.24, -1), cat(300, 464, .9)]
    save('1-hall.svg', 800, 480, b, 'A hall with wooden gutters full of marbles. At the open door stands a pair of shoes. On a slate are three lines. Beside the first is a 3 and beside the last a 2, and the middle one is empty. Beside it a leather bag hangs on a hook, and the champion stands in front of it in white. A broad woman with a broom, Alice, Oliver, the professor and Euclid look on')

    # ---- 2: the Grumbler
    b = ['<rect width="620" height="412" fill="#fbf4e4"/>', grumbler(92, 44, 88, START)]
    save('1-grumbler.svg', 620, 412, b, 'A frame of twelve discs in three rows of four: −5, −5, 4, 6, then 3, 1, 1, −6, then 2, 4, −4, 1. The rows make 0, −1 and 3. The columns make 0, 0, 1 and 1. Only the −1 is red')

    # ---- 3: the marks on the wall
    ts = [total(t) for t in states()]; top = sizes(START)
    def Y(v): return 372-7.6*v
    b = ['<rect width="720" height="410" fill="#efe3cc"/>', gutter(16, 24, 700, 10), gutter(20, 396, 704, 404)]
    b += [line(64, Y(top), 690, Y(top), '#8a5a2b', 8), text(40, Y(top)+9, top, 26, '#8a5a2b'), line(64, Y(0), 690, Y(0), SOFT, 2.4, 'stroke-dasharray="4 7"'), text(40, Y(0)+4, 0, 20, INK)]
    for i, v in enumerate(ts):
        x = 106+92*i
        if i: b += [arrow(x-92+30, Y(ts[i-1])-3, x-28, Y(v)+5 if v-ts[i-1] > 3 else Y(v)+1, RED, 3, 10)]
        b += [line(x-22, Y(v), x+22, Y(v), INK, 7), text(x, Y(v)+(32 if v > 30 else -12), m(v), 25, INK)]
    save('1-wall.svg', 720, 410, b, 'Seven chalk marks on a wall, each higher than the one before: 2, 4, 16, 20, 22, 24 and 38. Above them runs a thick line at 42')

    # ---- the still picture of the play
    b = ['<rect x="4" y="4" width="410" height="284" rx="8" fill="#fbf4e4" stroke="#6b4526" stroke-width="3"/>', grumbler(30, 34, 58, START)]
    b += [line(380, 40, 380, 262, SOFT, 14), line(362, 44, 398, 44, '#8a5a2b', 6), line(362, 262-222*2/42, 398, 262-222*2/42, RED, 6)]
    save('play-still.svg', 418, 292, b, 'The Grumbler: a frame of twelve discs with the sums of its rows and columns. The sums below nought are red. At the right a mark shows how high the sum of all is')
