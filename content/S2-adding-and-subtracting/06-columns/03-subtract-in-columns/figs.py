"""The pictures of S2 6.3: 724 − 358 on the table, with the two bands that open, and the marks that they leave in the book.

STAGES has what lies in the trays after each step. The asserts say that opening a band changes no number, and that only the cart takes rods away.
"""
import kit
from lane import BLUE, BLUE_EDGE, INK, RED_EDGE, band, columns, digits_of, guest, room, squares, table
from sheet import Sheet, both

A, B = 724, 358
STAGES = [(7, 2, 4), (7, 1, 14), (7, 1, 6), (6, 11, 6), (6, 6, 6), (3, 6, 6)]       # start, red band, 8 rods, blue band, 5 bundles, 3 big bundles
VALUE = [100 * b + 10 * r + e for b, r, e in STAGES]
assert VALUE == [724, 724, 716, 716, 666, 366] and A - B == 366 and 366 + B == A
assert 14 - 8 == 6 and 11 - 5 == 6 and 6 - 3 == 3                                  # the English way
assert 12 - (5 + 1) == 6 and 7 - (3 + 1) == 3                                      # the Vietnamese way
HOME = (532, 175)
assert HOME[0] - HOME[1] == 357


def foot(x, y, turn=0, k=1.0):
    """One track of a hen: three toes forward and a short one back."""
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" fill="none" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"><path d="M0 0 V-22 M0 0 L-13 -17 M0 0 L13 -17 M0 0 V9"/></g>'


def feather(x, y, turn=0, k=1.0):
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="#6b4426" stroke-width="2" stroke-linejoin="round"><path d="M0 0 C-20 -16 -20 -62 2 -86 C20 -60 18 -18 0 0 Z" fill="#b57a45"/>'
            '<path d="M0 22 Q2 -30 2 -80 M1 -20 L-12 -32 M1 -20 L12 -34 M2 -42 L-11 -54 M2 -42 L12 -56" fill="none"/></g>')


TEXT = {
    'en': dict(hen='Oliver stands before a large page with 724 minus 358 = 366 and many small digits, and Luka comes up', start='The counting table with seven big bundles, two bundles and four rods',
               red='A red band flies over the table: one bundle is left in the red tray, and ten loose rods lie in front of four others', blue='A blue band flies over the table: six big bundles are left, and ten bundles lie in front of the red tray, which holds one',
               marks='The page with 724 minus 358, a blue band at the left and a red band at the right; arrows lead from each band to its marks', back='The addition 366 + 358 = 724 in the squared book',
               feather='A page with the tracks of a hen all over it, and a brown feather', home='Squared paper with 532 minus 175, and a sheet with three trays: five blue, three red and two black strokes'),
    'vi': dict(hen='Oliver đứng trước trang giấy lớn ghi 724 trừ 358 bằng 366 với mấy số nhớ nhỏ xíu, chú Luka đi tới', start='Bàn đếm có bảy bó to, hai bó và bốn que lẻ',
               red='Dây đỏ bay qua bàn: khay đỏ còn một bó, mười que lẻ nằm trước khay đang có bốn que', blue='Dây xanh bay qua bàn: còn sáu bó to, mười bó nằm trước khay đỏ đang có một bó',
               marks='Trang giấy ghi 724 trừ 358, bên trái là dây xanh, bên phải là dây đỏ; mũi tên nối mỗi dây với số nhớ của dây ấy', back='Phép cộng 366 + 358 = 724 trong cuốn sổ ô vuông',
               feather='Một trang giấy đầy dấu chân gà, và một cái lông gà màu nâu', home='Giấy kẻ ô có phép tính 532 trừ 175, và tờ giấy vẽ ba khay: năm vạch xanh, ba vạch đỏ, hai vạch đen'),
}


