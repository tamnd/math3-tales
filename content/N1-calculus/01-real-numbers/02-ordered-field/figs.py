import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both

ROPE = '#8a5a2b'

TEXT = {
    'en': dict(
        groups=['Adding', 'Multiplying', 'Both', 'Order'],
        boards=['any order', '+ 0', '− x', 'any order', '· 1', '1/x', 'brackets', '<, = or >', 'x < y < z', '+ z', '· z > 0'],
        turn='turn about 0', winch='the winch', start='start',
        light=['off', 'on', 'off'], press='press', sums=['0 + 0 = 0', '0 + 1 = 1', '1 + 1 = 0'],
        dist='distance 5', way='the straight way: 1.4', stops=['stop at 0.7', 'stop at 1.5', 'stop at −0.2'], costs=['1.4', '1.6 = 1.4 + 2 · 0.1', '1.8 = 1.4 + 2 · 0.2'],
        first='first movement x', second='second movement y', both='together x + y',
        near='less than r away', far='too far',
        steps=[('The bill', 'the way back costs too'), ('The boards', 'eleven rules'), ('The minus', 'it turns the order'),
               ('The size', '|x| has no direction'), ('The detour', '|x + y| ≤ |x| + |y|'), ('The empty nail', 'the hole is still there')],
        titles=['Twelve nails in two rows, eleven with a small board and the last one with a cap',
                'The numbers 2 and 3 to the right of 0 and their reflections -2 and -3 to the left',
                'A lamp that is off, then on after one press, then off again after another, with the three sums of 0 and 1',
                'The marks -2, 0 and 3 on a line, with the sizes 2 and 3 and the distance 5',
                'The straight way from 0 to 1.4 and three ways with a stop at 0.7, at 1.5 and at -0.2',
                'Three lines with the pieces from -1.5 to 1.5, from -0.1 to 0.1 and from -1.6 to 1.6, and the movements in them',
                'A line with the point c in the middle of a window from c - r to c + r',
                'The steps of the tale in six boxes']),
    'vi': dict(
        groups=['Cộng', 'Nhân', 'Cả hai', 'Thứ tự'],
        boards=['đổi chỗ', '+ 0', '− x', 'đổi chỗ', '· 1', '1/x', 'phá ngoặc', '<, = hay >', 'x < y < z', '+ z', '· z > 0'],
        turn='xoay quanh 0', winch='trục quay', start='xuất phát',
        light=['tắt', 'sáng', 'tắt'], press='bấm', sums=['0 + 0 = 0', '0 + 1 = 1', '1 + 1 = 0'],
        dist='khoảng cách 5', way='đi thẳng: 1,4', stops=['dừng ở 0,7', 'dừng ở 1,5', 'dừng ở −0,2'], costs=['1,4', '1,6 = 1,4 + 2 · 0,1', '1,8 = 1,4 + 2 · 0,2'],
        first='lần di chuyển đầu x', second='lần di chuyển sau y', both='cộng lại x + y',
        near='cách c chưa tới r', far='quá xa',
        steps=[('Tờ hóa đơn', 'đi lui cũng tốn tiền'), ('Các tấm bảng', 'mười một quy tắc'), ('Dấu trừ', 'làm thứ tự đổi chiều'),
               ('Độ lớn', '|x| không có chiều'), ('Đường vòng', '|x + y| ≤ |x| + |y|'), ('Chiếc đinh trống', 'cái lỗ vẫn còn đó')],
        titles=['Mười hai chiếc đinh xếp hai hàng, mười một chiếc treo bảng, chiếc cuối treo cái mũ',
                'Các số 2 và 3 ở bên phải số 0 và bóng của chúng, -2 và -3, ở bên trái',
                'Ngọn đèn đang tắt, bấm một lần thì sáng, bấm lần nữa thì tắt, kèm ba phép cộng của 0 và 1',
                'Các vạch -2, 0 và 3 trên một đường thẳng, với hai độ lớn 2, 3 và khoảng cách 5',
                'Đường thẳng từ 0 đến 1,4 và ba đường có chỗ dừng ở 0,7, ở 1,5 và ở -0,2',
                'Ba đường thẳng với các đoạn từ -1,5 đến 1,5, từ -0,1 đến 0,1 và từ -1,6 đến 1,6, cùng các lần di chuyển nằm trong đó',
                'Một đường thẳng với điểm c ở giữa ô cửa từ c - r đến c + r',
                'Sáu ô ghi lại các bước của câu chuyện']),
}


