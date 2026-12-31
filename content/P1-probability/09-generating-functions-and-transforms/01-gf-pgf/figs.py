"""The eight pictures of P1 9.1. The other tales of the chapter use hanger, ticket and cupboard from here."""
from math import cos, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both

WOOD, RED = '#c8a06a', '#a33b3b'


def power(k, letter='s'):
    """The words s, s², s³ and so on. The peg 0 has the factor 1."""
    return '1' if k == 0 else letter + ''.join('⁰¹²³⁴⁵⁶⁷⁸⁹'[int(d)] for d in str(k)) if k > 1 else letter


def ticket(s, x, y, words, w=54, h=32, colour=BLUE, bold=True, size=16):
    """A paper ticket whose upper edge has its middle at (x, y)."""
    s.rect(x - w / 2, y, w, h, '#fff', colour, 2, r=4)
    s.text(x, y + h / 2 + 6, words, bold=bold, size=size)


def hanger(s, x, y, w, words, down=None, high=46, colour=BLUE, tw=54, size=16, below=None, drop=16):
    """A coat hanger with its hook at (x, y). words are the tickets, down the signs under the pegs. It returns the places of the pegs."""
    s.path(f'M{x} {y + 26}v-10q14 -2 12 -14q-4 -12 -16 -8', stroke=INK, width=3)
    bar = y + 26 + high
    s.path(f'M{x} {y + 26}L{x - w / 2} {bar}H{x + w / 2}Z', stroke=WOOD, width=6)
    n = len(words)
    gap = (w - 30) / n
    xs = [x - w / 2 + 15 + gap * (i + .5) for i in range(n)]
    for i, px in enumerate(xs):
        s.line(px, bar, px, bar + drop, INK, 2)
        if words[i] is not None:
            ticket(s, px, bar + drop, words[i], tw, colour=colour, size=size)
        if down:
            s.text(px, bar + drop + 54, down[i], size=size)
        if below:
            s.text(px, bar + drop + 76, below[i], GREY, size=14)
    return xs, bar


def dial(s, x, y, r, point=7, num=str):
    """The dial of the cupboard with the sums 2 to 12; the hand is at point."""
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2.5"/>')
    for k in range(2, 13):
        a = radians(210 - (k - 2) * 24)
        s.text(x + (r - 15) * cos(a), y - (r - 15) * sin(a) + 5, num(k), RED if k == 7 else INK, size=14, bold=k == 7)
    a = radians(210 - (point - 2) * 24)
    s.arrow(x, y, x + (r - 28) * cos(a), y - (r - 28) * sin(a), INK, 3, head=9)
    s.dot(x, y, INK, 4)


def cupboard(s, x, y, w, h, point=7):
    """The cupboard with its dial and its handle; (x, y) is the upper left corner."""
    s.rect(x, y, w, h, WOOD, INK, 2.5, r=5)
    s.rect(x + 10, y + 10, w - 20, h - 26, '#dcbf90', INK, 1.5, r=4)
    dial(s, x + w / 2, y + 74, min(w / 2 - 18, 56), point)
    s.rect(x + w / 2 - 24, y + h - 72, 48, 10, INK, r=5)
    s.line(x + w / 2, y + h - 62, x + w / 2, y + h - 44, INK, 5)
    s.dot(x + w / 2, y + h - 40, RED, 7)


