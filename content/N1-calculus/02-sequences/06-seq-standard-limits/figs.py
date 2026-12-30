"""The pictures of tale 2.6."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import bound, left, race, root

PALSEV = ('officer', dict(coat='#e2b714', hair='#5a4632'))
GREEN = '#2f6b5e'
TEXT = {
    'en': dict(t1='A cake that is halved each day', day='day', card='half of the rest', book='the little book',
               t2='What is left of the cake and of the cheese', part='part left', days='days', cake='cake', cheese='cheese',
               t3='Growth and the staircase with equal steps', amount='amount', real='real amount', stairs='equal steps',
               t4='The roots of 1,000 go to 1', value='value', one='limit 1',
               t5='The n-th root of n rises to n = 3 and then falls to 1', peak='largest, at n = 3',
               t6='Five brackets and their ten pairs', bracket='bracket', pairs='10 pairs', h2='each pair gives h · h',
               t7='The quotient of the square of n and the n-th power of 2', top='peak',
               t8='A quotient that rises for a hundred terms and then falls to 0', ten=('n = 10:', 'about 4 billion'), share='per cent of the peak', far=('n = 300: still about', '2 million million'),
               t9='The road of tale 2.6',
               road=[('the slow ones', '1/n and its family'), ('cake and cheese', 'powers of r'), ('roots', 'go to 1'),
                     ('races', 'growth beats powers'), ('two tricks', 'simple interest, pairs'), ('a lamp on a kite', 'the next tale')]),
    'vi': dict(t1='Cái bánh mỗi ngày còn một nửa', day='ngày', card='một nửa chỗ còn lại', book='cuốn sổ nhỏ',
               t2='Phần còn lại của bánh và của pho mát', part='phần còn lại', days='số ngày', cake='bánh', cheese='pho mát',
               t3='Số tiền thật và cầu thang bậc đều', amount='số tiền', real='số tiền thật', stairs='bậc đều',
               t4='Các căn của 1000 đi về 1', value='giá trị', one='giới hạn 1',
               t5='Căn bậc n của n đi lên đến n = 3 rồi đi xuống về 1', peak='lớn nhất, ở n = 3',
               t6='Năm thừa số và mười cặp', bracket='thừa số', pairs='10 cặp', h2='mỗi cặp cho h · h',
               t7='Thương của bình phương n và lũy thừa bậc n của 2', top='đỉnh',
               t8='Một thương đi lên suốt một trăm số hạng rồi về 0', ten=('n = 10:', 'khoảng 4 tỉ'), share='phần trăm so với đỉnh', far=('n = 300: vẫn còn', 'khoảng 2 nghìn tỉ'),
               t9='Con đường của truyện 2.6',
               road=[('bạn chậm chạp', '1/n và họ hàng'), ('bánh và pho mát', 'lũy thừa của r'), ('các căn bậc', 'đi về 1'),
                     ('những cuộc đua', 'cấp số nhân thắng'), ('hai cái mẹo', 'lãi đơn, các cặp'), ('đèn trên diều', 'truyện tiếp theo')]),
}


def cake(s, x, y, part, r=38):
    """A cake from above; the part that is left is coloured."""
    s.ring(x, y, r, colour=GREY)
    if part == 1:
        s.dot(x, y, INK, r + 1.5)
        s.dot(x, y, '#f3dcc0', r)
        s.dot(x, y, '#c2402e', 7)
        return
    a = 2 * pi * part
    s.path(f'M{x} {y} L{x} {y - r} A{r} {r} 0 {int(a > pi)} 1 {x + r * sin(a):.2f} {y - r * cos(a):.2f} Z', '#f3dcc0', INK, 2)


def pipe(s, x, y, look=1):
    s.line(x, y, x + 13 * look, y + 5, '#4a2f1e', 3)
    s.rect(x + 13 * look - 4, y - 3, 9, 12, '#4a2f1e', r=2)


def axis(s, p, ns, name):
    for n in ns:
        s.text(p(n, 0)[0], p(0, 0)[1] + 21, str(n), size=14)
    s.text(p(ns[-1], 0)[0] + 22, p(0, 0)[1] + 21, name, at='start', size=14)


def draw(lang, t, num):
    # 1: the cake on the first days
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#f6efe2')
    s.rect(0, 262, 700, 68, '#c9a27a')
    s.add(kit.person('oliver', 70, 262, 1.2, 1, 20), kit.person(PALSEV, 630, 262, 1.25, -1, 35))
    pipe(s, 617, 262 - 1.25 * 103, -1)
    s.rect(564, 97, 20, 26, '#7a3b2e', INK, 1.5, 2)
    s.text(574, 84, t['book'], size=15)
    s.rect(130, 252, 420, 12, '#8a5a2b', INK, 1.5, 3)
    for k in range(5):
        x = 180 + k * 80
        cake(s, x, 196, .5 ** k, 34)
        s.text(x, 290, f"{t['day']} {k}", size=15, bold=True)
        s.text(x, 313, '1' if k == 0 else f'1/{2 ** k}', size=15)
    s.rect(200, 60, 200, 44, '#fff', INK, 1.5, 4)
    s.text(300, 88, t['card'], bold=True)
    s.line(300, 104, 206, 160, GREY, 1.5)
    s.save('01', lang, t['t1'])

    # 2: cake and cheese
    s = Sheet(700, 320)
    p = s.plane(60, 276, 27, (0, 20), (0, 1), grid=False, unit_y=210, names=('', t['part']), numbers=False)
    for v in (.25, .5, .75, 1):
        s.line(*p(0, v), *p(20, v), '#e0e0e0', 1)
        s.text(50, p(0, v)[1] + 5, num(v), at='end', size=14)
    for n in range(0, 21):
        s.dot(*p(n, left(.5, n)), BLUE, 5.5)
        x, y = p(n, left(.9, n))
        s.rect(x - 5, y - 5, 10, 10, ORANGE)
    s.text(*p(6.4, .62), t['cheese'], ORANGE, 'start', 16, True)
    s.text(*p(3.4, .16), t['cake'], BLUE, 'start', 16, True)
    axis(s, p, range(0, 21, 2), t['days'])
    s.save('02', lang, t['t2'])

    # 3: Bernoulli's staircase
    s = Sheet(700, 350)
    p = s.plane(60, 306, 60, (0, 8), (0, 6), grid=False, unit_y=43, names=('', t['amount']), numbers=False)
    for v in range(1, 7):
        s.line(*p(0, v), *p(8, v), '#e0e0e0', 1)
        s.text(50, p(0, v)[1] + 5, str(v), at='end', size=14)
    for n in range(0, 9):
        real, low = (1.25) ** n, bound(.25, n)
        s.line(*p(n, low), *p(n, real), GREY, 1.5, '4 4')
        s.dot(*p(n, real), BLUE, 6)
        s.line(p(n, 0)[0] - 30 * (n > 0), p(0, low)[1], p(n, 0)[0] + 30, p(0, low)[1], ORANGE, 3)
        if n:
            s.line(p(n, 0)[0] - 30, p(0, low)[1], p(n, 0)[0] - 30, p(0, low - .25)[1], ORANGE, 3)
    s.text(p(8, 0)[0] + 38, p(0, 5.9)[1], t['real'], BLUE, 'start', 15, True)
    s.text(p(8, 0)[0] + 38, p(0, 3)[1] + 5, t['stairs'], ORANGE, 'start', 15, True)
    axis(s, p, range(0, 9), t['days'])
    s.save('03', lang, t['t3'])

    # 4: roots of 1,000
    s = Sheet(700, 320)
    p = s.plane(60, 276, 17.5, (0, 30), (0, 10), grid=False, unit_y=22, names=('', t['value']), numbers=False)
    for v in (2, 4, 6, 8, 10):
        s.line(*p(0, v), *p(30, v), '#e0e0e0', 1)
    for v in (1, 2, 4, 6, 8, 10):
        s.text(50, p(0, v)[1] + 5, str(v), at='end', size=14, bold=v == 1)
    s.line(*p(0, 1), *p(30, 1), ORANGE, 2)
    s.text(p(30, 1)[0] + 16, p(0, 1)[1] + 5, t['one'], ORANGE, 'start', 15, True)
    for n in range(3, 31):
        s.dot(*p(n, root(1000, n)), BLUE, 5)
    for n, dx, dy in ((3, 14, 5), (10, 0, -14)):
        x, y = p(n, root(1000, n))
        s.text(x + dx, y + dy, f"n = {n}: {num(root(1000, n), 3 if n > 3 else 0)}", at='start', size=15)
    axis(s, p, range(0, 31, 5), 'n')
    s.save('04', lang, t['t4'])

    # 5: the tug of war
    s = Sheet(700, 320)
    p = s.plane(60, 276, 17.5, (0, 30), (0, 5), grid=False, unit_y=42, names=('', t['value']), numbers=False)
    for v in range(6):
        if v:
            s.line(*p(0, v), *p(30, v), '#e0e0e0', 1)
        s.text(50, p(0, v)[1] + 5, num(1 + v / 10), at='end', size=14, bold=v == 0)
    s.line(*p(0, 0), *p(30, 0), ORANGE, 2.5)
    s.text(p(30, 0)[0] + 16, p(0, 0)[1] - 8, t['one'], ORANGE, 'start', 15, True)
    for n in range(1, 31):
        s.dot(*p(n, 10 * root(n, n) - 10), ORANGE if n == 3 else BLUE, 6)
    s.text(p(3, 0)[0] + 14, p(0, 10 * root(3, 3) - 10)[1] - 6, t['peak'], at='start', size=15)
    axis(s, p, range(0, 31, 5), 'n')
    s.save('05', lang, t['t5'])

    # 6: pairs of brackets
    s = Sheet(700, 290)
    spots = [(190 + 108 * sin(2 * pi * k / 5), 150 - 108 * cos(2 * pi * k / 5)) for k in range(5)]
    for i in range(5):
        for j in range(i):
            chosen = (i, j) == (3, 1)
            s.line(*spots[i], *spots[j], ORANGE if chosen else '#a9bccd', 5 if chosen else 2)
    for k, (x, y) in enumerate(spots):
        s.dot(x, y, INK, 18)
        s.dot(x, y, SAND, 16)
        s.text(x, y + 6, str(k + 1), bold=True)
    for k in range(5):
        x = 372 + k * 64
        on = k in (1, 3)
        s.rect(x - 30, 84, 60, 40, ORANGE if on else BLUE, INK, 1.5, 4, .3 if on else .1)
        s.text(x, 110, '1 + h', bold=on)
        s.text(x, 74, str(k + 1), size=14)
        s.text(x, 150, 'h' if on else '1', ORANGE if on else INK, bold=on, size=18)
    s.text(500, 190, t['h2'])
    s.text(500, 222, t['pairs'], bold=True)
    s.text(500, 40, t['bracket'], size=15)
    s.save('06', lang, t['t6'])

    # 7: n^2 against 2^n
    s = Sheet(700, 300)
    p = s.plane(60, 256, 44, (0, 12), (0, 1), grid=False, unit_y=170, names=('', t['value']), numbers=False)
    for v in (.5, 1):
        s.line(*p(0, v), *p(12.5, v), '#e0e0e0', 1)
        s.text(50, p(0, v)[1] + 5, num(v), at='end', size=14)
    for n in range(1, 13):
        v = float(race(2, 2, n))
        x, y = p(n, v)
        s.rect(x - 14, y, 28, 170 * v, ORANGE if n == 3 else BLUE)
        if n < 6 or n == 10:
            s.text(x, y - 8, num(v, {3: 3, 10: 3, 5: 2}.get(n)), size=14)
    axis(s, p, range(1, 13), 'n')
    s.save('07', lang, t['t7'])

    # 8: a hundred misleading terms
    s = Sheet(700, 320)
    p = s.plane(76, 266, 1.85, (0, 300), (0, 1), grid=False, step=400, unit_y=200, names=('', t['share']), numbers=False)
    for v in (.5, 1):
        s.line(*p(0, v), *p(300, v), '#e0e0e0', 1)
        s.text(66, p(0, v)[1] + 5, f'{round(100 * v)}%', at='end', size=14)
    s.text(66, p(0, 0)[1] + 5, '0%', at='end', size=14)
    s.arrow(p(300, 0)[0] - 10, p(0, 0)[1], p(300, 0)[0] + 18, p(0, 0)[1], GREY, 1.5, head=8)
    peak = race(10, 1.1, 105)
    s.curve([p(n, float(race(10, 1.1, n) / peak)) for n in range(1, 301, 2)], BLUE, 3)
    s.dot(*p(105, 1), ORANGE, 7)
    s.text(p(105, 0)[0], p(0, 1)[1] - 13, f"{t['top']}: n = 105", bold=True)
    s.dot(*p(10, 0), ORANGE, 6)
    for k in (0, 1):
        s.text(p(3, 0)[0], p(0, .76 - .1 * k)[1], t['ten'][k], at='start', size=15)
        s.text(p(300, 0)[0] + 8, p(0, .37 - .1 * k)[1], t['far'][k], at='end', size=15)
    s.dot(*p(300, 0), ORANGE, 6)
    s.line(p(300, 0)[0], p(0, .23)[1], p(300, 0)[0], p(0, .05)[1], GREY, 1.5)
    s.line(p(10, 0)[0], p(0, .63)[1], p(10, 0)[0], p(0, .05)[1], GREY, 1.5)
    axis(s, p, (0, 50, 100, 150, 200, 250, 300), 'n')
    s.save('08', lang, t['t8'])

    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('09', lang, t['t9'])


both(draw, TEXT)
