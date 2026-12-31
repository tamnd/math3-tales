"""The six pictures of P1 9.3."""
import runpy
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import EVEN, QUINCE, SHRINK, ended, value

ONE = runpy.run_path(str(Path(__file__).parent.with_name('01-gf-pgf') / 'figs.py'))
TEXT = {
    'en': dict(
        book='the family book', ribbon='the black ribbon', blank='empty', page=['page 1', 'page 2', 'page 3', 'page 4', 'page 5'],
        line='height = s', curve='G(s)', first='first meeting', second='second meeting', names=['Shrinking, mean 0.75', 'Level, mean 1', 'Quince, mean 1.25'],
        count='names on the last page', chance='chance that the name ends',
        road=[('The model', '0, 1 or 2 children'), ('Ask the children', 'one line for each child'), ('A machine', 'one page more: G(q)'),
              ('The staircase', 'from 0 upwards'), ('First meeting', 'the chance of the end'), ('Mean and 1', 'at most 1: a sure end')],
        titles=['The archivist, Alice and Oliver at a table with an open book. Oliver holds a black ribbon',
                'A tree on four pages: Augustus, then Barnaby and Mary Lou, then Ada and Ben, then Clement, Dora and Ellis. The fifth page is empty',
                'The curve of G and the slanted line. A staircase from 0 climbs between them to the first meeting at one half. The second meeting is at 1',
                'Three small graphs. The first two curves stay above the line until 1, the third one crosses it at one half',
                'Four bars with the heights one half, one quarter, one eighth and one sixteenth',
                'Six boxes: the model, ask the children, a machine, the staircase, first meeting, mean and 1']),
    'vi': dict(
        book='cuốn gia phả', ribbon='dải ruy băng đen', blank='để trắng', page=['trang 1', 'trang 2', 'trang 3', 'trang 4', 'trang 5'],
        line='độ cao = s', curve='G(s)', first='chỗ gặp đầu tiên', second='chỗ gặp thứ hai', names=['Thưa dần, kỳ vọng 0,75', 'Ngang bằng, kỳ vọng 1', 'Quince, kỳ vọng 1,25'],
        count='số tên ở trang cuối', chance='xác suất dòng họ tắt',
        road=[('Mô hình', '0, 1 hoặc 2 con'), ('Hỏi những đứa con', 'mỗi người con một nhánh'), ('Một cỗ máy', 'thêm một trang: G(q)'),
              ('Cầu thang', 'đi lên từ số 0'), ('Chỗ gặp đầu tiên', 'xác suất dòng họ tắt'), ('Kỳ vọng và số 1', 'không quá 1: chắc chắn tắt')],
        titles=['Ông giữ kho, Alice và Oliver bên bàn có cuốn sách mở. Oliver cầm một dải ruy băng đen',
                'Cây gia đình trên bốn trang: Augustus, rồi Barnaby và Mary Lou, rồi Ada và Ben, rồi Clement, Dora và Ellis. Trang thứ năm để trắng',
                'Đường cong của G và đường thẳng chéo. Cầu thang từ 0 leo lên giữa hai đường, tới chỗ gặp đầu tiên tại một phần hai. Chỗ gặp thứ hai tại 1',
                'Ba đồ thị nhỏ. Hai đường cong đầu ở phía trên đường thẳng cho đến 1, đường thứ ba cắt đường thẳng tại một phần hai',
                'Bốn cột cao một phần hai, một phần tư, một phần tám và một phần mười sáu',
                'Sáu ô: mô hình, hỏi những đứa con, một cỗ máy, cầu thang, chỗ gặp đầu tiên, kỳ vọng và số 1']),
}


def graph(s, q, law, colour=BLUE):
    """The curve of a hanger and the slanted line between 0 and 1."""
    s.line(*q(0, 0), *q(1, 1), GREY, 2)
    s.curve([q(i / 60, float(value(law, i / 60))) for i in range(61)], colour, 3)


