"""The seven pictures of T1 5.1: the hall, the bags of 12, a jumping row of bars, the sum and the strangers of 12, two bells, the coloured table, the road."""
from math import cos, gcd, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BARS, big_omega, divisors, mu, phi, primes_in, sigma, small_omega, tau

GREEN = '#2f8462'
PRIME = {2: BLUE, 3: ORANGE, 5: GREEN}
REGISTRAR = ('clara', dict(coat='#5b6b7a', hair='#6b5a4a'))
TEXT = {
    'en': dict(
        ask=['How many', 'divisors?'], add=['What is', 'their sum?'], strange=['How many', 'strangers?'], prim=['How many', 'primes?'], sign=['Plus, minus', 'or nothing?'], one=['One kind', 'of prime?'],
        case='suitcase of 360', twos='how many 2s', threes='with a 3?', no='without', yes='with', empty='empty bag',
        divs='number of divisors', number='number', summed='laid end to end: 28', ring='the ring of 12: 4 lamps are lit',
        kinds='kinds', blocks='blocks', stamp='stamp', plus='plus', minus='minus', nothing='nothing', of='suitcase of', key=['large answer', 'small answer'],
        road=[('The suitcase', 'the primes of n'), ('The small bags', 'the divisors of n'), ('The counters', 'one question each'), ('No order in the rows', '24, then 3'), ('Plus, minus, nothing', 'equal blocks give 0'), ('One look inside', 'gives each answer')],
        titles=['Number 360 with its suitcase in front of the six counters', 'The six bags that can be packed from the suitcase of 12', 'The number of divisors of each number from 349 to 371',
                'The divisors of 12 end to end, and a ring of 12 lamps', 'The suitcases of 6, 30, 12 and 360 with the counts and the stamp', 'The answers of five counters for the numbers 1 to 12', 'The steps of the tale']),
    'vi': dict(
        ask=['Có bao', 'nhiêu ước?'], add=['Tổng các', 'ước?'], strange=['Bao nhiêu', 'số lạ?'], prim=['Bao nhiêu số', 'nguyên tố?'], sign=['Cộng, trừ, hay', 'không gì cả?'], one=['Chỉ một loại', 'nguyên tố?'],
        case='va li của 360', twos='lấy mấy số 2', threes='có lấy số 3?', no='không lấy', yes='lấy', empty='túi rỗng',
        divs='số ước', number='số', summed='đặt nối đuôi nhau: 28', ring='vòng 12 ngọn đèn: 4 đèn sáng',
        kinds='số loại', blocks='số khối', stamp='con dấu', plus='cộng', minus='trừ', nothing='không gì', of='va li của', key=['đáp số lớn', 'đáp số nhỏ'],
        road=[('Chiếc va li', 'các số nguyên tố của n'), ('Những chiếc túi', 'các ước của n'), ('Các quầy', 'mỗi quầy một câu hỏi'), ('Nhảy lên nhảy xuống', '24, rồi 3'), ('Cộng, trừ, không gì', 'hai khối giống nhau: 0'), ('Mở va li ra', 'là trả lời được hết')],
        titles=['Số 360 xách va li đứng trước sáu quầy', 'Sáu chiếc túi xếp được từ va li của 12', 'Số ước của từng số từ 349 đến 371',
                'Các ước của 12 đặt nối đuôi nhau, và một vòng 12 ngọn đèn', 'Va li của 6, 30, 12 và 360, kèm số đếm và con dấu', 'Đáp số của năm quầy cho các số từ 1 đến 12', 'Các chặng của câu chuyện']),
}


def block(s, x, y, p, a=26):
    s.rect(x, y, a, a, PRIME.get(p, '#6b6b6b'), INK, 1.2, r=4)
    s.text(x + a / 2, y + a / 2 + 6, p, '#fff', bold=True)


def suitcase(s, x, y, primes, a=26, gap=4):
    """A suitcase with the blocks in one row. Its width depends on the number of the blocks. It returns the width."""
    w = max(len(primes), 1) * (a + gap) + gap + 12
    s.path(f'M{x + w / 2 - 12} {y}v-9h24v9', stroke='#7a4a2b', width=4)
    s.rect(x, y, w, a + 16, '#e9d9bd', '#7a4a2b', 3, r=6)
    for i, p in enumerate(primes):
        block(s, x + 8 + i * (a + gap), y + 8, p, a)
    return w


def hall(t, num):
    s = Sheet(700, 300)
    s.rect(0, 232, 700, 68, '#e4ddcc')
    for i, (key, sign) in enumerate(zip(('ask', 'add', 'strange', 'prim', 'sign', 'one'), ('τ', 'σ', 'φ', 'ω, Ω', 'μ', 'Λ'), strict=True)):
        x = 8 + i * 115
        s.rect(x, 24, 109, 104, '#f8efe0', '#7a4a2b', 2, r=6)
        s.dot(x + 54, 24, '#7a4a2b', 13, i + 1)
        for k, line in enumerate(t[key]):
            s.text(x + 54, 60 + 20 * k, line, size=15)
        s.text(x + 54, 114, sign, BLUE, size=22, bold=True)
        s.rect(x - 1, 128, 111, 9, '#a9764a')
    s.add(kit.person('oliver', 70, 282, .95, 1, 20), kit.person('alice', 180, 282, .95, 1), kit.person(REGISTRAR, 640, 282, 1.0, -1, 70), kit.cat(560, 288, .7))
    w = suitcase(s, 290, 236, primes_in(360))
    s.text(290 + w / 2, 208, t['case'], bold=True)
    return s


