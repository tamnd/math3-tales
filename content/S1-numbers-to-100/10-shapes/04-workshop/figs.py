"""The pictures of the workshop of chapter 10: the prints of the play, the shapes and the rules of the doorman, the paper sail, and five puzzles."""
import os
import sys
from math import cos, hypot, pi, sin

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from landing import INK
from loft import (
    BLUE,
    GREEN,
    RED,
    SAIL,
    SHOW,
    WHITE,
    YELLOW,
    ball,
    can,
    cloth,
    cone,
    corner_angles,
    cube,
    dent,
    print_circle,
    print_dot,
    print_square,
    print_stripe,
    sail,
    sand,
    side_lengths,
    turned,
)
from sheet import Sheet, both

# The play: what each of the four things leaves when it stands up, lies down and rolls. The letters are those of the picture.
PRINTS = dict(square='A', dent='B', circle='C', wide='D', line='E', long='F', disc='G', squares='H', stripe='I', groove='J')
CASES = {('crate', 'up'): 'square', ('crate', 'down'): 'square', ('crate', 'roll'): 'squares', ('can', 'up'): 'circle', ('can', 'down'): 'line', ('can', 'roll'): 'stripe',
         ('ball', 'up'): 'dent', ('ball', 'down'): 'dent', ('ball', 'roll'): 'groove', ('cone', 'up'): 'wide', ('cone', 'down'): 'long', ('cone', 'roll'): 'disc'}
assert len(CASES) == 12 and set(CASES.values()) == set(PRINTS)
CRATE, FOOT, LENGTH, CONE = 70, 32, 84, 1.36                                        # as in tale 10.3: the cone stands on a wider circle than the can
RIM, SLANT = 34 * CONE, hypot(34, 92) * CONE                                        # the cone: half the width of its foot, and the way from its point to its edge
assert RIM > FOOT + 10 and SLANT > LENGTH + 10

# The doorman: nine shapes. The two with a round edge have no list of straight sides.
TRIANGLE, THIN = [(-52, 40), (52, 40), (8, -46)], [(-16, -52), (16, -46), (4, 54)]
SQUARE, LONG = [(-36, -36), (36, -36), (36, 36), (-36, 36)], [(-60, -28), (60, -28), (60, 28), (-60, 28)]
LEAN, HOUSE = [(-62, 32), (18, 32), (60, -32), (-20, -32)], [(-40, 46), (-40, -6), (0, -30), (40, -6), (40, 46)]
STRAIGHT = dict(triangle=TRIANGLE, thin=THIN, square=SQUARE, tipped=turned(SQUARE, 45), long=LONG, lean=LEAN, house=HOUSE)
ROUND = ['circle', 'half']
RULES = {
    'three': {n for n, p in STRAIGHT.items() if len(p) == 3},
    'four': {n for n, p in STRAIGHT.items() if len(p) == 4},
    'right': {n for n, p in STRAIGHT.items() if len(p) == 4 and all(abs(a - 90) < .1 for a in corner_angles(p))},
    'round': set(ROUND),
    'straight': set(STRAIGHT),
}
assert {k: len(v) for k, v in RULES.items()} == dict(three=2, four=4, right=3, round=2, straight=7)
assert len({frozenset(v) for v in RULES.values()}) == 5 and len(STRAIGHT) + len(ROUND) == 9           # each rule lets in other shapes, so the answers decide
NUMBERS = dict(triangle=1, circle=2, tipped=3, long=4, thin=5, lean=6, half=7, square=8, house=9)
assert {k: sorted(NUMBERS[n] for n in v) for k, v in RULES.items()} == dict(three=[1, 5], four=[3, 4, 6, 8], right=[3, 4, 8], round=[2, 7], straight=[1, 3, 4, 5, 6, 8, 9])
assert not any(85 < a < 95 for a in corner_angles(HOUSE)[1:4])                      # the corners of the roof are far from square

