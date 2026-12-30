"""The seven pictures of T1 10.1, drawn from the primes in sums.py."""
from math import log

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BLOCKS, COUNT, PRIMES, pi, psi, theta

LIGHT, TULLA = '#f6c945', dict(h=112, coat='#5d6b3f', hair='#d8d4cc')
TEXT = {
    'en': dict(
        owner=['owned by 2', 'owned by 3', 'owned by 5'], stone='stone', houses='houses', stairs='houses up to this stone',
        pair='near neighbours', dark='13 stones without a house', sign=['THE END', 'OF THE ROAD'],
        zeros=['10', '100', '1,000', '10,000', '100,000', '1,000,000'], mean='stones for one house', guide='grows by 2.303 for each zero',
        hundred='hundred', expect='expected by the logarithm', theta='θ: a weight at each house', psi='ψ: also at the powers', one='each stone counts for 1',
        road=[('The old rule', 'a house owns its multiples'), ('The staircase', 'π(x) counts the houses'), ('Single gaps', 'near or far, no order'),
              ('The average', '2.3 more for each zero'), ('The guess', 'x / log x houses'), ('The weights', 'θ and ψ follow the line')],
        titles=['Thirty stones in two rows with houses at 2, 3, 5, 7, 11, 13, 17, 19, 23 and 29. Lines under the stones show the multiples of 2, 3 and 5',
                'A staircase that goes up by one at each prime and reaches 25 at stone 100',
                'The stones 100 to 132. Houses at 101, 103, 107, 109, 113, 127 and 131, and a sign at 124',
                'Six points: 2.5, 4.0, 6.0, 8.1, 10.4 and 12.7 over 10 to 1,000,000, beside a straight grey line',
                'Ten bars: 25, 21, 16, 16, 17, 14, 16, 14, 15 and 14 houses, with dashed marks that go down slowly',
                'Two staircases for theta and psi near the diagonal line up to stone 100',
                'Six steps: the old rule, the staircase, single gaps, the average, the guess, the weights']),
    'vi': dict(
        owner=['của nhà số 2', 'của nhà số 3', 'của nhà số 5'], stone='số trên mốc', houses='số nhà', stairs='số nhà tính đến mốc này',
        pair='hai nhà sát nhau', dark='13 mốc không có nhà', sign=['HẾT', 'ĐƯỜNG'],
        zeros=['10', '100', '1000', '10 000', '100 000', '1 000 000'], mean='bao nhiêu mốc thì có một nhà', guide='thêm 2,303 cho mỗi số 0',
        hundred='trăm thứ', expect='logarit dự đoán', theta='θ: mỗi nhà một quả cân', psi='ψ: thêm cả các lũy thừa', one='mỗi mốc tính là 1',
        road=[('Lệ cũ', 'mỗi nhà giữ các bội'), ('Cầu thang', 'π(x) đếm số nhà'), ('Từng khoảng trống', 'gần xa thất thường'),
              ('Trung bình', 'thêm số 0, thêm 2,3'), ('Phỏng đoán', 'có x / log x nhà'), ('Quả cân', 'θ và ψ bám đường thẳng')],
        titles=['Ba mươi mốc đá xếp hai hàng, có nhà ở 2, 3, 5, 7, 11, 13, 17, 19, 23 và 29. Các vạch bên dưới chỉ bội của 2, 3 và 5',
                'Cầu thang lên một bậc ở mỗi số nguyên tố và tới 25 ở mốc 100',
                'Các mốc từ 100 đến 132. Có nhà ở 101, 103, 107, 109, 113, 127 và 131, tấm biển ở 124',
                'Sáu điểm 2,5; 4,0; 6,0; 8,1; 10,4 và 12,7 ứng với 10 đến 1 000 000, bên cạnh một đường thẳng xám',
                'Mười cột: 25, 21, 16, 16, 17, 14, 16, 14, 15 và 14 nhà, có vạch đứt thấp dần',
                'Hai cầu thang theta và psi nằm sát đường chéo đến mốc 100',
                'Sáu bước: lệ cũ, cầu thang, từng khoảng trống, trung bình, phỏng đoán, quả cân']),
}


def house(s, x, y, w=26, lit=True, wall=BLUE):
    """A house on the ground line y with its middle at x, and a lit window."""
    h = w * .8
    s.poly([(x - w * .62, y - h), (x, y - h - w * .55), (x + w * .62, y - h)], fill=INK)
    s.rect(x - w / 2, y - h, w, h, wall)
    s.rect(x - w * .2, y - h * .72, w * .4, w * .4, LIGHT if lit else '#fff', INK, 1)


def first(t, num):
    s = Sheet(700, 356)
    colours = (BLUE, ORANGE, GREY)
    for m in range(1, 31):
        row, k = divmod(m - 1, 15)
        x, y = 32 + 45.4 * k, 78 + 146 * row
        s.line(x - 22, y, x + 22, y, INK, 2)
        s.rect(x - 15, y + 6, 30, 24, SAND, GREY, 1, 6)
        s.text(x, y + 23, m, size=15, bold=m in PRIMES[:10])
        if m in PRIMES[:10]:
            house(s, x, y, 28)
        for i, p in enumerate((2, 3, 5)):
            if m % p == 0 and m > p:
                s.line(x - 14, y + 42 + 11 * i, x + 14, y + 42 + 11 * i, colours[i], 5, '1 8' if i == 2 else '')
    for i in range(3):
        x = 90 + 200 * i
        s.line(x, 330, x + 34, 330, colours[i], 5, '1 8' if i == 2 else '')
        s.text(x + 46, 335, t['owner'][i], at='start', size=15)
    return s


