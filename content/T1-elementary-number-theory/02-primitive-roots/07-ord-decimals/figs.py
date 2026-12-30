"""The pictures of T1 2.7: the strip of paper, the ring of seven, a tail, the periods of the primes, and the share of the good dials."""
import runpy
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import DIGITS, GOOD, PERIOD, REST, divide, share

Dial = runpy.run_path(str(Path(__file__).parent.parent / 'dial.py'))['Dial']

TEXT = {
    'en': dict(rest='remainder', zero='with a zero', away='sevens taken away', digit='digit', again='and again', one='1 : 7', three='3 : 7', twelve='1 : 12', seven='1 : 7', tail='tail', ring='ring',
               tops='p − 1', full='full', part='period', guess='Artin: 37.4 percent', prime='primes up to ...', grand='{}000', shareof='percent',
               t1='The division of 1 by 7 on a strip of paper: the remainders 1, 3, 2, 6, 4, 5 and 1, and the digits 1, 4, 2, 8, 5, 7',
               t2='The dial of seven with the way 1, 3, 2, 6, 4, 5. At each arrow stands a digit. 1 : 7 gets on at stone 1, 3 : 7 at stone 3',
               t3='The remainders of 1 : 12 run from 1 to 10 to 4 and stay there. Those of 1 : 7 make a ring', t4='Columns for the primes from 3 to 97. The coloured part shows the decimal period',
               t5='The share of the primes for which 10 is a primitive root, up to 100000. The curve comes close to 37.4 percent', t6='The road of the tale in six boxes',
               road_=[('The strip', 'the remainder 1 returns'), ('Dancer 10', 'period = order'), ('Rows of nines', '99999 = 9 · 41 · 271'), ('Factors 2 and 5', 'a tail before the ring'),
                      ('Good dials', '7, 17, 19, 23, 29, ...'), ('Endlessly many?', 'a proof is announced')]),
    'vi': dict(rest='số dư', zero='thêm chữ số 0', away='bớt bội của 7', digit='chữ số', again='lại từ đầu', one='1 : 7', three='3 : 7', twelve='1 : 12', seven='1 : 7', tail='đuôi', ring='vòng',
               tops='p − 1', full='đầy', part='chu kỳ', guess='Artin: 37,4 phần trăm', prime='các số nguyên tố đến ...', grand='{} 000', shareof='phần trăm',
               t1='Phép chia 1 cho 7 trên dải giấy: các số dư 1, 3, 2, 6, 4, 5 và 1, các chữ số 1, 4, 2, 8, 5, 7',
               t2='Mặt số bảy phiến với đường đi 1, 3, 2, 6, 4, 5. Cạnh mỗi mũi tên là một chữ số. 1 : 7 bước vào ở phiến 1, 3 : 7 ở phiến 3',
               t3='Các số dư của 1 : 12 đi từ 1 đến 10, đến 4 rồi ở lại đó. Các số dư của 1 : 7 làm thành một vòng', t4='Các cột cho số nguyên tố từ 3 đến 97. Phần tô màu là độ dài chu kỳ',
               t5='Tỉ lệ các số nguyên tố nhận 10 làm căn nguyên thủy, tính đến 100 000. Đường cong tiến gần đến 37,4 phần trăm', t6='Con đường của câu chuyện trong sáu ô',
               road_=[('Dải giấy', 'số dư 1 trở lại'), ('Vũ công số 10', 'độ dài chu kỳ = cấp'), ('Dãy chữ số 9', '99999 = 9 · 41 · 271'), ('Thừa số 2 và 5', 'có đuôi trước vòng'),
                      ('Mặt số tốt', '7, 17, 19, 23, 29, ...'), ('Có vô số không?', 'mới có bản tiền ấn phẩm')]),
}


def first(t, num):
    s = Sheet(700, 286)
    s.rect(8, 12, 684, 262, SAND, INK, 1.8, 3)
    for y, key in ((62, 'rest'), (118, 'zero'), (174, 'away'), (232, 'digit')):
        s.text(150, y, t[key], at='end', size=15, bold=key == 'digit')
    for i, rest in enumerate(REST):
        x = 192 + 76 * i
        home = rest == 1
        s.add(f'<circle cx="{x}" cy="56" r="20" fill="{ORANGE if home else BLUE}"/>')
        s.text(x, 63, rest, '#fff', bold=True, size=19)
        if i == 6:
            s.text(x, 118, t['again'], '#a8520a', size=14, bold=True)
            break
        s.text(x, 118, 10 * rest, size=18)
        s.text(x, 174, f'{DIGITS[i]} · 7 = {7 * DIGITS[i]}', GREY, size=14)
        s.cell(x - 21, 206, 42, 40, DIGITS[i], '#fff', 1, bold=True)
        s.arrow(x + 23, 56, x + 52, 56, INK, 2)
        s.line(x, 78, x, 101, GREY, 1.4)
        s.line(x, 125, x, 159, GREY, 1.4)
        s.line(x, 180, x, 205, GREY, 1.4)
    return s