def draw(lang, t, num):
    word = 'nhớ' if lang == 'vi' else ''
    # 1: the hen
    s = Sheet(700, 360)
    room(s, 215)
    columns(s, 246, 52, A, B, '−', lang, size=60, word=word)
    s.add(kit.person('oliver', 130, 344, 1.75, 1, 32), guest('luka', 606, 344, 1.6, -1, -10))
    s.save('01', lang, t['hen'])

    # 2: before
    s = Sheet(700, 372)
    room(s, 150)
    table(s, 46, 20, .87, *STAGES[0], legs=32)
    s.save('02', lang, t['start'])

    # 3: the red band
    s = Sheet(700, 480)
    room(s, 190)
    table(s, 46, 76, .87, 7, 1, 4, front=(0, 0, 10), legs=24)
    s.add(band(452, 42, 1.5, 'red', 'flying', -8))
    s.save('03', lang, t['red'])

    # 4: the blue band
    s = Sheet(700, 490)
    room(s, 190)
    table(s, 46, 86, .87, 6, 1, 6, front=(0, 10, 0), legs=24)
    s.add(band(246, 42, 1.05, 'blue', 'flying', -6))
    s.save('04', lang, t['blue'])

    # 5: the marks and their bands
    s = Sheet(700, 350)
    s.rect(0, 0, 700, 350, '#f7efdc')
    at = columns(s, 234, 52, A, B, '−', lang, size=62, word=word)
    s.add(band(92, 70, 1.15, 'blue', 'open'), band(612, 84, 1.7, 'red', 'open'))
    bow = dict(width=4.5, opacity=0, extra='stroke-linecap="round"')

    def lead(x1, y1, cx, cy, x2, y2, colour):
        s.path(f'M{x1} {y1} Q{cx} {cy} {x2} {y2}', stroke=colour, **bow)
        length = ((x2 - cx) ** 2 + (y2 - cy) ** 2) ** .5
        c, d = (x2 - cx) / length, (y2 - cy) / length
        s.poly([(x2 + 8 * c, y2 + 8 * d), (x2 - 10 * c - 8 * d, y2 - 10 * d + 8 * c), (x2 - 10 * c + 8 * d, y2 - 10 * d - 8 * c)], fill=colour)
    if lang == 'en':
        (ax, ay), (bx, by), (cx, cy) = (at(0, p) for p in (0, 1, 2))
        lead(580, 66, 500, 40, ax + 24, ay, RED_EDGE)
        lead(596, 56, 470, -28, bx + 12, by - 16, RED_EDGE)
        lead(150, 52, 250, 26, cx - 16, cy - 2, BLUE)
        lead(140, 40, 260, -28, bx - 12, by - 16, BLUE)
    else:
        (bx, by), (cx, cy) = (at(2, p) for p in (1, 2))
        lead(600, 110, 560, 196, bx + 32, by - 17, RED_EDGE)
        lead(92, 108, 120, 200, cx - 32, cy - 17, BLUE_EDGE)
    s.save('05', lang, t['marks'])

    # 6: the rods come back
    s = Sheet(700, 320)
    s.rect(0, 0, 700, 320, '#f7efdc')
    columns(s, 242, 40, A - B, B, way=lang, size=60, word=word)
    s.save('06', lang, t['back'])

    # 7: this was a hen
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#ecd2a8')
    squares(s, 232, 40, 4, 3, 64)
    for x, y, turn in ((262, 262, 40), (300, 224, 62), (336, 252, 50), (372, 196, 30), (412, 214, 14), (396, 142, -12), (440, 150, 8), (404, 84, -40), (360, 104, -60), (322, 66, -74), (290, 110, -96), (262, 78, -80), (450, 262, 120)):
        s.add(foot(x, y, turn, 1.15))
    s.add(feather(560, 262, 24, 1.5))
    s.save('07', lang, t['feather'])

    # 8: now you
    s = Sheet(700, 320)
    s.rect(0, 0, 700, 320, '#ecd2a8')
    size = 52
    at = squares(s, 52, 58, 4, 3, size)
    for row, n in ((1, HOME[0]), (2, HOME[1])):
        for place, d in enumerate(digits_of(n)):
            x, y = at(row, place)
            s.text(x, y + 12, str(d), size=34, bold=True)
    x, y = at(2, 3)
    s.text(x, y + (12 if lang == 'en' else -14), '−', size=34, bold=True)
    s.line(58, 58 + 3 * size, 49 + 4 * size, 58 + 3 * size, INK, 4)
    s.rect(330, 42, 342, 236, '#fffdf7', INK, 2, r=4)
    for i, (colour, fill) in enumerate((('#2f66ad', '#d3e3f5'), ('#cf4a3c', '#f8d6cf'), (INK, '#f7ecd2'))):
        x = 340 + 110 * i
        s.rect(x, 58, 102, 204, fill, colour, 2.4, r=8)
        for j in range(int(str(HOME[0])[i])):
            s.line(x + 14 + 17 * j, 82, x + 14 + 17 * j, 138, colour, 5)
    s.save('08', lang, t['home'])


both(draw, TEXT)
