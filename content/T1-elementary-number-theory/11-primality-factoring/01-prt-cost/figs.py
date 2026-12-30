"""The seven pictures of T1 11.1: the door, the tiles, the stairs, the pairs of divisors, two kinds of growth, the free tile and the road."""
from math import log10

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import LAST, RUNGS, SPEED, USED, power_steps, trials

GUARD = ('officer', dict(coat='#7a3b2e', hair='#8d8a86'))
TEXT = {
    'en': dict(
        door='2,021,027', plate=['If I am prime, knock.', 'If I am not prime, tell me', 'the smaller one of my two parts.', 'One answer each evening.'], guard='the guard',
        d7='7 digits: 49 tiles', d14='14 digits: 196 tiles', above='squares: each arrow doubles', below='times 3, again and again: 12 products', rem='remainder', exponent='exponent',
        root='square root', stop='a search can stop here',
        digits='digits of the number', time='time', power='one power', trial='trial division', marks=['1 second', '1 year', 'age of the universe'],
        middle='only the sum', free='(2 + 3) · (1 + 4) − 2 − 12 = 11', total='23 · 14 = 200 + 110 + 12 = 322',
        road=[('Small step', 'two single digits'), ('One product', 'a square floor'), ('One power', 'stairs that double'),
              ('Trial division', 'up to the square root'), ('Longer numbers', 'who grows how?'), ('The choice', 'first one power')],
        titles=['A door in a hill with the number 2,021,027 and a plate, the guard and his chair beside it, Alice and Oliver before it',
                'A square of 7 by 7 tiles beside a square of 14 by 14 tiles that holds four of the small ones',
                'Above: stairs for the exponents 1, 2, 4, 8 with the remainders 3, 9, 81, 97, each as high as its exponent, and the orange stairs 8, 4 and 1 piled up to 13 with the remainder 38. Below: thirteen steps of the same size',
                'The divisors 1, 2, 3, 4, 6, 9, 12, 18, 36 of 36. Arcs join 1 and 36, 2 and 18, 3 and 12, 4 and 9 across 6',
                'Two lines for 10 to 60 digits. The time for a power stays below a hundredth of a second, the time for trial division rises far above the age of the universe',
                'Four tiles for 23 times 14 with the products 2, 8, 3 and 12. The tiles 8 and 3 are orange',
                'Six steps: small step, product, power, trial division, longer numbers, choice']),
    'vi': dict(
        door='2\u2009021\u2009027', plate=['Nếu ta là số nguyên tố, hãy gõ cửa.', 'Nếu không, hãy nói cho ta nghe', 'phần nhỏ hơn trong hai phần của ta.', 'Mỗi tối một câu trả lời.'], guard='bác gác cửa',
        d7='7 chữ số: 49 viên gạch', d14='14 chữ số: 196 viên gạch', above='bình phương: mỗi mũi tên gấp đôi số mũ', below='nhân với 3 hết lần này đến lần khác: 12 phép nhân', rem='số dư', exponent='số mũ',
        root='căn bậc hai', stop='tìm tới đây là dừng được',
        digits='số chữ số', time='thời gian', power='một lũy thừa', trial='phép chia thử', marks=['1 giây', '1 năm', 'tuổi của vũ trụ'],
        middle='chỉ cần tổng', free='(2 + 3) · (1 + 4) − 2 − 12 = 11', total='23 · 14 = 200 + 110 + 12 = 322',
        road=[('Bước nhỏ', 'hai chữ số gặp nhau'), ('Một phép nhân', 'một cái sân vuông'), ('Một lũy thừa', 'thang gấp đôi'),
              ('Phép chia thử', 'tới căn bậc hai'), ('Số dài thêm', 'giá nào tăng ra sao?'), ('Chọn cách làm', 'lũy thừa trước đã')],
        titles=['Cánh cửa trên sườn đồi mang số 2 021 027 và một tấm biển, bác gác cửa và chiếc ghế bên cạnh, Alice và Oliver đứng trước cửa',
                'Hình vuông 7 nhân 7 viên gạch cạnh hình vuông 14 nhân 14 viên, hình lớn chứa bốn hình nhỏ',
                'Trên: bậc thang cho các số mũ 1, 2, 4, 8 với số dư 3, 9, 81, 97, bậc cao theo số mũ, và ba bậc màu cam 8, 4, 1 chồng lên thành 13 với số dư 38. Dưới: mười ba bước đều nhau',
                'Các ước 1, 2, 3, 4, 6, 9, 12, 18, 36 của 36. Các cung nối 1 với 36, 2 với 18, 3 với 12, 4 với 9 qua số 6',
                'Hai đường cho số từ 10 đến 60 chữ số. Thời gian của lũy thừa luôn dưới một phần trăm giây, thời gian chia thử vượt xa tuổi vũ trụ',
                'Bốn viên gạch cho 23 nhân 14 với các tích 2, 8, 3 và 12. Viên 8 và viên 3 màu cam',
                'Sáu bước: bước nhỏ, phép nhân, lũy thừa, phép chia thử, số dài thêm, chọn cách làm']),
}


