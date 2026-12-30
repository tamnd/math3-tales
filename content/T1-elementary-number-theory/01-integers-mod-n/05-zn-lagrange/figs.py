"""The pictures of T1 1.5."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import LINE, PAIRS13, SENT, SQUARES


def place(cx, cy, r, k, n):
    """Place k of n on a circle: 0 at the top, then clockwise."""
    a = 2 * pi * k / n
    return cx + r * sin(a), cy - r * cos(a)


TEXT = {
    'en': dict(t1='Who gets cake?', c7='7 chairs: two guests', c8='8 chairs: four guests', cake='cake', t2='Taking out roots', start='degree {}', root='root x = {}', out='takes out x − {}',
               t3='Each number and its square at seven chairs', t4='Five values and one mistake', heard='heard', right='belongs here', t5='Pairs with the product 1 at thirteen chairs', self='alone',
               t6='The road of this tale', road=[('Two plates', 'four guests at 8'), ('Zero divisors', '2 · 4 is a round'), ('Taking out roots', 'one degree each'), ('At most d roots', 'at a prime'),
                                                 ('A crackling tube', 'one rule fits'), ('Wilson', '1 and 12 are left')]),
    'vi': dict(t1='Ai được ăn bánh?', c7='7 ghế: hai người khách', c8='8 ghế: bốn người khách', cake='bánh', t2='Tách nghiệm', start='bậc {}', root='nghiệm x = {}', out='tách ra x − {}',
               t3='Mỗi số và bình phương của số ấy ở bàn bảy ghế', t4='Năm giá trị và một chỗ sai', heard='nghe được', right='chỗ đúng', t5='Các cặp có tích bằng 1 ở bàn mười ba ghế', self='tự ghép với mình',
               t6='Con đường của truyện này', road=[('Hai chiếc đĩa', 'bốn khách ở bàn 8'), ('Ước của 0', '2 · 4 trọn một vòng'), ('Tách nghiệm', 'mỗi nghiệm một bậc'), ('Nhiều nhất d nghiệm', 'với số nguyên tố'),
                                                    ('Ống nói rè rè', 'chỉ một quy tắc hợp'), ('Định lý Wilson', 'còn lại 1 và 12')]),
}


def draw(lang, t, num):
    s = Sheet(700, 330)
    for cx, n, words in ((170, 7, t['c7']), (530, 8, t['c8'])):
        s.add(f'<circle cx="{cx}" cy="140" r="62" fill="{SAND}" stroke="{INK}" stroke-width="2.4"/>')
        for k in range(n):
            x, y = place(cx, 140, 84, k, n)
            guest = SQUARES[n][k] == 1
            s.dot(x, y, ORANGE if guest else '#fff', 17)
            s.ring(x, y, 17, 17, INK, 2, dash=None)
            s.text(x, y + 6, k, '#fff' if guest else INK, bold=True)
            x, y = place(cx, 140, 118, k, n)
            s.text(x, y + 6, SQUARES[n][k], bold=guest, size=18 if guest else 16)
            if guest:
                x, y = place(cx, 140, 46, k, n)
                s.poly([(x - 9, y + 6), (x + 9, y + 6), (x, y - 9)], ORANGE, INK, 1.4)
        s.text(cx, 312, words, bold=True)
    s.save('01', lang, t['t1'])

    s = Sheet(700, 250)
    steps = [('x³ − 1', 3), ('x² + x + 1', 2), ('x − 4', 1), ('1', 0)]
    for i, (words, d) in enumerate(steps):
        x, y = 14 + 176 * i, 24 + 48 * i
        s.rect(x, y, 122, 46, SAND, INK, r=7)
        s.text(x + 61, y + 30, words, bold=True, size=18)
        s.text(x + 61, y + 68, t['start'].format(d), size=15)
        if i < 3:
            s.arrow(x + 126, y + 24, x + 172, y + 66, ORANGE, 3)
            s.text(x + 144, y + 8, t['root'].format((1, 2, 4)[i]), at='start', size=15, bold=True)
            s.text(x + 144, y + 27, t['out'].format((1, 2, 4)[i]), at='start', size=14)
    s.save('02', lang, t['t2'])

    s = Sheet(700, 230)
    xs = [80 + 90 * k for k in range(7)]
    for k, x in enumerate(xs):
        q = xs[SQUARES[7][k]]
        s.arrow(x, 62, q + (8 if x > q else -8 if x < q else 0), 154, ORANGE if SQUARES[7][k] in (1, 2, 4) else GREY, 2.5)
        s.dot(x, 44, BLUE, 17, k)
    for k, x in enumerate(xs):
        got = k in SQUARES[7]
        s.dot(x, 172, SAND if got else '#fff', 17)
        s.ring(x, 172, 17, 17, INK if got else GREY, 2, dash=None if got else '4 4')
        s.text(x, 178, k, INK, bold=got)
    s.text(38, 50, 'x', italic=True)
    s.text(38, 178, 'x²', italic=True)
    for x, words in ((150, '1² ≡ 6² ≡ 1'), (350, '3² ≡ 4² ≡ 2'), (550, '2² ≡ 5² ≡ 4')):
        s.text(x, 218, words)
    s.save('03', lang, t['t3'])

    s = Sheet(700, 316)
    p = s.plane(130, 262, 62, xs=(0, 5), ys=(0, 6), unit_y=36, names=('x', ''))
    for x, (y, z) in enumerate(zip(SENT, LINE, strict=True)):
        if y == z:
            s.dot(*p(x, y), BLUE, 8)
        else:
            s.dot(*p(x, y), ORANGE, 9)
            s.ring(*p(x, z), 11, 11, INK, 2.4, dash='4 4')
            s.arrow(p(x, y)[0], p(x, y)[1] + 14, p(x, z)[0], p(x, z)[1] - 15, INK, 2)
    s.rect(p(2, 6)[0] + 13, p(2, 6)[1] - 12, 100, 24, '#fff', '#fff', 0)
    s.rect(p(2, 1)[0] + 15, p(2, 1)[1] - 12, 122, 24, '#fff', '#fff', 0)
    s.text(p(2, 6)[0] + 16, p(2, 6)[1] + 5, f'{t["heard"]}: 6', at='start', bold=True)
    s.text(p(2, 1)[0] + 18, p(2, 1)[1] + 6, f'{t["right"]}: 1', at='start', bold=True)
    s.text(600, 120, '3x + 2', italic=True, size=20)
    s.text(600, 146, '(mod 7)', size=16)
    s.text(600, 176, '2, 5, 1, 4, 0', BLUE, bold=True, size=16)
    s.save('04', lang, t['t4'])

    s = Sheet(700, 330)
    cx, cy, r = 260, 165, 118
    s.ring(cx, cy, r, r, INK, 2.4, dash=None)
    for a, b in PAIRS13:
        if a != b:
            s.line(*place(cx, cy, r, a, 13), *place(cx, cy, r, b, 13), BLUE, 3)
    for k in range(13):
        x, y = place(cx, cy, r, k, 13)
        alone = k in (1, 12)
        s.dot(x, y, ORANGE if alone else '#fff' if k == 0 else BLUE, 16)
        if alone:
            s.ring(x, y, 21, 21, ORANGE, 2.4, dash='4 4')
        if k == 0:
            s.ring(x, y, 16, 16, GREY, 2, dash=None)
        s.text(x, y + 6, k, INK if k == 0 else '#fff', bold=True)
    for i, (a, b) in enumerate(q for q in PAIRS13 if q[0] != q[1]):
        s.text(520, 72 + 30 * i, f'{a} · {b} = {a * b} = {a * b // 13} · 13 + 1', at='middle', size=16)
    s.dot(462, 246, ORANGE, 14, 1)
    s.dot(502, 246, ORANGE, 14, 12)
    s.text(530, 252, t['self'], at='start', bold=True)
    s.save('05', lang, t['t5'])

    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('06', lang, t['t6'])


both(draw, TEXT)
