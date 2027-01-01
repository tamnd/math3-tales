"""The pictures of tale 12.5, drawn from the numbers in sums.py."""
from math import log10

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import BACK, LISTS, STEPS, WALK, reach

GREEN = '#398d76'
GLOW = '#f6d77a'
TEXT = {
    'en': dict(big=('1,000', '10,000'),
        home='home', river='to the river', woods='to the woods', window='window', lamp='lamp', flights='number of flights', throws='number of throws', up='up: lamps towards the river', visits='mean number of returns',
        names=['street', 'net', 'space'], net='in the net: 1/4 each', space='in space: 1/6 each',
        road=[('A fair moth', 'left or right, 1/2 each'), ('A window at lamp N', 'from lamp 1: 1/N'), ('Certain return', 'with an infinite mean time'), ('Count the visits', 'add the chances at home'), ('Compare the sums', 'do they have a bound?'), ('Street, net, space', 'certain, certain, not')],
        titles=['A street with a row of lamps at night, a moth beside the lamp next to home', 'Points that rise in equal steps from 0 at home to 1 at the window at lamp 4',
                'A line of 200 throws that goes up and down and meets the height of home seven times', 'A crossing with four arrows, and a crossing in space with six arrows',
                'Three curves for the mean number of returns: the street runs off the sheet, the net rises evenly, space stays near one half', 'Two rows of three boxes: the street with a window, and the count of the visits for street, net and space',
                'Oliver, Alice and the small girl under the first lamp, with a moth on it']),
    'vi': dict(big=('1000', '10 000'),
        home='nhà', river='về phía sông', woods='về phía rừng', window='cửa sổ', lamp='ngọn đèn', flights='số lần bay', throws='số lần tung', up='lên trên: số đèn về phía sông', visits='số lần trở lại trung bình',
        names=['con phố', 'mạng lưới phố', 'không gian'], net='trên mạng lưới phố: mỗi hướng 1/4', space='trong không gian: mỗi hướng 1/6',
        road=[('Bướm không thiên vị', 'trái, phải: mỗi bên 1/2'), ('Cửa sổ ở đèn số N', 'từ ngọn đèn số 1: 1/N'), ('Chắc chắn trở lại', 'chờ trung bình vô hạn'), ('Đếm số lần ghé', 'cộng xác suất đang ở nhà'), ('So các tổng', 'tổng có bị chặn không?'), ('Phố, lưới, không gian', 'chắc, chắc, không chắc')],
        titles=['Một con phố ban đêm với một hàng đèn, con bướm ở cạnh ngọn đèn kế bên nhà', 'Các điểm tăng từng bước bằng nhau, từ 0 ở nhà đến 1 ở cửa sổ tại ngọn đèn số 4',
                'Đường gấp khúc của 200 lần tung, lên lên xuống xuống và bảy lần gặp lại độ cao của nhà', 'Một ngã tư với bốn mũi tên, và một nút trong không gian với sáu mũi tên',
                'Ba đường cho số lần trở lại trung bình: con phố vọt ra khỏi hình, mạng lưới phố tăng đều, không gian đứng gần một nửa', 'Hai hàng, mỗi hàng ba ô: con phố có cửa sổ, và cách đếm số lần ghé cho con phố, mạng lưới phố và không gian',
                'Oliver, Alice và cô bé dưới ngọn đèn đầu tiên, trên đèn có một con bướm']),
}


def lamp(s, x, y, h=120, own=False, light=True):
    if light:
        s.dot(x, y - h - 8, '#fbeec2' if not own else GLOW, 26)
    s.line(x, y, x, y - h + 4, INK, 5)
    s.rect(x - 11, y - 5, 22, 6, INK, r=2)
    s.poly([(x - 9, y - h + 4), (x + 9, y - h + 4), (x + 13, y - h - 20), (x - 13, y - h - 20)], ORANGE if own else GLOW, INK, 1.6)
    s.poly([(x - 16, y - h - 20), (x + 16, y - h - 20), (x, y - h - 32)], INK)


