"""The pictures of A1 9.1: the tree on the floor, Arthur at the fountain, the three shares, the coin, the still of the play."""
from kit import INK, PAPER, RED, SOFT, arrow, cat, cos, line, paw, person, radians, save, sin, text

TINT = {'clock': '#8fb3d9', 'fountain': '#e3a45c', 'book': '#8db28f'}
SQUARES = list(TINT)
ARTHUR = ('dealer', dict(coat='#80868f', hair='#5d5850', legs='#4a4a55'))
THOMAS = ('officer', dict(coat='#2f4f7f', hair='#a9764a'))


def clock_sign(x, y, r=14):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/>' + line(x, y, x, y-r*.68, INK, 2) + line(x, y, x+r*.45, y+r*.2, INK, 2)


def fountain_sign(x, y, r=14):
    k = r/14
    g = f'<g transform="translate({x} {y}) scale({k})">' + '<path d="M-13 6 L13 6 L9 13 L-9 13 Z" fill="#e9e4d8" stroke="#3b3a36" stroke-width="1.6"/>'
    g += ''.join(f'<path d="M0 5 C{d*.4} -16 {d} -12 {d*1.3} 3" fill="none" stroke="#4f86b5" stroke-width="2" stroke-linecap="round"/>' for d in (-8, 8))
    return g + '<path d="M0 5 L0 -13" stroke="#4f86b5" stroke-width="2" stroke-linecap="round"/></g>'


def book_sign(x, y, r=14):
    k = r/14
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M0 -8 C-5 -12 -11 -11 -14 -9 L-14 9 C-10 7 -5 7 0 11 C5 7 10 7 14 9 L14 -9 C11 -11 5 -12 0 -8 Z" '
            f'fill="#fff" stroke="{INK}" stroke-width="1.8"/><path d="M0 -8 L0 11" stroke="{INK}" stroke-width="1.6"/></g>')


SIGN = {'clock': clock_sign, 'fountain': fountain_sign, 'book': book_sign}


def case(x, y, s=1.0):
    """The brown suitcase with brass corners, (x, y) at the middle of its base."""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-10 -38 C-10 -48 10 -48 10 -38" fill="none" stroke="#5e3920" stroke-width="4"/>'
    g += f'<rect x="-32" y="-38" width="64" height="38" rx="5" fill="#7a4a2b" stroke="{INK}" stroke-width="1.5"/>'
    g += ''.join(f'<path d="M{a} {b} h{c} l{-c} {d} Z" fill="#c79a2b"/>' for a, b, c, d in ((-31, -37, 9, 9), (31, -37, -9, 9), (-31, -1, 9, -9), (31, -1, -9, -9)))
    return g + '<rect x="-14" y="-26" width="28" height="13" fill="#fffdf7" stroke="#d8d2c2"/></g>'


def iris(x, y, s=1.0, c='#4b57a8'):
    g = f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="1.3">'
    for a in (-52, 52):
        g += f'<path d="M0 0 C-13 -12 -13 -32 0 -42 C13 -32 13 -12 0 0 Z" transform="rotate({a*.62})" fill="{c}" opacity=".85"/>'
    g += f'<path d="M0 2 C-11 -12 -11 -36 0 -47 C11 -36 11 -12 0 2 Z" fill="{c}"/>'
    for a in (118, 180, 242):
        g += f'<path d="M0 -2 C-13 -10 -15 -30 0 -40 C15 -30 13 -10 0 -2 Z" transform="rotate({a})" fill="{c}"/><path d="M0 -8 L0 -24" transform="rotate({a})" stroke="#e8c44c" stroke-width="4" stroke-linecap="round"/>'
    return g + '</g>'


# ---- 1. the tree on the floor
W, H = 760, 430
b = [f'<rect width="{W}" height="{H}" fill="#d9c19a"/>']
b += [line(0, y, W, y, '#c3a877', 1.5) for y in range(43, H, 43)]
b += [line(x, y, x, y+43, '#c3a877', 1.5) for y, xs in ((0, (210, 560)), (43, (90, 420, 690)), (86, (300, 610)), (129, (150, 480)), (172, (40, 360, 700)), (215, (240, 540)), (258, (120, 430, 650)), (301, (330,)), (344, (200, 580)), (387, (70, 460))) for x in xs]
top, dy = 52, 74
level = [(380, 0)]
CH = '#fffdf7'
for n in range(1, 5):
    gap = 176/2**(n-1); nxt = []
    for x, sq in level:
        for go in (0, 1):
            nx = x+(gap if go else -gap)
            b.append(line(x, top+dy*(n-1)+18, nx, top+dy*n-18, CH, 3)); nxt.append((nx, (sq+go) % 3))
    for x, sq in level:
        b.append(f'<circle cx="{x}" cy="{top+dy*(n-1)}" r="21" fill="{TINT[SQUARES[sq]]}" stroke="{CH}" stroke-width="2.5"/>' + SIGN[SQUARES[sq]](x, top+dy*(n-1), 12))
    level = nxt
