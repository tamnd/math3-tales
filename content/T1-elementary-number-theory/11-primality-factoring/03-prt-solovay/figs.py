"""The seven pictures of T1 11.3: two machines, the squares at the table with 13 places, one disagreement, the pairs for 15, the base 11, the coin and the road."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import FOOLED15, SQUARES13, half, symbol, units

GUARD = ('officer', dict(coat='#7a3b2e', hair='#8d8a86'))
TEXT = {
    'en': dict(
        left='powers', right='turning over', slip='slip', square='square: half power 1', other='no square: half power −1',
        l='left machine', r='right machine', turn='turn over', rest='remainder', differ='they do not agree: 561 is not prime', ok='the only answers of a prime',
        fooled='fooled', honest='honest', dbl='times 2', places='places', want3='no square: symbol −1', want5='a square: symbol 1', sym='right machine: −1 · 1 = −1', pw='left machine: with 5 places it gives 1, so it cannot say −1',
        questions='questions', chance='chance at most', list=['1/2', '1/4', '1/8', '1/16', '1/32', '1/64', '1/128', '1/256'],
        road=[('Half exponent', 'only 1 or −1'), ('Turning over', 'the symbol, no divisor'), ('Two machines', 'do they agree?'),
              ('One honest base', 'one always exists'), ('Pairs', 'at least half honest'), ('The coin', 'half the doubt each time')],
        titles=['Two machines stand back to back on a table. The left one makes powers, the right one turns numbers over. The guard and Alice stand beside them',
                'A table with 13 places. 1, 3, 4, 9, 10 and 12 are blue, the other six are orange',
                'Left: 5 to the power 280 leaves 67. Right: the symbol 5 over 561 is turned over to 561 over 5, then 1 over 5, which is 1',
                'The fooled bases 1 and 14 are joined by arrows with the honest bases 2 and 13. The bases 4, 7, 8 and 11 are honest too',
                'The number 11 stands on 2 at the table with 3 places and on 1 at the table with 5 places',
                'Bars for one to eight questions, each half as high as the one before',
                'Six steps: half exponent, turning over, two machines, one honest base, pairs, the coin']),
    'vi': dict(
        left='lũy thừa', right='lật ngược', slip='phiếu', square='chỗ chính phương: ra 1', other='chỗ khác: ra −1',
        l='máy bên trái', r='máy bên phải', turn='lật ngược', rest='số dư', differ='không khớp: 561 không nguyên tố', ok='số nguyên tố chỉ ra hai kết quả này',
        fooled='bị lừa', honest='thật thà', dbl='nhân 2', places='chỗ', want3='không chính phương: ký hiệu −1', want5='chính phương: ký hiệu 1', sym='máy bên phải: −1 · 1 = −1', pw='máy bên trái: ở bàn 5 chỗ ra 1, nên không thể nói −1',
        questions='số câu hỏi', chance='xác suất nhiều nhất', list=['1/2', '1/4', '1/8', '1/16', '1/32', '1/64', '1/128', '1/256'],
        road=[('Nửa số mũ', 'chỉ ra 1 hoặc −1'), ('Lật ngược', 'ký hiệu, không cần ước'), ('Hai chiếc máy', 'có khớp nhau không?'),
              ('Một cơ số thật thà', 'lúc nào cũng có'), ('Ghép cặp', 'ít nhất một nửa thật thà'), ('Đồng xu', 'mối ngờ giảm một nửa')],
        titles=['Hai chiếc máy đứng quay lưng vào nhau trên bàn. Máy trái tính lũy thừa, máy phải lật ngược các số. Bác gác cửa và Alice đứng bên',
                'Bàn 13 chỗ. Các chỗ 1, 3, 4, 9, 10 và 12 màu xanh, sáu chỗ còn lại màu cam',
                'Bên trái: 5 lũy thừa 280 dư 67. Bên phải: ký hiệu 5 trên 561 lật thành 561 trên 5, rồi 1 trên 5, bằng 1',
                'Hai cơ số bị lừa 1 và 14 nối bằng mũi tên với hai cơ số thật thà 2 và 13. Các cơ số 4, 7, 8 và 11 cũng thật thà',
                'Số 11 đứng ở chỗ 2 của bàn 3 chỗ và ở chỗ 1 của bàn 5 chỗ',
                'Các cột cho một đến tám câu hỏi, cột sau cao bằng nửa cột trước',
                'Sáu bước: nửa số mũ, lật ngược, hai chiếc máy, một cơ số thật thà, ghép cặp, đồng xu']),
}


def seat(cx, cy, r, i, n):
    return cx + r * sin(2 * pi * i / n), cy - r * cos(2 * pi * i / n)


def machine(s, x, y, colour, words, look):
    s.rect(x, y, 130, 104, colour, INK, r=9, opacity=.4)
    face = x + (30 if look < 0 else 100)
    s.dot(face - 9, y + 26, INK, 3.5)
    s.dot(face + 9, y + 26, INK, 3.5)
    s.path(f'M{face - 10} {y + 44}Q{face} {y + 36} {face + 10} {y + 44}', stroke=INK, width=2)
    s.rect(x + 12, y + 60, 106, 30, '#fff', INK, r=4)
    s.text(x + 65, y + 80, words, size=14, bold=True)


def symbols(s, x, y, a, n, size=20):
    """The symbol (a/n): two numbers one above the other in tall brackets."""
    s.text(x, y - 6, a, size=size, bold=True)
    s.text(x, y + 22, n, size=size, bold=True)
    s.line(x - 22, y, x + 22, y, INK, 1.6)
    s.path(f'M{x - 26} {y - 26}Q{x - 40} {y} {x - 26} {y + 28}', stroke=INK, width=2)
    s.path(f'M{x + 26} {y - 26}Q{x + 40} {y} {x + 26} {y + 28}', stroke=INK, width=2)


def machines(t, num):
    s = Sheet(700, 300)
    s.rect(170, 176, 360, 14, '#a57a48', INK)
    for x in (190, 500):
        s.rect(x, 190, 12, 84, '#a57a48', INK)
    machine(s, 214, 72, BLUE, t['left'], -1)
    machine(s, 356, 72, ORANGE, t['right'], 1)
    s.line(0, 274, 700, 274, GREY, 2)
    for x in (178, 498):
        s.path(f'M{x} 150h26v24h-26z', fill='#fff', stroke=INK, width=1.5)
        s.line(x + 5, 158, x + 21, 158, GREY, 1.5)
        s.line(x + 5, 165, x + 17, 165, GREY, 1.5)
    s.text(188, 142, t['slip'], size=14)
    s.text(514, 142, t['slip'], size=14)
    s.add(kit.person(GUARD, 96, 274, 1.1), kit.person('alice', 586, 274, 1.1, look=-1), kit.person('oliver', 644, 274, 1.1, look=-1))
    return s


def squares(t, num):
    s = Sheet(700, 320)
    s.ring(180, 160, 124, colour=PALE, width=3, dash='')
    for i in range(13):
        x, y = seat(180, 160, 124, i, 13)
        s.dot(x, y, GREY if i == 0 else BLUE if i in SQUARES13 else ORANGE, 17)
        s.text(x, y + 6, i, '#fff', bold=True)
    s.dot(372, 122, BLUE, 12)
    s.text(394, 128, t['square'], at='start', size=15)
    s.dot(372, 172, ORANGE, 12)
    s.text(394, 178, t['other'], at='start', size=15)
    s.text(360, 226, t['ok'], at='start', size=15, bold=True)
    return s


def disagree(t, num):
    s = Sheet(700, 270)
    s.rect(14, 14, 240, 190, BLUE, INK, r=9, opacity=.12)
    s.rect(270, 14, 416, 190, ORANGE, INK, r=9, opacity=.12)
    s.text(134, 44, t['l'], bold=True)
    s.text(478, 44, t['r'], bold=True)
    s.add(f'<text x="134" y="112" fill="{INK}" text-anchor="middle" font-size="24">5<tspan dy="-9" font-size="16">280</tspan><tspan dy="9"> ≡ {half(5, 561)}</tspan></text>')
    symbols(s, 330, 106, 5, 561)
    symbols(s, 454, 106, 561, 5)
    symbols(s, 578, 106, 1, 5)
    for x, words in ((392, t['turn']), (516, t['rest'])):
        s.arrow(x - 19, 106, x + 19, 106, INK, 2, head=9)
        s.text(x, 160, words, size=14)
    s.text(642, 113, f'= {symbol(5, 561)}', size=22, bold=True)
    s.text(350, 244, t['differ'], size=18, bold=True)
    return s


def partners(t, num):
    s = Sheet(700, 280)
    s.rect(14, 30, 200, 232, BLUE, INK, r=9, opacity=.12)
    s.rect(330, 30, 356, 232, ORANGE, INK, r=9, opacity=.14)
    s.text(114, 58, t['fooled'], bold=True)
    s.text(508, 58, t['honest'], bold=True)
    for a, y in zip(FOOLED15, (112, 202), strict=True):
        b = 2 * a % 15
        s.dot(114, y, BLUE, 24)
        s.text(114, y + 7, a, '#fff', size=20, bold=True)
        s.dot(394, y, ORANGE, 24)
        s.text(394, y + 7, b, '#fff', size=20, bold=True)
        s.arrow(142, y, 366, y, INK, 2.5)
        s.text(272, y - 10, t['dbl'], size=15)
    rest = [a for a in units(15) if a not in FOOLED15 and a not in (2, 13)]
    for i, a in enumerate(rest):
        x, y = 510 + 90 * (i % 2), 112 + 90 * (i // 2)
        s.dot(x, y, ORANGE, 24)
        s.text(x, y + 7, a, '#fff', size=20, bold=True)
    return s


def eleven(t, num):
    s = Sheet(700, 326)
    for cx, p, words in ((170, 3, t['want3']), (490, 5, t['want5'])):
        s.ring(cx, 112, 78, colour=PALE, width=3, dash='')
        for i in range(p):
            x, y = seat(cx, 112, 78, i, p)
            here = i == 11 % p
            s.dot(x, y, ORANGE if here and p == 3 else BLUE if here else '#a9a9a9', 19 if here else 13)
            s.text(x, y + 6, i, '#fff', bold=True)
        s.text(cx, 118, f"{p} {t['places']}", size=17, bold=True)
        s.text(cx, 220, f'11 = {11 // p} · {p} + {11 % p}', bold=True)
        s.text(cx, 244, words, size=15)
    s.text(350, 284, t['sym'], bold=True)
    s.text(350, 312, t['pw'], bold=True)
    return s


def coin(t, num):
    s = Sheet(700, 310)
    s.line(60, 256, 680, 256, INK, 1.5)
    for i, words in enumerate(t['list']):
        x, h = 74 + 76 * i, 200 / 2**i
        s.rect(x, 256 - h, 50, h, BLUE, opacity=.75, r=2)
        s.text(x + 25, 248 - h, words, size=15, bold=True)
        s.text(x + 25, 278, i + 1, size=15)
    s.text(370, 302, t['questions'], size=15)
    s.text(60, 26, t['chance'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((machines, squares, disagree, partners, eleven, coin, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
