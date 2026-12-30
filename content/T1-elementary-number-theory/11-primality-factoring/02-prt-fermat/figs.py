"""The seven pictures of T1 11.2: the window, the tables with 7 and 9 places, the two answers, 561 after its bow, three small tables and the road."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import DIALS, ORDER7, ORDER9

GUARD = ('officer', dict(coat='#7a3b2e', hair='#8d8a86'))
TEXT = {
    'en': dict(
        ask=('What does 2', '6', ' leave?'), nine=('2', '8', ' leaves 4'), seven=('2', '6', ' leaves 1'), window='badges here', queue='the queue',
        before='before', after='after', chairs='the chairs 1 to 6 are full again', crowd='three chairs for eight guests',
        question='the answer to a base', no='not 1', yes='1', sure='n is not prime: this is certain', maybe='nothing is decided', perhaps=['a prime', 'or a pseudoprime'],
        badges='320 badges', places='table with {} places', laps='rounds of', steps='steps', stop='560 steps: all three stand at 1',
        road=[('One question', 'the power of 2'), ('Why primes say 1', 'the same chairs'), ('Not 1', 'certainly not prime'),
              ('A false badge', '341 says 1 too'), ('A second question', 'base 3 unmasks 341'), ('Carmichael', '561 knows them all')],
        titles=['A window with the guard. The number 7 wears a badge, the number 9 is sent away, and more numbers wait in a queue',
                'A table with 7 places. Arrows lead from 1 to 3, 2 to 6, 3 to 2, 4 to 5, 5 to 1 and 6 to 4',
                'A table with 9 places. Arrows lead from 1, 4 and 7 to 3, from 2, 5 and 8 to 6, and from 3 and 6 to 0',
                'A fork. The answer not 1 leads to: certainly not prime. The answer 1 leads to: a prime or a pseudoprime',
                'Badges lie on the ground around three small numbers 3, 11 and 17',
                'Three walks on the tables with 3, 11 and 17 places. A round has 2, 10 or 16 steps and starts at 1, and 560 steps are 280, 56 and 35 rounds',
                'Six steps: one question, why primes say 1, not 1, a false badge, a second question, Carmichael']),
    'vi': dict(
        ask=('2', '6', ' dư mấy?'), nine=('2', '8', ' dư 4'), seven=('2', '6', ' dư 1'), window='phát huy hiệu', queue='hàng chờ',
        before='trước', after='sau', chairs='ghế từ 1 đến 6 lại kín', crowd='tám người khách, ba chiếc ghế',
        question='câu trả lời với một cơ số', no='khác 1', yes='bằng 1', sure='n không nguyên tố: chắc chắn', maybe='chưa kết luận được', perhaps=['số nguyên tố', 'hoặc số giả nguyên tố'],
        badges='320 huy hiệu', places='bàn {} chỗ', laps='vòng, mỗi vòng', steps='bước', stop='sau 560 bước, cả ba bàn cùng ở chỗ 1',
        road=[('Một câu hỏi', 'lũy thừa của 2'), ('Vì sao ra 1', 'vẫn những ghế cũ'), ('Khác 1', 'chắc chắn là hợp số'),
              ('Huy hiệu nhầm', '341 cũng nói 1'), ('Câu hỏi thứ hai', 'cơ số 3 làm lộ 341'), ('Số Carmichael', '561 thuộc hết bài')],
        titles=['Ô cửa sổ có bác gác cửa. Số 7 đeo huy hiệu, số 9 bị mời về, các số khác đứng chờ trong hàng',
                'Bàn tròn 7 chỗ. Mũi tên đi từ 1 đến 3, 2 đến 6, 3 đến 2, 4 đến 5, 5 đến 1 và 6 đến 4',
                'Bàn tròn 9 chỗ. Mũi tên từ 1, 4 và 7 đến 3, từ 2, 5 và 8 đến 6, từ 3 và 6 đến 0',
                'Ngã rẽ. Khác 1 thì chắc chắn không nguyên tố. Bằng 1 thì là số nguyên tố hoặc số giả nguyên tố',
                'Huy hiệu nằm vung vãi quanh ba số nhỏ 3, 11 và 17',
                'Ba chuyến đi ở các bàn 3, 11 và 17 chỗ. Mỗi vòng có 2, 10 hoặc 16 bước và bắt đầu từ 1, và 560 bước là 280, 56 và 35 vòng',
                'Sáu bước: một câu hỏi, vì sao ra 1, khác 1, huy hiệu nhầm, câu hỏi thứ hai, số Carmichael']),
}


def guest(s, x, y, words, colour=BLUE, w=54, badge=False):
    """A number with legs and eyes that stands at (x, y)."""
    for d in (-9, 9):
        s.line(x + d, y - 22, x + d, y - 2, INK, 2.5)
        s.line(x + d, y - 2, x + d + 6, y - 2, INK, 2.5)
    s.rect(x - w / 2, y - 80, w, 60, colour, INK, r=10, opacity=.3)
    for d in (-8, 8):
        s.dot(x + d, y - 66, INK, 2.4)
    s.text(x, y - 34, words, size=20, bold=True)
    if badge:
        star(s, x + w / 2 - 6, y - 74)


def power(s, x, y, words, size=15):
    """A line with one exponent: (before, exponent, after)."""
    a, e, b = words
    s.add(f'<text x="{x}" y="{y}" fill="{INK}" text-anchor="middle" font-size="{size}">{a}<tspan dy="-6" font-size="14">{e}</tspan><tspan dy="6">{b}</tspan></text>')


def star(s, x, y, r=9):
    s.dot(x, y, '#e3b23c', r)
    s.ring(x, y, r, colour='#8a6414', width=1.3, dash='')


def seat(cx, cy, r, i, n):
    return cx + r * sin(2 * pi * i / n), cy - r * cos(2 * pi * i / n)


def window(t, num):
    s = Sheet(700, 300)
    s.rect(30, 40, 190, 222, '#dfe8d6', '#8fa77f', r=4)
    s.rect(60, 70, 130, 116, '#fff', INK, width=2.5)
    s.add(kit.person(GUARD, 125, 212, .95))
    s.rect(44, 186, 162, 76, '#c9a06a', INK, width=2)
    s.text(125, 230, t['window'], size=15, bold=True)
    s.line(0, 262, 700, 262, GREY, 2)
    s.path('M232 58H392V96H262L236 116L244 96H232Z', fill=SAND, stroke=INK, width=1.5)
    power(s, 314, 83, t['ask'])
    for x, n in ((290, 7), (440, 9)):
        guest(s, x, 262, n, BLUE if n == 7 else ORANGE, badge=n == 7)
    power(s, 290, 166, t['seven'])
    power(s, 440, 166, t['nine'])
    for x, n in ((540, 341), (602, 11), (664, 561)):
        guest(s, x, 262, n, GREY, w=50)
    s.text(602, 288, t['queue'], size=15)
    s.add(kit.person('alice', 366, 262, .95))
    return s


def table(s, n, order, cx, cy, r, colour):
    s.ring(cx, cy, r - 34, colour=PALE, width=3, dash='')
    for x, to in enumerate(order, 1):
        (a, b), (c, d) = seat(cx, cy, r - 20, x, n), seat(cx, cy, r - 22, to, n)
        if x != to:
            s.arrow(a, b, c, d, ORANGE, 2)
    for i in range(n):
        x, y = seat(cx, cy, r, i, n)
        s.dot(x, y, colour(i), 17)
        s.text(x, y + 6, i, '#fff', bold=True)


def seven(t, num):
    s = Sheet(700, 330)
    table(s, 7, ORDER7, 170, 164, 134, lambda i: BLUE if i else '#9a9a9a')
    s.text(364, 88, t['before'], at='start', size=15)
    s.text(364, 254, t['after'], at='start', size=15)
    for x, to in enumerate(ORDER7, 1):
        s.cell(310 + 54 * x, 104, 44, 40, x, BLUE, .25, bold=True)
        s.cell(310 + 54 * x, 190, 44, 40, to, ORANGE, .35, bold=True)
        s.arrow(332 + 54 * x, 148, 332 + 54 * x, 186, INK, 1.6, head=8)
    s.text(520, 290, t['chairs'], bold=True)
    s.text(362, 174, '· 3', at='end', size=17, bold=True)
    return s


def nine(t, num):
    s = Sheet(700, 330)
    table(s, 9, ORDER9, 170, 164, 134, lambda i: ORANGE if i in ORDER9 else BLUE)
    s.text(364, 88, t['before'], at='start', size=15)
    s.text(364, 254, t['after'], at='start', size=15)
    for x, to in enumerate(ORDER9, 1):
        s.cell(316 + 40 * x, 104, 34, 40, x, BLUE, .25, bold=True)
        s.cell(316 + 40 * x, 190, 34, 40, to, ORANGE, .35, bold=True)
        s.arrow(333 + 40 * x, 148, 333 + 40 * x, 186, INK, 1.6, head=8)
    s.text(512, 290, t['crowd'], bold=True)
    s.text(350, 174, '· 3', at='end', size=17, bold=True)
    return s


def fork(t, num):
    s = Sheet(700, 270)
    s.rect(20, 100, 210, 60, SAND, INK, r=9)
    s.text(125, 136, t['question'], size=15, bold=True)
    s.arrow(234, 118, 346, 66, INK, 2.5)
    s.arrow(234, 142, 346, 194, INK, 2.5)
    s.text(284, 74, t['no'], at='end', bold=True)
    s.text(284, 196, t['yes'], at='end', bold=True)
    s.rect(352, 32, 330, 60, ORANGE, INK, r=9, opacity=.3)
    s.text(517, 68, t['sure'], bold=True)
    s.rect(352, 150, 330, 104, BLUE, INK, r=9, opacity=.2)
    s.text(517, 178, t['maybe'], bold=True)
    for i, words in enumerate(t['perhaps']):
        s.text(517, 206 + 26 * i, words)
    return s


def bow(t, num):
    s = Sheet(700, 270)
    s.line(0, 232, 700, 232, GREY, 2)
    for x, n in ((200, 3), (330, 11), (500, 17)):
        guest(s, x, 232, n, BLUE)
    for i in range(46):
        x = 140 + (i * 83) % 440
        star(s, x, 242 + (i * 37) % 20, 7)
    for x, y in ((160, 126), (262, 112), (286, 170), (400, 120), (420, 180), (560, 134), (452, 96), (346, 84), (232, 76)):
        star(s, x, y, 8)
    s.add(kit.person(GUARD, 60, 232, 1.05), kit.person('oliver', 610, 232, 1.0, look=-1), kit.person('alice', 664, 232, 1.0, look=-1))
    s.text(350, 40, t['badges'], size=18, bold=True)
    return s


def dials(t, num):
    s = Sheet(700, 320)
    for cx, (p, laps) in zip((120, 350, 580), DIALS.items(), strict=True):
        s.ring(cx, 126, 78, colour=PALE, width=3, dash='')
        for i in range(p - 1):
            x, y = seat(cx, 126, 78, i, p - 1)
            s.dot(x, y, '#b9b9b9' if i else ORANGE, 6 if i else 13)
        s.text(cx, 54, 1, '#fff', bold=True)
        s.path(f'M{cx - 34} 118A36 36 0 1 1 {cx + 24} 152', stroke=GREY, width=1.8)
        s.arrow(cx + 26, 150, cx + 17, 157, GREY, 1.8, head=8)
        s.text(cx, 124, p - 1, size=24, bold=True)
        s.text(cx, 144, t['steps'], size=14)
        s.text(cx, 24, t['places'].format(p), size=15)
        s.text(cx, 242, f'560 = {laps} · {p - 1}', size=17, bold=True)
        s.text(cx, 266, f"{laps} {t['laps']} {p - 1} {t['steps']}", size=14)
    s.text(350, 306, t['stop'], bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((window, seven, nine, fork, bow, dials, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
