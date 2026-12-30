"""The nine pictures of T1 5.3: the clean window, three scales, the chain of 28, the bags of 120, six ones, the row of exponents, the full pan, two chairs, the road."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import EXTRA, ONES, divisors, prime, rest

GREEN = '#2f8462'
REGISTRAR = ('clara', dict(coat='#5b6b7a', hair='#6b5a4a'))
TEXT = {
    'en': dict(
        sign='ODD AND PERFECT', verdict=['deficient', 'perfect', 'abundant'], smaller='smaller divisors',
        first='1 + 2 + 4 = 7', then=['7 + 7 = 14', '14 + 14 = 28'], own='the visitor', chain='the bags of the chain', extra='the bags from 15 = 3 · 5',
        ones='63 = 32 + 16 + 8 + 4 + 2 + 1', twos='in twos: 3 · (16 + 4 + 1) = 3 · 21', threes='in threes: 7 · (8 + 1) = 7 · 9',
        k='k', kprime='k is a prime', knot='k is not a prime', good='prime', parts='= 23 · 89',
        all='all bags of m together: 8c', big='7c, the largest bag', small='c', full='No room for a third bag',
        seat='smaller divisors add up to',
        road=[('A pair of scales', 'n and its smaller divisors'), ('Four on a list', 'a rule that is not one'), ('The chain doubles', '1, 2, 4, then 7, 14'), ('A prime is needed', '120 is too heavy'), ('No other even ones', 'two bags fill the pan'), ('Odd ones', 'nobody knows')],
        titles=['The window for odd perfect numbers, with the registrar, Alice, Oliver and the cat', 'Three pairs of scales with 10, 28 and 12', 'The divisors of 28 as a chain of bars that doubles', 'The smaller divisors of 120',
                'A row of six powers of two in groups of two and in groups of three', 'The numbers k from 2 to 13 and the numbers two to the k minus one', 'The bags of m fill the length 8c', 'The numbers 220 and 284 on two chairs', 'The steps of the tale']),
    'vi': dict(
        sign='SỐ HOÀN HẢO LẺ', verdict=['thiếu hụt', 'hoàn hảo', 'phong phú'], smaller='các ước nhỏ hơn',
        first='1 + 2 + 4 = 7', then=['7 + 7 = 14', '14 + 14 = 28'], own='vị khách', chain='các túi của dây chuyền', extra='các túi do 15 = 3 · 5',
        ones='63 = 32 + 16 + 8 + 4 + 2 + 1', twos='nhóm hai: 3 · (16 + 4 + 1) = 3 · 21', threes='nhóm ba: 7 · (8 + 1) = 7 · 9',
        k='k', kprime='k là số nguyên tố', knot='k là hợp số', good='nguyên tố', parts='= 23 · 89',
        all='mọi túi của m gộp lại: 8c', big='7c, túi lớn nhất', small='c', full='Không còn chỗ cho túi thứ ba',
        seat='các ước nhỏ hơn có tổng',
        road=[('Chiếc cân hai đĩa', 'n và các ước nhỏ hơn'), ('Bốn số trên tường', 'quy luật hóa ra sai'), ('Dây chuyền nhân đôi', '1, 2, 4, rồi 7, 14'), ('Phải là số nguyên tố', '120 thì quá nặng'), ('Hết số chẵn khác', 'hai túi là đầy đĩa'), ('Số lẻ', 'chưa ai biết')],
        titles=['Ô cửa cho số hoàn hảo lẻ, với bà trưởng phòng, Alice, Oliver và con mèo', 'Ba chiếc cân với 10, 28 và 12', 'Các ước của 28 là một dây chuyền nhân đôi', 'Các ước nhỏ hơn của 120',
                'Một hàng sáu lũy thừa của 2 chia nhóm hai và nhóm ba', 'Các số k từ 2 đến 13 và các số 2 mũ k trừ 1', 'Các túi của m lấp đầy độ dài 8c', 'Hai số 220 và 284 trên hai chiếc ghế', 'Các chặng của câu chuyện']),
}


def window(t, num):
    s = Sheet(700, 290)
    s.rect(0, 236, 700, 54, '#e4ddcc')
    s.rect(230, 26, 220, 176, '#f8efe0', '#7a4a2b', 7, r=6)
    s.rect(246, 42, 188, 144, '#cfe2f2', '#7a4a2b', 2)
    s.line(340, 42, 340, 186, '#7a4a2b', 4)
    for x in (262, 356):
        s.path(f'M{x} 106l34 -46M{x + 14} 120l34 -46', stroke='#fff', width=5)
    s.rect(212, 202, 256, 14, '#a9764a', '#7a4a2b', 1.5)
    s.rect(248, 128, 184, 30, '#fffdf7', '#7a4a2b', 1.5, r=3)
    s.text(340, 149, t['sign'], bold=True)
    s.add(kit.person(REGISTRAR, 512, 274, 1.05, -1, 45), kit.person('alice', 116, 276, .95, 1), kit.person('oliver', 60, 276, .95, 1), kit.cat(606, 280, .75, look=-1))
    s.rect(446, 134, 26, 20, '#fff', GREY, 1.5, r=4)
    return s


def scales(t, num):
    s = Sheet(700, 270)
    for i, n in enumerate((10, 28, 12)):
        x, tilt = 122 + 228 * i, [16, 0, -16][i]
        s.line(x, 70, x, 200, '#7a4a2b', 6)
        s.rect(x - 34, 198, 68, 12, '#7a4a2b', r=3)
        s.line(x - 72, 70 + tilt, x + 72, 70 - tilt, '#7a4a2b', 5)
        s.dot(x, 70, '#7a4a2b', 7)
        for side, words, colour in ((-1, str(n), BLUE), (1, ' + '.join(map(str, divisors(n)[:-1])), ORANGE)):
            px, py = x + 72 * side, 70 - tilt * side
            s.line(px, py, px - 26, py + 44, GREY, 1.5)
            s.line(px, py, px + 26, py + 44, GREY, 1.5)
            s.path(f'M{px - 34} {py + 44}h68c-6 16 -62 16 -68 0z', '#d9c7a3', '#7a4a2b', 2)
            s.rect(px - 22, py + 18, 44, 26, colour, r=4)
            s.text(px, py + 37, n if side < 0 else rest(n), '#fff', bold=True)
        s.text(x, 234, f"{n}: {' + '.join(map(str, divisors(n)[:-1]))} = {rest(n)}", size=15)
        s.text(x, 258, t['verdict'][i], bold=True)
    return s


def chain(t, num):
    s = Sheet(700, 240)
    x0, u = 34, 15.6
    rows = [([1, 2, 4], t['first']), ([7, 7], t['then'][0]), ([14, 14], t['then'][1])]
    for i, (parts, words) in enumerate(rows):
        y, x = 24 + 76 * i, x0
        for j, v in enumerate(parts):
            collected = i > 0 and j == 0
            s.rect(x, y, u * v, 44, PALE if collected else (BLUE if v < 7 else ORANGE), INK, 1.3, opacity=1 if collected else .45)
            s.text(x + u * v / 2, y + 28, v, bold=not collected)
            x += u * v
        s.text(x + 18, y + 28, words, at='start', bold=True)
        if i < 2:
            s.line(x0, y + 46, x0, y + 74, GREY, 1.4, '4 4')
            s.line(x, y + 46, x, y + 74, GREY, 1.4, '4 4')
    return s


def heavy(t, num):
    s = Sheet(700, 236)
    u, x0 = 2.75, 20
    s.rect(x0, 34, u * 120, 40, BLUE, INK, 1.3, opacity=.35)
    s.text(x0 + u * 60, 60, f"{t['own']} 120", bold=True)
    x = x0
    for v in (1, 2, 4, 8, 15, 30, 60, *EXTRA):
        extra = v in EXTRA
        s.rect(x, 124, u * v, 40, ORANGE if extra else PALE, INK, 1.1, opacity=.55 if extra else 1)
        if v > 9:
            s.text(x + u * v / 2, 150, v, bold=extra)
        x += u * v
    s.line(x0 + u * 120, 30, x0 + u * 120, 176, INK, 1.6, '6 5')
    s.text(x0 + u * 60, 196, f"{t['chain']}: 120", size=15, bold=True)
    s.text(x0 + u * 180, 196, f"{t['extra']}: 120", ORANGE, size=15, bold=True)
    s.text(x0, 114, t['smaller'], at='start', size=15)
    s.text(x0 + u * 60, 222, '1 + 2 + 4 + 8 + 15 + 30 + 60', size=15)
    s.text(x0 + u * 180, 222, ' + '.join(map(str, EXTRA)), size=15)
    return s


def ones(t, num):
    s = Sheet(700, 268)
    values = [32, 16, 8, 4, 2, 1]
    for r, (group, words) in enumerate(((1, 'ones'), (2, 'twos'), (3, 'threes'))):
        y = 18 + 84 * r
        for i, v in enumerate(values):
            c = GREY if group == 1 else [BLUE, ORANGE, GREEN][i // group]
            s.cell(24 + 50 * i, y + 8, 46, 42, v, c, .3, bold=True)
        for g in range(6 // group if group > 1 else 0):
            s.rect(21 + 50 * group * g, y + 4, 50 * group - 2, 50, 'none', [BLUE, ORANGE, GREEN][g], 3, r=8)
        s.text(348, y + 35, t[words], at='start', bold=True)
    return s


def exponents(t, num):
    s = Sheet(700, 196)
    s.text(8, 32, t['k'], at='start', bold=True, size=18)
    s.text(8, 76, '2ᵏ − 1', at='start', bold=True)
    for i, k in enumerate(ONES):
        x = 66 + 52.5 * i
        s.text(x + 24, 32, k, BLUE if prime(k) else GREY, bold=True, size=18)
        ok = prime(2 ** k - 1)
        s.rect(x, 48, 49, 58, GREEN if ok else ORANGE if prime(k) else '#bdbdbd', INK if prime(k) else None, 1.5, r=5, opacity=.4)
        s.text(x + 24, 74, 2 ** k - 1, bold=True)
        s.text(x + 24, 96, '✓' if ok else '✗', size=16)
    s.text(66 + 52.5 * 9 + 25, 126, t['parts'], ORANGE, size=15, bold=True)
    s.rect(60, 156, 22, 18, GREEN, INK, 1.2, opacity=.4)
    s.text(90, 171, t['kprime'] + ' ✓', at='start', size=15)
    s.rect(280, 156, 22, 18, ORANGE, INK, 1.2, opacity=.4)
    s.text(310, 171, t['kprime'] + ' ✗', at='start', size=15)
    s.rect(500, 156, 22, 18, '#bdbdbd', opacity=.6)
    s.text(530, 171, t['knot'], at='start', size=15)
    return s


def full(t, num):
    s = Sheet(700, 200)
    x0, u = 38, 78
    s.size(x0, 46, x0 + 8 * u, 46)
    s.text(350, 32, t['all'], bold=True)
    s.rect(x0, 62, 7 * u, 52, BLUE, INK, 1.5, opacity=.35)
    s.text(x0 + 3.5 * u, 94, t['big'], bold=True)
    s.rect(x0 + 7 * u, 62, u, 52, ORANGE, INK, 1.5, opacity=.55)
    s.text(x0 + 7.5 * u, 94, t['small'], bold=True)
    s.text(350, 158, t['full'], bold=True)
    return s


def chairs(t, num):
    s = Sheet(700, 250)
    for x, n, c in ((130, 220, BLUE), (570, 284, ORANGE)):
        s.rect(x - 50, 150, 100, 12, '#a9764a', '#7a4a2b', 1.5)
        for dx in (-36, 30):
            s.rect(x + dx, 162, 7, 44, '#a9764a')
        back = x - 50 if n == 220 else x + 42
        s.rect(back, 78, 8, 74, '#a9764a', '#7a4a2b', 1.2)
        s.text(x + (6 if n == 220 else -6), 142, n, c, size=42, bold=True)
    s.path('M190 96C290 34 410 34 506 92', stroke=BLUE, width=2.5)
    s.arrow(490, 81, 508, 94, BLUE)
    s.path('M508 176C410 226 290 226 194 180', stroke=ORANGE, width=2.5)
    s.arrow(212, 190, 192, 178, ORANGE)
    s.text(350, 82, t['seat'] + ' 284', size=15)
    s.text(350, 196, t['seat'] + ' 220', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((window, scales, chain, heavy, ones, exponents, full, chairs, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