def door(t, num):
    s = Sheet(700, 330)
    s.path('M0 292C70 120 190 24 350 22C520 20 640 130 700 292Z', fill='#dfe8d6', stroke='#8fa77f', width=2)
    s.line(0, 292, 700, 292, GREY, 2)
    s.path('M205 292V120C205 60 495 60 495 120V292Z', fill='#c9a06a', stroke=INK, width=2.5)
    s.text(350, 130, t['door'], size=34, bold=True)
    s.rect(222, 156, 256, 102, '#e3c982', INK, r=5)
    for i, words in enumerate(t['plate']):
        s.text(350, 179 + 22 * i, words, size=14)
    s.add(kit.person('oliver', 70, 292, 1.05), kit.person('alice', 138, 292, 1.05), kit.person(GUARD, 560, 292, 1.05, look=-1))
    s.path('M600 292V238H640V292M640 238V196', stroke='#7a5a34', width=5)
    s.text(575, 318, t['guard'], size=15)
    return s


def tiles(t, num):
    s, u = Sheet(700, 340), 19
    for x, k in ((60, 7), (380, 14)):
        y = 34 + (14 - k) * u
        for i in range(k):
            for j in range(k):
                dark = (i // 7 + j // 7) % 2
                s.rect(x + j * u + 1, y + i * u + 1, u - 2, u - 2, ORANGE if dark else BLUE, opacity=.55, r=2)
    s.text(60 + 3.5 * u, 326, t['d7'], bold=True)
    s.text(380 + 7 * u, 326, t['d14'], bold=True)
    return s


def stairs(t, num):
    s = Sheet(700, 340)
    x = lambda e: 40 + 46 * e
    s.text(14, 26, t['above'], at='start', bold=True)
    for i, (e, r) in enumerate(RUNGS):
        y = 176 - 11 * e
        s.rect(x(e) - 19, y, 38, 176 - y, ORANGE if e in USED else BLUE, opacity=.75 if e in USED else .25)
        s.text(x(e), y - 8, r, bold=True)
        s.text(x(e), 196, e, size=15)
        if i:
            p = RUNGS[i - 1][0]
            s.arrow(x(p) + 12, 176 - 11 * p - 20, x(e) - 23, y + 4, INK, 2)
    top = 176
    for e in reversed(USED):
        s.rect(x(13) - 19, top - 11 * e, 38, 11 * e, ORANGE, INK, 1, opacity=.75)
        s.text(x(13) + 30, top - 5.5 * e + 5, e, size=15)
        top -= 11 * e
    s.text(x(13), top - 8, LAST, bold=True)
    s.text(x(13), 196, '13 = 8 + 4 + 1', size=15, bold=True)
    s.line(20, 176, 686, 176, INK, 1.5)
    s.text(x(10.3), 196, t['exponent'], size=14)
    s.text(x(8) + 26, 80, t['rem'], at='start', size=14)
    s.text(14, 240, t['below'], at='start', bold=True)
    s.line(20, 290, 660, 290, INK, 1.5)
    for e in range(1, 14):
        s.dot(x(e), 290, ORANGE if e in (1, 13) else GREY, 5)
        s.text(x(e), 314, e, size=15)
        if e > 1:
            s.path(f'M{x(e - 1)} 282Q{x(e) - 23} 258 {x(e)} 282', stroke=GREY, width=1.8)
    return s


def pairs(t, num):
    s = Sheet(700, 290)
    d = [1, 2, 3, 4, 6, 9, 12, 18, 36]
    x = lambda n: 350 + 190 * log10(n / 6) / log10(6) * 1.65
    s.rect(20, 226, 330, 12, BLUE, opacity=.25, r=6)
    s.line(20, 232, 680, 232, INK, 1.5)
    for n in d:
        if n < 6:
            r = x(36 // n) - 350
            s.path(f'M{x(n):.1f} 224C{x(n) + r * .3:.1f} {224 - r * .86:.1f} {x(36 // n) - r * .3:.1f} {224 - r * .86:.1f} {x(36 // n):.1f} 224', stroke=ORANGE, width=2.5)
        s.dot(x(n), 232, BLUE if n <= 6 else GREY, 7)
        s.text(x(n), 262, n, bold=True)
    s.line(350, 30, 350, 222, GREY, 1.5, '5 5')
    s.text(360, 66, t['root'], at='start', size=15)
    s.text(185, 284, t['stop'], size=14)
    s.arrow(270, 279, 336, 246, GREY, 1.5, head=8)
    return s


def growth(t, num):
    s = Sheet(700, 400)
    x, y = (lambda d: 90 + (d - 10) * 10.6), (lambda e: 262 - 11 * e)
    for sec, words in ((0, t['marks'][0]), (log10(31557600), t['marks'][1]), (log10(13.8e9 * 31557600), t['marks'][2])):
        s.line(90, y(sec), 640, y(sec), GREY, 1.3, '5 5')
        s.text(96, y(sec) - 7, words, at='start', size=14)
    s.arrow(90, 330, 90, 22, INK, 1.5, head=9)
    s.arrow(90, 330, 668, 330, INK, 1.5, head=9)
    for d in range(10, 61, 10):
        s.line(x(d), 326, x(d), 334, INK, 1.5)
        s.text(x(d), 353, d, size=15)
    for e in range(-6, 21):
        s.line(86, y(e), 94, y(e), INK, 1)
    s.curve([(x(d), y(log10(power_steps(d) / SPEED))) for d in range(10, 61)], BLUE, 4)
    s.curve([(x(d), y(log10(trials(d) / SPEED))) for d in range(10, 61, 2)], ORANGE, 4)
    s.text(x(50), y(-2.8) + 22, t['power'], bold=True)
    s.text(x(45) - 14, y(log10(trials(46) / SPEED)) - 14, t['trial'], at='end', bold=True)
    s.text(384, 382, t['digits'], size=15)
    s.text(102, 24, t['time'], at='start', size=15)
    return s


def corner(t, num):
    s = Sheet(700, 300)
    x, y, u = 90, 60, 96
    for j, d in enumerate((1, 4)):
        s.text(x + j * (u + 6) + u / 2, y - 14, d, size=20, bold=True)
    for i, d in enumerate((2, 3)):
        s.text(x - 22, y + i * (u + 6) + u / 2 + 7, d, size=20, bold=True)
        for j, e in enumerate((1, 4)):
            s.rect(x + j * (u + 6), y + i * (u + 6), u, u, ORANGE if i != j else BLUE, opacity=.45 if i != j else .25, r=6)
            s.text(x + j * (u + 6) + u / 2, y + i * (u + 6) + u / 2 + 7, f'{d} · {e} = {d * e}', size=18)
    s.text(330, 100, t['middle'] + ': 8 + 3 = 11', at='start', size=17, bold=True)
    s.text(330, 150, t['free'], at='start', size=18)
    s.text(330, 200, t['total'], at='start', size=18)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((door, tiles, stairs, pairs, growth, corner, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