ARCHIVIST = ('bernard', dict(h=138, coat='#5b6470', hair='#6d6257'))
TEXT = {
    'en': dict(
        hook='one free hook', drawers='4,000 full drawers', table='the new table', two='two dice inside, a dial outside',
        umbrellas='umbrellas on one day', chance='chance', tags=['umbrellas', 'hens', 'trains', 'lost gloves'],
        peg='number of the peg', factor='factor', ticket='ticket', at='s = 0.1', digits=['peg 0', 'peg 1', 'peg 2', 'peg 3'], sum='the sum',
        s='s', g='G(s)', slope='slope 1.5 = the mean', start='0.2 = chance of no umbrella', slope6='slope 6 = the mean', wall='here the series ends: s = 1.2',
        road=[('The table', 'one chance per value'), ('Pegs', 'peg k has the factor sᵏ'), ('One function', 'the sum of all terms'),
              ('Near s = 0', 'every ticket comes back'), ('At s = 1', 'height 1, slope = mean'), ('Short form', 'endless tables too')],
        titles=['A wall with drawers, one hook beside the door, the archivist with his coat, and a cupboard with a dial that shows sums from 2 to 12',
                'Four bars: chance 0.2 for no umbrella, 0.4 for one, 0.1 for two, 0.3 for three',
                'Four tags on a string, for umbrellas, hens, trains and lost gloves, and each tag says 1',
                'A coat hanger with four pegs. The tickets 0.2, 0.4, 0.1 and 0.3 hang on the pegs 0 to 3, and under them are the factors 1, s, s squared and s cubed',
                'The number 0.2413 with four coloured digits, one for each peg',
                'A curve that climbs from 0.2 at s = 0 to 1 at s = 1, with a tangent at the right end',
                'The curve s over 6 minus 5 s: flat at first, then steep, with a tangent of slope 6 at the point 1, 1',
                'Six boxes: the table, pegs, one function, near s = 0, at s = 1, short form']),
    'vi': dict(
        hook='một chiếc đinh trống', drawers='4000 ngăn kéo đã đầy', table='bảng mới', two='xúc xắc ở trong, mặt chỉ tổng ở ngoài',
        umbrellas='số ô trong một ngày', chance='xác suất', tags=['ô', 'gà mái', 'tàu hỏa', 'găng tay mất'],
        peg='số của mấu', factor='thừa số', ticket='thẻ', at='s = 0,1', digits=['mấu 0', 'mấu 1', 'mấu 2', 'mấu 3'], sum='tổng',
        s='s', g='G(s)', slope='độ dốc 1,5 = kỳ vọng', start='0,2 = xác suất không có ô nào', slope6='độ dốc 6 = kỳ vọng', wall='chuỗi chỉ tới đây: s = 1,2',
        road=[('Cái bảng', 'mỗi giá trị một xác suất'), ('Những chiếc mấu', 'mấu k có thừa số sᵏ'), ('Một hàm số', 'cộng mọi số hạng'),
              ('Gần s = 0', 'lấy lại từng tấm thẻ'), ('Tại s = 1', 'cao 1, độ dốc = kỳ vọng'), ('Dạng gọn', 'dùng cả cho bảng vô tận')],
        titles=['Bức tường đầy ngăn kéo, một chiếc đinh cạnh cửa, ông giữ kho cầm áo khoác, và chiếc tủ có mặt đồng hồ chỉ các tổng từ 2 đến 12',
                'Bốn cột: xác suất 0,2 cho không ô nào, 0,4 cho một ô, 0,1 cho hai ô, 0,3 cho ba ô',
                'Bốn mảnh bìa trên một sợi dây, cho ô, gà mái, tàu hỏa và găng tay mất, mảnh nào cũng ghi số 1',
                'Chiếc móc áo có bốn mấu. Các thẻ 0,2; 0,4; 0,1; 0,3 treo ở mấu 0 đến 3, bên dưới là các thừa số 1, s, s bình phương, s lập phương',
                'Số 0,2413 với bốn chữ số tô màu, mỗi mấu một chữ số',
                'Đường cong leo từ 0,2 tại s = 0 lên 1 tại s = 1, có đường tiếp tuyến ở đầu bên phải',
                'Đường cong s chia cho 6 trừ 5s: lúc đầu thoải, sau rất dốc, có tiếp tuyến với độ dốc 6 tại điểm (1; 1)',
                'Sáu ô: cái bảng, những chiếc mấu, một hàm số, gần s = 0, tại s = 1, dạng gọn']),
}
COLOURS = [BLUE, ORANGE, '#398d76', '#9670b5']


