"""The six pictures of P1 6.4, drawn from the curves in sums.py."""
from math import pi, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import beta, gamma, later

GREEN, WALL, PURPLE, COPPER = '#398d76', '#eef2ea', '#7a5ba6', '#c08a57'
TEXT = {
    'en': dict(
        five='from the fifth guest on', minutes='minutes', thick='thickness of the chance', names=['first guest', 'second', 'fifth', 'tenth'],
        start='after eight o’clock', half='cold pot after 30 minutes', ten=['0.05', '0.61'], more='minutes from now',
        clock=['8', '10', 'noon', '2', '4'], who=['first', 'fifth', 'last'], day='a day with nine guests',
        shapes=['flat', 'hump', 'slope', 'bowl'], pairs=['Beta(1, 1)', 'Beta(5, 5)', 'Beta(2, 1)', 'Beta(½, ½)'],
        road=[('Five chairs', 'count, do not watch the door'), ('Five numbers', 'a sum from Poisson'), ('The belly', 'its peak is at 24 minutes'),
              ('The chairs remember', 'the door does not'), ('Nine guests', 'four on each side of the fifth'), ('Shares', 'curves from 0 to 1')],
        titles=['Five empty chairs in a row with the numbers 1 to 5. At the right a big pot stands beside a cold stove. Alice and Oliver look at the chairs, Professor Abel stands next to the stove',
                'Four curves over 0 to 90 minutes. The curve for the first guest falls from the start. Those for the second, fifth and tenth guest rise from 0, are lower and lower, and have their peaks at 6, 24 and 54',
                'Two curves. On the left the wait from the opening, with a tiny coloured area in the first twelve minutes. On the right the rest of the wait after half an hour, with a large coloured area',
                'Nine dots on a line from eight to four. Above it three curves: the first guest near the morning, the fifth around noon, the last near four',
                'Four small pictures: a flat line, a hump, a rising slope whose right half is dark, and a bowl that is high at both ends',
                'Six steps: five chairs, five numbers, the belly, the chairs remember, nine guests, shares']),
    'vi': dict(
        five='từ người khách thứ năm', minutes='phút', thick='độ dày của xác suất', names=['người thứ nhất', 'thứ hai', 'thứ năm', 'thứ mười'],
        start='kể từ tám giờ', half='sau 30 phút ấm vẫn nguội', ten=['0,05', '0,61'], more='phút, kể từ bây giờ',
        clock=['8', '10', '12', '14', '16'], who=['đầu tiên', 'thứ năm', 'cuối cùng'], day='một ngày có chín người khách',
        shapes=['phẳng', 'bướu', 'dốc', 'lòng bát'], pairs=['Beta(1; 1)', 'Beta(5; 5)', 'Beta(2; 1)', 'Beta(½; ½)'],
        road=[('Năm chiếc ghế', 'đếm ghế, đừng nhìn cửa'), ('Năm con số', 'một tổng Poisson'), ('Cái bụng', 'cao nhất ở 24 phút'),
              ('Ghế biết nhớ', 'cửa thì không'), ('Chín người khách', 'bốn người ở mỗi bên'), ('Tỉ lệ', 'đường cong từ 0 đến 1')],
        titles=['Năm chiếc ghế trống xếp hàng, đánh số từ 1 đến 5. Bên phải là chiếc ấm lớn cạnh cái bếp nguội. Alice và Oliver nhìn những chiếc ghế, giáo sư Abel đứng cạnh bếp',
                'Bốn đường cong từ 0 đến 90 phút. Đường của người thứ nhất đi xuống ngay từ đầu. Đường của người thứ hai, thứ năm và thứ mười đi lên từ 0, mỗi đường một thấp, cao nhất ở 6, 24 và 54',
                'Hai đường cong. Bên trái là thời gian đợi từ lúc mở cửa, mười hai phút đầu chỉ có một diện tích tí xíu. Bên phải là phần còn lại sau nửa tiếng, diện tích tô màu lớn hơn nhiều',
                'Chín chấm trên một trục từ 8 đến 16 giờ. Phía trên có ba đường cong: người đầu tiên gần buổi sáng, người thứ năm quanh giữa trưa, người cuối cùng gần 16 giờ',
                'Bốn hình nhỏ: đường nằm ngang, cái bướu, con dốc đi lên có nửa bên phải tô sẫm, và lòng bát cao ở hai đầu',
                'Sáu bước: năm chiếc ghế, năm con số, cái bụng, ghế biết nhớ, chín người khách, tỉ lệ']),
}