for x, sq in level:
    b.append(f'<circle cx="{x}" cy="{top+dy*4}" r="17" fill="{TINT[SQUARES[sq]]}" stroke="{CH}" stroke-width="2"/>' + SIGN[SQUARES[sq]](x, top+dy*4, 10))
    b += [line(x, top+dy*4+18, x+d, top+dy*4+34, CH, 2) for d in (-9, 9)]
    b += [line(x+d, top+dy*4+34, x+d+e, H+4, CH, 1.3) for d in (-9, 9) for e in (-5, 5)]
b += [cat(676, 184, 1.1, '#22211f', -1), paw(598, 196, .9, '#fff'), paw(566, 188, .9, '#fff')]
b += [f'<rect x="62" y="96" width="46" height="13" rx="4" transform="rotate(-18 85 102)" fill="{CH}" stroke="{SOFT}"/>']
save('1-tree.svg', W, H, b, 'A tree of chalk lines on a wooden floor. From one dot at the top each branch splits into two, four times, and then the branches run off the picture. Each dot has the sign of a square: a clock, a fountain or a book. A black cat sits beside the third row')

# ---- 2. Monday at the fountain
W, H = 760, 420
b = [f'<rect width="{W}" height="{H}" fill="#eef4f6"/>']
for x, w, h, c in ((0, 120, 190, '#e7d3b1'), (112, 104, 150, '#dcc3a0'), (560, 100, 160, '#e7d3b1'), (652, 110, 200, '#d9bf9b')):
    b += [f'<rect x="{x}" y="{290-h}" width="{w}" height="{h}" fill="{c}"/>', f'<path d="M{x-6} {290-h} L{x+w/2} {290-h-40} L{x+w+6} {290-h} Z" fill="#b4533a"/>']
    b += [f'<rect x="{x+w*f:.0f}" y="{290-h+24}" width="16" height="24" fill="#8fa9b5" stroke="#fff" stroke-width="2"/>' for f in (.22, .62)]
b += ['<rect x="350" y="64" width="44" height="226" fill="#dccdb2"/>', '<path d="M342 66 L372 14 L402 66 Z" fill="#6f8a96"/>', f'<circle cx="372" cy="100" r="17" fill="#fff" stroke="{INK}" stroke-width="2"/>']
b += [line(372, 100, 374.6, 87, INK, 2), line(372, 100, 363.4, 104.6, INK, 2.8), f'<rect y="290" width="{W}" height="130" fill="#d8cdb8"/>']
b += [f'<path d="M{x} {y} h{w}" stroke="#c5b89f" stroke-width="2"/>' for x, y, w in ((20, 318, 90), (180, 344, 70), (590, 316, 110), (660, 360, 80), (60, 390, 120), (330, 408, 110), (560, 400, 90))]
# the fountain
b += [f'<ellipse cx="372" cy="338" rx="176" ry="30" fill="#f1ece2" stroke="{INK}" stroke-width="1.6"/>', '<ellipse cx="372" cy="332" rx="156" ry="21" fill="#9cc6da"/>']
b += [f'<path d="M360 332 L364 236 L380 236 L384 332 Z" fill="#f1ece2" stroke="{INK}" stroke-width="1.4"/>', f'<path d="M326 226 L418 226 L398 242 L346 242 Z" fill="#f1ece2" stroke="{INK}" stroke-width="1.4"/>']
b += [f'<path d="M372 222 C{372+d*.5} 176 {372+d} 190 {372+d*1.25} 326" fill="none" stroke="#6fa8c7" stroke-width="3" stroke-linecap="round"/>' for d in (-84, -46, 46, 84)]
b += [f'<path d="M196 338 A176 30 0 0 0 548 338 L548 366 A176 30 0 0 1 196 366 Z" fill="#e6dfd1" stroke="{INK}" stroke-width="1.6"/>']
b += [case(300, 408, 1.0), person(ARTHUR, 372, 402, 1.06, -1, 20), person('alice', 232, 404, 1.06, 1, 26), person('oliver', 158, 402, 1.06, 1, -62), person(THOMAS, 610, 404, 1.06, -1, 18)]
b += [f'<circle cx="288" cy="296" r="19" fill="#d9dde0" stroke="{INK}" stroke-width="2"/>', iris(288, 299, .32)]
b += ['<rect x="546" y="298" width="42" height="54" rx="3" fill="#8a3b2e" stroke="#3b3a36" stroke-width="1.6" transform="rotate(-6 567 325)"/>', f'<rect x="541" y="304" width="7" height="46" fill="#f4ead2" stroke="{INK}" transform="rotate(-6 567 325)"/>']
b += [cat(706, 408, .85, '#22211f', -1)]
save('2-fountain.svg', W, H, b, 'A square with a marble fountain and a clock tower behind it. A man in a long grey coat with a hat holds out a silver coin with a flower on it, and a brown suitcase stands beside him. Alice and Oliver look at the coin, and a postman comes with a thick book')

