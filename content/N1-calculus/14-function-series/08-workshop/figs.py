"""The four pictures of the workshop of N1 Chapter 14, drawn from sums.py."""
import runpy
from fractions import Fraction as F
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import BOARDS, bend, hill, shine

yard = runpy.run_path(str(Path(__file__).parent.parent / 'yard.py'))
frame, hole, key = yard['frame'], yard['hole'], yard['key']

TEXT = {
    'en': dict(
        boards=['the cliff', 'the gorge', 'the mole', 'the short board'], day='day {}', plan='the plan', x='x (m)', shine='x', goal='1/(1 − x)', height='height',
        titles=['Four small graphs with the models of days 1, 3 and 10 and the plan: the cliff, the gorge, the mole and the short board',
                'Three handles joined by two lines, and three more lines that touch a round curve at the parts one quarter, one half and three quarters',
                'A hill of 16 straight pieces on squared paper, and below it the lines of rounds 1, 2 and 3',
                'The models of days 2, 5 and 10 follow the curve 1/(1 − x) between −1 and 1 and leave it outside']),
    'vi': dict(
        boards=['vách đá', 'hẻm núi', 'chuột chũi', 'ván ngắn'], day='ngày {}', plan='bản vẽ', x='x (m)', shine='x', goal='1/(1 − x)', height='độ cao',
        titles=['Bốn đồ thị nhỏ có mô hình của ngày 1, 3, 10 và bản vẽ: vách đá, hẻm núi, chuột chũi và ván ngắn',
                'Ba tay cầm nối bằng hai đoạn thẳng, và ba đoạn nữa chạm vào một đường cong tròn tại các phần một phần tư, một phần hai và ba phần tư',
                'Một ngọn đồi gồm 16 đoạn thẳng trên giấy kẻ ô, phía dưới là các đường của lượt 1, 2 và 3',
                'Các mô hình của ngày 2, 5 và 10 đi theo đường 1/(1 − x) giữa −1 và 1, ra ngoài thì rời xa']),
}


def boards(t, num):
    s = Sheet(700, 440)
    for i, (f, plan, a, b) in enumerate(BOARDS):
        x0, y0 = 50 + 300 * (i % 2), 44 + 210 * (i // 2)
        s.text(x0 + 105, y0 - 16, t['boards'][i], bold=True, size=15)
        at = frame(s, (x0, y0, 210, 130), (a, 0, b) if a else (a, b), (0, .5, 1, 1.5) if i == 1 else (0, .5, 1), num=num)
        xs = [a + (b - a) * k / 300 for k in range(301)]
        for n, colour in ((1, GREY), (3, ORANGE), (10, BLUE)):
            s.curve([at(x, f(n, x)) for x in xs], colour, 2.4)
        s.line(*at(a, plan(a)), *at(0 if a else b, 0), INK, 2.4, '6 5')
        if a:
            s.line(*at(0, 0), *at(b, plan(b)), INK, 2.4, '6 5')
        if not i:
            hole(s, *at(1, 0), INK, 5)
            s.dot(*at(1, 1), INK, 5)
    key(s, 602, 100, [(t['day'].format(1), GREY), (t['day'].format(3), ORANGE), (t['day'].format(10), BLUE)])
    s.line(602, 166, 626, 166, INK, 2.4, '6 5')
    s.text(636, 171, t['plan'], at='start', size=15)
    return s


def string(t, num):
    s = Sheet(700, 370)

    def at(x, y):
        return 200 + 25 * x, 330 - 25 * y
    for k in range(13):
        s.line(*at(k, 0), *at(k, 12), PALE, 1)
        s.line(*at(0, k), *at(12, k), PALE, 1)
        if k % 3 == 0:
            s.text(at(k, 0)[0], 352, num(k), '#666', size=14)
            s.text(188, at(0, k)[1] + 5, num(k), '#666', at='end', size=14)
    s.curve([at(0, 12), at(6, 0), at(12, 12)], GREY, 2.2)
    for x in (.25, .5, .75):
        s.line(*at(6 * x, 12 - 12 * x), *at(6 + 6 * x, 12 * x), ORANGE, 2)
        for p in ((6 * x, 12 - 12 * x), (6 + 6 * x, 12 * x)):
            s.dot(*at(*p), GREY, 4)
    s.curve([at(*bend(k / 60)) for k in range(61)], BLUE, 3)
    for x in (.25, .5, .75):
        s.dot(*at(*bend(x)), BLUE, 6)
    for p, name, dx in (((0, 12), 'A', 0), ((6, 0), 'B', 20), ((12, 12), 'C', 0)):
        s.dot(*at(*p), INK, 6)
        s.text(at(*p)[0] + dx, at(*p)[1] - 12, name, bold=True, italic=True)
    return s


def paper(t, num):
    s = Sheet(700, 370)

    def at(x, y):
        return 110 + 30 * float(x), 330 - 30 * float(y)
    for k in range(17):
        s.line(*at(k, 0), *at(k, 11), PALE, 1)
        s.text(at(k, 0)[0], 352, num(k), '#666', size=14)
    for k in range(12):
        s.line(*at(0, k), *at(16, k), PALE, 1)
        if k % 2 == 0:
            s.text(98, at(0, k)[1] + 5, num(k), '#666', at='end', size=14)
    for n in (1, 2, 3, 4):
        s.curve([at(16 * F(j, 2**n), 16 * hill(n, F(j, 2**n))) for j in range(2**n + 1)], BLUE if n == 4 else GREY, 3.4 if n == 4 else 1.8)
    for j in range(17):
        s.dot(*at(j, 16 * hill(4, F(j, 16))), BLUE, 4.5)
    return s


def lamp(t, num):
    s = Sheet(700, 400)
    at = frame(s, (70, 50, 460, 280), (-1.5, -1, -.5, 0, .5, 1, 1.5), (-2, 0, 2, 4, 6, 8), t['shine'], t['height'], num)
    for v in (-1, 1):
        s.line(*at(v, -2), *at(v, 8), INK, 1.6, '7 6')
    for n, colour in ((2, GREY), (5, ORANGE), (10, BLUE)):
        s.curve([at(x, shine(n, x)) for x in (k / 200 for k in range(-300, 301)) if -2 <= shine(n, x) <= 8], colour, 2.6)
    s.curve([at(x, 1 / (1 - x)) for x in (k / 400 for k in range(-400, 351))], INK, 2.6)
    key(s, 560, 110, [(t['day'].format(2), GREY), (t['day'].format(5), ORANGE), (t['day'].format(10), BLUE), (t['goal'], INK)])
    return s


PICTURES = [boards, string, paper, lamp]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
