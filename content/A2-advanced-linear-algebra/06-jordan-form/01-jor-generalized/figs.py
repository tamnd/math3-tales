"""The seven pictures of A2 6.1, drawn from the arrows on Edmund's shelf and in his basket."""
import sys
from math import hypot
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import ARROWS, BEATS, LONG, A, B, vanished, walk

sys.path.append(str(Path(__file__).parents[1]))
from stairs import at, less, stair

TEXT = {
    'en': dict(
        x='first dial', y='second dial', shelf='on the shelf', basket='in the basket', twice='doubled: (0, 2)', rest='added: (1, 0)', out='out: (1, 2)',
        beats=['before', 'after 1 weighing', 'after 2 weighings', 'after 3 weighings'], steps=['shelf', 'basket'], gone='gone',
        k='weighings', d='free numbers that are gone', long='three twos on the diagonal', b='plate B, number 3', stop='one weighing more brings nothing',
        after='after {} beats', at0='at the start', one='after 1 beat', line='the line of (1, 0)',
        road=[('Turned?', 'then in the basket'), ('Less the doubling', 'S = A - 2I'), ('Weigh again', 'until it is gone'),
              ('The kernels grow', 'and then they stop'), ('A room for λ', 'the space G'), ('Use', 'ten beats in one line')],
        titles=['Two arrows on squared paper: (1, 0) becomes (2, 0) and keeps its direction, (0, 1) becomes (1, 2) and turns',
                'The arrow (1, 2) as the sum of the arrow (0, 2) and the arrow (1, 0)',
                'A stair of two steps three times: the arrow (0, 1) on step 2, then (1, 0) on step 1, then the stair is empty',
                'A stair of three steps with the numbers 5, 7, 4. After one weighing 7, 4 are left, after two only 4, after three the stair is empty',
                'Two rows of points over 0 to 4 weighings: 0, 1, 2, 3, 3 and 0, 1, 2, 2, 2',
                'Five arrows of the same length that turn from upright towards the horizontal line',
                'Six steps: turned, less the doubling, weigh again, the kernels grow, a room, the use']),
    'vi': dict(
        x='mặt số thứ nhất', y='mặt số thứ hai', shelf='lên giá', basket='vào giỏ', twice='gấp đôi: (0; 2)', rest='thêm vào: (1; 0)', out='đi ra: (1; 2)',
        beats=['lúc đầu', 'sau 1 lần cân', 'sau 2 lần cân', 'sau 3 lần cân'], steps=['giá', 'giỏ'], gone='đã mất',
        k='số lần cân', d='số chiều đã mất', long='ba số 2 trên đường chéo chính', b='tấm biển B, số 3', stop='cân thêm cũng không được gì mới',
        after='sau {} nhịp', at0='lúc đầu', one='sau 1 nhịp', line='đường của (1; 0)',
        road=[('Bị xoay?', 'thì vào giỏ'), ('Bớt phần gấp đôi', 'S = A - 2I'), ('Cân lần nữa', 'đến khi mất hẳn'),
              ('Hạt nhân lớn dần', 'rồi dừng hẳn'), ('Căn phòng của λ', 'không gian G'), ('Dùng', 'mười nhịp, một dòng')],
        titles=['Hai mũi tên trên giấy kẻ ô: (1; 0) thành (2; 0) và giữ nguyên hướng, (0; 1) thành (1; 2) và bị xoay',
                'Mũi tên (1; 2) là tổng của mũi tên (0; 2) và mũi tên (1; 0)',
                'Ba lần vẽ một cầu thang hai bậc: mũi tên (0; 1) ở bậc 2, rồi (1; 0) ở bậc 1, rồi cầu thang trống',
                'Cầu thang ba bậc với các số 5; 7; 4. Sau một lần cân còn 7 và 4, sau hai lần chỉ còn 4, sau ba lần cầu thang trống',
                'Hai dãy điểm ứng với 0 đến 4 lần cân: dãy thứ nhất là 0; 1; 2; 3; 3, dãy thứ hai là 0; 1; 2; 2; 2',
                'Năm mũi tên dài bằng nhau, xoay dần từ hướng thẳng đứng về phía đường nằm ngang',
                'Sáu bước: bị xoay, bớt phần gấp đôi, cân lần nữa, hạt nhân lớn dần, căn phòng, công dụng']),
}


def pair(v, lang):
    return '(' + (', ' if lang == 'en' else '; ').join(map(str, v)) + ')'


