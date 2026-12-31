"""The six pictures of N1 14.5, drawn from the layers in sums.py."""
import runpy
from math import pi, sin
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import budget, hill, spent

yard = runpy.run_path(str(Path(__file__).parent.parent / 'yard.py'))
frame, fork, hole, key = yard['frame'], yard['fork'], yard['hole'], yard['key']
COLOURS = (GREY, BLUE, ORANGE, INK)

TEXT = {
    'en': dict(
        place='place x (m)', height='height (cm)', change='change (cm)', day='evening {}', used='used after evening 5', rest='still to come', less='less than 2 cm', five='after evening 5', plan='the plan',
        whole='the whole board', piece='from 0 to 0.9', layer='layer {}', ceiling='budget 1 for each layer', small='budget',
        weight='weight of the left half (kg)', none='0',
        titles=['Four waves with 1, 2, 3 and 4 arches up and down. The heights of the arches are 10, 2.5, 1.11 and 0.625 centimetres',
                'A bar made of the budgets 10, 2.5, 1.11, 0.625 and 0.4, and after it a short piece for all later evenings',
                'The curve of the hill after five evenings with a strip of 2 centimetres above and below. The curve of the plan lies in the strip',
                'Bars for the weights of the layers 1 to 7: 3.183, 0, 0.118, 0, 0.025, 0, 0.009',
                'Left: the curves of x to the powers 1, 3, 10 and 40 up to 1, all come to the ceiling 1. Right: the same curves up to 0.9, with smaller and smaller end heights',
                'A map: one number for each layer, then the question if the budget has a total. With a total: no jump, weigh layer by layer. Without a total: the test is silent. The slopes need a budget of their own'],
        road=[('One number per layer', 'the same for all places'), ('It has a total', 'uniform convergence'), ('It has no total', 'the test is silent'), ('No jump', 'and weigh by layers'), ('Slopes?', 'a budget of their own'),
              ('Look more closely', 'it can go well or badly')]),
    'vi': dict(
        place='vị trí x (m)', height='độ cao (cm)', change='thay đổi (cm)', day='tối {}', used='đã dùng sau tối thứ 5', rest='còn lại', less='chưa đến 2 cm', five='sau tối thứ 5', plan='bản vẽ',
        whole='cả tấm ván', piece='từ 0 đến 0,9', layer='lớp {}', ceiling='lớp nào cũng cần ngân sách 1', small='ngân sách',
        weight='cân nặng nửa bên trái (kg)', none='0',
        titles=['Bốn đường sóng có 1, 2, 3 và 4 nhịp lên xuống. Độ cao của các nhịp là 10, 2,5, 1,11 và 0,625 xentimét',
                'Một thanh ghép từ các ngân sách 10, 2,5, 1,11, 0,625 và 0,4, sau đó là một khúc ngắn cho tất cả các tối về sau',
                'Đường cong của ngọn đồi sau năm tối, cùng một dải rộng 2 xentimét ở trên và ở dưới. Đường của bản vẽ nằm trong dải',
                'Các cột cân nặng của lớp 1 đến lớp 7: 3,183, 0, 0,118, 0, 0,025, 0, 0,009',
                'Bên trái: các đường x mũ 1, 3, 10 và 40 đến chỗ 1, đường nào cũng chạm trần 1. Bên phải: vẫn các đường ấy nhưng chỉ đến 0,9, độ cao cuối nhỏ dần',
                'Sơ đồ: mỗi lớp một con số, rồi hỏi ngân sách có tổng không. Có tổng: không có bước nhảy, cân được từng lớp. Không có tổng: tiêu chuẩn im lặng. Độ dốc cần ngân sách riêng'],
        road=[('Mỗi lớp một con số', 'chung cho mọi chỗ'), ('Có tổng', 'hội tụ đều'), ('Không có tổng', 'tiêu chuẩn im lặng'), ('Không có bước nhảy', 'cân được từng lớp'), ('Còn độ dốc?', 'cần ngân sách riêng'),
              ('Phải xem kỹ hơn', 'có thể tốt, có thể hỏng')]),
}


