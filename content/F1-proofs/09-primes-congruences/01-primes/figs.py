"""The 8 pictures of tale 9.1: three tables of 24, the cat in the gap, five rows of five, twelve heaps, the sieve, the split six, two villages, the map."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import person
from postoffice import BLUE, GREY, INK, ORANGE, SAND, SOFT, chart, lying_cat, parcel, rows
from sheet import Sheet, both
from sums import PRIMES, is_prime, shapes

TEXT = {
    'en': dict(
        titles=['Three tables of 24 parcels', 'The cat in the last place', 'Five rows of five need 25 parcels', 'The heaps from 1 to 12', 'The sieve up to 100',
                'The six in four times nine', 'Two villages less seven streets', 'What lies on what in tale 9.1'],
        table='{} rows of {}', label='parcel no. 24', rows5='5 rows', wide5='at least 5 in each row', missing='23 parcels are here, 2 are missing',
        prime='prime', other='not prime', four='4 streets', nine='9 houses', bag='a bag of 6', two='the 2 is here', three='the 3 is here',
        street='street {}', first='first village', second='second village', away='7 equal streets:', away2='full bags of 7', left='1 street is left:', left2='full bags of 7',
        boxes=[('Equal rows', 'at least 2 by 2'), ('Prime', 'only one single row'), ('The smaller side', 'its square is at most n'), ('Multiples 1 apart', 'from Chapter 8'),
               ('A short test', 'and the sieve'), ("Euclid's lemma", 'p goes into a factor')]),
    'vi': dict(
        titles=['Ba cách xếp 24 bưu kiện', 'Chú mèo ở chỗ cuối cùng', 'Năm hàng năm cần 25 kiện', 'Các đống từ 1 đến 12 kiện', 'Cái sàng đến 100',
                'Số sáu trong bốn nhân chín', 'Hai làng bớt bảy phố', 'Điều gì dựa vào điều gì trong truyện 9.1'],
        table='{} hàng, mỗi hàng {}', label='kiện số 24', rows5='5 hàng', wide5='mỗi hàng ít nhất 5 kiện', missing='có 23 kiện, còn thiếu 2',
        prime='số nguyên tố', other='không phải', four='4 phố', nine='9 nhà', bag='một bao 6 kiện', two='thừa số 2 ở đây', three='thừa số 3 ở đây',
        street='phố {}', first='làng, xe thứ nhất', second='làng, xe thứ hai', away='7 phố bằng nhau:', away2='đầy các bao 7 kiện', left='còn lại 1 phố:', left2='đầy các bao 7 kiện',
        boxes=[('Hàng bằng nhau', 'ít nhất 2 hàng, 2 cột'), ('Số nguyên tố', 'chỉ xếp được một hàng'), ('Cạnh nhỏ hơn', 'bình phương không quá n'),
               ('Hai bội hơn kém 1', 'từ Chương 8'), ('Phép thử ngắn', 'và cái sàng'), ('Bổ đề Euclid', 'một thừa số chia hết cho p')]),
}


def tables(t, num):
    s, x = Sheet(700, 178), 14
    for a, b in shapes(24):
        size, gap = 20, 3
        rows(s, x, 24, 24, b, size, gap)
        s.text(x + (b * (size + gap) - gap) / 2, 24 + 4 * (size + gap) + 26, t['table'].format(a, b), size=17)
        x += b * (size + gap) + 28
    return s


def cat(t, num):
    s = Sheet(700, 268)
    s.rect(196, 20, 316, 222, SAND, INK, r=8)
    rows(s, 216, 36, 23, 6, 42, 6)
    lying_cat(s, 216 + 5 * 48 + 21, 36 + 3 * 48 + 21)
    s.add(person('oliver', 120, 252, 1.25))
    s.add(person(('clara', dict(coat='#3f6b5a')), 590, 252, 1.2, -1))
    s.text(526, 50, t['label'], at='start', size=16)
    s.line(540, 58, 486, 184, SOFT, 1.2, '4 4')
    return s


def five(t, num):
    s = Sheet(700, 262)
    x, y, c = 262, 46, 38
    for k in range(25):
        px, py = x + k % 5 * c, y + k // 5 * c
        if k < 23:
            parcel(s, px, py, 32)
        else:
            s.rect(px, py, 32, 32, 'none', ORANGE, 2, 3)
            s.text(px + 16, py + 22, '?', ORANGE, size=18, bold=True)
    s.text(x + 92, 28, t['wide5'], size=17)
    s.text(x - 18, y + 100, t['rows5'], at='end', size=17)
    s.text(x + 92, y + 5 * c + 20, t['missing'], size=16)
    return s


def heaps(t, num):
    s = Sheet(700, 290)
    line = {n: (n > 6) + (n > 10) for n in range(1, 13)}
    start = {1: 26, 2: 80, 3: 156, 4: 260, 5: 340, 6: 500, 7: 26, 8: 220, 9: 350, 10: 450, 11: 26, 12: 350}
    for n in range(1, 13):
        wide = shapes(n)[-1][1] if shapes(n) else n
        x, y = start[n], 30 + (0, 74, 172)[line[n]]
        rows(s, x, y, n, wide, 18, 3, ORANGE if is_prime(n) else GREY, .55 if is_prime(n) else .3)
        s.text(x, y - 8, n, ORANGE if is_prime(n) else INK, 'start', 17, bold=is_prime(n))
    parcel(s, 520, 222, 18, ORANGE, .55)
    s.text(546, 237, t['prime'], at='start', size=16)
    parcel(s, 520, 250, 18, GREY, .3)
    s.text(546, 265, t['other'], at='start', size=16)
    return s


def sieve(t, num):
    s = Sheet(700, 352)
    for n in range(1, 101):
        x, y = 100 + (n - 1) % 10 * 50, 14 + (n - 1) // 10 * 32
        s.rect(x, y, 46, 28, BLUE if n in PRIMES else '#fff', GREY, 1, 3)
        s.text(x + 23, y + 20, n, '#fff' if n in PRIMES else SOFT, size=16, bold=n in PRIMES)
    return s


def split(t, num):
    s = Sheet(700, 250)
    for x, n, per, colour, name in ((60, 4, 2, BLUE, 'four'), (400, 9, 3, ORANGE, 'nine')):
        w = 240
        s.rect(x, 26, w, 84, 'none', GREY, 1.5, 8)
        step = w / n
        for k in range(n):
            group = k // per
            s.dot(x + step * (k + .5), 58, colour if group == 0 else GREY, 7)
        s.rect(x + 3, 42, step * per - 6, 32, 'none', colour, 2.5, 12)
        s.text(x + w / 2, 100, t[name], size=16)
    s.text(350, 74, '×', size=30)
    for k in range(6):
        s.rect(308 + k % 3 * 30, 176 + k // 3 * 26, 26, 22, SAND, INK, 1.2, 3)
    s.text(350, 246, t['bag'], size=16)
    s.arrow(296, 196, 124, 122, BLUE, 2.5)
    s.arrow(404, 196, 444, 122, ORANGE, 2.5)
    s.text(180, 186, t['two'], BLUE, 'end', 16)
    s.text(446, 172, t['three'], ORANGE, 'start', 16)
    return s


def villages(t, num):
    s = Sheet(700, 316)
    for k in range(8):
        last = k == 7
        y = 20 + 34 * k + (10 if k > 3 else 0) + (6 if last else 0)
        s.rect(150, y, 230, 26, ORANGE if last else BLUE, ORANGE if last else BLUE, 1.5, 4, .35 if last else .2)
        for j in (0, 1, 2, 7):
            parcel(s, 160 + 27 * j, y + 4, 18, ORANGE if last else BLUE, .4)
        s.text(292, y + 18, '.  .  .  ?  .  .  .', size=16)
        s.text(138, y + 19, t['street'].format(k % 4 + 1), at='end', size=15)
    s.line(394, 20, 394, 20 + 34 * 6 + 36, BLUE, 3)
    s.text(410, 132, t['away'], BLUE, 'start', 17, bold=True)
    s.text(410, 156, t['away2'], INK, 'start', 17)
    s.line(394, 274, 394, 300, ORANGE, 3)
    s.text(410, 282, t['left'], ORANGE, 'start', 17, bold=True)
    s.text(410, 304, t['left2'], INK, 'start', 17)
    return s


def chain(t, num):
    s, b = Sheet(700, 300), t['boxes']
    spots = {'rows': (252, 12), 'prime': (252, 116), 'side': (18, 116), 'one': (486, 116), 'test': (18, 224), 'lemma': (372, 224)}
    colour = {'one': BLUE, 'lemma': ORANGE, 'test': ORANGE}
    chart(s, {k: (*spots[k], *b[i], colour.get(k)) for i, k in enumerate(('rows', 'prime', 'side', 'one', 'test', 'lemma'))},
          [('rows', 'prime'), ('rows', 'side'), ('side', 'test'), ('prime', 'test'), ('prime', 'lemma'), ('one', 'lemma')])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((tables, cat, five, heaps, sieve, split, villages, chain), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
