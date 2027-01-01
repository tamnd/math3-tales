"""The pictures of S4 9.2: the bets on 3, 5, 7, 9 and 51, the three tries for 29, a small blanket before and after a turn, and the first try for 37 at home.

Each group is drawn from its number and its number of rows, and the patches that are left over lie beside it.
"""
# ruff: noqa: E501
import kit
from lighthouse import CREAM, DARK, INK, WOOD, rectangle, room, square
from sheet import BLUE, Sheet, both

WON, CUSHION, BIG, TEST, HOME, TURNED = (3, 5, 7), 9, 51, 29, 37, (7, 4)
BROWN = '#8a5a2b'
assert CUSHION == 3 * 3 and BIG == 3 * 17 and [divmod(TEST, r) for r in (2, 3, 5)] == [(14, 1), (9, 2), (5, 4)] and 6 * 6 > TEST > 5 * 5
assert divmod(HOME, 2) == (18, 1)

TEXT = {
    'en': dict(won='Three rows of patches: three, five and seven, and beside each row a button', nine='Nine loose patches on a table, and Oliver and Alice look at them', cushion='The nine patches as a cushion with three rows of three', long='A very long row of fifty-one small patches, and under it three brown buttons',
               seventeen='Fifty-one patches in three rows of seventeen', tries='Twenty-nine patches three times: two rows of fourteen and one patch, three rows of nine and two patches, five rows of five and four patches', six='A frame for six rows of six patches; twenty-nine places are full and seven places are empty', turn='A blanket of seven rows with four patches in each, and the same blanket after a turn: four rows with seven patches in each',
               home='Squared paper with two rows of eighteen squares and one more square', rows=('2 rows', '3 rows', '5 rows')),
    'vi': dict(won='Ba hàng ô vải: ba ô, năm ô và bảy ô, cạnh mỗi hàng có một chiếc cúc', nine='Chín ô vải rời trên bàn, Oliver và Alice đứng nhìn', cushion='Chín ô vải xếp thành chiếc gối ba hàng, mỗi hàng ba ô', long='Một hàng rất dài gồm năm mươi mốt ô vải nhỏ, bên dưới là ba chiếc cúc nâu',
               seventeen='Năm mươi mốt ô vải xếp thành ba hàng, mỗi hàng mười bảy ô', tries='Hai mươi chín ô vải xếp ba lần: hai hàng, mỗi hàng mười bốn ô và một ô rời; ba hàng, mỗi hàng chín ô và hai ô rời; năm hàng, mỗi hàng năm ô và bốn ô rời', six='Khung cho sáu hàng, mỗi hàng sáu ô; hai mươi chín chỗ đã có vải, bảy chỗ còn trống', turn='Tấm chăn bảy hàng, mỗi hàng bốn ô, và vẫn tấm chăn ấy sau khi xoay: bốn hàng, mỗi hàng bảy ô',
               home='Giấy kẻ ô có hai hàng, mỗi hàng mười tám ô tô màu, và thêm một ô', rows=('2 hàng', '3 hàng', '5 hàng')),
}


def button(x, y, k=1.0, colour=BROWN):
    holes = ''.join(f'<circle cx="{a}" cy="{b}" r="2.7" fill="{CREAM}"/>' for a in (-5, 5) for b in (-5, 5))
    return f'<g transform="translate({x} {y}) scale({k})"><circle r="19" fill="{colour}" stroke="{INK}" stroke-width="2"/><circle r="13" fill="none" stroke="{INK}" stroke-width="1.2" opacity=".5"/>{holes}</g>'


def cloth_top(s, colour='#dfe6d3'):
    s.rect(0, 0, s.w, s.h, colour)
    for y in range(46, s.h, 62):
        s.line(0, y, s.w, y, '#cdd8bd', 1.8)


def group(s, x, y, n, rows, a):
    """n patches in full rows, and the rest beside them, a little apart. Returns how many are left over."""
    each, left = divmod(n, rows)
    rectangle(s, x, y, each, rows, a, 'cloth')
    for i in range(left):
        s.add(square('cloth', x + each * a + a * .8, y + (rows - left) * a / 2 + i * a, a * .94, i + 1))
    return left