# ---- 3. the shares
W, H = 760, 400
b = []; x0, y0, bw, hh = 88, 330, 40, 280
x = (1.0, 0.0, 0.0)
names = ['X', 'XI', 'XII'] + 'I II III IV V VI VII VIII'.split()
for n, name in enumerate(names):
    y = y0; X = x0+n*54
    for sq, v in zip(SQUARES, x, strict=True):
        y -= v*hh
        b.append(f'<rect x="{X}" y="{y:.1f}" width="{bw}" height="{v*hh:.1f}" fill="{TINT[sq]}" stroke="{PAPER}" stroke-width="2"/>')
    b.append(text(X+bw/2, y0+24, name, 16))
    x = tuple(.5*x[i]+.5*x[i-1] for i in range(3))
for k in (1, 2):
    b.append(line(x0-10, y0-hh*k/3, x0+11*54+4, y0-hh*k/3, INK, 1.5, 'stroke-dasharray="2 6"'))
b += [text(x0-16, y0-hh/3+6, '⅓', 20, INK, 'end'), text(x0-16, y0-hh*2/3+6, '⅔', 20, INK, 'end'), text(x0-16, y0-hh+6, '1', 18, INK, 'end'), line(x0-10, y0, x0+598, y0, INK, 2)]
b += [SIGN[sq](x0+624, y0-hh*(i+.5)/3, 19) for i, sq in enumerate(SQUARES)] + [clock_sign(40, y0+18, 11)]
save('3-shares.svg', W, H, b, 'Eleven bars, one for each stroke of the clock from ten at night to eight in the morning. Each bar is split into three colours for the three squares. The first bar has one colour, and after five or six strokes the three parts are nearly equal')

# ---- 4. the two sides of the coin
W, H = 760, 300
b = [f'<rect width="{W}" height="{H}" fill="#2d3550"/>'] + [f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f2e6b8"/>' for x, y, r in ((40, 40, 2), (120, 90, 1.5), (380, 30, 2), (700, 50, 2), (640, 120, 1.5), (380, 270, 1.5), (60, 230, 1.6), (720, 240, 2))]
for cx in (230, 530):
    b += [f'<circle cx="{cx}" cy="150" r="112" fill="#cdd3d8" stroke="#8e979e" stroke-width="5"/>', f'<circle cx="{cx}" cy="150" r="97" fill="none" stroke="#aab2b8" stroke-width="2"/>']
    b += [f'<circle cx="{cx+103*cos(radians(a)):.1f}" cy="{150+103*sin(radians(a)):.1f}" r="2.4" fill="#aab2b8"/>' for a in range(0, 360, 12) if a not in (24, 36, 200, 212, 224)]
b += [iris(230, 156, 1.62), text(530, 197, '1', 138, '#5b646b')]
b += [f'<path d="M206 {150+134} h48" stroke="#f2e6b8" stroke-width="5" stroke-linecap="round"/>', arrow(504, 284, 560, 284, '#f2e6b8', 5, 18)]
save('4-coin.svg', W, H, b, 'Two sides of a silver coin against a night sky. On one side is an iris with three petals up and three petals down, on the other side is the number one')

# ---- the still of the play
W, H = 640, 330
b = []
for i, (sq, v) in enumerate(zip(SQUARES, (.25, .375, .375), strict=True)):
    X = 60+i*200
    b += [f'<rect x="{X}" y="60" width="120" height="200" rx="8" fill="#fff" stroke="{INK}" stroke-width="2"/>', f'<rect x="{X}" y="{260-200*v}" width="120" height="{200*v}" fill="{TINT[sq]}"/>']
    b += [f'<rect x="{X}" y="60" width="120" height="200" rx="8" fill="none" stroke="{INK}" stroke-width="2"/>', SIGN[sq](X+60, 30, 18), text(X+60, 288, ('¼', '⅜', '⅜')[i], 24)]
    if i < 2: b.append(arrow(X+128, 160, X+192, 160, RED, 4, 15))
b.append(f'<path d="M520 300 C520 326 120 326 120 306" fill="none" stroke="{RED}" stroke-width="4"/>' + arrow(120, 318, 120, 294, RED, 4, 15))
save('play-still.svg', W, H, b, 'Three boxes in a ring, for the square with the clock, the square with the fountain and the square with the books. They are filled to one quarter, three eighths and three eighths')