TEXT = {
    'en': dict(play='A crate, a can, a ball and a paper cone, and under them ten prints in the sand with the letters A to J', shapes='Nine shapes with the numbers 1 to 9: two triangles, a square, a square on its corner, a rectangle, a leaning shape with four sides, a circle, a half circle and a shape with five sides',
               rules='Five cards with the rules of the doorman', three='3 corners', four='4 sides', right='4 square corners', round='a round edge', straight='only straight sides',
               sail='A paper sail with three loops of wool at its corners, and the same sail on a door handle', seam='A sail that is sewn together from a blue and a yellow triangle',
               cut='A striped sail with three corners. A red dotted line runs across below its point', hide='A striped cloth hides a yellow shape. Only one square corner looks out', tracks='A track in the sand, from left to right: a circle, a broad long stripe, and a circle again',
               tower='A crate, a can and a paper cone stand side by side'),
    'vi': dict(play='Cái thùng, cái lon, quả bóng, cái nón giấy, và bên dưới là mười dấu trên cát mang chữ A đến J', shapes='Chín hình đánh số từ 1 đến 9: hai hình tam giác, một hình vuông, một hình vuông đứng trên góc, một hình chữ nhật, một hình bốn cạnh bị nghiêng, một hình tròn, một nửa hình tròn và một hình năm cạnh',
               rules='Năm tấm thẻ ghi luật của người gác cửa', three='3 góc', four='4 cạnh', right='4 góc vuông', round='có cạnh cong', straight='toàn cạnh thẳng',
               sail='Cánh buồm giấy có ba vòng len ở ba góc, và cánh buồm ấy treo trên tay nắm cửa', seam='Một cánh buồm khâu từ một hình tam giác xanh dương và một hình tam giác vàng',
               cut='Một cánh buồm kẻ sọc có ba góc. Một đường đỏ đứt đoạn cắt ngang phía dưới mũi nhọn', hide='Tấm vải kẻ sọc che một hình màu vàng, chỉ thò ra một góc vuông', tracks='Dấu trên cát, từ trái sang phải: một hình tròn, một vệt dài và rộng, rồi lại một hình tròn',
               tower='Cái thùng, cái lon và cái nón giấy đứng cạnh nhau'),
}


def squares(x, y, n, a):
    return ''.join(print_square(x + a / 2 + i * a, y, a) for i in range(n))


def disc(x, y, r):
    """The way of a cone that rolls round its own point: thin line beside thin line, all from one place."""
    spokes = ''.join(f'M{x:.1f} {y:.1f} L{x + (r - 4) * cos(i * pi / 12):.1f} {y + (r - 4) * sin(i * pi / 12):.1f} ' for i in range(24))
    return print_circle(x, y, r) + f'<path d="{spokes}" stroke="#a98a4c" stroke-width="1.3" stroke-opacity=".6" fill="none"/><circle cx="{x}" cy="{y}" r="5" fill="#8a6f3c"/>'


def round_shape(s, name, x, y):
    d = 'M-46 0 A46 46 0 1 0 46 0 A46 46 0 1 0 -46 0 Z' if name == 'circle' else 'M-54 26 A54 54 0 0 1 54 26 Z'
    s.add(f'<path d="{d}" transform="translate({x} {y})" fill="{BLUE if name == "circle" else RED}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>')


HANG = 53.4                                                                         # by so much the sail turns when it hangs at a corner of its short side, with its middle under the knob