def moth(s, x, y, k=1.0, c='#7a6a4f'):
    for d in (-1, 1):
        s.path(f'M{x} {y - 4 * k}C{x + d * 10 * k} {y - 22 * k} {x + d * 28 * k} {y - 16 * k} {x + d * 24 * k} {y - 2 * k}C{x + d * 22 * k} {y + 4 * k} {x + d * 8 * k} {y + 4 * k} {x} {y + 2 * k}z', fill='#cbb98f', stroke=c, width=1.5)
        s.path(f'M{x} {y + 1 * k}C{x + d * 14 * k} {y + 2 * k} {x + d * 18 * k} {y + 16 * k} {x + d * 9 * k} {y + 17 * k}C{x + d * 4 * k} {y + 16 * k} {x} {y + 8 * k} {x} {y + 1 * k}z', fill='#dccdab', stroke=c, width=1.5)
        s.dot(x + d * 15 * k, y - 8 * k, ORANGE, 2.8 * k)
        s.path(f'M{x} {y - 9 * k}q{d * 3 * k} {-7 * k} {d * 8 * k} {-9 * k}', stroke=c, width=1.3)
    s.path(f'M{x} {y - 10 * k}v{22 * k}', stroke=c, width=4 * k, extra='stroke-linecap="round"')


def street(t, num):
    s = Sheet(700, 268)
    s.rect(0, 0, 700, 268, '#dfe5f1')
    s.rect(0, 206, 700, 62, '#c9cedb')
    for i in range(-3, 4):
        x = 350 + 100 * i
        lamp(s, x, 212, own=i == 0)
        s.text(x, 236, abs(i), bold=i == 0)
    s.text(350, 256, t['home'], bold=True, size=15)
    moth(s, 450, 38, 1.0)
    for d in (-1, 1):
        s.path(f'M{450 + d * 26} 34q{d * 20} -14 {d * 40} 12', stroke=ORANGE, width=2, extra='stroke-dasharray="5 5"')
        s.text(450 + d * 60, 24, '1/2', size=15)
    s.arrow(76, 253, 22, 253, INK, 2)
    s.text(84, 258, t['river'], at='start', size=15)
    s.arrow(624, 253, 678, 253, INK, 2)
    s.text(616, 258, t['woods'], at='end', size=15)
    return s


def steps(t, num):
    s = Sheet(700, 300)
    h = reach(4)

    def at(i):
        return 110 + 120 * i, 236 - 180 * float(h[i])
    for i in range(5):
        s.line(110, at(i)[1], 590, at(i)[1], PALE, 1.5)
        s.text(98, at(i)[1] + 5, '0' if i == 0 else '1' if i == 4 else f'{h[i].numerator}/{h[i].denominator}', at='end')
    s.line(110, 236, 590, 236, GREY, 1.5)
    for i in range(4):
        (a, b), (c, d) = at(i), at(i + 1)
        s.path(f'M{a} {b}H{c}V{d}', stroke=GREY, width=1.6, extra='stroke-dasharray="4 5"')
        s.line(a, b, c, d, BLUE, 2.5)
    for i in range(5):
        s.dot(*at(i), ORANGE if i == 1 else BLUE, 7 if i == 1 else 6)
        s.text(at(i)[0], 260, i)
    s.text(110, 282, t['home'], bold=True)
    s.text(590, 282, t['window'], bold=True)
    s.text(350, 282, t['lamp'], size=15)
    moth(s, at(1)[0], at(1)[1] - 30, .8)
    return s


def walk(t, num):
    s = Sheet(700, 292)
    top = max(WALK)

    def at(n):
        return 70 + 2.95 * n, 26 + 10.6 * (top - WALK[n])
    zero = 26 + 10.6 * top
    for k in (5, 10, 15):
        s.line(70, zero - 10.6 * k, 660, zero - 10.6 * k, PALE, 1.5)
        s.text(60, zero - 10.6 * k + 5, k, at='end', size=14)
    s.line(70, zero, 660, zero, ORANGE, 2)
    s.text(60, zero + 5, t['home'], ORANGE, at='end', size=15, bold=True)
    s.curve([at(n) for n in range(STEPS + 1)], BLUE, 2)
    for n in BACK:
        s.dot(*at(n), ORANGE, 5)
    for n in (0, 50, 100, 150, 200):
        s.text(70 + 2.95 * n, 262, n, size=14)
    s.text(365, 284, t['throws'], size=15)
    s.text(78, 20, t['up'], at='start', size=14)
    return s