def draw(lang, t, num):
    names = iter(t['titles'])

    s = Sheet(700, 310)
    s.rect(0, 0, 700, 270, '#f1efe8')
    s.rect(0, 270, 700, 40, '#d9d2c2')
    s.add(kit.person(ONE['ARCHIVIST'], 190, 272, 1.05, 1))
    s.add(kit.person('alice', 480, 272, .95, -1), kit.person('oliver', 560, 272, .95, -1, 10))
    s.path('M522 196q-16 26 -4 44q10 14 -2 32', stroke=INK, width=7)
    s.rect(226, 206, 214, 12, '#8a6a42', INK, 2)
    s.rect(244, 218, 12, 52, '#8a6a42', INK, 2)
    s.rect(410, 218, 12, 52, '#8a6a42', INK, 2)
    s.poly([(262, 202), (333, 206), (333, 128), (262, 120)], '#fff', INK, 2)
    s.poly([(404, 202), (333, 206), (333, 128), (404, 120)], '#fff', INK, 2)
    for i in range(3):
        s.line(276, 144 + 16 * i, 318, 148 + 16 * i, GREY, 3)
    s.text(368, 170, t['blank'], GREY, size=14, italic=True)
    s.text(333, 98, t['book'], size=15)
    s.text(600, 118, t['ribbon'], size=15)
    s.save('01', lang, next(names))

    s = Sheet(700, 400)
    for i, page in enumerate(t['page']):
        s.rect(10, 10 + 77 * i, 680, 70, SAND if i < 4 else '#fff', GREY, 1.2, r=5)
        s.text(24, 51 + 77 * i, page, GREY, at='start', size=15)
    place = {'Augustus': (390, 0), 'Barnaby': (230, 1), 'Mary Lou': (510, 1), 'Ada': (390, 2), 'Ben': (600, 2), 'Clement': (390, 3), 'Dora': (540, 3), 'Ellis': (645, 3)}
    for a, b in (('Augustus', 'Barnaby'), ('Augustus', 'Mary Lou'), ('Mary Lou', 'Ada'), ('Mary Lou', 'Ben'), ('Ada', 'Clement'), ('Ben', 'Dora'), ('Ben', 'Ellis')):
        (x1, i), (x2, j) = place[a], place[b]
        s.line(x1, 45 + 77 * i + 16, x2, 45 + 77 * j - 16, INK, 2)
    for name, (x, i) in place.items():
        half = 6 + 5 * len(name)
        s.rect(x - half, 45 + 77 * i - 16, 2 * half, 32, '#fff', ORANGE if i == 3 else BLUE, 2.2, r=6)
        s.text(x, 45 + 77 * i + 5.5, name, bold=True, size=15)
    s.text(390, 45 + 77 * 4 + 5, t['blank'], GREY, italic=True, size=15)
    s.save('02', lang, next(names))

    s = Sheet(700, 520)
    q = s.plane(110, 470, 420, (0, 1), (0, 1), grid=False, numbers=False, names=('s', ''))
    for v in (.25, .5, .75, 1):
        s.line(*q(v, 0), *q(v, 1), PALE, 1)
        s.line(*q(0, v), *q(1, v), PALE, 1)
        s.text(q(v, 0)[0], 490, num(v), GREY, size=14)
        if v != .25:
            s.text(100, q(0, v)[1] + 5, num(v), GREY, at='end', size=14)
    s.text(100, 490, '0', GREY, at='end', size=14)
    graph(s, q, QUINCE)
    q1, q2, q3 = (float(v) for v in ended(QUINCE, 3))
    s.text(100, q(0, q1)[1] + 5, f'q₁ = {num(.25)}', at='end', bold=True, size=15)
    for a, b, word in ((q1, q2, 'q₂'), (q2, q3, 'q₃')):
        s.line(*q(0, b), *q(a, b), INK, 1.2, '4 4')
        s.text(100, q(0, b)[1] + 5, word, at='end', bold=True, size=15)
    x = y = 0.
    for v in map(float, ended(QUINCE, 14)):
        s.line(*q(x, y), *q(x, v), ORANGE, 2.5)
        s.line(*q(x, v), *q(v, v), ORANGE, 2.5)

        x = y = v
    for v in (.5, 1):
        s.dot(*q(v, v), INK, 7)
    s.text(q(.5, 0)[0] + 16, q(0, .5)[1] + 22, t['first'], at='start', bold=True)
    s.text(q(1, 0)[0] + 14, q(0, 1)[1] + 6, t['second'], at='start', bold=True)
    s.arrow(330, 112, q(.76, 0)[0] - 2, q(0, .76)[1] - 1, GREY, 1.5, head=8)
    s.text(322, 112, t['line'], at='end', size=15)
    s.arrow(556, 250, q(.76, 0)[0] + 2, q(0, float(value(QUINCE, .76)))[1] + 2, BLUE, 1.5, head=8)
    s.text(562, 260, t['curve'], at='start', size=15)
    s.save('03', lang, next(names))

    s = Sheet(700, 270)
    for i, (law, meet) in enumerate(((SHRINK, (1,)), (EVEN, (1,)), (QUINCE, (.5, 1)))):
        q = s.plane(36 + 232 * i, 214, 170, (0, 1), (0, 1), grid=False, numbers=False)
        graph(s, q, law)
        for v in meet:
            s.dot(*q(v, v), ORANGE, 6)
        s.text(q(1, 0)[0], 233, '1', GREY, size=14)
        s.text(q(0, 0)[0] - 8, 233, '0', GREY, size=14)
        s.text(q(.5, 0)[0], 256, t['names'][i], bold=True, size=15)
    s.save('04', lang, next(names))

    s = Sheet(700, 290)
    s.line(110, 230, 620, 230, GREY, 1.5)
    for i in range(1, 5):
        x, v = 110 + 116 * (i - .4), .5 ** i
        s.rect(x - 34, 230 - 310 * v, 68, 310 * v, ORANGE if i == 3 else BLUE, opacity=.85)
        s.text(x, 230 - 310 * v - 9, f'1/{2 ** i}', bold=True)
        s.text(x, 252, i)
    s.text(365, 278, t['count'], size=15)
    s.text(60, 26, t['chance'], at='start', size=15)
    s.save('05', lang, next(names))

    s = Sheet(700, 214)
    s.road(t['road'], w=204)
    s.save('06', lang, next(names))


if __name__ == '__main__':
    both(draw, TEXT)
