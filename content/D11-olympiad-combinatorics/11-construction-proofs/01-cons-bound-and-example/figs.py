"""The pictures of tale 11.1."""
from itertools import combinations

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import FOURTEEN, KNIGHTS, NINE, PAIRS, SIXTEEN, TWELVE, empty_frames, touch

NOLBREN = ('bernard', dict(coat='#7c8a4a', hair='#a8713c'))
DARK = '#d9cdb4'
TEXT = {
    'en': dict(
        titles=['Nolbren and a board with a king in the middle and a king in the corner', 'Three full boards with 9, 12 and 14 kings', 'The six pairs of squares in the window frame', 'The board with 14 kings under 16 frames', 'The board with 16 kings', 'Four knights in a frame, and a plank with four pairs', 'The board with 32 knights', 'The road of this tale'],
        name='Nolbren', middle='8 squares', corner='3 squares', forbidden='no other king here', kings='{} kings', full='no place left',
        side='{} pairs share a side', edge='{} pairs share a corner', empty='empty frame', filled='one king', frames='16 frames', count='14 kings', free='2 empty frames',
        rows='row', columns='column', odd='odd rows, odd columns', gap='an empty row or column between', frame='frame: 4 knights', plank='plank: 4 pairs, at most 4 knights',
        planks='8 planks', most='at most 4 knights each', dark='32 dark squares',
        road=[('A full board', 'speaks of one board'), ('Two sentences', 'here is M, and no more'), ('The frame', 'room for one king'), ('The bound', '16 frames, at most 16'), ('One in each frame', 'the same corner'), ('16 kings', 'both halves meet')]),
    'vi': dict(
        titles=['Bác Nolbren và bàn cờ có một vua ở giữa, một vua ở góc', 'Ba bàn cờ hết chỗ với 9, 12 và 14 vua', 'Sáu cặp ô trong khung cửa sổ', 'Bàn cờ 14 vua dưới 16 khung', 'Bàn cờ 16 vua', 'Bốn con mã trong khung, và tấm ván có bốn cặp ô', 'Bàn cờ 32 con mã', 'Con đường của truyện này'],
        name='bác Nolbren', middle='chạm 8 ô', corner='chạm 3 ô', forbidden='không vua nào khác được đứng', kings='{} vua', full='hết chỗ',
        side='{} cặp chung cạnh', edge='{} cặp chung góc', empty='khung trống', filled='có một vua', frames='16 khung', count='14 vua', free='2 khung trống',
        rows='hàng', columns='cột', odd='hàng lẻ, cột lẻ', gap='ở giữa có hàng trống hoặc cột trống', frame='khung: 4 con mã', plank='tấm ván: 4 cặp, nhiều nhất 4 con mã',
        planks='8 tấm ván', most='mỗi tấm nhiều nhất 4 con mã', dark='32 ô tối',
        road=[('Bàn cờ hết chỗ', 'chỉ nói về một bàn cờ'), ('Hai câu khẳng định', 'có M, và không hơn M'), ('Khung cửa sổ', 'chỉ chứa một vua'), ('Chặn trên', '16 khung, nhiều nhất 16'), ('Mỗi khung một vua', 'cùng một góc'), ('16 vua', 'hai nửa gặp nhau')]),
}


def king(s, x, y, u, colour=INK):
    """A chess king in a square with the centre (x, y) and the side u."""
    k = u / 40
    p = [(-11, 14), (11, 14), (9, 7), (13, -5), (6, -8), (0, -2), (-6, -8), (-13, -5), (-9, 7)]
    s.poly([(x + a * k, y + b * k) for a, b in p], fill=colour)
    s.line(x, y - 4 * k, x, y - 16 * k, colour, 3 * k)
    s.line(x - 4 * k, y - 12 * k, x + 4 * k, y - 12 * k, colour, 3 * k)


def knight(s, x, y, u, colour=INK):
    """The head of a horse."""
    k = u / 40
    p = [(-10, 14), (11, 14), (11, 2), (7, -9), (0, -13), (-2, -17), (-5, -12), (-13, 0), (-10, 4), (-3, 0), (-1, 2), (-9, 10)]
    s.poly([(x + a * k, y + b * k) for a, b in p], fill=colour)
    s.dot(x - 2 * k, y - 7 * k, '#fff', 1.6 * k)


def board(s, x, y, u, rows=8, columns=8):
    for r in range(rows):
        for c in range(columns):
            s.rect(x + c * u, y + r * u, u, u, DARK if (r + c) % 2 else '#fff')
    s.rect(x, y, columns * u, rows * u, stroke=INK, width=1.5)


def at(x, y, u, square):
    return x + (square[1] - .5) * u, y + (square[0] - .5) * u


def cross(s, x, y, r=6):
    s.line(x - r, y - r, x + r, y + r, ORANGE, 3)
    s.line(x - r, y + r, x + r, y - r, ORANGE, 3)