def around(s, d, digits, rest, colour=BLUE):
    """The arrows of a division on a dial, with the digit on each arrow, away from the crossings."""
    for a, b, digit, k in zip(rest, rest[1:], digits, (.6, .5, .3, .6, .5, .3), strict=False):
        d.step(a, b, colour)
        (x1, y1), (x2, y2) = d.at(a), d.at(b)
        x, y = x1 + k * (x2 - x1), y1 + k * (y2 - y1)
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="{SAND}" stroke="{INK}" stroke-width="1"/>')
        s.text(x, y + 6, digit, bold=True, size=17)


def second(t, num):
    s = Sheet(700, 390)
    d = Dial(s, 330, 212, 150, 7, 20)
    d.stones({1: ORANGE} | dict.fromkeys((2, 3, 4, 5, 6), BLUE), face=20)
    around(s, d, DIGITS, REST)
    x, y = d.at(1)
    s.arrow(590, y, x + 26, y, ORANGE, 4)
    s.text(600, y + 6, t['one'], '#a8520a', at='start', bold=True, size=19)
    x, y = d.at(3)
    s.arrow(590, y, x + 26, y, INK, 4)
    s.text(600, y + 6, t['three'], at='start', bold=True, size=19)
    return s


def third(t, num):
    s = Sheet(700, 330)
    a = Dial(s, 170, 180, 118, 12, 16)
    a.stones({1: ORANGE, 10: BLUE, 4: '#3d8b57'}, sleeper=False)
    a.step(1, 10, BLUE)
    a.step(10, 4, BLUE)
    x, y = a.at(4)
    s.path(f'M{x + 8} {y - 17}C{x + 36} {y - 52} {x + 58} {y + 2} {x + 21} {y + 5}', stroke='#3d8b57', width=2.8)
    s.arrow(x + 27, y + 7, x + 18, y + 5, '#3d8b57', 2.8)
    s.text(x + 52, y - 18, t['ring'], '#3d8b57', at='start', bold=True, size=15)
    s.text(150, 190, t['tail'], BLUE, bold=True, size=15, at='end')
    s.text(170, 30, t['twelve'], bold=True, size=18)
    b = Dial(s, 540, 180, 118, 7, 16)
    b.stones({1: ORANGE} | dict.fromkeys((2, 3, 4, 5, 6), '#3d8b57'), sleeper=False)
    b.way(REST, '#3d8b57')
    s.text(540, 30, t['seven'], bold=True, size=18)
    s.text(540, 190, t['ring'], '#3d8b57', bold=True, size=15)
    return s


def fourth(t, num):
    s = Sheet(700, 350)
    base, k = 312, 2.8
    for v in (0, 20, 40, 60, 80):
        s.line(42, base - k * v, 694, base - k * v, PALE, 1)
        s.text(36, base - k * v + 5, v, at='end', size=14)
    for i, (p, d) in enumerate(PERIOD.items()):
        x, good = 48 + 28.2 * i, p in GOOD
        s.rect(x, base - k * (p - 1), 20, k * (p - 1), '#fff', GREY, 1.2)
        s.rect(x, base - k * d, 20, k * d, ORANGE if good else BLUE, ORANGE if good else BLUE, 1.2)
        s.text(x + 10, base + 20, p, size=14, bold=good)
    s.rect(70, 24, 18, 18, '#fff', GREY, 1.2)
    s.text(96, 39, t['tops'], at='start', size=15)
    s.rect(70, 52, 18, 18, BLUE)
    s.text(96, 67, t['part'], at='start', size=15)
    s.rect(70, 80, 18, 18, ORANGE)
    s.text(96, 95, f'{t["part"]} = {t["tops"]}', at='start', size=15)
    return s


def fifth(t, num):
    s = Sheet(700, 330)
    left, base, dx, dy = 62, 272, 5.9, 17
    for v in (30, 35, 40):
        s.line(left, base - dy * (v - 30), left + dx * 104, base - dy * (v - 30), PALE, 1)
        s.text(left - 10, base - dy * (v - 30) + 5, v, at='end', size=14)
    points = [(left + dx * p / 1000, base - dy * (100 * v - 30)) for p, v in share() if p > 200]
    s.poly(points[:300] + points[300::12] + points[-1:], 'none', BLUE, 2.4, 1, False)
    s.line(left, base - dy * 7.4, left + dx * 104, base - dy * 7.4, ORANGE, 2.2, '8 5')
    s.text(left + dx * 104, base - dy * 7.4 + 28, t['guess'], '#a8520a', at='end', bold=True, size=16)
    s.arrow(left, base, left + dx * 106, base, INK, 1.6)
    s.arrow(left, base, left, 14, INK, 1.6)
    for v in (20, 40, 60, 80, 100):
        s.text(left + dx * v, base + 22, t['grand'].format(v), size=14)
    s.text(690, base + 46, t['prime'], at='end', size=15, bold=True)
    s.text(left + 12, 24, t['shareof'], at='start', size=15, bold=True)
    return s


def sixth(t, num):
    s = Sheet(700, 214)
    s.road(t['road_'])
    return s


def draw(lang, t, num):
    for i, picture in enumerate((first, second, third, fourth, fifth, sixth), 1):
        picture(t, num).save(f'{i:02d}', lang, t[f't{i}'])


if __name__ == '__main__':
    assert divide(1, 12, 3)[0] == [1, 10, 4, 4]
    both(draw, TEXT)