def crossings(t, num):
    s = Sheet(700, 282)
    cx, cy = 180, 130
    for d in (-80, 0, 80):
        s.line(cx - 120, cy + d, cx + 120, cy + d, PALE, 7)
        s.line(cx + d, cy - 120, cx + d, cy + 120, PALE, 7)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        s.arrow(cx + 12 * dx, cy + 12 * dy, cx + 68 * dx, cy + 68 * dy, BLUE, 3)
    for a in (-80, 0, 80):
        for b in (-80, 0, 80):
            s.dot(cx + a, cy + b, ORANGE if a == b == 0 else GREY, 8 if a == b == 0 else 5)
    s.text(cx, 272, t['net'], bold=True)
    cx = 520

    def at(x, y, z):
        return cx + 74 * x + 40 * y, cy - 74 * z + 26 * y * -1
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            s.line(*at(-1, a, b), *at(1, a, b), '#dfe3ea', 1.5)
            s.line(*at(a, -1, b), *at(a, 1, b), '#dfe3ea', 1.5)
            s.line(*at(a, b, -1), *at(a, b, 1), '#dfe3ea', 1.5)
    for v, c in (((1, 0, 0), BLUE), ((-1, 0, 0), BLUE), ((0, 1, 0), BLUE), ((0, -1, 0), BLUE), ((0, 0, 1), GREEN), ((0, 0, -1), GREEN)):
        (x, y), (p, q) = at(0, 0, 0), at(*v)
        s.arrow(x + (p - x) * .16, y + (q - y) * .16, x + (p - x) * .88, y + (q - y) * .88, c, 3)
        s.dot(p, q, GREY, 5)
    s.dot(*at(0, 0, 0), ORANGE, 8)
    s.text(cx, 272, t['space'], bold=True)
    return s


def returns(t, num):
    s = Sheet(700, 312)

    def at(n, v):
        return 80 + 130 * log10(2 * n), 256 - 74 * v
    for v in range(4):
        s.line(80, 256 - 74 * v, 600, 256 - 74 * v, PALE if v else GREY, 1.5)
        s.text(70, 261 - 74 * v, v, at='end', size=14)
    for k, words in enumerate(('1', '10', '100', *t['big'])):
        s.line(80 + 130 * k, 252, 80 + 130 * k, 260, GREY, 1.5)
        s.text(80 + 130 * k, 278, words, size=14)
    s.text(340, 302, t['flights'], size=15)
    s.text(56, 18, t['visits'], at='start', size=15)
    ends = []
    for u, colour in zip(LISTS, (BLUE, ORANGE, GREEN), strict=True):
        total, points = 0, []
        for n in range(1, len(u)):
            total += u[n]
            if total > 3.15:
                break
            if n < 40 or n % 25 == 0:
                points.append(at(n, total))
        s.curve(points, colour, 3)
        ends.append(points[-1])
    s.text(ends[0][0] + 12, ends[0][1] + 8, t['names'][0], BLUE, at='start', bold=True)
    s.text(ends[1][0] - 130, ends[1][1] + 34, t['names'][1], ORANGE, at='end', bold=True)
    s.text(ends[2][0] - 60, ends[2][1] - 14, t['names'][2], GREEN, at='end', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 190)
    s.road(t['road'][:3], w=208)
    s.road(t['road'][3:], w=208, y=106)
    return s


def evening(t, num):
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#d3dbea')
    s.rect(0, 238, 700, 62, '#bcc4d4')
    s.rect(478, 0, 150, 238, '#a9aebb', INK, 1.5)
    for row in range(8):
        s.line(478, 28 + 30 * row, 628, 28 + 30 * row, '#959baa', 1.2)
        for k in range(4):
            s.line(496 + 38 * k + 14 * (row % 2), 28 + 30 * row, 496 + 38 * k + 14 * (row % 2), -2 + 30 * row, '#959baa', 1.2)
    s.path('M520 238v-70a34 34 0 0 1 68 0v70z', fill='#7a4a2b', stroke=INK, width=2)
    s.dot(576, 200, GLOW, 3)
    s.dot(350, 92, '#f7ecc4', 88)
    lamp(s, 350, 250, 150, own=True)
    moth(s, 350, 58, .8)
    s.add(kit.person('oliver', 210, 262, 1.0, 1))
    s.add(kit.person('alice', 272, 262, 1.0, 1))
    s.add(kit.person(('clara', dict(coat='#d9a41c', hair='#8a5a2b', h=112)), 420, 262, .64, -1))
    lamp(s, 60, 246, 92)
    return s


PICTURES = (street, steps, walk, crossings, returns, road, evening)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


if __name__ == '__main__':
    both(draw, TEXT)
