"""The five pictures of the workshop of A2 6: the books with eight coins, the closed curtain, the two cups, the bell and the map of a set."""
import sys
from pathlib import Path

from kit import cat, person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BELL, MAP, F, noise

sys.path.append(str(Path(__file__).parents[1]))
from stairs import DARK, WOOD, bend, left, stair

BOOKS = ('#7fa8d6', '#d8b27a', '#9fb8a0', '#c99a8f', '#b9b3cc')
TEXT = {
    'en': dict(
        beats='beats', calls='what is left', behind='behind the curtain', mine='your set', before='before the beat', after='after the beat',
        x='x', y='y', half='half stays in each cup', low='½x + y', up='½y', bell='the bell', noise='noise on step 1',
        steps=['4 steps', '2 steps', '1 step'], start='at the start', beat='beat', takes='takes', leaves='leaves',
        first='The first row: 3 stairs, and 3 is the dimension of the kernel.', longest='The longest column: all is 0 after 4 beats.',
        titles=['Oliver stands at a table with four stairs of books and a coin on each of the eight steps. Behind an open newspaper stands Alice, under the table sits Euclid',
                'A closed curtain, a row of boxes with the number 8 in the first one, and a single step as your own set',
                'Two cups on two steps, before and after one beat. The lower one holds x and then half of x plus y, the upper one y and then half of y',
                'Dots that rise to 3.87 and fall again, far below a dashed line at 10 on which a bell hangs',
                'Columns of 4, 2 and 1 dots. The four rows have 3, 2, 1 and 1 dots, and after each row 4, 2, 1 and 0 dots are left']),
    'vi': dict(
        beats='số nhịp', calls='còn lại', behind='sau màn', mine='bộ của bạn', before='trước nhịp', after='sau nhịp',
        x='x', y='y', half='cốc nào cũng giữ một nửa', low='½x + y', up='½y', bell='cái chuông', noise='tiếng ồn ở bậc 1',
        steps=['4 bậc', '2 bậc', '1 bậc'], start='lúc đầu', beat='nhịp', takes='mất', leaves='còn',
        first='Hàng thứ nhất: có 3 cầu thang, và hạt nhân có số chiều 3.', longest='Cột dài nhất: sau 4 nhịp, tất cả thành 0.',
        titles=['Oliver đứng bên bàn có bốn cầu thang xếp bằng sách, trên mỗi bậc trong tám bậc có một đồng xu. Alice đứng sau tờ báo mở rộng, mèo Euclid ngồi dưới gầm bàn',
                'Một tấm màn đóng kín, một dãy ô, ô đầu ghi số 8, và một bậc rời là bộ của bạn',
                'Hai chiếc cốc trên hai bậc, trước và sau một nhịp. Cốc dưới có x rồi có một nửa x cộng y, cốc trên có y rồi còn một nửa y',
                'Các chấm lên đến 3,87 rồi xuống, cách xa phía dưới đường nét đứt ở mức 10, nơi treo cái chuông',
                'Các cột 4; 2 và 1 chấm. Bốn hàng lần lượt có 3; 2; 1 và 1 chấm, sau mỗi hàng còn lại 4; 2; 1 và 0 chấm']),
}


def books(lang, t, num):
    s = Sheet(700, 290)
    table, floor, w, h = 176, 274, 42, 19
    s.add(person('oliver', 52, floor, 1.62, 1, 8))
    s.add(person('alice', 642, floor, 1.62, -1))
    x, n = 142, 0
    for k in (3, 2, 2, 1):
        for j in range(k):
            for i in range(j + 1):
                s.rect(x + (i * 5 + n) % 4, table - (i + 1) * h, w - 3, h, BOOKS[(n + 2 * i) % 5], INK, 1.5, r=2)
            s.dot(x + w / 2, table - (j + 1) * h - 11, BLUE if j else ORANGE, 10)
            x, n = x + w, n + 1
        x += 13
    s.poly([(534, table), (530, 52), (570, 38), (572, table)], '#fbfaf5', INK, 1.5)
    s.poly([(572, table), (570, 38), (604, 50), (606, table)], '#efece2', INK, 1.5)
    s.line(540, 66, 563, 59, INK, 5)
    s.line(579, 59, 598, 65, INK, 5)
    for i in range(7):
        s.line(540, 82 + 13 * i, 564, 77 + 13 * i, GREY, 1.5)
        s.line(580, 77 + 13 * i, 599, 81 + 13 * i, GREY, 1.5)
    s.poly([(98, 144), (128, 144), (124, table), (102, table)], '#fff', INK, 2)
    s.rect(88, table, 524, 12, WOOD, DARK, 2)
    for a in (110, 580):
        s.rect(a, table + 12, 12, floor - table - 12, WOOD, DARK, 2)
    s.line(10, floor, 690, floor, DARK, 2)
    s.add(cat(350, floor, 1.15))
    return s