def nails(t, num):
    s = Sheet(700, 268)
    s.rect(10, 10, 680, 248, '#f6f1e6', '#c9b48d', 2, 8)
    colour = [BLUE] * 3 + [ORANGE] * 3 + ['#6c8a4a'] + ['#7a5aa0'] * 4
    group = [0] * 3 + [1] * 3 + [2] + [3] * 4
    for i in range(12):
        x, y = 68 + (i % 6) * 113, 40 + i // 6 * 112
        if i < 11:
            s.line(x, y, x - 26, y + 22, GREY, 1.2)
            s.line(x, y, x + 26, y + 22, GREY, 1.2)
            s.rect(x - 50, y + 22, 100, 60, '#fff', colour[i], 2, 5)
            s.text(x, y + 44, t['groups'][group[i]], colour[i], size=14)
            s.text(x, y + 69, t['boards'][i], bold=True, size=15)
        else:
            s.path(f'M{x - 27} {y + 30}q0 -28 26 -28q26 0 26 28z', fill='#2f6f8f')
            s.path(f'M{x + 20} {y + 30}q22 0 26 8h-73v-8z', fill='#1f4f6a')
            s.text(x, y + 69, '?', '#a8492e', bold=True, size=24)
        s.dot(x, y, INK, 4)
    return s


def mirror(t, num):
    s = Sheet(700, 230)
    y, u = 120, 96

    def at(v):
        return 350 + v * u
    s.rect(0, 0, 350, 230, '#dcebf0', opacity=.8)
    s.line(20, y, 680, y, ROPE, 5)
    for v in range(-3, 4):
        s.line(at(v), y - 9, at(v), y + 9, INK, 3)
        s.text(at(v), y + 32, str(v).replace('-', '−'), {2: '#1f4f7a', 3: '#a8492e'}.get(abs(v), INK), bold=True, size=18)
    for v, c in ((2, BLUE), (3, ORANGE)):
        n = 40
        h = 26 + 24 * (v - 1)
        points = [(at(v * (1 - 2 * i / n)), y - 14 - 4 * h * i / n * (1 - i / n)) for i in range(n + 1)]
        s.curve(points[:-1], c, 2)
        s.arrow(*points[-2], at(-v), y - 13, c, 2, head=9)
    s.line(350, y - 96, 350, y + 14, GREY, 1.5, '5 4')
    s.text(350, 18, t['turn'], size=15)
    s.text(at(2.5), y + 68, '2 < 3', bold=True, size=20)
    s.text(at(-2.5), y + 68, '−3 < −2', bold=True, size=20)
    return s


def lamp(t, num):
    s = Sheet(700, 250)
    for i, on in enumerate((False, True, False)):
        x = 110 + i * 240
        s.line(x, 10, x, 40, INK, 3)
        s.path(f'M{x - 26} 66q4 -26 26 -26q22 0 26 26z', fill='#6b5b8c')
        if on:
            s.poly([(x - 22, 68), (x + 22, 68), (x + 66, 150), (x - 66, 150)], fill='#f5d35c', opacity=.45)
        s.dot(x, 72, '#f0b429' if on else '#c9c9c9', 11)
        s.text(x, 142, t['light'][i], bold=True, size=18)
        s.text(x, 176, '1' if on else '0', '#a8492e' if on else '#1f4f7a', size=22, bold=True)
        if i < 2:
            s.arrow(x + 82, 90, x + 158, 90, INK, 2.5)
            s.text(x + 120, 78, t['press'], size=15)
            s.text(x + 120, 116, '+ 1', bold=True)
    for i, w in enumerate(t['sums']):
        s.cell(110 + i * 170 - 10, 200, 150, 38, w, BLUE if i < 2 else ORANGE, .2, bold=i == 2)
    return s