def chairs(t, num):
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, WALL)
    s.rect(0, 262, 700, 28, SAND)
    for k in range(5):
        x = 138 + 63 * k
        s.rect(x, 152, 8, 110, '#8a6a4a', INK, 1.5, 2)
        s.rect(x, 206, 44, 9, '#8a6a4a', INK, 1.5, 2)
        s.rect(x + 36, 215, 8, 47, '#8a6a4a', INK, 1.5, 2)
        s.text(x + 26, 192, k + 1, size=22, bold=True)
    s.rect(522, 182, 150, 80, '#5b5f66', INK, 2, 4)
    s.rect(560, 208, 74, 42, '#33363b', INK, 1.5, 4)
    s.add(f'<g transform="translate(590 182) scale(1.35)"><path d="M-34 0C-46 -14 -38 -46 0 -46C38 -46 46 -14 34 0Z" fill="{COPPER}" stroke="{INK}" stroke-width="2"/>'
          f'<path d="M36 -14L58 -40L50 -46L28 -30Z" fill="{COPPER}" stroke="{INK}" stroke-width="2"/><path d="M-24 -42C-20 -74 20 -74 24 -42" fill="none" stroke="{INK}" stroke-width="4.5"/><circle cx="0" cy="-50" r="5" fill="{INK}"/></g>')
    s.text(590, 56, t['five'], size=16, bold=True)
    s.add(kit.person('alice', 42, 262, 1.1, 1), kit.person('oliver', 96, 262, 1.1, 1), kit.person('abel', 484, 262, 1.1, 1))
    return s


def floor(s, x, y, marks, words, name=None, right=660, down=44):
    for v, w in zip(marks, words, strict=True):
        s.line(x(v), y, x(v), y + 5, GREY, 1.5)
        s.text(x(v), y + 22, w, size=14)
    if name:
        s.text(right, y + down, name, at='end', size=14)


def path(x, y, high, g, a, b, n=180):
    return [(x(a + (b - a) * k / n), y - high * g(a + (b - a) * k / n)) for k in range(n + 1)]


def waits(t, num):
    s = Sheet(700, 340)
    x, y, high = lambda v: 60 + v * 6.7, 280, 3000
    s.line(60, y, 670, y, GREY, 2)
    s.line(60, y, 60, 40, GREY, 1.5)
    s.text(60, 28, t['thick'], at='start', size=15, bold=True)
    for r, colour in ((1, INK), (2, GREEN), (5, ORANGE), (10, BLUE)):
        s.curve(path(x, y, high, lambda v, r=r: gamma(v, r), 4.4 if r == 1 else 0, 90), colour, 3.5)
    for (v, h), name, colour in zip(((5.8, 222), (12, 146), (27, 106), (56, 76)), t['names'], (INK, GREEN, ORANGE, BLUE), strict=True):
        s.text(x(v), y - h, name, colour, 'start', 15, True)
    s.line(x(24), y, x(24), y - high * gamma(24), ORANGE, 1.5, '4 4')
    floor(s, x, y, (0, 12, 24, 30, 48, 60, 90), (0, 12, 24, 30, 48, 60, 90), t['minutes'])
    return s


