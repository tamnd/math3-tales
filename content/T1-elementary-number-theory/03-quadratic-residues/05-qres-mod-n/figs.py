"""The pictures of T1 3.5: the white goat, the seam, the table and the four goats."""
from math import cos, pi, radians, sin

from kit import GOLD, INK, PAPER, SKIN, WOOD, cat, person, save, text

HILL, HILL2, ROCK, ROCK2, DARK, FLOOR = '#7f9a76', '#8fa888', '#9a9084', '#857b70', '#3a3532', '#b8ac98'


def gunn(x, y, s=1.0, look=1, arm=-50, sit=False):
    """Gunnakarr: long and thin, a brown smock, and a scarf of goat wool that goes around his neck many times."""
    a = radians(arm)
    ax, ay = 5+44*cos(a), -112-44*sin(a)
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})">'
    if sit:
        g += f'<path d="M-16 -34 H20 M-10 -34 L-15 0 M14 -34 L19 0" stroke="{WOOD}" stroke-width="5" stroke-linecap="round"/><g transform="translate(0 22)"><path d="M-2 -62 L28 -60 L30 -26 L38 -24" fill="none" stroke="#4f5a44" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    else:
        g += '<g><path d="M-5 -62 L-5 -3 L2 -3 M6 -62 L7 -3 L14 -3" fill="none" stroke="#4f5a44" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M-9 -122 L9 -122 L12 -56 L-12 -56 Z" fill="#8a6b45" stroke="#8a6b45" stroke-width="5" stroke-linejoin="round"/><path d="M-13 -78 H13" stroke="{INK}" stroke-width="3"/>'
    g += f'<line x1="5" y1="-112" x2="{ax:.1f}" y2="{ay:.1f}" stroke="{PAPER}" stroke-width="10" stroke-linecap="round"/><line x1="5" y1="-112" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#8a6b45" stroke-width="7.5" stroke-linecap="round"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="4.4" fill="{SKIN}"/>'
    g += f'<ellipse cx="1" cy="-154" rx="12" ry="15" fill="{SKIN}"/><path d="M-12 -152 C-17 -176 12 -180 14 -160 C6 -163 -4 -163 -12 -152 Z" fill="#b5722e"/><path d="M-6 -170 l-3 -9 l8 6 l2 -9 l5 8" fill="#b5722e"/>'
    g += ''.join(f'<rect x="{-17-i*1.4:.1f}" y="{-144+i*7}" width="{34+i*2.8:.1f}" height="8" rx="4" fill="{["#f1ead9", "#e2d6bd"][i % 2]}" stroke="#a89a7c" stroke-width="1"/>' for i in range(5))
    g += '<path d="M-15 -112 L-20 -80 L-10 -79 L-7 -110 Z" fill="#e2d6bd" stroke="#a89a7c" stroke-width="1"/>'
    return g+f'<circle cx="5" cy="-156" r="1.6" fill="{INK}"/><circle cx="11" cy="-156" r="1.6" fill="{INK}"/><path d="M5 -148 q3 -2 5 0" fill="none" stroke="{INK}" stroke-width="1.4"/></g></g>'


def goat(x, y, s=1.0, look=1, c='#f4efe3', old=False):
    """A goat from the side, looking to the right; (x, y) is between its hooves."""
    g = f'<g transform="translate({x} {y}) scale({s*look} {s})"><path d="M-20 -22 V0 M-13 -22 V0 M12 -22 V0 M19 -22 V0" stroke="{INK}" stroke-width="5.4"/><path d="M-20 -22 V-3 M-13 -22 V-3 M12 -22 V-3 M19 -22 V-3" stroke="{c}" stroke-width="3.4"/>'
    g += f'<path d="M-24 -40 C-14 -46 8 -45 18 -42 L25 -58 L38 -52 L41 -46 L32 -43 C28 -32 26 -22 20 -19 C4 -15 -12 -16 -23 -20 C-29 -26 -28 -36 -24 -40 Z" fill="{c}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>'
    g += f'<path d="M26 -57 C24 -68 18 -72 12 -72 M30 -56 C29 -67 24 -74 19 -77" fill="none" stroke="#8c7a5c" stroke-width="3.4" stroke-linecap="round"/><path d="M24 -54 l-9 3 l7 4 Z" fill="{c}" stroke="{INK}" stroke-width="1.2"/><path d="M-26 -38 l-7 -7 l8 2 Z" fill="{c}" stroke="{INK}" stroke-width="1.2"/><circle cx="32" cy="-51" r="1.7" fill="{INK}"/>'
    return g+(f'<path d="M35 -45 L36 {-26 if old else -35} L31 -43 Z" fill="{"#d8d2c2" if old else c}" stroke="{INK}" stroke-width="1"/></g>')


