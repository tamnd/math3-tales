"""The eight pictures of T1 5.2: the queue, a good and a bad cut of 12, the lamps in a grid, 360 in three parts, a row doubled, two rectangles, the road."""
from math import gcd

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CUT, LAMPS, PARTS, phi, primes_in, sigma, tau

GREEN = '#2f8462'
PRIME = {2: BLUE, 3: ORANGE, 5: GREEN}
TEXT = {
    'en': dict(
        office='OFFICE OF DIVISORS', good='12 cut into 4 and 3', bad='12 cut into 2 and 6', once='each bag once: 6', twice='2 and 6 are there twice: 8', of='bags of',
        by4='remainder when divided by 4', by3=['remainder when', 'divided by 3'], whole='the answer for 360',
        single='the row', double='doubled', left='What is left: 16 without 1', rows='row sums', total='The whole rectangle: 15 · 13 = 195', area='The whole rectangle: 8 · 9 = 72', values='Each tile has the area φ(d).',
        side='for d =', sideval='length φ(d)',
        road=[('Two light suitcases', 'cut one number in two'), ('No prime in common', 'each bag just once'), ('Multiply', 'f(mn) = f(m) f(n)'), ('Down to prime powers', '360 = 8 · 9 · 5'), ('Rows and columns', 'sums multiply too'), ('Some only add', 'ω, Ω')],
        titles=['A queue of numbers from the office to the duck pond, with Oliver and his scissors', 'The bags of 12 from the parts 4 and 3, and from the parts 2 and 6', 'The lamps 1 to 12 in a grid of remainders', 'The suitcase of 360 cut into 8, 9 and 5',
                'The row 1, 2, 4, 8 and the same row doubled', 'A rectangle with sides 15 and 13 made of the divisors of 72', 'A rectangle with sides 8 and 9 made of the values of phi', 'The steps of the tale']),
    'vi': dict(
        office='PHÒNG HỒ SƠ ƯỚC SỐ', good='12 cắt thành 4 và 3', bad='12 cắt thành 2 và 6', once='mỗi túi một lần: 6', twice='2 và 6 có mặt hai lần: 8', of='túi của',
        by4='số dư khi chia cho 4', by3=['số dư khi', 'chia cho 3'], whole='đáp số của 360',
        single='hàng ban đầu', double='nhân đôi', left='Phần còn lại: 16 bớt đi 1', rows='tổng hàng', total='Cả hình chữ nhật: 15 · 13 = 195', area='Cả hình chữ nhật: 8 · 9 = 72', values='Mỗi viên gạch có diện tích φ(d).',
        side='với d =', sideval='dài φ(d)',
        road=[('Hai va li nhẹ', 'cắt một số làm đôi'), ('Không chung thừa số', 'mỗi túi đúng một lần'), ('Nhân lại', 'f(mn) = f(m) f(n)'), ('Lũy thừa của số nguyên tố', '360 = 8 · 9 · 5'), ('Hàng và cột', 'tổng cũng nhân được'), ('Có quầy chỉ cộng', 'ω, Ω')],
        titles=['Hàng số đợi từ phòng hồ sơ đến ao vịt, và Oliver với chiếc kéo', 'Các túi của 12 từ hai phần 4 và 3, và từ hai phần 2 và 6', 'Các đèn từ 1 đến 12 trong bảng số dư', 'Va li của 360 cắt thành 8, 9 và 5',
                'Hàng 1, 2, 4, 8 và chính hàng ấy nhân đôi', 'Hình chữ nhật cạnh 15 và 13 ghép từ các ước của 72', 'Hình chữ nhật cạnh 8 và 9 ghép từ các giá trị của phi', 'Các chặng của câu chuyện']),
}


def suitcase(s, x, y, primes, a=26, gap=4):
    w = max(len(primes), 1) * (a + gap) + gap + 12
    s.path(f'M{x + w / 2 - 10} {y}v-8h20v8', stroke='#7a4a2b', width=3.5)
    s.rect(x, y, w, a + 16, '#e9d9bd', '#7a4a2b', 2.5, r=6)
    for i, p in enumerate(primes):
        s.rect(x + 8 + i * (a + gap), y + 8, a, a, PRIME.get(p, '#6b6b6b'), INK, 1.1, r=4)
        s.text(x + 8 + i * (a + gap) + a / 2, y + 8 + a / 2 + 5.5, p, '#fff', size=15, bold=True)
    return w