def distance(t, num):
    s = Sheet(700, 210)
    y, u = 92, 100

    def at(v):
        return 290 + v * u
    s.line(20, y, 680, y, ROPE, 5)
    for v in range(-2, 4):
        s.line(at(v), y - 9, at(v), y + 9, INK, 3)
        s.text(at(v), y + 32, str(v).replace('-', '−'), bold=v in (-2, 0, 3), size=17)
    s.line(at(-2), y - 26, at(0) - 3, y - 26, BLUE, 6)
    s.line(at(0) + 3, y - 26, at(3), y - 26, ORANGE, 6)
    s.text(at(-1), y - 42, '|−2| = 2', '#1f4f7a', bold=True)
    s.text(at(1.5), y - 42, '|3| = 3', '#a8492e', bold=True)
    s.size(at(-2), y + 56, at(3), y + 56, t['dist'])
    return s


def detours(t, num):
    s = Sheet(700, 350)
    u = 250

    def at(v):
        return 250 + v * u
    s.line(at(-.32), 42, at(1.62), 42, ROPE, 5)
    for v, w in ((-.2, num(-.2)), (0, '0'), (.7, num(.7)), (1.4, num(1.4)), (1.5, num(1.5))):
        s.line(at(v), 33, at(v), 51, INK, 3)
        s.text(at(v) + (-8 if v == 1.4 else 12 if v == 1.5 else 0), 24, w, bold=True)
    s.arrow(at(0), 78, at(1.4), 78, GREY, 3)
    s.text(at(.7), 100, t['way'], GREY, size=15)
    for v in (0, 1.4):
        s.line(at(v), 56, at(v), 336, PALE, 1.5)
    for i, z in enumerate((.7, 1.5, -.2)):
        y = 136 + i * 74
        s.text(12, y + 2, t['stops'][i], at='start', bold=True, size=15)
        a, b = at(0), at(z)
        s.arrow(a, y - 8, b, y - 8, BLUE, 4)
        s.arrow(b, y + 8, at(1.4), y + 8, ORANGE, 4)
        s.dot(b, y, INK, 5)
        s.text(at(.7), y + 32, t['costs'][i], bold=True)
    return s


def caught(t, num):
    s = Sheet(700, 330)
    u = 140

    def at(v):
        return 440 + v * u
    rows = [(1.5, 1.5, 'first', BLUE), (.1, -.1, 'second', ORANGE), (1.6, 1.4, 'both', '#6c8a4a')]
    s.line(at(0), 30, at(0), 306, GREY, 1.5, '5 4')
    s.text(at(0), 22, '0', GREY)
    for i, (size, v, key, c) in enumerate(rows):
        y = 78 + i * 98
        s.text(14, y + 6, t[key], at='start', bold=True, size=15)
        s.line(at(-1.7), y, at(1.7), y, PALE, 3)
        s.rect(at(-size), y - 14, 2 * size * u, 28, c, opacity=.25)
        for e in (-size, size):
            s.line(at(e), y - 18, at(e), y + 18, c, 3)
        left, right = at(-size), at(size)
        s.text(left - (12 if size == .1 else 0), y + 42, num(-size), size=15)
        s.text(right + (12 if size == .1 else 0), y + 42, num(size), size=15)
        s.arrow(at(0), y, at(v), y, INK, 3)
        if i == 1:
            s.text(at(0) - 22, y - 26, num(v), bold=True)
        else:
            s.text(at(v / 2), y - 22, num(v), bold=True)
    return s


def window(t, num):
    s = Sheet(700, 190)
    y = 88
    s.line(20, y, 680, y, ROPE, 5)
    s.rect(200, y - 40, 300, 80, BLUE, opacity=.18)
    for x, w in ((200, 'c − r'), (350, 'c'), (500, 'c + r')):
        s.line(x, y - (40 if x != 350 else 10), x, y + (40 if x != 350 else 10), INK if x == 350 else BLUE, 3)
        s.text(x, y + 64, w, bold=True, size=18)
    s.dot(430, y, ORANGE, 7)
    s.text(430, y + 28, 'x', '#a8492e', bold=True, size=18)
    s.size(350, y - 16, 430, y - 16)
    s.text(390, y - 24, '|x − c|', size=15)
    s.text(350, 34, t['near'], '#1f4f7a')
    s.text(100, 66, t['far'], GREY)
    s.text(600, 66, t['far'], GREY)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['steps'])
    return s


PICTURES = [nails, mirror, lamp, distance, detours, caught, window, road]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
