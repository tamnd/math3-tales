"""The pictures of P1 2.4: eight rows of coins, a cake for the first head, and the twenty-four buttons. All numbers come from sums.py."""
from fractions import Fraction as F

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import DOUBLE, WORDS, first, none, some, weight

TAIL = '#767676'
TEXT = {
    'en': dict(
        h='H', t='T', good='good coin', bent='bent coin, heads 1/3', key='H: heads, T: tails', past='four tails are behind us', next='the fifth throw', w='weight 1/32', c='chance 1/2',
        first='first head at throw', rest='nothing yet: 1/64 is left', buttons='buttons', chance='at least one double six', half='one half', b24='24 buttons: 0.491', b25='25 buttons: 0.506', fails='{} throws, none',
        look='look at the dice',
        road=[('A row of trials', 'multiply its chances'), ('Four tails', 'the next one: 1/2'), ('The first time', 'fail, fail, succeed'), ('At least one', '1 minus none'), ('24 buttons', 'one too few'), ('A long bad row', 'doubt the model')],
        titles=['The eight rows of three throws with bars. With the good coin all bars are equal. With the bent coin three tails have the longest bar', 'Four tails, and then two ways: a head or a tail, both with the weight 1/32',
                'A strip of length 1 that is cut into a half, a quarter, an eighth and so on', 'The chance of at least one double six against the number of buttons, from 0 to 100. It passes one half between 24 and 25',
                'Three bars for the chance that good dice fail 24, 100 and 200 times: 0.509, 0.060 and 0.0036', 'Six steps: a row of trials, four tails, the first time, at least one, 24 buttons, a long bad row']),
    'vi': dict(
        h='N', t='S', good='đồng xu cân đối', bent='đồng xu méo, ngửa 1/3', key='N: ngửa, S: sấp', past='bốn lần sấp đã qua', next='lần tung thứ năm', w='nặng 1/32', c='xác suất 1/2',
        first='mặt ngửa đầu tiên ở lần tung thứ', rest='chưa ngửa: còn 1/64', buttons='số cúc', chance='ít nhất một đôi sáu', half='một nửa', b24='24 cúc: 0,491', b25='25 cúc: 0,506', fails='{} lần đều trượt',
        look='xem lại xúc xắc',
        road=[('Một dãy phép thử', 'nhân các xác suất'), ('Bốn lần sấp', 'lần sau vẫn 1/2'), ('Lần đầu tiên', 'trượt, trượt, trúng'), ('Ít nhất một lần', '1 trừ xác suất trượt hết'), ('24 chiếc cúc', 'thiếu mất một'), ('Trượt quá lâu', 'xem lại giả thiết')],
        titles=['Tám dãy của ba lần tung kèm các thanh. Với đồng xu cân đối mọi thanh bằng nhau. Với đồng xu méo, ba lần sấp có thanh dài nhất', 'Bốn lần sấp, rồi hai khả năng: ngửa hoặc sấp, cả hai nặng 1/32',
                'Một dải dài 1 được cắt thành một nửa, một phần tư, một phần tám và cứ thế', 'Xác suất có ít nhất một đôi sáu theo số cúc, từ 0 đến 100. Nó vượt một nửa giữa 24 và 25',
                'Ba thanh cho xác suất xúc xắc cân đối trượt 24, 100 và 200 lần: 0,509, 0,060 và 0,0036', 'Sáu bước: một dãy phép thử, bốn lần sấp, lần đầu tiên, ít nhất một lần, 24 chiếc cúc, trượt quá lâu']),
}


def coin(s, t, x, y, side, r=13):
    s.dot(x, y, BLUE if side == 'H' else TAIL, r, t['h' if side == 'H' else 't'])


def rows(t, num):
    s = Sheet(700, 356)
    s.text(150, 28, t['good'], at='start', bold=True)
    s.text(420, 28, t['bent'], at='start', bold=True)
    for i, w in enumerate(WORDS):
        y = 42 + 35 * i
        for j, side in enumerate(w):
            coin(s, t, 38 + 32 * j, y + 14, side)
        for x, p in ((150, F(1, 2)), (420, F(1, 3))):
            v = weight(w, p)
            s.bar(x, y + 4, 600 * v, 20, ORANGE)
            n = 27 * v if p == F(1, 3) else 1
            s.text(x + 600 * float(v) + 8, y + 20, f'{n}/{27 if p == F(1, 3) else 8}', at='start', size=15)
    s.text(38, 342, t['key'], at='start', size=15)
    return s