def bags(t, num):
    s = Sheet(700, 270)
    s.text(395, 24, t['twos'], bold=True)
    for a in range(3):
        s.text(245 + 160 * a, 50, num(a), size=18, bold=True)
    s.text(60, 24, t['threes'], bold=True)
    for b in range(2):
        s.text(60, 116 + 100 * b, [t['no'], t['yes']][b])
        for a in range(3):
            x, y, items = 172 + 160 * a, 66 + 100 * b, [2] * a + [3] * b
            s.rect(x, y, 146, 84, SAND, '#7a4a2b', 2, r=10)
            left = x + 73 - (len(items) * 30 - 4) / 2
            for i, p in enumerate(items):
                block(s, left + 30 * i, y + 12, p)
            if not items:
                s.text(x + 73, y + 32, t['empty'], GREY, size=14)
            s.text(x + 73, y + 70, 2 ** a * 3 ** b, size=22, bold=True)
    return s


def jumps(t, num):
    s = Sheet(700, 290)
    base, up = 238, 8.0
    for k in (0, 6, 12, 18, 24):
        s.line(48, base - up * k, 690, base - up * k, PALE, 1)
        s.text(40, base - up * k + 5, k, GREY, 'end', 14)
    s.text(12, 24, t['divs'], at='start', size=15)
    for i, (n, v) in enumerate(BARS.items()):
        x = 56 + 27.4 * i
        s.rect(x, base - up * v, 20, up * v, ORANGE if n in (360, 361) else BLUE, r=2, opacity=1 if n in (360, 361) else .55)
        if n in (360, 361):
            s.text(x + 10, base - up * v - 6, v, bold=True)
        if n in (349, 353, 367):
            s.text(x + 10, base + 20, n, size=14)
    for n in (360, 361):
        x = 66 + 27.4 * (n - 349)
        s.text(x + (-8 if n == 360 else 10), base + 20, n, size=15, bold=True)
    s.text(690, base + 42, t['number'], at='end', size=15)
    return s


def lamps(t, num):
    s = Sheet(700, 290)
    s.text(180, 30, t['summed'], bold=True)
    x, unit = 20, 11.6
    for i, d in enumerate(divisors(12)):
        s.rect(x, 110, unit * d, 46, [BLUE, ORANGE][i % 2], INK, 1.2, opacity=.35)
        s.text(x + unit * d / 2, 98 if d < 2 else 139, d, bold=True)
        x += unit * d
    s.size(20, 182, x, 182, 28)
    s.text(530, 30, t['ring'], bold=True)
    for k in range(1, 13):
        a = pi / 2 - 2 * pi * k / 12
        x, y = 530 + 96 * cos(a), 162 - 96 * sin(a)
        lit = gcd(k, 12) == 1
        if lit:
            s.dot(x, y, '#ffe39a', 23)
        s.dot(x, y, ORANGE if lit else '#b9b9b9', 16)
        s.text(x, y + 6, k, '#fff' if lit else INK, bold=True)
    return s


def bells(t, num):
    s = Sheet(700, 292)
    for x, key in ((420, 'kinds'), (520, 'blocks'), (628, 'stamp')):
        s.text(x, 24, t[key], bold=True)
    for x, sign in ((420, 'ω'), (520, 'Ω'), (628, 'μ')):
        s.text(x, 44, sign, BLUE, bold=True)
    for i, n in enumerate((6, 30, 12, 360)):
        y = 68 + 58 * i
        s.text(90, y + 26, f"{t['of']} {n}", at='middle')
        suitcase(s, 174, y, primes_in(n), a=22)
        same = small_omega(n) == big_omega(n)
        for x, v in ((420, small_omega(n)), (520, big_omega(n))):
            s.rect(x - 26, y + 2, 52, 34, GREEN if same else ORANGE, r=6, opacity=.28)
            s.text(x, y + 25, v, bold=True)
        m = mu(n)
        s.ring(628, y + 19, 42, 18, [GREY, BLUE, ORANGE][m], 2.5, '')
        s.text(628, y + 25, [t['nothing'], t['plus'], t['minus']][m], size=15, bold=True)
    return s


def table(t, num):
    s = Sheet(700, 292)
    rows = [('τ', tau), ('σ', sigma), ('φ', phi), ('ω', small_omega), ('μ', mu)]
    for n in range(1, 13):
        s.text(76 + 52 * (n - 1), 28, n, GREEN if n in (2, 3, 5, 7, 11) else INK, bold=True)
    for r, (sign, f) in enumerate(rows):
        y, vals = 42 + 42 * r, [f(n) for n in range(1, 13)]
        s.text(26, y + 26, sign, BLUE, size=20, bold=True)
        for i, v in enumerate(vals):
            if sign == 'μ':
                colour, o = {1: (BLUE, .4), -1: (ORANGE, .45), 0: ('#bbbbbb', .25)}[v]
            else:
                colour, o = BLUE, .08 + .62 * v / max(vals)
            s.cell(52 + 52 * i, y, 48, 37, num(v), colour, o)
    for n in (2, 3, 5, 7, 11):
        s.rect(50 + 52 * (n - 1), 9, 52, 244, 'none', GREEN, 2.5, r=6)
    s.rect(150, 266, 22, 16, BLUE, opacity=.7)
    s.text(180, 280, t['key'][0], at='start', size=15)
    s.rect(330, 266, 22, 16, BLUE, opacity=.1)
    s.text(360, 280, t['key'][1], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((hall, bags, jumps, lamps, bells, table, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