def loop(x, y, turn, k=1.0):
    """A loop of wool whose two ends are fixed with tape at (x, y). It sticks out in the direction turn."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})"><path d="M-4 16 C-22 -18 -14 -34 0 -34 C14 -34 22 -18 4 16" fill="none" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>'
            '<rect x="-17" y="4" width="34" height="13" rx="2" fill="#f3e6a8" stroke="#b9a654" stroke-width="1.5"/></g>')


def paper_sail(s, x, y, turn):
    pts = turned(SAIL, turn, x, y, .92)
    sail(s, pts, rings=False)
    for i, (a, b) in enumerate(turned([(-74, -80), (74, -80), (0, 80)], turn, x, y, .92)):
        s.add(loop(a, b, turn + (-HANG, HANG, 180)[i]))


def draw(lang, t, num):
    # 1: the still picture of the play. Things and prints have one scale.
    s = Sheet(700, 560)
    sand(s, 0, lines=False)
    k = .8
    s.add(cube(104, 124, k), can(270, 126, k), ball(424, 122, k), cone(588, 126, CONE * k))
    s.line(20, 150, 680, 150, '#cbb07a', 3, '2 9')

    def thin(x, y, length):
        return dent(f'M{x - length * k / 2:.1f} {y - 5} h{length * k:.1f} v10 h{-length * k:.1f} Z')
    s.add(print_square(64, 206, CRATE * k), print_dot(156, 206, 9), print_circle(246, 206, FOOT * k), print_circle(360, 206, round(RIM * k, 1)), thin(490, 206, LENGTH), thin(620, 206, SLANT))
    s.add(disc(130, 410, round(SLANT * k, 1)), squares(330, 330, 5, CRATE * k), print_stripe(330, 418, 280, LENGTH * k), dent('M337 492 h266 a7 7 0 0 1 0 14 h-266 a7 7 0 0 1 0 -14 Z'))
    for x, y, name in ((64, 276, 'A'), (156, 276, 'B'), (246, 276, 'C'), (360, 276, 'D'), (490, 276, 'E'), (620, 276, 'F'), (130, 544, 'G'), (646, 338, 'H'), (646, 426, 'I'), (646, 507, 'J')):
        s.text(x, y, name, INK, size=24, bold=True)
    s.save('01', lang, t['play'])

    # 2: nine shapes
    s = Sheet(700, 520)
    s.rect(0, 0, 700, 520, '#fbf1dc')
    at = [(x, y) for y in (92, 262, 432) for x in (120, 350, 580)]
    row = [('triangle', YELLOW), ('circle', BLUE), ('tipped', GREEN), ('long', BLUE), ('thin', RED), ('lean', YELLOW), ('half', RED), ('square', GREEN), ('house', BLUE)]
    assert sorted(n for n, _ in row) == sorted([*STRAIGHT, *ROUND])
    assert [NUMBERS[n] for n, _ in row] == list(range(1, 10))
    for (x, y), (name, colour) in zip(at, row, strict=True):
        s.text(x - 88, y - 42, NUMBERS[name], INK, size=22, bold=True)
        if name in STRAIGHT:
            cloth(s, turned(STRAIGHT[name], 0, x, y, 1.2), colour, seam=False)
        else:
            round_shape(s, name, x, y)
    s.save('02', lang, t['shapes'])

    # 3: five rules
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#fbf1dc')
    for i, name in enumerate(RULES):
        x, y = (126, 350, 574, 238, 462)[i], 24 if i < 3 else 176
        s.rect(x - 100, y, 200, 132, '#fffdf7', INK, 2, 10)
        m = y + 50
        if name == 'three':
            for a in (-44, 0, 44):
                s.poly([(x + a - 13, m + 15), (x + a, m - 15), (x + a + 13, m + 15)], stroke=SHOW, width=4, closed=False)
        elif name == 'four':
            for a in (-48, -16, 16, 48):
                s.line(x + a, m - 22, x + a, m + 22, SHOW, 4)
        elif name == 'right':
            for a in (-60, -22, 16, 54):
                s.poly([(x + a - 9, m - 14), (x + a - 9, m + 14), (x + a + 19, m + 14)], stroke=SHOW, width=4, closed=False)
        elif name == 'round':
            s.path(f'M{x - 46} {m + 18} Q{x} {m - 52} {x + 46} {m + 18}', stroke=SHOW, width=4)
        else:
            s.line(x - 56, m + 14, x + 56, m - 14, SHOW, 4)
        s.text(x, y + 112, t[name], INK, size=20, bold=True)
    s.save('03', lang, t['rules'])

    # 4: the paper sail
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#fbf3e2')
    s.rect(28, 40, 320, 320, '#c9a574', INK, 2.2, 8)
    paper_sail(s, 188, 196, 0)
    s.rect(420, 0, 240, 400, '#dfe9e6', '#8fa39d', 3)
    s.rect(448, 250, 184, 150, 'none', '#b3c4bf', 3, 4)
    s.add('<circle cx="550" cy="66" r="24" fill="#b7c9c3"/>')
    (a, b), = turned([(-74, -80)], HANG, 0, 0, .92)
    paper_sail(s, 550 - a, 66 - b + 32, HANG)
    s.add(f'<circle cx="550" cy="66" r="12" fill="#efc64f" stroke="{INK}" stroke-width="2.4"/>')
    s.save('04', lang, t['sail'])

    # 5: a sail of two pieces
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#e9dcc0')
    left, foot, right, top = (170, 262), (330, 262), (550, 262), (290, 34)
    s.poly([left, foot, top], '#8fb9dc')
    s.poly([foot, right, top], '#f4d67a')
    s.line(*foot, *top, INK, 2.5)
    L = hypot(top[0] - foot[0], top[1] - foot[1])
    u, v = (top[0] - foot[0]) / L, (top[1] - foot[1]) / L
    for i in range(1, 12):                                                          # stitches across the seam, so that no thin strip appears beside it
        x, y = foot[0] + i * L / 12 * u, foot[1] + i * L / 12 * v
        s.line(x - 6 * v, y + 6 * u, x + 6 * v, y - 6 * u, INK, 2)
    s.poly([left, right, top], 'none', INK, 3)
    s.save('05', lang, t['seam'])

    # 6: one corner is cut off
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#e9dcc0')
    pts = turned(SAIL, 180, 350, 176, 1.35)
    sail(s, pts, rings=False)
    (a, b), (c, d), (e, g) = pts                                                     # the two corners below and the point at the top
    cut = [(e + .36 * (a - e), g + .36 * (b - g)), (e + .36 * (c - e), g + .36 * (d - g))]
    rest = [pts[0], pts[1], cut[1], cut[0]]
    assert len(pts) == 3 and len(corner_angles(rest)) == 4 and all(a < 179 for a in corner_angles(rest))
    (x1, y1), (x2, y2) = sorted(cut)
    s.line(x1 - 34, y1, x2 + 34, y2, SHOW, 4, '9 8')
    s.save('06', lang, t['cut'])

    # 7: what hides there?
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#e9dcc0')
    s.poly([(430, 56), (560, 56), (560, 190), (430, 190)], YELLOW, INK, 2.5)
    wavy = 'M90 40 Q200 24 330 36 T452 34 L606 222 Q592 240 596 262 Q440 250 300 262 T84 256 Q100 150 90 40 Z'
    s.add(f'<clipPath id="wavy"><path d="{wavy}"/></clipPath>')
    s.path(wavy, fill='#fffdf6')
    s.add(''.join(f'<rect x="70" y="{y}" width="540" height="24" fill="#7fb0cc" clip-path="url(#wavy)"/>' for y in (70, 130, 190)))
    s.path(wavy, stroke=INK, width=2.5)
    s.save('07', lang, t['hide'])

    # 8: a track that one reads from left to right
    s = Sheet(700, 210)
    sand(s, 0, lines=False)
    s.add(print_circle(78, 105, 36), print_stripe(152, 105, 396, 94), print_circle(622, 105, 36))
    s.save('08', lang, t['tracks'])

    # 9: three things for one tower
    s = Sheet(700, 230)
    s.rect(0, 0, 700, 230, '#fbf1dc')
    sand(s, 126, lines=False)
    s.add(cone(140, 184, CONE * 1.1), cube(350, 182, 1.1), can(560, 184, 1.1))
    s.save('09', lang, t['tower'])


assert side_lengths(SQUARE) == [72] * 4 and WHITE
both(draw, TEXT)
