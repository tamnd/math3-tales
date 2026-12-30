"""The six pictures of T1 11.4: the strip on the stairs, four roots of 1, 66 times 68, three questions, the square cut into four and the road."""
from math import gcd

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import LIARS561, ROOTS15, ROW561

TEXT = {
    'en': dict(
        exp='exponent', before='before the first 1', left='table with 3 places', right='table with 5 places', m='−1',
        divided='divided', whole='of one mind', divides='561 divides 66 · 68 = 8 · 561', part='common part', times='33 · 17 = 561',
        q=['Fermat: the end only', 'two machines', 'the whole strip'], fooled='fooled bases, out of 320', step=['1 question', '2 questions', '3 questions'],
        road=[('The strip', 'squares on the stairs'), ('Roots of 1', 'a prime has only ±1'), ('A false root', 'and a part for free'),
              ('Miller-Rabin', 'look before the first 1'), ('Draw the base', '2047 knows the two'), ('Three of four', 'tell the truth at least')],
        titles=['Five stairs with 263, 166, 67, 1 and 1 for the exponents 35, 70, 140, 280 and 560. Alice stands at the top',
                'A square of four fields: 1, 4, 11 and 14, sorted by the places 1 or −1 on the table with 3 and on the table with 5',
                '66 is 2 times 33 and 68 is 4 times 17. The parts 33 and 17 are orange, and together they give 561',
                'Three bars of the lengths 320, 80 and 10', 'Three squares with an orange part of 1/4, 1/16 and 1/64',
                'Six steps: the strip, roots of 1, a false root, Miller-Rabin, draw the base, three of four']),
    'vi': dict(
        exp='số mũ', before='ngay trước số 1 đầu tiên', left='bàn 3 chỗ', right='bàn 5 chỗ', m='−1',
        divided='bất nhất', whole='nhất trí', divides='561 chia hết 66 · 68 = 8 · 561', part='phần chung', times='33 · 17 = 561',
        q=['Fermat: chỉ xem bậc cuối', 'hai chiếc máy', 'cả dải giấy'], fooled='cơ số bị lừa, trong 320', step=['1 câu hỏi', '2 câu hỏi', '3 câu hỏi'],
        road=[('Dải giấy', 'bình phương trên thềm'), ('Căn của 1', 'nguyên tố: chỉ có ±1'), ('Một căn giả', 'và một phần biếu không'),
              ('Miller-Rabin', 'xem trước số 1 đầu tiên'), ('Bốc thăm cơ số', '2047 thuộc cơ số 2'), ('Ba trên bốn', 'ít nhất thế nói thật')],
        titles=['Năm bậc thềm ghi 263, 166, 67, 1 và 1 cho các số mũ 35, 70, 140, 280 và 560. Alice đứng ở bậc trên cùng',
                'Hình vuông bốn ô: 1, 4, 11 và 14, xếp theo chỗ 1 hay −1 ở bàn 3 chỗ và ở bàn 5 chỗ',
                '66 là 2 nhân 33 và 68 là 4 nhân 17. Hai phần 33 và 17 màu cam, nhân lại được 561',
                'Ba thanh dài 320, 80 và 10', 'Ba hình vuông có phần màu cam bằng 1/4, 1/16 và 1/64',
                'Sáu bước: dải giấy, căn của 1, một căn giả, Miller-Rabin, bốc thăm cơ số, ba trên bốn']),
}


