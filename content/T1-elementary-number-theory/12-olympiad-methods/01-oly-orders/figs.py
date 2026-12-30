"""The six pictures of T1 12.1: the recipe, three dials, the lamps, the divisors of 77, the numbers up to 45 and the road."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import DIALS, TRIALS, order, walk

TEXT = {
    'en': dict(
        start='start', twice='doubled', cat='one for the cat', share='3 guests, 2 buns each', over='1 bun over', dial='dial of', steps='steps back to 1',
        step='number of doublings', on='lamp burns: the walk is at 1', off='dark', div='divisors of 77', small='numbers below 7', both='in both rows',
        one='one more than a multiple of 11', prime='and also a prime',
        road=[('A riddle', 'does n divide 2ⁿ − 1?'), ('Ask one divisor', 'a prime p of n'), ('Walk on its dial', 'the order of 2'),
              ('The order divides n', 'lamps at its multiples'), ('The first prime', 'nothing below it but 1'), ('No such n', 'p would divide 1')],
        titles=['One bun becomes 2, 4 and 8. One bun goes to the cat, three guests get two each and one is left over',
                'Three dials with arrows. On 3 the walk is 1, 2. On 5 it is 1, 2, 4, 3. On 7 it is 1, 2, 4',
                'Three rows of lamps for the steps 1 to 36. The row of 3 burns at each second step, the row of 5 at each fourth, the row of 7 at each third',
                'The divisors 1, 7, 11 and 77 above the numbers 1 to 6. Only 1 is in both rows',
                'The numbers 1 to 45 with 12, 23, 34 and 45 marked, and 23 as the one prime among them',
                'Six steps from the riddle to the proof that there is no such number']),
    'vi': dict(
        start='lúc đầu', twice='gấp đôi', cat='một chiếc biếu mèo', share='3 khách, mỗi người 2 chiếc', over='thừa 1 chiếc', dial='mặt số', steps='bước thì về 1',
        step='số lần gấp đôi', on='đèn sáng: bột đứng ở 1', off='đèn tắt', div='các ước của 77', small='các số nhỏ hơn 7', both='có ở cả hai hàng',
        one='hơn một bội của 11 đúng 1', prime='lại là số nguyên tố',
        road=[('Câu đố', 'n có là ước của 2ⁿ − 1?'), ('Hỏi một ước thôi', 'ước nguyên tố p của n'), ('Đi vòng trên mặt số', 'cấp của 2'),
              ('Cấp là ước của n', 'đèn sáng ở các bội'), ('Ước nguyên tố nhỏ nhất', 'bên dưới chỉ có 1'), ('Không có n nào', 'p là ước của 1: vô lý')],
        titles=['Một viên bột thành 2, 4 rồi 8. Một chiếc biếu mèo, ba khách mỗi người hai chiếc, thừa một chiếc',
                'Ba mặt số có mũi tên. Trên mặt số 3 đi 1, 2. Trên mặt số 5 đi 1, 2, 4, 3. Trên mặt số 7 đi 1, 2, 4',
                'Ba hàng đèn cho các bước 1 đến 36. Hàng của 3 sáng hai bước một lần, hàng của 5 bốn bước, hàng của 7 ba bước',
                'Các ước 1, 7, 11, 77 đặt trên các số 1 đến 6. Chỉ số 1 có ở cả hai hàng',
                'Các số từ 1 đến 45, đánh dấu 12, 23, 34, 45, trong đó chỉ 23 là số nguyên tố',
                'Sáu bước từ câu đố đến kết luận không có số nào như vậy']),
}
BUN = '#d8a657'


def bun(s, x, y, r=11, edge=INK):
    s.path(f'M{x - r} {y}C{x - r} {y - r * 1.3} {x + r} {y - r * 1.3} {x + r} {y}C{x + r} {y + r * .45} {x - r} {y + r * .45} {x - r} {y}Z', fill=BUN, stroke=edge, width=1.4)


def recipe(t, num):
    s = Sheet(700, 290)
    for i, n in enumerate((1, 2, 4, 8)):
        x = 60 + i * 112
        for k in range(n):
            bun(s, x + (k % 2) * 27 - (13 if n > 1 else 0), 128 - (k // 2) * 24)
        s.text(x, 164, str(n), bold=True, size=18)
        if i:
            s.arrow(x - 80, 118, x - 36, 118, INK, 2)
        s.text(x, 186, t['twice'] if i else t['start'], size=14)
    s.arrow(438, 100, 492, 66, INK, 2)
    s.arrow(438, 124, 492, 172, INK, 2)
    s.add(kit.cat(540, 82, .95, look=-1))
    bun(s, 512, 82)
    s.text(620, 60, '1', bold=True, size=18)
    s.text(560, 108, t['cat'], size=15)
    for k in range(3):
        x = 520 + k * 42
        s.rect(x - 17, 164, 34, 58, SAND, INK, 1.2, r=6)
        bun(s, x, 186)
        bun(s, x, 210)
    bun(s, 658, 210, edge=ORANGE)
    s.ring(658, 206, 20, 20, ORANGE, 2.5, dash='')
    s.text(556, 246, t['share'], size=15)
    s.text(680, 268, t['over'], at='end', size=15, bold=True)
    return s


def at(cx, cy, r, k, p):
    a = 2 * pi * k / p
    return cx + r * sin(a), cy - r * cos(a)


def dials(t, num):
    s, r = Sheet(700, 292), 80
    for (cx, p) in zip((120, 350, 580), DIALS, strict=True):
        cy, w = 120, walk(p)
        s.ring(cx, cy, r, r, PALE, 3, dash='')
        for a, b in zip(w, w[1:] + [1], strict=True):
            (x1, y1), (x2, y2) = at(cx, cy, r, a, p), at(cx, cy, r, b, p)
            if p == 3:  # two arrows between the same two places, one above the other
                d = 9 if a == 1 else -9
                s.arrow(x1 + (-20 if a == 1 else 20), y1 + d, x2 + (20 if a == 1 else -20), y2 + d, ORANGE, 3)
                continue
            length = ((x2 - x1)**2 + (y2 - y1)**2)**.5
            ux, uy = (x2 - x1) / length, (y2 - y1) / length
            s.arrow(x1 + 19 * ux, y1 + 19 * uy, x2 - 19 * ux, y2 - 19 * uy, ORANGE, 3)
        for k in range(p):
            x, y = at(cx, cy, r, k, p)
            s.dot(x, y, INK if k in w else GREY, 17)
            s.dot(x, y, BLUE if k == 1 else ('#fff' if k in w else PALE), 15.5)
            s.text(x, y + 6, k, '#fff' if k == 1 else INK, bold=k in w)
        s.text(cx, 250, f"{t['dial']} {p}", bold=True, size=17)
        s.text(cx, 274, f"{order(p)} {t['steps']}", size=15)
    return s


def lamps(t, num):
    s, x0, u = Sheet(700, 224), 74, 17
    for n in (15, 21, 35):
        s.rect(x0 + (n - 1) * u - 9, 14, 18, 140, SAND, INK, 1.2, r=5)
        s.text(x0 + (n - 1) * u, 174, n, bold=True, size=15)
    for i, p in enumerate(DIALS):
        y, d = 38 + i * 44, order(p)
        s.text(24, y + 6, p, bold=True, size=18)
        for n in range(1, 37):
            x = x0 + (n - 1) * u
            if n % d == 0:
                s.dot(x, y, ORANGE, 7)
            else:
                s.dot(x, y, GREY, 4)
                s.dot(x, y, '#fff', 2.8)
    for n in (1, 5, 10, 25, 30):
        s.text(x0 + (n - 1) * u, 174, n, GREY, size=14)
    s.dot(80, 206, ORANGE, 7)
    s.text(96, 211, t['on'], at='start', size=15)
    s.dot(380, 206, GREY, 4)
    s.dot(380, 206, '#fff', 2.8)
    s.text(394, 211, t['off'], at='start', size=15)
    s.text(676, 211, t['step'], at='end', size=15)
    return s


def squeeze(t, num):
    s, x0, w = Sheet(700, 200), 200, 50
    s.text(180, 56, t['div'], at='end')
    s.text(180, 126, t['small'], at='end')
    for i, v in enumerate((1, 7, 11, 77)):
        s.cell(x0 + (0 if i == 0 else 330 + (i - 1) * 56), 30, 44, 38, v, ORANGE if i == 0 else BLUE, .3 if i == 0 else .15, bold=i == 0)
    for v in range(1, 7):
        s.cell(x0 + (v - 1) * w, 100, 44, 38, v, ORANGE if v == 1 else GREY, .3 if v == 1 else .15, bold=v == 1)
    s.rect(x0 - 8, 20, 60, 128, 'none', ORANGE, 2.5, r=8)
    s.line(x0 + 315, 20, x0 + 315, 148, GREY, 1.5, '5 5')
    s.text(x0 + 22, 174, t['both'], bold=True, size=15)
    return s


def strip(t, num):
    s, w = Sheet(700, 262), 44
    for n in range(1, 46):
        i, j = divmod(n - 1, 11)
        x, y = 104 + j * w, 14 + i * 38
        good = n in TRIALS
        s.cell(x, y, 38, 32, n, ORANGE if n == 23 else BLUE if good else GREY, .55 if n == 23 else .22 if good else .07, INK if good else GREY, bold=good)
    s.rect(104, 226, 22, 20, BLUE, r=4, opacity=.22)
    s.text(134, 242, t['one'], at='start', size=15)
    s.rect(402, 226, 22, 20, ORANGE, r=4, opacity=.55)
    s.text(432, 242, t['prime'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (recipe, dials, lamps, squeeze, strip, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