def draw(lang, t, num):
    names = iter(t['titles'])

    s = Sheet(700, 372)
    s.add(person(NOLBREN, 80, 318, 1.5, 1, 20))
    s.text(80, 348, t['name'], bold=True)
    x, y, u = 200, 14, 42
    board(s, x, y, u)
    for spot in ((4, 5), (8, 1)):
        king(s, *at(x, y, u, spot), u)
        for r in range(1, 9):
            for c in range(1, 9):
                if touch(spot, (r, c)):
                    cross(s, *at(x, y, u, (r, c)))
    s.text(550, 150, t['middle'], bold=True, at='start')
    s.text(550, 320, t['corner'], bold=True, at='start')
    s.line(545, 145, x + 5.9 * u, 150, GREY, 1.5, '4 4')
    s.line(545, 315, x + 2.1 * u, 315, GREY, 1.5, '4 4')
    s.save('01', lang, next(names))

    s = Sheet(700, 280)
    for i, kings in enumerate((NINE, TWELVE, FOURTEEN)):
        x, y, u = 14 + i * 234, 14, 25.5
        board(s, x, y, u)
        for k in kings:
            king(s, *at(x, y, u, k), u)
        s.text(x + 102, 244, t['kings'].format(len(kings)), bold=True)
        s.text(x + 102, 266, t['full'], size=14)
    s.save('02', lang, next(names))

    s = Sheet(700, 250)
    window = [(1, 1), (1, 2), (2, 1), (2, 2)]
    for i, corner in enumerate((False, True)):
        x, y, u = 100 + i * 320, 20, 84
        board(s, x, y, u, 2, 2)
        s.rect(x, y, 2 * u, 2 * u, stroke=BLUE, width=6)
        pairs = [(a, b) for a, b in combinations(window, 2) if (a[0] != b[0] and a[1] != b[1]) == corner]
        for a, b in pairs:
            s.line(*at(x, y, u, a), *at(x, y, u, b), ORANGE, 4, '9 7' if corner else '')
        for a in window:
            s.dot(*at(x, y, u, a), INK, 7)
        s.text(x + u, 222, (t['edge'] if corner else t['side']).format(len(pairs)), bold=True)
    s.save('03', lang, next(names))

    s = Sheet(700, 350)
    x, y, u = 60, 14, 40
    board(s, x, y, u)
    for k in FOURTEEN:
        king(s, *at(x, y, u, k), u)
    empty = empty_frames(FOURTEEN)
    for r in range(4):
        for c in range(4):
            if (r, c) in empty:
                s.rect(x + 2 * c * u + 3, y + 2 * r * u + 3, 2 * u - 6, 2 * u - 6, ORANGE, r=4, opacity=.35)
            s.rect(x + 2 * c * u + 2, y + 2 * r * u + 2, 2 * u - 4, 2 * u - 4, stroke=BLUE, width=3.5, r=4)
    s.text(430, 60, t['frames'] + ', ' + t['count'], bold=True, at='start', size=18)
    s.rect(430, 110, 44, 44, stroke=BLUE, width=3.5, r=4)
    king(s, 444, 124, 24)
    s.text(488, 138, t['filled'], at='start')
    s.rect(430, 180, 44, 44, ORANGE, BLUE, 3.5, 4, .35)
    s.text(488, 208, t['empty'], at='start')
    s.text(430, 270, t['free'], bold=True, at='start')
    s.save('04', lang, next(names))

    s = Sheet(700, 372)
    x, y, u = 90, 40, 39
    board(s, x, y, u)
    for i in range(1, 9):
        s.text(x - 16, y + (i - .5) * u + 6, i, bold=i % 2 == 1, colour=INK if i % 2 else GREY)
        s.text(x + (i - .5) * u, y - 10, i, bold=i % 2 == 1, colour=INK if i % 2 else GREY)
    for r in range(4):
        for c in range(4):
            s.rect(x + 2 * c * u + 2, y + 2 * r * u + 2, 2 * u - 4, 2 * u - 4, stroke=BLUE, width=3, r=4)
    for k in SIXTEEN:
        king(s, *at(x, y, u, k), u)
    s.text(28, y + 4 * u + 5, t['rows'], size=15)
    s.text(x + 8 * u + 8, y - 10, t['columns'], size=15, at='start')
    s.text(430, 130, t['kings'].format(len(SIXTEEN)), bold=True, at='start', size=20)
    s.text(430, 165, t['odd'], at='start')
    s.text(430, 195, t['gap'], at='start', size=15)
    s.save('05', lang, next(names))

    s = Sheet(700, 250)
    x, y, u = 50, 30, 76
    board(s, x, y, u, 2, 2)
    for a in window:
        knight(s, *at(x, y, u, a), 62)
    s.rect(x, y, 2 * u, 2 * u, stroke=BLUE, width=6)
    s.text(x + u, 222, t['frame'], bold=True)
    x = 320
    board(s, x, y, u, 2, 4)
    for pair, colour, dash in zip(PAIRS, (ORANGE, BLUE, ORANGE, BLUE), ('', '', '7 6', '7 6'), strict=True):
        a, b = (at(x, y, u, q) for q in pair)
        s.line(*a, *b, colour, 3, dash)
    for letter, pair in zip('ABCD', PAIRS, strict=True):
        for q in pair:
            s.dot(*at(x, y, u, q), INK, 15, letter)
    s.text(x + 2 * u, 222, t['plank'], bold=True)
    s.save('06', lang, next(names))

    s = Sheet(700, 350)
    x, y, u = 60, 14, 40
    board(s, x, y, u)
    for k in KNIGHTS:
        knight(s, *at(x, y, u, k), 34)
    for r in range(4):
        for c in range(2):
            s.rect(x + 4 * c * u + 2, y + 2 * r * u + 2, 4 * u - 4, 2 * u - 4, stroke=BLUE, width=3.5, r=4)
    s.text(430, 130, t['planks'], bold=True, at='start', size=18)
    s.text(430, 160, t['most'], at='start')
    s.text(430, 205, t['dark'], bold=True, at='start', size=18)
    s.save('07', lang, next(names))

    s = Sheet(700, 205)
    s.road(t['road'])
    s.save('08', lang, next(names))


if __name__ == '__main__':
    assert PALE and SAND
    both(draw, TEXT)