def draw(lang, t, num):
    from sums import UMBRELLAS, door, slope, value  # here, because the other tales run this file beside their own sums
    p = UMBRELLAS
    names = iter(t['titles'])

    s = Sheet(700, 330)
    s.rect(0, 0, 700, 290, '#f1efe8')
    s.rect(0, 290, 700, 40, '#d9d2c2')
    for i in range(6):
        for j in range(5):
            s.rect(16 + 40 * i, 46 + 48 * j, 36, 43, SAND, INK, 1.2, r=2)
            s.dot(34 + 40 * i, 72 + 48 * j, INK, 2.5)
    s.text(134, 32, t['drawers'], size=15)
    s.path('M330 74v14q0 10 10 10q9 0 9 -9', stroke=INK, width=4)
    s.text(336, 58, t['hook'], size=15)
    s.add(kit.person(ARCHIVIST, 330, 292, 1.05, 1))
    s.add(kit.person('alice', 398, 292, .9, -1), kit.person('oliver', 452, 292, .95, -1))
    cupboard(s, 536, 62, 142, 228, 9)
    s.text(690, 32, t['two'], size=14, at='end')
    s.save('01', lang, next(names))

    s = Sheet(700, 280)
    q = s.plane(120, 220, 120, (0, 4), (0, 0), grid=False, numbers=False)
    for k, c in enumerate(p):
        x, y = q(k + .5, 0)
        high = float(c) * 380
        s.rect(x - 32, y - high, 64, high, COLOURS[k], opacity=.8)
        s.text(x, y - high - 9, num(float(c)), bold=True)
        s.text(x, y + 22, k)
    s.text(360, 266, t['umbrellas'], size=15)
    s.text(104, 60, t['chance'], size=15)
    s.save('02', lang, next(names))

    s = Sheet(700, 190)
    s.path('M20 34Q350 74 680 34', stroke=GREY, width=2.5)
    for i, name in enumerate(t['tags']):
        x = 110 + 160 * i
        y = 34 + 20 * (1 - ((x - 350) / 330) ** 2)
        s.line(x, y, x, y + 18, INK, 2)
        s.rect(x - 34, y + 18, 68, 54, SAND, INK, 1.8, r=6)
        s.text(x, y + 55, '1', size=26, bold=True)
        s.text(x, 162, name, GREY)
    s.save('03', lang, next(names))

    s = Sheet(700, 250)
    xs, bar = hanger(s, 390, 14, 520, [num(float(c)) for c in p], [power(k) for k in range(4)], below=['0', '1', '2', '3'])
    s.text(20, bar + 38, t['ticket'], at='start', size=15)
    s.text(20, bar + 70, t['factor'], at='start', size=15)
    s.text(20, bar + 92, t['peg'], GREY, at='start', size=14)
    s.text(390, 230, f"G(s) = {num(.2)} + {num(.4)}s + {num(.1)}s² + {num(.3)}s³", bold=True, size=18)
    s.save('04', lang, next(names))

    s = Sheet(700, 270)
    s.text(350, 30, t['at'], bold=True)
    for k, c in enumerate(p):
        y = 72 + 38 * k
        s.text(150, y, t['digits'][k], COLOURS[k], bold=True)
        s.text(216, y, f"{num(float(c))} × {['1', num(.1), num(.01), num(.001, 3)][k]}", at='start')
        s.text(400, y, '=')
        digits = num(float(c) * .1 ** k, k + 1)
        for i, d in enumerate(digits):
            s.text(450 + 22 * i, y, d, COLOURS[k] if i == k + 2 else INK, size=20, bold=i == k + 2)
    s.line(430, 206, 600, 206, INK, 2)
    for i, d in enumerate(num(.2413, 4)):
        s.text(450 + 22 * i, 240, d, COLOURS[i - 2] if i > 1 else INK, size=24, bold=True)
    s.text(390, 240, t['sum'])
    s.save('05', lang, next(names))

    s = Sheet(700, 410)
    q = s.plane(130, 350, 400, (0, 1), (0, 1), grid=False, numbers=False, unit_y=270, names=(t['s'], t['g']))
    for v in (.2, .4, .6, .8, 1):
        s.line(*q(v, 0), *q(v, 1), PALE, 1)
        s.line(*q(0, v), *q(1, v), PALE, 1)
        s.text(q(v, 0)[0], 370, num(v), GREY, size=14)
        s.text(120, q(0, v)[1] + 5, num(v), GREY, at='end', size=14)
    s.text(120, 370, '0', GREY, at='end', size=14)
    s.curve([q(i / 60, float(value(p, i / 60))) for i in range(61)], BLUE, 3)
    m = float(slope(p, 1))
    s.line(*q(.55, 1 - .45 * m), *q(1.05, 1 + .05 * m), ORANGE, 2.5)
    s.dot(*q(1, 1), ORANGE, 6)
    s.dot(*q(0, .2), BLUE, 6)
    s.text(q(.64, 0)[0], q(0, .3)[1], t['slope'], at='start', bold=True)
    s.text(q(.05, 0)[0], q(0, .1)[1], t['start'], at='start', size=15)
    s.save('06', lang, next(names))

    s = Sheet(700, 420)
    q = s.plane(120, 360, 380, (0, 1), (0, 2), grid=False, numbers=False, unit_y=140, names=('', t['g']))
    s.rect(490, 350, 40, 20, '#fff')
    s.arrow(480, 360, 640, 360, GREY, 1.5, head=8)
    s.text(650, 365, t['s'], at='start', size=15)
    for v in (.5, 1):
        s.line(*q(v, 0), *q(v, 2), PALE, 1)
        s.text(q(v, 0)[0], 380, num(v), GREY, size=14)
        s.text(110, q(0, v)[1] + 5, num(v), GREY, at='end', size=14)
        s.line(*q(0, v), *q(1.2, v), PALE, 1)
    s.text(110, q(0, 2)[1] + 5, num(2), GREY, at='end', size=14)
    s.line(*q(0, 2), *q(1.2, 2), PALE, 1)
    s.text(110, 380, '0', GREY, at='end', size=14)
    s.line(*q(1.2, 0), *q(1.2, 2.1), GREY, 1.8, '6 5')
    s.text(q(1.2, 0)[0], 404, t['wall'], size=15)
    s.curve([q(i / 200, door(i / 200)) for i in range(221)], BLUE, 3)
    s.line(*q(.86, 1 - .14 * 6), *q(1.12, 1 + .12 * 6), ORANGE, 2.5)
    s.dot(*q(1, 1), ORANGE, 6)
    s.text(q(.96, 0)[0], q(0, 1.2)[1], t['slope6'], at='end', bold=True)
    s.save('07', lang, next(names))

    s = Sheet(700, 214)
    s.road(t['road'], w=204)
    s.save('08', lang, next(names))


if __name__ == '__main__':
    both(draw, TEXT)