def layers(t, num):
    s = Sheet(700, 370)
    at = frame(s, (70, 50, 460, 250), (0, .25, .5, .75, 1), (-10, -5, 0, 5, 10), t['place'], t['change'], num)
    for n, colour in zip((1, 2, 3, 4), COLOURS, strict=True):
        s.curve([at(i / 300, 10 / n**2 * sin(2 * pi * n * i / 300)) for i in range(301)], colour, 2.8)
    key(s, 560, 110, [(t['day'].format(n), c) for n, c in zip((1, 2, 3, 4), COLOURS, strict=True)])
    return s


def bar(t, num):
    s = Sheet(700, 230)
    x, scale, y = 30, 37.5, 90
    for n in range(1, 6):
        w = float(budget(n)) * scale
        s.rect(x, y, w, 56, BLUE, INK, 1.6, opacity=.12 + .1 * n)
        if n < 4:
            s.text(x + w / 2, y + 34, num(float(budget(n))), size=15)
        x += w
    assert abs(x - 30 - float(spent(5)) * scale) < 1e-6
    s.rect(x, y, 2 * scale, 56, 'none', ORANGE, 2.4)
    s.line(30, y + 74, x - 3, y + 74, INK, 1.6)
    s.text((30 + x) / 2, y + 98, t['used'], size=15, bold=True)
    s.text(x + scale, y - 34, t['rest'], ORANGE, size=15, bold=True)
    s.text(x + scale, y - 13, t['less'], ORANGE, size=14)
    s.text(30 + 5 * scale, y - 14, t['day'].format(1), size=14)
    s.text(30 + 11.25 * scale, y - 14, t['day'].format(2), size=14)
    return s


def strip(t, num):
    s = Sheet(700, 370)
    at = frame(s, (70, 50, 460, 250), (0, .25, .5, .75, 1), (-12, -6, 0, 6, 12), t['place'], t['height'], num)
    xs = [i / 200 for i in range(201)]
    s.poly([at(x, hill(5, x) + 2) for x in xs] + [at(x, hill(5, x) - 2) for x in reversed(xs)], BLUE, 'none', opacity=.18)
    s.curve([at(x, hill(5, x)) for x in xs], BLUE, 2.8)
    s.curve([at(x, hill(400, x)) for x in xs], INK, 2.4)
    key(s, 552, 110, [(t['five'], BLUE), (t['plan'], INK)])
    return s


def weigh(t, num):
    s = Sheet(700, 300)
    s.text(60, 30, t['weight'], at='start', size=15, bold=True)
    s.line(60, 240, 640, 240, GREY, 1.6)
    for n in range(1, 8):
        x, w = 24 + 78 * n, 10 / (pi * n**3) if n % 2 else 0
        if w:
            s.rect(x - 20, 240 - 56 * w, 40, 56 * w, ORANGE, INK, 1.4, opacity=.4)
        s.text(x, 240 - 56 * w - 8, num(w, 3) if w else '0', size=15)
        s.text(x, 264, t['layer'].format(n), '#666', size=14)
    return s


def powers(t, num):
    s = Sheet(700, 330)
    for x0, end, words, foot in ((60, 1, t['whole'], t['ceiling']), (400, .9, t['piece'], None)):
        s.text(x0 + 125, 24, words, bold=True)
        at = frame(s, (x0, 60, 250, 190), (0, .25, .5, .75, 1), (0, .5, 1), t['place'], '', num)
        for n, colour in zip((1, 3, 10, 40), COLOURS, strict=True):
            s.curve([at(end * i / 200, (end * i / 200)**n) for i in range(201)], colour, 2.8)
            if end < 1:
                s.dot(*at(.9, .9**n), colour, 5)
        if foot:
            s.line(*at(0, 1), *at(1, 1), INK, 2, '7 5')
            hole(s, *at(1, 1), INK, 5)
            s.text(at(.5, 0)[0], at(0, 1)[1] - 10, foot, size=14)
        key(s, x0 + 14, 92, [(f'k = {n}', c) for n, c in zip((1, 3, 10, 40), COLOURS, strict=True)], 20)
    return s


def road(t, num):
    s = Sheet(700, 266)
    r = t['road']
    fork(s, [(0, 1, *r[0]), (1, .5, *r[1]), (1, 2, *r[2]), (2, 0, *r[3]), (2, 1, *r[4]), (2, 2, *r[5])], [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5)], down=88)
    return s


PICTURES = [layers, bar, strip, weigh, powers, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
