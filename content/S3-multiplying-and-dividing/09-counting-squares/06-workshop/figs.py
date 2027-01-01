"""The pictures of the workshop of S3 chapter 9. Each shape is a set of squares (row, column); asserts count it and push it together."""
import kit
from market import DARK, FELT, GOLD, INK, cloth, label
from sheet import Sheet, both

EDGE, LIGHT_FELT = '#3f6b43', '#cfdf9a'


def block(rows, columns):
    return {(r, c) for r in rows for c in columns}


def moved(cells, down, right):
    return {(r + down, c + right) for r, c in cells}


# the four forms of the play, each as pieces with their way: (cells, rows down, squares to the right)
FORMS = dict(
    slipped=[(block([1], range(3, 8)), 0, -2), (block([2], range(2, 7)), 0, -1), (block([3], range(1, 6)), 0, 0)],
    ell=[(block([1, 2], range(1, 7)), 0, 0), (block([3, 4], range(1, 4)), -2, 6)],
    stairs=[({(r, c) for c in (3, 4, 5) for r in range(6 - c, 6)}, 0, 0), ({(4, 2), (5, 2)}, -3, 1), ({(5, 1)}, -4, 3)],
    castle=[(block(range(2, 6), range(1, 7)) - {(5, 3), (5, 4)}, 0, 0), ({(1, 3), (1, 4)}, 4, 0)])
ENDS = dict(slipped=(3, 5), ell=(2, 9), stairs=(5, 3), castle=(4, 6))
WHOLE = {name: set().union(*(cells for cells, _, _ in pieces)) for name, pieces in FORMS.items()}
for name, pieces in FORMS.items():
    after = [moved(*piece) for piece in pieces]
    rows, columns = ENDS[name]
    assert sum(map(len, after)) == len(set().union(*after)) == len(WHOLE[name]) == rows * columns
    r0, c0 = (min(p[i] for p in set().union(*after)) for i in (0, 1))
    assert set().union(*after) == block(range(r0, r0 + rows), range(c0, c0 + columns))
assert {name: len(cells) for name, cells in WHOLE.items()} == dict(slipped=15, ell=18, stairs=15, castle=24)

# the game: three rectangles lie on the sheet, and the dice show 3 and 6
LAID = [(block(range(1, 5), range(1, 7)), 24), (block(range(5, 11), range(1, 6)), 30), (block((1, 2), range(8, 11)), 6)]
USED = set().union(*(cells for cells, _ in LAID))
assert sum(n for _, n in LAID) == len(USED) == 60 and all(len(cells) == n for cells, n in LAID)
fits = lambda rows, columns: [(r, c) for r in range(1, 12 - rows) for c in range(1, 12 - columns) if not USED & block(range(r, r + rows), range(c, c + columns))]
assert not fits(3, 6) and fits(6, 3)

PLUS = block((1, 2), (3, 4)) | block((3, 4), range(1, 7)) | block((5, 6), (3, 4))
WINDOW = block(range(1, 6), range(1, 8)) - block((2, 3, 4), (3, 4, 5))
assert len(PLUS) == 20 and len(WINDOW) == 35 - 9 == 26
LEFT = block((1, 2), range(1, 7)) | block((3, 4), range(1, 4))          # puzzle 8: 4 rows of 9 become 6 rows of 6
RIGHT = block(range(1, 5), range(1, 10)) - LEFT
assert LEFT | moved(RIGHT, 2, -3) == block(range(1, 7), range(1, 7)) and len(LEFT) == len(RIGHT) == 18

TEXT = {
    'en': dict(a='A wooden box, and above it four crooked pieces of felt with the letters A, B, C and D', b='Three rows of five squares. Each row lies one square further to the right than the row below it',
               c='A sheet of 10 rows of 10 squares with three rectangles in it, and two dice that show three and six', d='A square metre of newspaper from above, taped to the floor, with pairs of feet in socks on it',
               e='Three rectangles of felt squares, A, B and C', f='Squares of felt, and a toolbox lies on the middle of them', g='A stamp, a door and a plate, and three labels: 300 square centimetres, 2 square metres, 6 square centimetres',
               h='A cross of green squares', i='A rectangle of green squares with a hole in the middle', j='Loose squares of felt, all over the table', k='Four rows of nine squares with a thick line like a stair across them'),
    'vi': dict(a='Một cái hộp gỗ, phía trên có bốn miếng nỉ méo mó ghi chữ A, B, C và D', b='Ba hàng, mỗi hàng năm ô. Hàng trên lệch sang phải một ô so với hàng dưới',
               c='Một tờ giấy có 10 hàng, mỗi hàng 10 ô, trên đó có ba hình chữ nhật, và hai con xúc xắc ra ba và sáu', d='Một mét vuông giấy báo dán xuống sàn, nhìn từ trên xuống, trên đó có những đôi chân đi tất',
               e='Ba hình chữ nhật ghép bằng ô nỉ, A, B và C', f='Những ô nỉ, chính giữa có một hộp đồ nghề đè lên', g='Con tem, cánh cửa, cái đĩa và ba tấm nhãn: 300 xăng-ti-mét vuông, 2 mét vuông, 6 xăng-ti-mét vuông',
               h='Một hình chữ thập ghép bằng ô xanh lá', i='Một hình chữ nhật ghép bằng ô xanh lá, ở giữa có lỗ', j='Những ô nỉ rời nằm rải rác trên bàn', k='Bốn hàng, mỗi hàng chín ô, có một đường đậm gấp khúc cắt qua'),
}
SOCKS = [('#2f6f8f', '#dbe8f3'), ('#b8483a', '#f6d9a8'), ('#5b7b3d', '#dbe8b0'), ('#3b3a36', '#c9c5bc'),
         ('#e0a92e', '#fff3cf'), ('#7b4f96', '#e5d3ef'), ('#e58fa6', '#fff'), ('#f4f2ec', '#8fb6d6')]