def draw(lang, t, num):
    # 1: three bets, three buttons
    s = Sheet(700, 300)
    cloth_top(s)
    a = 66
    for i, n in enumerate(WON):
        rectangle(s, 40, 24 + i * 90, n, 1, a, 'cloth')
        s.add(button(600, 24 + i * 90 + a / 2, 1.3))
    s.save('01', lang, t['won'])

    # 2: nine loose patches
    s = Sheet(700, 360)
    room(s, 600, floor=212, window=(350, 96))
    s.add(kit.person('oliver', 84, 330, 1.5, 1, 6), kit.person('alice', 622, 330, 1.5, -1, -40))
    for u in (150, 532):
        s.rect(u, 330, 16, 24, WOOD, DARK, 2)
    s.poly([(186, 228), (514, 228), (562, 326), (138, 326)], fill='#d6b384', stroke=DARK, width=2.4)
    s.rect(136, 324, 428, 13, WOOD, DARK, 2.2, r=3)
    at = [(206, 262, -14), (262, 298, 10), (304, 252, 22), (332, 300, -8), (374, 256, 6), (400, 300, 18), (446, 258, -20), (482, 298, 8), (254, 250, 4)]
    assert len(at) == CUSHION
    for i, (x, y, turn) in enumerate(at):
        s.add(f'<g transform="rotate({turn} {x} {y})">{square("cloth", x - 18, y - 18, 36, i)}</g>')
    s.save('02', lang, t['nine'])

    # 3: the cushion
    s = Sheet(700, 250)
    cloth_top(s)
    s.path('M255 30 Q350 6 445 30 Q474 125 445 220 Q350 244 255 220 Q226 125 255 30 Z', fill='#8a5a2b', stroke=INK, width=2.4)
    rectangle(s, 350 - 93, 125 - 93, 3, CUSHION // 3, 62, 'cloth')
    s.save('03', lang, t['cushion'])

    # 4: fifty-one in one row
    s = Sheet(700, 150)
    cloth_top(s)
    a = 13.2
    assert BIG * a < 680
    rectangle(s, (700 - BIG * a) / 2, 34, BIG, 1, a, 'cloth')
    for i in range(3):
        s.add(button(296 + i * 54, 104, 1.15))
    s.save('04', lang, t['long'])

    # 5: three rows of seventeen
    s = Sheet(700, 176)
    cloth_top(s)
    a = 38.5
    rectangle(s, (700 - 17 * a) / 2, 30, BIG // 3, 3, a, 'cloth')
    s.save('05', lang, t['seventeen'])

    # 6: the three tries for 29
    s = Sheet(700, 400)
    cloth_top(s)
    a = 34
    for words, x, y, rows in zip(t['rows'], (30, 30, 448), (50, 206, 206), (2, 3, 5), strict=True):
        left = group(s, x, y, TEST, rows, a)
        assert left == TEST % rows
        s.text(x, y - 13, words, at='start', size=24, bold=True)
    s.save('06', lang, t['tries'])

    # 7: six rows of six would be more than 29
    s = Sheet(700, 330)
    cloth_top(s)
    a = 49
    x0, y0 = 350 - 3 * a, 18
    for i in range(36):
        r, c = divmod(i, 6)
        if i < TEST:
            s.add(square('cloth', x0 + c * a, y0 + r * a, a, i + r))
        else:
            s.add(f'<rect x="{x0 + c * a + 3}" y="{y0 + r * a + 3}" width="{a - 6}" height="{a - 6}" fill="#fffdf7" stroke="{INK}" stroke-width="2" stroke-dasharray="6 5"/>')
    s.save('07', lang, t['six'])

    # 8: seven rows of four, turned to the right: the patch in row r and place c comes to row c, and row 0 to the right end
    s = Sheet(700, 330)
    cloth_top(s)
    a, (rows, each) = 41, TURNED
    for r in range(rows):
        for c in range(each):
            s.add(square('cloth', 54 + c * a, 22 + r * a, a, r + 2 * c))
            s.add(square('cloth', 372 + (rows - 1 - r) * a, 84 + c * a, a, r + 2 * c))
    s.path('M238 92 Q300 54 340 112', stroke='#c03d0a', width=6, opacity=0, extra='stroke-linecap="round"')
    s.poly([(348, 128), (330, 114), (350, 104)], fill='#c03d0a')
    s.save('08', lang, t['turn'])

    # 9: the first try for 37
    s = Sheet(700, 210)
    s.rect(0, 0, 700, 210, '#e9ddc8')
    a, x0, y0 = 32, 30, 12
    s.rect(x0 - 12, y0 - 2, 20 * a + 24, 190, '#fffdf7', DARK, 2)
    for c in range(21):
        s.line(x0 + c * a, y0, x0 + c * a, y0 + 186, '#a9c4d4', 1.4)
    for r in range(6):
        s.line(x0 - 11, y0 + 14 + r * a, x0 + 20 * a + 11, y0 + 14 + r * a, '#a9c4d4', 1.4)
    each, left = divmod(HOME, 2)
    cells = [(c, r) for r in (2, 3) for c in range(each)] + [(each + 1, 3)] * left
    assert len(cells) == HOME
    for c, r in cells:
        s.rect(x0 + c * a, y0 + 14 + r * a, a, a, '#e6c774', INK, 1.8)
    s.text(x0 + a, y0 + 14 + 1.5 * a + 4, HOME, BLUE, size=34, bold=True)
    s.save('09', lang, t['home'])


both(draw, TEXT)
