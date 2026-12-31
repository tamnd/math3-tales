"""The six pictures of tale 11.3: thirty boats, the steps of the counter, boards and cloth and a row between them, two antiderivatives, the gap, the map."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from archive import BLUE, GREY, INK, ORANGE, SAND, SOFT, Graph, amount, flow, forked
from sheet import Sheet, both
from sums import DAYS, FIRST, LAST

TEXT = {
    'en': dict(titles=['A sheet with 417 at the left, a sheet with 510 at the right, and thirty paper boats on the river between them',
                       'The curve of the counter from 417 to 425 with four steps of the heights 1.25, 1.75, 2.25 and 2.75',
                       'The flow over four days with low boards, high cloth and a dark row of heights 1.25, 1.75, 2.25, 2.75 between them',
                       'Two parallel curves, one from 0 to 8 and one from 5 to 13',
                       'Left: a curve that rises without a bound on both sides of 0. Right: a curve in two pieces, both climbing, with a break at 0',
                       'A map: a function G with the slope f leads to two facts, they meet in the theorem, and below it are two remarks'],
               first='first sheet', last='last sheet', boats='thirty boats', diff='510 − 417 = 93', days='days', count='Counter (million m³)', fast='How Fast (million m³ a day)', much='How Much (million m³)',
               cloth='cloth: 9', row='the row between: 8', boards='boards: 7', climb='climbs by 8', f='f(x) = 1/x²', g='G(x) = −1/x', gap='the gap',
               road=[('G has the slope f', 'an antiderivative of f'), ('The changes of G', 'in the middle all cancels'), ('Each change', 'is a height of f times a width'), ('Integral of f = G(b) − G(a)', 'boards and cloth leave one number'),
                     ('Another G', 'the same difference'), ('A gap in between', 'the rule says nothing')]),
    'vi': dict(titles=['Bên trái một tờ ghi 417, bên phải một tờ ghi 510, ở giữa là ba mươi chiếc thuyền giấy trên sông',
                       'Đường cong của máy đếm từ 417 đến 425 với bốn bậc cao 1,25, 1,75, 2,25 và 2,75',
                       'Lưu lượng trong bốn ngày, có ván thấp, vải cao, và một hàng màu sẫm ở giữa với các độ cao 1,25, 1,75, 2,25, 2,75',
                       'Hai đường cong song song, một đường từ 0 đến 8, một đường từ 5 đến 13',
                       'Trái: đường cong lên cao không có mức chặn ở hai bên số 0. Phải: đường cong gồm hai mảnh cùng leo lên, bị đứt tại 0',
                       'Bản đồ: hàm số G có độ dốc f dẫn đến hai điều, hai điều gặp nhau trong định lý, bên dưới là hai nhận xét'],
               first='tờ đầu', last='tờ cuối', boats='ba mươi chiếc thuyền', diff='510 − 417 = 93', days='ngày', count='Máy đếm (triệu m³)', fast='Sổ Nhanh (triệu m³ một ngày)', much='Sổ Nhiều (triệu m³)',
               cloth='vải: 9', row='hàng ở giữa: 8', boards='ván: 7', climb='lên thêm 8', f='f(x) = 1/x²', g='G(x) = −1/x', gap='chỗ đứt',
               road=[('G có độ dốc là f', 'một nguyên hàm của f'), ('Các thay đổi của G', 'ở giữa triệt tiêu hết'), ('Mỗi thay đổi', 'một độ cao của f nhân chiều rộng'), ('Tích phân của f = G(b) − G(a)', 'ván và vải chỉ kẹp đúng một số'),
                     ('Một G khác', 'hiệu vẫn như cũ'), ('Có chỗ bị đứt', 'quy tắc không nói gì')]),
}


def paper_boat(s, x, y, u):
    """A folded boat of the size u with the middle of its bottom at (x, y)."""
    s.poly([(x - .62 * u, y - .42 * u), (x + .62 * u, y - .42 * u), (x + .34 * u, y), (x - .34 * u, y)], fill='#fff', stroke=INK, width=1.6)
    s.poly([(x - .3 * u, y - .42 * u), (x, y - .92 * u), (x + .3 * u, y - .42 * u)], fill=SAND, stroke=INK, width=1.6)


def fleet(t, num):
    s = Sheet(700, 300)
    s.poly([(140, 40), (560, 40), (560, 236), (140, 236)], fill=BLUE, opacity=.14)
    for k in range(30):
        i, j = k % 10, k // 10
        paper_boat(s, 172 + 38 * i + 6 * (j % 2), 96 + 56 * j + (5 if i % 2 else 0), 30)
    for x, n, w in ((66, FIRST, t['first']), (634, LAST, t['last'])):
        s.rect(x - 48, 74, 96, 122, '#fff', INK)
        s.text(x, 145, num(n), size=26, bold=True, colour=ORANGE)
        s.text(x, 222, w, size=15)
    s.text(350, 26, t['boats'], bold=True)
    s.text(350, 272, t['diff'], bold=True, size=19)
    return s


def steps(t, num):
    s = Sheet(700, 344)
    g = Graph(s, 80, 290, 126, 29, (0, 4), (0, 8), (t['days'], t['count']), num, range(5), ())
    for d, before, after, diff, _ in DAYS:
        a, b = g.at(d - 1, before - FIRST), g.at(d, after - FIRST)
        s.line(*a, b[0], a[1], GREY, 1.6)
        s.line(b[0], a[1], *b, INK, 3)
        s.text(b[0] + 9, (a[1] + b[1]) / 2 + 5, num(float(diff)), at='start', bold=True)
        s.text(b[0] - 12, b[1] - 9, num(float(after)), SOFT, at='end', size=15)
    s.text(g.at(0, 0)[0] - 10, g.at(0, 0)[1] - 4, num(FIRST), SOFT, at='end', size=15)
    g.curve(amount, 0, 4, ORANGE)
    for x in range(5):
        g.dot(x, amount(x))
    x = g.at(4, 0)[0] + 74
    s.size(x, g.at(0, 0)[1], x, g.at(0, 8)[1], '8')
    return s


def rows(t, num):
    s = Sheet(700, 340)
    g = Graph(s, 80, 286, 104, 76, (0, 4), (0, 3), ('', t['fast']), num, range(5), range(4))
    s.text(g.at(4, 0)[0] + 26, g.at(0, 0)[1] + 5, t['days'], at='start', size=15)
    for d in range(4):
        x1, x2 = g.at(d, 0)[0], g.at(d + 1, 0)[0]
        s.rect(x1, g.at(0, flow(d))[1], x2 - x1, float(flow(d)) * 76, SAND, GREY, width=1.2)
        s.poly([g.at(d, flow(d)), g.at(d, flow(d + 1)), g.at(d + 1, flow(d + 1)), g.at(d + 1, flow(d))], fill=BLUE, opacity=.16)
        s.line(*g.at(d, flow(d + 1)), *g.at(d + 1, flow(d + 1)), BLUE, 1.8, '6 4')
        s.line(*g.at(d, DAYS[d][4]), *g.at(d + 1, DAYS[d][4]), INK, 4)
    g.curve(flow, 0, 4)
    for d in range(4):
        s.text(g.at(d, 0)[0] + 5, g.at(0, DAYS[d][4])[1] - 4, num(float(DAYS[d][4])), at='start', bold=True, size=14)
    y = 74
    for words, colour, kind in ((t['cloth'], BLUE, '6 4'), (t['row'], INK, ''), (t['boards'], None, '')):
        if colour:
            s.line(518, y - 5, 542, y - 5, colour, 4 if colour == INK else 1.8, kind)
        else:
            s.rect(518, y - 14, 24, 16, SAND, GREY, width=1.2)
        s.text(550, y, words, at='start', size=15)
        y += 34
    return s


def family(t, num):
    s = Sheet(700, 370)
    s.text(80 + 116 * 3.5, 307, t['days'], size=15)
    g = Graph(s, 80, 316, 116, 20, (0, 4), (0, 13), ('', t['much']), num, range(5), (0, 5, 8, 13))
    for up, colour in ((0, ORANGE), (5, INK)):
        g.curve(lambda x, up=up: amount(x) + up, 0, 4, colour)
        g.dot(0, up, colour)
        g.dot(4, 8 + up, colour)
        x = g.at(4, 0)[0] + (22 if up == 0 else 46)
        s.arrow(x, g.at(0, up)[1] - (14 if up == 0 else 0), x, g.at(0, 8 + up)[1], colour, 2.4)
    s.text(g.at(4, 0)[0] + 58, g.at(0, 8)[1], t['climb'], at='start', bold=True)
    return s


def gap(t, num):
    s = Sheet(700, 330)
    a = Graph(s, 176, 276, 130, 24, (-1, 1), (0, 9), ('x', ''), num, (-1, 0, 1), (1, 4, 9))
    for u, v in ((-1, -1 / 3), (1 / 3, 1)):
        a.curve(lambda x: 1 / x**2, u, v)
    s.line(*a.at(0, 0), *a.at(0, 9.6), GREY, 1.6, '4 5')
    s.text(a.at(0, 0)[0], 34, t['f'], bold=True)
    b = Graph(s, 520, 154, 130, 24, (-1, 1), (-4, 4), ('x', ''), num, (-1, 1), (-4, -1, 1, 4))
    for u, v in ((-1, -1 / 4), (1 / 4, 1)):
        b.curve(lambda x: -1 / x, u, v, ORANGE)
    b.dot(-1, 1)
    b.dot(1, -1)
    s.line(*b.at(0, -4.4), *b.at(0, 4.2), GREY, 1.6, '4 5')
    s.text(b.at(0, 0)[0], 34, t['g'], bold=True)
    s.text(b.at(0, 0)[0] + 10, b.at(0, 1.7)[1], t['gap'], at='start', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 424)
    boxes = [(350, 14, *t['road'][0]), (176, 122, *t['road'][1]), (524, 122, *t['road'][2]), (350, 230, *t['road'][3]), (176, 342, *t['road'][4]), (524, 342, *t['road'][5])]
    forked(s, boxes, [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (3, 5)], w=264)
    return s


PICTURES = [fleet, steps, rows, family, gap, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