PIPS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, 1), (-1, 1), (1, -1)],
        5: [(-1, -1), (1, 1), (-1, 1), (1, -1), (0, 0)], 6: [(-1, -1), (-1, 0), (-1, 1), (1, -1), (1, 0), (1, 1)]}


def shape(s, x, y, cells, size, colour=FELT, line=EDGE):
    """Squares; (x, y) is the corner at the top, on the left, of row 1, column 1."""
    for r, c in sorted(cells):
        s.rect(round(x + (c - 1) * size, 1), round(y + (r - 1) * size, 1), size, size, colour, line, 2)


def die(s, x, y, n, size=76):
    s.rect(x - size / 2, y - size / 2, size, size, '#fff', INK, 3, r=12)
    for a, b in PIPS[n]:
        s.dot(x + a * size * .27, y + b * size * .27, INK, 7.5)


def draw(lang, t, num):
    s = Sheet(700, 420)
    cloth(s, '#ead9bd')
    for letter, name, x, y in (('A', 'slipped', 70, 50), ('B', 'ell', 420, 46), ('C', 'stairs', 70, 200), ('D', 'castle', 420, 200)):
        shape(s, x, y, WHOLE[name], 30)
        s.text(x - 24, y + 24, letter, size=26, bold=True)
    s.path('M270 262 L376 262 L366 330 H280 Z', fill='#b98f63', stroke=DARK, width=3)          # the box of the crooked pieces
    s.path('M276 284 H371 M279 306 H368', stroke=DARK, width=1.8)
    s.save('01', lang, t['a'])

    s = Sheet(700, 230)
    cloth(s, '#ead9bd')
    shape(s, 175, 40, WHOLE['slipped'], 50)
    s.save('02', lang, t['b'])

    s = Sheet(700, 400)
    cloth(s)
    c, x0, y0 = 34, 60, 30
    s.rect(x0, y0, 10 * c, 10 * c, '#fffdf6', INK, 3)
    for k in range(1, 10):
        s.line(x0 + k * c, y0, x0 + k * c, y0 + 10 * c, '#b9cfdc', 1.6)
        s.line(x0, y0 + k * c, x0 + 10 * c, y0 + k * c, '#b9cfdc', 1.6)
    for (cells, n), colour in zip(LAID, ('#a9cfa4', '#f6d9a8', '#dbe8f3'), strict=True):
        rows, columns = [r for r, _ in cells], [k for _, k in cells]
        a, b, w, h = x0 + (min(columns) - 1) * c, y0 + (min(rows) - 1) * c, (max(columns) - min(columns) + 1) * c, (max(rows) - min(rows) + 1) * c
        shape(s, x0, y0, cells, c, colour, '#8aa2ae')
        s.rect(a, b, w, h, 'none', INK, 3)
        s.add(f'<circle cx="{a + w / 2:.0f}" cy="{b + h / 2:.0f}" r="21" fill="#fff"/>')
        s.text(a + w / 2, b + h / 2 + 9, str(n), size=26, bold=True)
    die(s, 490, 190, 3)
    die(s, 595, 190, 6)
    s.save('03', lang, t['c'])

    # 1 m is 360 wide, so a foot of 24 cm is 86 long
    s = Sheet(700, 420)
    s.rect(0, 0, 700, 420, '#d9c7a8')
    s.rect(170, 30, 360, 360, '#f4f2ec', INK, 3)
    for k in range(3):
        for j in range(2):
            a, b = 170 + k * 120, 30 + j * 180
            s.rect(a, b, 120, 180, 'none', '#c4c0b6', 1.6)
            s.rect(a + 12, b + 12, 96, 12, '#cfccc3')
            for i in range(11):
                s.line(a + 12, b + 38 + i * 12, a + (108 if i % 4 else 84), b + 38 + i * 12, '#d5d2ca', 3)
    for a, b, w, h in ((162, 30, 18, 360), (520, 30, 18, 360), (170, 22, 360, 18), (170, 380, 360, 18)):      # the sticky tape
        s.rect(a, b, w, h, '#e9cf7a', '#b99b45', 1.4)
    for i, (x, y) in enumerate((x, y) for y in (125, 300) for x in (222, 306, 392, 478)):
        colour, toe = SOCKS[i]
        for d in (-17, 17):
            s.path(f'M{x + d - 11} {y + 24} C{x + d - 17} {y - 20} {x + d - 15} {y - 44} {x + d} {y - 44} C{x + d + 15} {y - 44} {x + d + 17} {y - 20} {x + d + 11} {y + 24} C{x + d + 10} {y + 46} {x + d - 10} {y + 46} {x + d - 11} {y + 24} Z', fill=colour, stroke=INK, width=2.4)
            s.add(f'<ellipse cx="{x + d}" cy="{y - 31}" rx="10" ry="9.5" fill="{toe}"/><ellipse cx="{x + d}" cy="{y + 30}" rx="7.5" ry="7" fill="{toe}"/>')
    s.save('04', lang, t['d'])

    s = Sheet(700, 250)
    cloth(s, '#ead9bd')
    for letter, x, y, rows, columns in (('A', 40, 60, 3, 8), ('B', 305, 46, 4, 6), ('C', 510, 32, 5, 5)):
        shape(s, x, y, block(range(1, rows + 1), range(1, columns + 1)), 28)
        s.text(x + columns * 14, 220, letter, size=26, bold=True)
    s.save('05', lang, t['e'])

    s = Sheet(700, 350)
    cloth(s, '#cda678')
    shape(s, 170, 35, block(range(1, 8), range(1, 10)), 40)
    s.rect(228, 92, 236, 164, '#b85c4a', '#5b2a20', 4, r=6)
    s.rect(228, 92, 236, 34, '#8e4435', '#5b2a20', 3, r=6)
    s.rect(304, 150, 84, 18, '#e9dcc0', '#5b2a20', 3, r=8)
    for x in (250, 442):
        s.dot(x, 110, GOLD, 6)
    s.save('06', lang, t['f'])

    s = Sheet(700, 330)
    cloth(s)
    s.path('M70 90 h84 v106 h-84 Z', fill='#fff', stroke='#8a8a8a', width=2, extra='stroke-dasharray="5 4"')
    s.rect(79, 99, 66, 88, '#cfe6ee', '#3f78b5', 2)
    s.add(kit.cat(112, 178, .9))
    s.rect(298, 30, 104, 196, '#a9794c', DARK, 4)
    s.rect(312, 46, 76, 70, 'none', DARK, 2.4)
    s.rect(312, 132, 76, 78, 'none', DARK, 2.4)
    s.dot(390, 126, GOLD, 5)
    s.add('<circle cx="576" cy="138" r="82" fill="#fff" stroke="#8a9aa5" stroke-width="3"/><circle cx="576" cy="138" r="50" fill="#f7fafb" stroke="#b9c6ce" stroke-width="3"/>')
    for x, words in ((112, '300 cm²'), (350, '6 cm²'), (576, '2 m²')):
        label(s, x, 284, words, 24, 128)
    s.save('07', lang, t['g'])

    s = Sheet(700, 290)
    cloth(s, '#ead9bd')
    shape(s, 224, 19, PLUS, 42)
    s.save('08', lang, t['h'])

    s = Sheet(700, 260)
    cloth(s, '#ead9bd')
    shape(s, 196, 20, WINDOW, 44)
    s.save('09', lang, t['i'])

    s = Sheet(700, 180)
    cloth(s, '#ead9bd')
    for x, y, turn in ((90, 60, 12), (188, 118, -18), (272, 48, 31), (358, 126, 8), (440, 56, -9), (528, 122, 24), (612, 64, -14)):
        s.add(f'<rect x="{x - 25}" y="{y - 25}" width="50" height="50" fill="{FELT}" stroke="{EDGE}" stroke-width="2" transform="rotate({turn} {x} {y})"/>')
    s.save('10', lang, t['j'])

    s = Sheet(700, 250)
    cloth(s, '#ead9bd')
    c, x0, y0 = 50, 125, 25
    shape(s, x0, y0, LEFT, c, FELT)
    shape(s, x0, y0, RIGHT, c, LIGHT_FELT)
    line = f'M{x0 + 6 * c} {y0} v{2 * c} h-{3 * c} v{2 * c}'
    s.path(line, stroke='#fff', width=10)
    s.path(line, stroke=INK, width=5)
    s.save('11', lang, t['k'])


both(draw, TEXT)
