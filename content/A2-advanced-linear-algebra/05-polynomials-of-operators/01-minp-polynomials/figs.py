"""The pictures of tale 5.1: the cake and the sheet, the division as a pile of sheets, and the table under the calendar."""
from math import cos, radians, sin

from kit import BLUE, GOLD, INK, PAPER, RED, WOOD, cat, line, person, save, text

DARK, FLOOR, IRON, BRICK, TIN = '#3f454d', '#2f343b', '#6d7680', '#5b463e', '#c9ced3'
DUNMIRRA = ('clara', dict(h=158, coat='#4b5a52', hair='#3b3a36'))
CAKE = ('#e9c07a', '#d6a557', '#bf8c42')
SHEET = ('#f7e7c6', '#ead3a4', '#d8bd87')
FINGER = ('#f0a48c', '#dd8469', '#c76a50')


def rect(x, y, w, h, c, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}" {extra}/>'


def poly(pts, c, extra=''):
    return '<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)+f' Z" fill="{c}" {extra}/>'


def cubes(x0, y0, u, parts):
    """Little cubes, seen from the front and from above. parts: a dict from (i, j, k) to three colours. i goes right, j goes left, k goes up."""
    c, s = u*cos(radians(30)), u*sin(radians(30))
    at = lambda i, j, k: (x0+(i-j)*c, y0+(i+j)*s-k*u)
    b = []
    for (i, j, k), (top, left, right) in sorted(parts.items(), key=lambda p: sum(p[0])):
        e = f'stroke="{INK}" stroke-width=".9" stroke-linejoin="round"'
        if (i, j, k+1) not in parts:
            b.append(poly([at(i, j, k+1), at(i+1, j, k+1), at(i+1, j+1, k+1), at(i, j+1, k+1)], top, e))
        if (i, j+1, k) not in parts:
            b.append(poly([at(i, j+1, k), at(i+1, j+1, k), at(i+1, j+1, k+1), at(i, j+1, k+1)], left, e))
        if (i+1, j, k) not in parts:
            b.append(poly([at(i+1, j, k), at(i+1, j+1, k), at(i+1, j+1, k+1), at(i+1, j, k+1)], right, e))
    return b


def block(a, b, c, col, gone=()):
    return {(i, j, k): col for i in range(a) for j in range(b) for k in range(c) if (i, j, k) not in gone}