def stairs(t, num):
    s = Sheet(700, 370)
    p = s.plane(56, 316, 5.9, (0, 100), (0, 25), step=10, unit_y=10.4, numbers=False)
    for j in (5, 10, 15, 20, 25):
        s.line(*p(0, j), *p(100, j), PALE, 1)
        s.text(46, p(0, j)[1] + 5, j, at='end', size=14)
    for i in range(10, 101, 10):
        s.text(p(i, 0)[0], 336, i, size=14)
    points = [p(0, 0)]
    for k, q in enumerate(PRIMES[:25]):
        points += [p(q, k), p(q, k + 1)]
    s.curve([*points, p(100, 25)], BLUE, 3)
    for k, q in enumerate(PRIMES[:25]):
        s.dot(*p(q, k + 1), ORANGE, 4)
    s.text(70, 30, t['stairs'], at='start', size=15)
    s.text(p(100, 0)[0] + 6, 358, t['stone'], at='end', size=15)
    return s


def dark(t, num):
    s = Sheet(700, 250)
    def x(m):
        return 26 + 20.2 * (m - 100)
    s.rect(x(113.5), 26, x(126.5) - x(113.5), 124, '#39405c', r=6)
    s.line(12, 150, 688, 150, INK, 2.5)
    for m in range(100, 133):
        s.line(x(m), 150, x(m), 160, INK, 1.5)
        if m in PRIMES:
            house(s, x(m), 150, 24)
            s.text(x(m), 180, m, size=15, bold=True)
    s.text(x(120), 58, t['dark'], '#fff', size=16)
    s.line(x(124), 150, x(124), 112, '#c9a86a', 5)
    s.rect(x(124) - 56, 76, 100, 42, '#f0dfb6', INK, 1.5, 3)
    for i, w in enumerate(t['sign']):
        s.text(x(124) - 6, 93 + 18 * i, w, size=14, bold=True)
    s.text(x(124), 180, 124, size=15)
    s.add(kit.person('oliver', x(119.6), 150, .66, 1, 30))
    for a, b in ((101, 103), (107, 109)):
        s.size(x(a), 200, x(b), 200)
    s.text(x(105), 226, t['pair'], size=15)
    return s


def mean(t, num):
    s = Sheet(700, 360)
    p = s.plane(80, 300, 96, (0, 6), (0, 14), step=2, unit_y=18, numbers=False)
    for j in range(2, 15, 2):
        s.line(*p(0, j), *p(6, j), PALE, 1)
        s.text(70, p(0, j)[1] + 5, j, at='end', size=14)
    s.line(*p(.4, log(10) * .4), *p(6, log(10) * 6), GREY, 2, '7 6')
    for k, m in enumerate(COUNT, 1):
        v = m / COUNT[m]
        s.dot(*p(k, v), ORANGE, 7)
        s.text(p(k, v)[0] + (8 if k < 6 else -4), p(k, v)[1] + 25, num(v, 1), size=16, bold=True)
        s.text(p(k, 0)[0], 322, t['zeros'][k - 1], size=15)
    s.text(92, 34, t['mean'], at='start', size=15)
    s.text(p(3.9, 0)[0], p(0, 11)[1], t['guide'], at='end', size=15)
    s.text(p(3, 0)[0], 348, t['stone'], size=15)
    return s


def blocks(t, num):
    s = Sheet(700, 340)
    for k, v in enumerate(BLOCKS):
        x, y = 66 + 62 * k, 280
        s.rect(x - 21, y - 8.4 * v, 42, 8.4 * v, BLUE, r=3)
        s.text(x, y - 14, v, '#fff', size=18, bold=True)
        e = sum(1 / log(m) for m in range(max(100 * k, 2), 100 * k + 100))
        s.line(x - 27, y - 8.4 * e, x + 27, y - 8.4 * e, INK, 3, '5 5')
        s.text(x, 300, k + 1, size=15)
    s.line(30, 280, 662, 280, INK, 2)
    s.text(345, 326, t['hundred'], size=15)
    s.line(392, 34, 440, 34, INK, 3, '5 5')
    s.text(450, 39, t['expect'], at='start', size=15)
    return s


def weights(t, num):
    s = Sheet(700, 420)
    p = s.plane(56, 372, 5.9, (0, 100), (0, 100), unit_y=3.35, grid=False, numbers=False)
    for j in range(20, 101, 20):
        s.line(*p(0, j), *p(100, j), PALE, 1)
        s.text(46, p(0, j)[1] + 5, j, at='end', size=14)
        s.text(p(j, 0)[0], 392, j, size=14)
    s.line(*p(0, 0), *p(100, 100), GREY, 2, '7 6')
    for f, c, w in ((theta, BLUE, 3), (psi, ORANGE, 3)):
        points, v = [p(0, 0)], 0
        for m in range(1, 101):
            points += [p(m, v), p(m, f(m))]
            v = f(m)
        s.curve(points, c, w)
    for i, (c, key, d) in enumerate(((ORANGE, 'psi', ''), (BLUE, 'theta', ''), (GREY, 'one', '7 6'))):
        s.line(80, 44 + 24 * i, 116, 44 + 24 * i, c, 3, d)
        s.text(126, 49 + 24 * i, t[key], at='start', size=15)
    s.text(p(100, 0)[0] + 6, 412, t['stone'], at='end', size=15)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'], w=206)
    return s


PICTURES = [first, stairs, dark, mean, blocks, weights, road]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
assert pi(100) == 25