def curtain(lang, t, num):
    s = Sheet(700, 330)
    s.text(20, 24, t['beats'], GREY, 'start', 14)
    s.text(20, 62, t['calls'], GREY, 'start', 14)
    for k in range(9):
        x = 112 + k * 64
        s.text(x + 26, 24, k, GREY, size=14)
        s.rect(x, 36, 52, 40, SAND if k == 0 else '#fff', INK if k == 0 else PALE, 2, r=6)
    s.text(138, 63, 8, size=20, bold=True)
    s.rect(24, 104, 312, 10, DARK, r=5)
    for i in range(13):
        s.path(f'M{32 + i * 23} 112V286Q{43.5 + i * 23} 298 {55 + i * 23} 286V112Z', '#b5483a' if i % 2 else '#c9604f')
    s.text(180, 318, t['behind'], size=15)
    s.line(376, 292, 676, 292, DARK, 2)
    stair(s, 380, 291, 1, 30, 22)
    s.text(526, 318, t['mine'], size=15)
    return s


def cup(s, x, y, words, fill):
    """A cup that stands at (x, y), x in the middle."""
    s.poly([(x - 34, y - 62), (x + 34, y - 62), (x + 26, y), (x - 26, y)], fill, INK, 2)
    s.path(f'M{x + 33} {y - 50}C{x + 56} {y - 52} {x + 52} {y - 14} {x + 28} {y - 18}', stroke=INK, width=2)
    s.text(x, y - 24, words, size=18 if len(words) < 4 else 15, bold=True)


def cups(lang, t, num):
    s, y = Sheet(700, 262), 216
    for x in (20, 410):
        s.poly([(x, y), (x, y - 20), (x + 130, y - 20), (x + 130, y - 76), (x + 260, y - 76), (x + 260, y)], WOOD, DARK, 2)
    cup(s, 82, y - 21, t['x'], '#dbe7f4')
    cup(s, 212, y - 77, t['y'], '#f6dcc2')
    cup(s, 472, y - 21, t['low'], '#dbe7f4')
    cup(s, 602, y - 77, t['up'], '#f6dcc2')
    s.text(150, 246, t['before'], size=15)
    s.text(540, 246, t['after'], size=15)
    bend(s, 244, 92, 400, 84, 446, 128, ORANGE, 3)
    s.text(352, 84, '+ y', ORANGE, size=17, bold=True)
    s.arrow(296, 170, 396, 170, GREY, 2, dash='6 5')
    bend(s, 212, 68, 400, 12, 590, 66, GREY, 2, '6 5')
    s.text(400, 24, t['half'], size=15)
    return s


def bell(lang, t, num):
    s = Sheet(700, 300)
    x0, y0, u, v = 60, 246, 10, 17
    for k in range(0, 13, 2):
        s.line(x0, y0 - k * v, x0 + 60 * u, y0 - k * v, INK if k == 0 else PALE, 1.5 if k == 0 else 1)
        s.text(x0 - 10, y0 - k * v + 5, k, at='end', size=14)
    for k in range(0, 61, 10):
        s.text(x0 + k * u, y0 + 20, k, size=14)
    s.text(x0 + 30 * u, y0 + 42, t['beats'], size=15)
    s.text(x0, 24, t['noise'], at='start', size=15)
    s.line(x0, y0 - BELL * v, x0 + 60 * u, y0 - BELL * v, ORANGE, 2.5, '7 5')
    s.path('M560 60C574 60 575 76 576 88L583 98L537 98L544 88C545 76 546 60 560 60Z', '#e0b040', INK, 2)
    s.dot(560, 102, INK, 4)
    s.text(528, 100, t['bell'], at='end', size=15)
    r = F(9, 10)
    for m in range(1, 61):
        s.dot(x0 + m * u, y0 - float(noise(m, 1, r)) * v, BLUE, 4)
    s.text(x0 + 9.5 * u, y0 - 3.87 * v - 14, num(3.87, 2), bold=True)
    return s


def chart(lang, t, num):
    s, rest = Sheet(700, 336), left(MAP, 4)
    x, y, a, b = 60, 74, 92, 50
    s.text(x + 300, 30, t['start'] + ': ' + str(rest[0]), at='start', bold=True)
    for i, k in enumerate(MAP):
        s.text(x + i * a, 30, t['steps'][i], bold=True)
        s.line(x + i * a, 44, x + i * a, y + (k - 1) * b, PALE, 10)
        for j in range(k):
            s.dot(x + i * a, y + j * b, BLUE if j else ORANGE, 12)
    for j in range(4):
        s.line(x + (sum(k > j for k in MAP) - 1) * a + 20, y + j * b, x + 282, y + j * b, GREY, 1.2, '4 4')
        s.text(x + 300, y + j * b + 6, f"{t['beat']} {j + 1}: {t['takes']} {rest[j] - rest[j + 1]}, {t['leaves']} {rest[j + 1]}", at='start')
    s.text(30, 292, t['first'], at='start', size=15)
    s.text(30, 318, t['longest'], at='start', size=15)
    return s


def draw(lang, t, num):
    for i, make in enumerate((books, curtain, cups, bell, chart)):
        make(lang, t, num).save(f'0{i + 1}', lang, t['titles'][i])


both(draw, TEXT)