def stairs(t, num):
    s = Sheet(700, 370)
    x0, w, y0, h = 110, 104, 116, 46
    for i, (e, r) in enumerate(ROW561):
        x, y = x0 + i * w, y0 + i * h
        s.rect(x, y, w, 340 - y, '#cfc8ba' if i % 2 else '#ddd6c8', '#8f8778')
        s.rect(x + 12, y - 34, w - 24, 32, ORANGE if r == 67 else '#fff', INK, r=3, opacity=.45 if r == 67 else 1)
        s.text(x + w / 2, y - 11, r, size=20, bold=True)
        s.text(x + w / 2, 332, e, size=15)
        if i:
            s.path(f'M{x - 10} {y - h - 20}Q{x + 26} {y - h - 14} {x + 34} {y - 44}', stroke=INK, width=1.6)
            s.poly([(x + 36, y - 36), (x + 29, y - 47), (x + 39, y - 47)], fill=INK)
    s.rect(20, 116, 90, 224, '#dfe8d6', '#8fa77f')
    s.add(kit.person('alice', 66, 116, 1.0))
    s.text(112, 360, t['exp'], at='start', size=15)
    s.arrow(476, 86, 412, 158, GREY, 1.6, head=9)
    s.text(450, 76, t['before'], at='start', size=15)
    s.add(kit.person('oliver', 664, 340, 1.0, look=-1))
    return s


def four(t, num):
    s = Sheet(700, 330)
    x, y, w, h = 240, 70, 170, 104
    s.text(x + w + 5, 26, t['right'], bold=True)
    s.text(120, y + h + 8, t['left'], bold=True)
    place = {(a, b): r for r, (a, b) in ROOTS15.items()}
    for j, b in enumerate((1, 4)):
        s.text(x + j * (w + 10) + w / 2, 58, t['m'] if b == 4 else 1, size=18)
    for i, a in enumerate((1, 2)):
        s.text(x - 20, y + i * (h + 10) + h / 2 + 6, t['m'] if a == 2 else 1, size=18)
        for j, b in enumerate((1, 4)):
            split = i != j
            u, v = x + j * (w + 10), y + i * (h + 10)
            s.rect(u, v, w, h, ORANGE if split else BLUE, INK, r=7, opacity=.35 if split else .2)
            s.text(u + w / 2, v + 52, place[a, b], size=30, bold=True)
            s.text(u + w / 2, v + 82, t['divided'] if split else t['whole'], size=15)
    s.text(x + w + 5, 316, '1² ≡ 4² ≡ 11² ≡ 14² ≡ 1', size=17)
    return s


def parts(t, num):
    s = Sheet(700, 250)
    s.text(350, 34, t['divides'], size=18, bold=True)
    for x, n in ((180, 66), (520, 68)):
        g = gcd(n, 561)
        s.text(x - 118, 108, f'{n} =', size=24, bold=True)
        s.cell(x - 74, 76, 58, 50, n // g, '#bdbdbd', .5, bold=True)
        s.text(x, 107, '·', size=24)
        s.rect(x + 16, 76, 104, 50, ORANGE, INK, r=4, opacity=.45)
        s.text(x + 68, 109, g, size=24, bold=True)
        s.text(x + 68, 152, t['part'], size=15)
    s.arrow(256, 164, 322, 204, INK, 2)
    s.arrow(580, 164, 384, 204, INK, 2)
    s.text(350, 232, t['times'], size=22, bold=True)
    return s


def three(t, num):
    s = Sheet(700, 250)
    s.text(20, 26, t['fooled'], at='start', size=15)
    for i, (words, k) in enumerate(zip(t['q'], (320, 80, len(LIARS561)), strict=True)):
        y = 48 + 66 * i
        s.text(20, y + 17, words, at='start', bold=True)
        s.bar(20, y + 26, k * 1.85, 20, ORANGE if i == 2 else BLUE, .8)
        s.text(30 + k * 1.85, y + 42, k, at='start', size=18, bold=True)
    return s


def quarters(t, num):
    s = Sheet(700, 270)
    for i, words in enumerate(t['step']):
        x, y, u = 30 + 224 * i, 24, 190
        s.rect(x, y, u, u, BLUE, INK, opacity=.15)
        a, b, v = x, y, u
        for _ in range(i + 1):
            v /= 2
            s.line(a + v, b, a + v, b + 2 * v, INK, 1.4)
            s.line(a, b + v, a + 2 * v, b + v, INK, 1.4)
            a, b = a, b + v
        s.rect(a, b, v, v, ORANGE, INK)
        s.text(x + u / 2, 240, words, size=15)
        s.text(x + u / 2, 262, f'1/{4**(i + 1)}', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((stairs, four, parts, three, quarters, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