if __name__ == '__main__':
    N = 4; CORNER = (N-1, N-1, N-1)
    # ---- 1: the cake and the sheet
    W, H = 720, 330
    b = cubes(200, 150, 34, block(N, N, N, CAKE, [CORNER]))
    b += cubes(530, 176, 34, block(N, N, 1, SHEET, [(N-1, N-1, 0)]))
    b += [text(200, 318, 'x³ − 1', 27, INK, 'middle', 'font-weight="700"'), text(530, 318, 'x² − 1', 27, INK, 'middle', 'font-weight="700"')]
    b += [line(330, 220, 330, 84, INK, 2), line(323, 220, 337, 220, INK, 2), line(323, 84, 337, 84, INK, 2), text(343, 160, 'x', 25, INK)]
    save('1-cake.svg', W, H, b, 'On the left a cube of cake made of little cubes, four in each direction, and the little cube at the front corner is missing. Under it stands x³ − 1. On the right a flat sheet of marzipan of the same width, one little cube high, and its front corner is missing too. Under it stands x² − 1')

    # ---- 2: the cake as a pile of sheets and one finger
    W, H = 760, 360
    b = cubes(140, 168, 28, block(N, N, N, CAKE, [CORNER]))
    b += [text(268, 200, '=', 34, INK, 'middle', 'font-weight="700"')]
    u = 28; gap = 13
    for k in range(N):
        b += cubes(400, 168-k*(u+gap)+54, u, block(N, N, 1, SHEET, [(N-1, N-1, 0)]))
    b += [text(536, 200, '+', 34, INK, 'middle', 'font-weight="700"')]
    b += cubes(620, 172, u, block(1, 1, N-1, FINGER))
    b += [text(140, 344, 'x³ − 1', 24, INK, 'middle', 'font-weight="700"'), text(400, 344, 'x · (x² − 1)', 24, INK, 'middle', 'font-weight="700"'), text(620, 344, 'x − 1', 24, RED, 'middle', 'font-weight="700"')]
    save('2-divide.svg', W, H, b, 'The cake is equal to four sheets of marzipan shape, one above the other, plus one finger of three little cubes. Under them stands x³ − 1 equals x times x² − 1, plus x − 1')

    # ---- 3: the table
    W, H = 760, 430
    b = [rect(0, 0, W, H, BRICK), rect(0, 386, W, 44, FLOOR), f'<circle cx="380" cy="60" r="250" fill="{GOLD}" opacity=".13"/>']
    b += [line(380, 0, 380, 36, INK, 3), poly([(352, 58), (408, 58), (394, 34), (366, 34)], IRON, f'stroke="{INK}" stroke-width="2"'), f'<circle cx="380" cy="62" r="11" fill="{GOLD}"/>']
    b += [rect(500, 56, 116, 104, PAPER, f'stroke="{INK}" stroke-width="2.4"'), rect(500, 56, 116, 26, RED, f'stroke="{INK}" stroke-width="2.4"'), text(558, 126, '11', 40, INK, 'middle', 'font-weight="700"'), line(616, 146, 760, 146, INK, 1.4)]
    b += [person(DUNMIRRA, 62, 392, 1.1, 1, 0), person('abel', 156, 392, 1.06, 1, 20), person('alice', 632, 392, 1.06, -1, 30), person('oliver', 712, 392, 1.06, -1, 40)]
    b += [rect(206, 300, 376, 14, WOOD, f'stroke="{INK}" stroke-width="2.4"'), rect(226, 314, 14, 76, WOOD, f'stroke="{INK}" stroke-width="2"'), rect(548, 314, 14, 76, WOOD, f'stroke="{INK}" stroke-width="2"')]
    u, lots = 8.6, [(272, block(6, 6, 5, CAKE)), (372, block(1, 6, 5, CAKE)), (418, block(1, 1, 5, CAKE)), (468, block(6, 1, 5, SHEET)), (548, block(1, 1, 5, SHEET))]
    for x0, p in lots:
        d = max(i+j for i, j, _ in p)+2
        b += cubes(x0, 299-d*u/2, u, p)
    b += [cat(416, 392, .85)]
    save('3-table.svg', W, H, b, 'A table in a brick hall under a lamp. On it stand fingers of cake in three lots, six by six, a row of six and a single one, and beside them a row of six fingers of marzipan and a single one. Dunmirra, the professor, Alice and Oliver stand around it, and the cat sits under it. On the wall hangs a calendar with the number 11, and a wire runs from it')

    # ---- the play
    W, H = 460, 240
    b = [rect(0, 0, W, H, '#f6f1e3')]
    X = lambda k: 400-k*86
    for k, s in enumerate(('1', 'x', 'x²', 'x³')):
        b += [text(X(k), 34, s, 20, IRON, 'middle', 'font-weight="700"')]
    for y, row, c in ((84, (-1, 0, 0, 1), INK), (138, (0, -1, 0, 1), BLUE), (208, (-1, 1, 0, 0), RED)):
        for k, v in enumerate(row):
            b += [rect(X(k)-32, y-25, 64, 38, PAPER, f'rx="5" stroke="{c}" stroke-width="{2.4 if v else 1}"'), text(X(k), y+2, str(v).replace('-', '−'), 21, c if v else '#a8a293', 'middle', 'font-weight="700"')]
    b += [text(60, 140, '−', 28, BLUE, 'middle', 'font-weight="700"'), line(80, 166, 440, 166, INK, 2.4)]
    save('play-still.svg', W, H, b, 'A division written in columns, one column for each jar x³, x², x and 1. Under the cake 1, 0, 0, −1 stands the piece 1, 0, −1, 0 that is taken away, and under the line the rest 0, 0, 1, −1')