def queue(t, num):
    s = Sheet(700, 270)
    s.rect(0, 205, 700, 65, '#dfe6d3')
    s.rect(14, 60, 122, 160, '#e9d9bd', '#7a4a2b', 2.5)
    s.poly([(4, 62), (75, 18), (146, 62)], '#a9764a', '#7a4a2b')
    s.rect(52, 118, 46, 102, '#7a4a2b', r=3)
    s.text(75, 88, t['office'].rsplit(' ', 2)[0] if t['office'].startswith('OFFICE') else 'PHÒNG HỒ SƠ', size=14, bold=True)
    s.text(75, 107, 'OF DIVISORS' if t['office'].startswith('OFFICE') else 'ƯỚC SỐ', size=14, bold=True)
    s.add('<ellipse cx="610" cy="236" rx="118" ry="28" fill="#a9cbe6"/>')
    for x, y, n, c in ((190, 196, 7, GREY), (372, 200, 45, GREEN), (456, 206, 28, ORANGE), (586, 220, 2520, BLUE)):
        w = 22 + 15 * len(str(n))
        s.text(x, y - 6, n, c, size=44, bold=True)
        for dx in (-8, 8):
            s.line(x + dx, y - 4, x + dx, y + 16, c, 4)
        if n < 100:
            s.rect(x + w / 2 + 4, y - 4, 24, 18, '#e9d9bd', '#7a4a2b', 2, r=3)
    s.rect(548, 138, 76, 34, '#e9d9bd', '#7a4a2b', 2.5, r=5)
    s.path('M574 138v-7h24v7', stroke='#7a4a2b', width=3)
    s.add('<ellipse cx="586" cy="240" rx="46" ry="9" fill="#a9cbe6"/>')
    s.add('<g transform="translate(-62 -92)"><path d="M650 226c-14 0-20-8-20-14 8 4 14 2 18-2 0-10 6-14 12-14s10 5 10 10l8 3-8 3c0 9-8 14-20 14z" fill="#e2b93b"/><circle cx="661" cy="204" r="1.8" fill="#2b2b2b"/></g>')
    s.add(kit.person('oliver', 268, 232, .95, 1, 40))
    s.add('<g transform="translate(318 158) rotate(-35)" fill="none" stroke="#555" stroke-width="3.5"><path d="M0 0L36 9M0 9L36 0"/><circle cx="-7" cy="-3" r="7"/><circle cx="-7" cy="13" r="7"/></g>')
    return s


def cuts(t, num):
    s = Sheet(700, 326)
    for x0, m, title, foot, w in ((14, 4, 'good', 'once', 64), (376, 2, 'bad', 'twice', 64)):
        rows, k = CUT[m], 12 // m
        if m == 2:
            rows = [list(r) for r in rows]
        width = 100 + w * len(rows[0])
        s.text(x0 + 150, 26, t[title], bold=True)
        s.text(x0 + 100 + w * len(rows[0]) / 2, 52, f"{t['of']} {m}", size=15)
        for j, d in enumerate([d for d in (1, 2, 4) if m % d == 0]):
            s.text(x0 + 100 + w * (j + .5), 74, d, BLUE, bold=True)
        s.text(x0 + 4, 74, f"{t['of']} {k}", at='start', size=15)
        for i, e in enumerate([e for e in (1, 2, 3, 6) if k % e == 0]):
            y = 82 + 46 * i
            s.text(x0 + 76, y + 27, e, ORANGE, bold=True)
            for j, v in enumerate(rows[i]):
                twice = m == 2 and v in (2, 6)
                s.cell(x0 + 102 + w * j, y + 2, w - 4, 42, v, ORANGE if twice else BLUE, .5 if twice else .14, bold=twice)
                if twice:
                    s.rect(x0 + 102 + w * j, y + 2, w - 4, 42, 'none', ORANGE, 2.5, r=4)
        s.text(x0 + 4 if m == 2 else x0 + 4, 304, t[foot], at='start', bold=True)
        assert width < 330
    s.line(352, 14, 352, 312, PALE, 2)
    return s


def grid(t, num):
    s = Sheet(700, 270)
    s.text(395, 24, t['by4'], bold=True)
    for k, line in enumerate(t['by3']):
        s.text(84, 128 + 20 * k, line, bold=True)
    for r in range(4):
        ok = gcd(r, 4) == 1
        s.text(235 + 105 * r, 52, r, BLUE if ok else GREY, size=18, bold=True)
        if ok:
            s.rect(186 + 105 * r, 60, 98, 196, BLUE, opacity=.13, r=8)
    for q in range(3):
        ok = gcd(q, 3) == 1
        y = 94 + 65 * q
        s.text(168, y + 6, q, ORANGE if ok else GREY, size=18, bold=True)
        if ok:
            s.rect(182, y - 30, 421, 60, ORANGE, opacity=.13, r=8)
        for r in range(4):
            lit = ok and gcd(r, 4) == 1
            x = 235 + 105 * r
            if lit:
                s.dot(x, y, '#ffe39a', 27)
            s.dot(x, y, '#c25a00' if lit else '#c4c4c4', 20)
            s.text(x, y + 6, LAMPS[r, q], '#fff' if lit else INK, bold=True)
    return s