def two_arrows(lang, t, num):
    s = Sheet(700, 300)
    p = s.plane(200, 240, 84, (0, 3), (0, 2), names=(t['x'], t['y']))
    for v, colour in ((ARROWS[0], BLUE), (ARROWS[1], ORANGE)):
        w = at(A, v)
        s.arrow(*p(0, 0), *p(*w), colour, 5, head=16)
        s.arrow(*p(0, 0), *p(*v), INK, 2)
    s.text(p(2, 0)[0], p(2, 0)[1] - 14, f"{pair(at(A, ARROWS[0]), lang)}: {t['shelf']}", at='start', bold=True)
    s.text(p(1, 2)[0] + 14, p(1, 2)[1] + 8, f"{pair(at(A, ARROWS[1]), lang)}: {t['basket']}", at='start', bold=True)
    s.text(p(0, 1)[0] - 28, p(0, 1)[1] + 5, pair(ARROWS[1], lang), at='end')
    s.text(p(1, 0)[0], p(1, 0)[1] + 40, pair(ARROWS[0], lang))
    return s


def parts_of(lang, t, num):
    s = Sheet(700, 300)
    p = s.plane(250, 240, 84, (0, 2), (0, 2), names=(t['x'], t['y']))
    s.arrow(*p(0, 0), *p(1, 2), GREY, 3)
    s.arrow(*p(0, 0), *p(0, 2), BLUE, 5, head=16)
    s.arrow(*p(0, 2), *p(1, 2), ORANGE, 5, head=16)
    s.text(p(0, 1.5)[0] - 34, p(0, 1.5)[1] + 5, t['twice'], at='end', bold=True)
    s.text(p(1, 2)[0] + 14, p(1, 2)[1] - 8, t['rest'], at='start', bold=True)
    s.text(p(.5, 1)[0] + 18, p(.5, 1)[1] + 6, t['out'], at='start', bold=True)
    return s


def two_steps(lang, t, num):
    s, words = Sheet(700, 220), [[None, pair((0, 1), lang)], [pair((1, 0), lang), None], [None, None]]
    for i, row in enumerate(words):
        x = 40 + i * 226
        stair(s, x, 164, 2, 72, 40)
        for j, word in enumerate(row):
            if word:
                s.cell(x + j * 72 + 6, 164 - (j + 1) * 40 - 30, 60, 26, word, ORANGE if j else BLUE, .28, bold=True)
        s.text(x + 72, 200, t['beats'][i], bold=True)
        if i < 2:
            s.arrow(x + 158, 110, x + 210, 110)
    for j, word in enumerate(t['steps']):
        s.text(40 + 36 + j * 72, 164 - 14 - j * 40 + (0 if j == 0 else 20), word, size=14)
    s.text(40 + 2 * 226 + 72, 60, t['gone'], GREY, italic=True)
    return s


def three_steps(lang, t, num):
    s, v, low = Sheet(700, 210), (5, 7, 4), less(LONG, 2)
    for i in range(4):
        x = 24 + i * 176
        balls = [str(c) if c else None for c in v]
        stair(s, x, 160, 3, 40, 32, balls, r=13)
        s.text(x + 60, 194, [t['at0'], *t['beats'][1:]][i], size=15, bold=True)
        if i < 3:
            s.arrow(x + 128, 140, x + 168, 140)
        v = at(low, v)
    s.text(24 + 3 * 176 + 34, 80, t['gone'], GREY, italic=True)
    return s


def growth(lang, t, num):
    s = Sheet(700, 290)
    p = s.plane(112, 230, 82, (0, 4), (0, 3), unit_y=56, names=(t['k'], t['d']))
    for a, c, colour, word, wide in ((LONG, 2, ORANGE, t['long'], 3), (B, 3, BLUE, t['b'], 0)):
        points = [p(k, v) for k, v in enumerate(vanished(a, c))]
        s.poly(points, stroke=colour, width=2.5 + 2 * wide, closed=False)
        for q in points:
            s.dot(*q, colour, 6 + wide)
        s.text(points[-1][0] + 14, points[-1][1] + 5, word, at='start', size=15)
    s.text(p(3, 2)[0] + 24, p(3, 2)[1] + 28, t['stop'], size=14)
    return s


def turning(lang, t, num):
    s = Sheet(700, 330)
    x0, y0, long = 120, 290, 236
    s.arrow(x0, y0, x0 + 420, y0, BLUE, 3)
    s.text(x0 + 430, y0 + 5, t['line'], at='start', size=15)
    for m in BEATS:
        a, b = walk(m)
        r = hypot(a, b)
        x, y = x0 + long * a / r, y0 - long * b / r
        s.arrow(x0, y0, x, y, ORANGE if m else INK, 3)
        word = t['at0'] if m == 0 else t['one'] if m == 1 else t['after'].format(m)
        s.text(x + 12, y + (0 if m < 10 else 6), word, at='start', size=15)
    s.dot(x0, y0, INK, 4)
    return s


def draw(lang, t, num):
    for i, make in enumerate((two_arrows, parts_of, two_steps, three_steps, growth, turning)):
        make(lang, t, num).save(f'0{i + 1}', lang, t['titles'][i])
    s = Sheet(700, 212)
    s.road(t['road'])
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