def after(t, num):
    s = Sheet(700, 210)
    for j in range(4):
        coin(s, t, 50 + 52 * j, 104, 'T', 20)
    s.text(128, 152, t['past'], size=15)
    s.text(340, 26, t['next'], bold=True)
    for y, side in ((64, 'H'), (144, 'T')):
        s.arrow(236, 104, 310, y, INK, 2)
        coin(s, t, 338, y, side, 20)
        s.rect(384, y - 22, 290, 44, SAND, GREY, 1.2, 8)
        s.text(400, y + 6, t['w'], at='start')
        s.text(660, y + 6, t['c'], at='end', bold=True)
    s.text(338, 200, t['key'], size=15)
    return s


def cake(t, num):
    s = Sheet(700, 180)
    x, w = 30, 640
    s.text(x, 28, t['first'], at='start', bold=True)
    for n in range(1, 7):
        v = w * float(first(F(1, 2), n))
        s.rect(x, 64, v, 52, ORANGE, INK, 1.5, opacity=.92 - .13 * n)
        if n < 6:
            s.text(x + v / 2, 54, n, bold=True, size=15)
        if n < 5:
            s.text(x + v / 2, 96, f'1/{2**n}', bold=n < 4, size=16 if n < 4 else 14)
        x += v
    s.rect(x, 64, 30 + w - x, 52, INK)
    s.text(670, 158, t['rest'], at='end', size=15)
    s.arrow(664, 142, 665, 121, INK, 1.5, head=8)
    return s


def curve(t, num):
    s = Sheet(700, 356)
    x0, y0, u, v = 70, 300, 5.8, 250
    for k in range(6):
        s.line(x0, y0 - v * k / 5, x0 + 600, y0 - v * k / 5, PALE if k else GREY, 1.5)
        s.text(x0 - 10, y0 - v * k / 5 + 5, num(k / 5, 1), at='end', size=14)
    for n in range(0, 101, 20):
        s.text(x0 + u * n, y0 + 20, n, size=14)
    s.line(x0, y0 - v / 2, x0 + 600, y0 - v / 2, INK, 1.5, '6 5')
    s.text(x0 + 600, y0 - v / 2 + 20, t['half'], at='end', size=15)
    for n in range(1, 101):
        s.dot(x0 + u * n, y0 - v * float(some(DOUBLE, n)), {24: BLUE, 25: ORANGE}.get(n, '#e3a266'), 2.4 if n not in (24, 25) else 3.4)
    s.text(x0 + 4, 34, t['chance'], at='start', bold=True)
    s.text(x0 + 600, y0 + 44, t['buttons'], at='end', bold=True)
    s.arrow(x0 + u * 24 - 38, y0 - v * .66, x0 + u * 24 - 4, y0 - v * .491 - 7, INK, 1.5, head=8)
    s.text(x0 + 10, y0 - v * .69, t['b25'], at='start', bold=True, size=15)
    s.arrow(x0 + u * 24 + 44, y0 - v * .33, x0 + u * 24 + 4, y0 - v * .491 + 8, INK, 1.5, head=8)
    s.text(x0 + u * 24 + 30, y0 - v * .27, t['b24'], at='start', bold=True, size=15)
    return s


def doubt(t, num):
    s = Sheet(700, 190)
    x0, w = 200, 700
    s.line(x0, 16, x0, 172, GREY, 1.5)
    for i, (n, d) in enumerate(((24, 3), (100, 3), (200, 4))):
        y = 24 + 50 * i
        v = float(none(DOUBLE, n))
        s.text(188, y + 24, t['fails'].format(n), at='end', bold=True, size=15)
        s.bar(x0, y, w * v, 36, BLUE if n < 200 else ORANGE)
        s.text(x0 + max(w * v, 3) + 12, y + 24, num(v, d), at='start', bold=True)
        if n == 200:
            s.text(x0 + 90, y + 24, t['look'], at='start')
    return s


def draw(lang, t, num):
    made = [f(t, num) for f in (rows, after, cake, curve, doubt)]
    s = Sheet(700, 204)
    s.road(t['road'])
    for n, (page, title) in enumerate(zip([*made, s], t['titles'], strict=True), 1):
        page.save(f'{n:02d}', lang, title)


both(draw, TEXT)