def three(t, num):
    s = Sheet(700, 306)
    whole = [p for n in PARTS for p in primes_in(n)]
    suitcase(s, 252, 24, whole)
    xs = (190, 330, 460)
    for x, n in zip(xs, PARTS, strict=True):
        w = len(primes_in(n)) * 30 + 16
        s.arrow(350 + (x - 330) * .4, 72, x, 102, GREY, 2)
        suitcase(s, x - w / 2, 112, primes_in(n))
        s.text(x, 178, n, bold=True)
    s.text(612, 178, t['whole'], size=15, bold=True)
    for i, (sign, f) in enumerate((('τ', tau), ('σ', sigma), ('φ', phi))):
        y = 190 + 38 * i
        s.text(80, y + 24, sign, BLUE, size=20, bold=True)
        for j, (x, n) in enumerate(zip(xs, PARTS, strict=True)):
            s.cell(x - 34, y, 68, 34, f[n], [BLUE, ORANGE, GREEN][j], .2)
            s.text((x + (*xs, 590)[j + 1]) / 2, y + 23, '·' if j < 2 else '=', size=20, bold=True)
        s.cell(566, y, 92, 34, num(f[360]), GREY, .22, bold=True)
    return s


def doubled(t, num):
    s = Sheet(700, 250)
    unit, x0 = 17.5, 150
    for y, first, name in ((30, 1, 'single'), (106, 2, 'double')):
        s.text(136, y + 27, t[name], at='end', bold=True)
        x = x0 + unit * (first - 1)
        for k in range(4):
            v = first * 2 ** k
            twin = (first == 1 and v > 1) or (first == 2 and v < 16)
            s.rect(x, y, unit * v, 42, PALE if twin else ORANGE, INK, 1.2, opacity=.95 if twin else .55)
            s.text(x + unit * v / 2, y + 27, v, bold=not twin)
            if twin and first == 1:
                s.line(x + unit * v / 2, y + 44, x + unit * v / 2, y + 74, GREY, 1.6, '4 4')
            x += unit * v
    s.text(x0 + unit * 15.5, 196, t['left'], bold=True, size=17)
    s.text(x0 + unit * 15.5, 226, '2S − S = 16 − 1', size=17)
    return s


def tiles(s, x0, y0, unit, cols, rows, label):
    x = x0
    for i, w in enumerate(cols):
        y = y0
        for j, h in enumerate(rows):
            s.rect(x, y, unit * w, unit * h, [BLUE, ORANGE][(i + j) % 2], INK, 1.2, opacity=.3)
            s.text(x + unit * w / 2, y + unit * h / 2 + 5, label(i, j), size=14 if min(w, h) == 1 else 16, bold=min(w, h) > 1)
            y += unit * h
        x += unit * w


def area(t, num):
    s = Sheet(700, 330)
    x0, y0, u = 120, 44, 19
    cols, rows = (1, 2, 4, 8), (1, 3, 9)
    tiles(s, x0, y0, u, cols, rows, lambda i, j: cols[i] * rows[j])
    x, y = x0, y0
    for w in cols:
        s.text(x + u * w / 2, y0 - 10, w, BLUE, bold=True)
        x += u * w
    s.text(486, 26, t['rows'], bold=True)
    for h in rows:
        s.text(x0 - 14, y + u * h / 2 + 6, h, ORANGE, 'end', bold=True)
        s.text(486, y + u * h / 2 + 6, f'{h} · 15 = {15 * h}')
        y += u * h
    s.text(x0 + u * 7.5, 318, t['total'], bold=True)
    return s


def parts(t, num):
    s = Sheet(700, 350)
    x0, y0, u = 170, 62, 27
    cols, rows = (1, 2, 4, 8), (1, 3, 9)
    tiles(s, x0, y0, u, [phi[c] for c in cols], [phi[r] for r in rows], lambda i, j: phi[cols[i]] * phi[rows[j]])
    x, y = x0, y0
    s.text(x0 - 12, 30, t['side'], GREY, 'end', 15)
    s.text(x0 - 12, 52, t['sideval'], GREY, 'end', 15)
    for c in cols:
        s.text(x + u * phi[c] / 2, 30, c, GREY, size=15)
        s.text(x + u * phi[c] / 2, 52, phi[c], BLUE, bold=True)
        x += u * phi[c]
    for r in rows:
        s.text(x0 - 14, y + u * phi[r] / 2 + 6, phi[r], ORANGE, 'end', bold=True)
        s.text(x0 - 60, y + u * phi[r] / 2 + 6, r, GREY, 'end', 15)
        y += u * phi[r]
    s.text(x0 + u * 4, 336, t['area'], bold=True)
    s.text(420, 190, t['values'], at='start')
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    assert SAND
    for n, (picture, title) in enumerate(zip((queue, cuts, grid, three, doubled, area, parts, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