def memory(t, num):
    s = Sheet(700, 330)
    for left, g, word, ten, name in ((44, gamma, t['start'], t['ten'][0], t['minutes']), (384, lambda v: gamma(v + 30) / later(30), t['half'], t['ten'][1], t['more'])):
        x, y, high = lambda v, left=left: left + v * 4.6, 262, 2700
        s.poly([(x(0), y)] + path(x, y, high, g, 0, 12, 40) + [(x(12), y)], '#f3b98a')
        s.line(left, y, left + 290, y, GREY, 2)
        s.line(x(12), y, x(12), y - high * g(12), ORANGE, 1.5)
        s.curve(path(x, y, high, g, 0, 62), ORANGE if left > 300 else BLUE, 3.5)
        s.text(left, 34, word, at='start', size=16, bold=True)
        s.text(x(6), 236 if left > 300 else 206, ten, size=17, bold=True)
        floor(s, x, y, (0, 12, 30, 60), (0, 12, 30, 60), name, left + 290)
    return s


def nine(t, num):
    s = Sheet(700, 330)
    x, y, high = lambda v: 60 + v * 580, 262, 22
    for a, b, colour in ((1, 9, GREEN), (9, 1, BLUE), (5, 5, ORANGE)):
        s.poly([(x(0), y)] + path(x, y, high, lambda v, a=a, b=b: beta(v, a, b), 0, 1) + [(x(1), y)], colour, opacity=.14)
        s.curve(path(x, y, high, lambda v, a=a, b=b: beta(v, a, b), 0, 1), colour, 3.5)
    s.line(x(0), y, x(1), y, GREY, 2)
    s.text(x(.1) + 4, 96, t['who'][0], GREEN, 'start', 16, True)
    s.text(x(.5), y - 68, t['who'][1], ORANGE, size=16, bold=True)
    s.text(x(.9) - 4, 96, t['who'][2], BLUE, 'end', 16, True)
    s.text(x(.5), 34, t['day'], size=16, bold=True)
    for k, v in enumerate((.09, .17, .31, .38, .53, .59, .71, .80, .93), 1):
        s.dot(x(v), y, {1: GREEN, 5: ORANGE, 9: BLUE}.get(k, INK), 7)
    for v, w in zip((0, .25, .5, .75, 1), t['clock'], strict=True):
        s.line(x(v), y + 10, x(v), y + 16, GREY, 1.5)
        s.text(x(v), y + 34, w, size=15)
    return s


def shapes(t, num):
    s = Sheet(700, 262)
    bowl = lambda v: 1 / (pi * sqrt(v * (1 - v)))
    y, high = 200, 48
    for k, (g, name, two) in enumerate(zip((lambda v: 1, lambda v: beta(v, 5, 5), lambda v: beta(v, 2, 1), bowl), t['shapes'], t['pairs'], strict=True)):
        left, colour = 34 + 168 * k, (INK, ORANGE, GREEN, PURPLE)[k]
        x = lambda v, left=left: left + v * 128
        a, b = (.013, .987) if k == 3 else (0, 1)
        pts = path(x, y, high, g, a, b, 240)
        s.poly([(x(0) if k < 3 else x(a), y)] + pts + [(x(1) if k < 3 else x(b), y)], colour, opacity=.16)
        if k == 2:
            s.poly([(x(.5), y), (x(.5), y - high), (x(1), y - 2 * high), (x(1), y)], colour, opacity=.45)
            s.text(x(.5), y + 20, '½', size=14)
        s.curve(pts, colour, 3.5)
        s.line(x(0), y, x(1), y, GREY, 2)
        s.line(x(0), y - high, x(1), y - high, PALE, 1.5)
        s.text(x(.5), 32, two, size=16, bold=True)
        s.text(x(.5), y + 46, name, size=16)
        for v in (0, 1):
            s.text(x(v), y + 20, v, size=14)
        if not k:
            s.text(x(0) - 8, y - high + 5, 1, at='end', size=14)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'], w=208)
    return s


def draw(lang, t, num):
    for n, (make, title) in enumerate(zip((chairs, waits, memory, nine, shapes, road), t['titles'], strict=True), 1):
        make(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