def spot(cx, cy, r, i, n=12):
    a = 2*pi*i/n
    return cx+r*sin(a), cy-r*cos(a)


def stone_gate(x, y, k, is_open=False, s=1.0, size=30):
    """A gate of grey stone with its number; (x, y) is the middle of its sill."""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 V-62 C-30 -96 30 -96 30 -62 V0 Z" fill="{DARK if is_open else "#c9c2b4"}" stroke="{INK}" stroke-width="2"/>'
    if is_open: g += f'<path d="M-30 0 V-62 C-30 -80 -22 -87 -13 -87 L-17 5 Z" fill="#c9c2b4" stroke="{INK}" stroke-width="1.6"/><path d="M-18 6 l13 0 l-13 -8 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1"/>'
    g += f'<circle cx="0" cy="-104" r="17" fill="{GOLD if is_open else PAPER}" stroke="{INK}" stroke-width="1.8"/></g>'
    return g+text(x, y-104*s+size*.34*s, k, size*.8*s, INK, 'middle', 'font-weight="700"')


def label(x, y, s, size=20, c=INK):
    return text(x, y, s, size, c, 'middle', 'font-weight="700"')


if __name__ == '__main__':
    REDS, BLUES = '#c2410c', '#1d4ed8'

    def sill(x, y, s, c): return f'<rect x="{x-38*s}" y="{y-3}" width="{76*s}" height="{11*s}" rx="2" fill="{c}" stroke="{INK}" stroke-width="1.6"/>'

    def note(x, y, *rows):
        g = f'<g transform="translate({x} {y})"><rect x="0" y="0" width="112" height="{22+34*len(rows)}" fill="{PAPER}" stroke="{INK}" stroke-width="2"/></g>'
        return g+''.join(label(x+56, y+36+34*i, r, 27) for i, r in enumerate(rows))

    wall = [f'<rect width="760" height="400" fill="{ROCK2}"/><path d="M0 0 H760 V40 C600 72 500 30 360 50 S120 30 0 56 Z" fill="{DARK}"/><path d="M0 318 H760 V400 H0 Z" fill="#9c9084"/>', '<path d="M0 66 C200 78 420 58 760 72" fill="none" stroke="#d9c08a" stroke-width="7"/>']
    # ---- 1: the white goat
    b = [*wall]
    b += [stone_gate(x, 320, k, k == 15, 1.75) for x, k in ((110, 14), (380, 15), (650, 16))]+[sill(110, 320, 1.75, REDS), sill(380, 320, 1.75, '#a8a294'), sill(650, 320, 1.75, '#a8a294')]
    b += [goat(400, 340, 1.5, 1, '#ffffff')]
    b += [person('oliver', 516, 390, 1.15, -1, 30), f'<path d="M438 326 h34 l-34 -15 Z" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>', person('alice', 232, 392, 1.12, 1, 30), note(172, 96, '13 , 64'), gunn(646, 392, 1.06, -1, 20), person('abel', 58, 392, 1.06, 1, -20), cat(712, 392, .8, '#1f1c1a', -1)]
    save('1-white-goat.svg', 760, 400, b, 'Gate 15 stands open between gates 14 and 16, and a white goat looks out of it; Oliver holds the wedge, and Alice has a paper on which stand only 13 and 64; gate 14 has a red sill')

    # ---- 2: the seam
    b = []
    for k in range(77):
        x, y = spot(380, 212, 172, k, 77)
        c = GOLD if k == 0 else REDS if k % 7 == 0 else BLUES if k % 11 == 0 else '#d9d3c5'
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{9 if k and c != "#d9d3c5" else 6}" fill="{c}" stroke="{INK}" stroke-width="1"/>')
        if k and (k % 7 == 0 or k % 11 == 0):
            u, v = spot(380, 212, 196, k, 77)
            b.append(label(round(u, 1), round(v+6, 1), k, 17, REDS if k % 7 == 0 else BLUES))
    b += [f'<path d="M354 52 V26 C354 2 406 2 406 26 V52 Z" fill="{GOLD}" stroke="{INK}" stroke-width="2.4"/>', label(380, 42, 77, 27)]
    for cx, n, c in ((312, 7, REDS), (450, 11, BLUES)):
        b.append(f'<circle cx="{cx}" cy="216" r="50" fill="none" stroke="{c}" stroke-width="2.4"/>')
        for i in range(n):
            x, y = spot(cx, 216, 50, i, n)
            b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{c if i == 0 else "#fff"}" stroke="{c}" stroke-width="2"/>')
        b.append(label(cx, 228, n, 34, c))
    save('2-seam.svg', 760, 426, b, 'A ring of 76 gates with the arch 77 at the top; each seventh gate is red and each eleventh is blue; inside are a small red ring of 7 and a small blue ring of 11')

    # ---- 3: the table for gate 15
    b = [label(98, 196, 7, 46, REDS), label(98, 226, '15 = 1', 21), label(416, 40, 11, 46, BLUES), label(500, 38, '15 = 4', 21)]
    for j, c in enumerate((2, 9)):
        b.append(f'<circle cx="{326+j*180}" cy="88" r="27" fill="#fff" stroke="{BLUES}" stroke-width="3"/>'+label(326+j*180, 98, c, 30, BLUES))
    for i, r in enumerate((1, 6)):
        y = 172+i*104
        b.append(f'<circle cx="190" cy="{y}" r="27" fill="#fff" stroke="{REDS}" stroke-width="3"/>'+label(190, y+10, r, 30, REDS))
        for j, c in enumerate((2, 9)):
            x = next(n for n in range(77) if n % 7 == r and n % 11 == c)
            new = x in (20, 57)
            b.append(f'<rect x="{240+j*180}" y="{y-46}" width="172" height="96" fill="{"#f6e3a8" if new else "#fffdf6"}" stroke="{INK}" stroke-width="2"/>'+label(326+j*180, y+18, x, 48))
    b += [goat(676, 312, 1.3, -1, '#ffffff'), label(700, 236, 20, 34, '#8a6a10')]
    save('3-table.svg', 760, 344, b, 'A table with the rows 1 and 6 for the hall of 7 and the columns 2 and 9 for the hall of 11; in the cells are 57, 64, 13 and 20; the 20 belongs to the white goat')

    # ---- 4: four goats
    b = [*wall]
    b += [stone_gate(x, 320, k, k == 37, 1.75) for x, k in ((60, 35), (230, 36), (420, 37), (640, 38))]+[sill(60, 320, 1.75, REDS), sill(230, 320, 1.75, '#a8a294'), sill(420, 320, 1.75, '#a8a294'), sill(640, 320, 1.75, '#a8a294')]
    b += [goat(434, 334, 1.15, 1, '#b8a98c'), goat(500, 352, 1.25, 1, '#a9a49a'), goat(590, 372, 1.35, 1, '#8d6f4c'), goat(690, 392, 1.4, 1, '#b7b1a6')]
    b += [f'<circle cx="{434+dx}" cy="{306+dy}" r="{r}" fill="#6d5a3c"/>' for dx, dy, r in ((-10, -2, 4), (2, 4, 3.4), (-18, 4, 3), (10, -4, 3))]
    b += [label(486+i*31, 160, 6, 32, '#ffe9a8') for i in range(4)]
    b += [person('oliver', 300, 392, 1.15, 1, 40), label(330, 128, 24, 60, '#ffe9a8'), person('alice', 214, 392, 1.1, 1, 10), person('abel', 126, 392, 1.06, 1, -20), gunn(46, 392, 1.04, 1, -24)]
    save('4-four-goats.svg', 760, 400, b, 'Oliver calls 24; gate 37 is open and four goats come out one behind the other, spotted, grey, brown and grey; above them stands a 6 four times')

    # ---- the still picture of the play
    b = []
    for r in range(7):
        for c in range(11):
            x = next(n for n in range(77) if n % 7 == r and n % 11 == c)
            hit = x in (13, 20, 57, 64)
            b += [f'<rect x="{26+c*30}" y="{26+r*27}" width="30" height="27" fill="{GOLD if hit else "#f7dccd" if r in (1, 6) else "#dde6fb" if c in (2, 9) else "#fffdf6"}" stroke="{INK}" stroke-width="{2 if hit else .8}"/>', label(41+c*30, 46+r*27, x, 16)]
    b += [label(13, 46+r*27, r, 16, REDS) for r in range(7)]+[label(41+c*30, 19, c, 16, BLUES) for c in range(11)]
    save('play-still.svg', 360, 222, b, 'All the numbers from 0 to 76 in a table with 7 rows and 11 columns; 13, 20, 57 and 64 are the corners of a rectangle')
