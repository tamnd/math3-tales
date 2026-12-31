"""The 6 pictures of tale 9.2: three letters, the steps that meet at 30, the house 30031, the closed album, the same letter again and again, the map."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from postoffice import BLUE, GREY, INK, ORANGE, SAND, SOFT, stamp
from sheet import Sheet, both
from sums import house, recipe

TEXT = {
    'en': dict(
        titles=['The stamps on three letters', 'The steps of 2, 3 and 5 at house 31', 'The house 30031', 'The letter to the closed album', 'The same letter again',
                'What lies on what in tale 9.2'],
        house='house {}', none='no stamp', steps='steps of {}', one='1 step after 30', big='house 30031', pages='the album with six pages', notin='not in the album',
        album='album: closed', letter=['To the house whose number', 'is the product of all', 'the stamps in your album,', 'plus one.'], n='{} pages', plus='missing:', also='{} and {}',
        ask='letter', boxes=[('Chapter 7', 'each number from 2 up', 'is a product of primes'), ('One step further', 'the product plus one', 'leaves remainder 1'),
                             ('A missing stamp', 'one prime at least', 'is not in the album'), ('Infinitely many', 'no finite list', 'is complete')]),
    'vi': dict(
        titles=['Tem trên ba lá thư', 'Bước chân của 2, 3 và 5 ở nhà số 31', 'Nhà số 30 031', 'Lá thư gửi cuốn album đóng kín', 'Vẫn lá thư ấy',
                'Điều gì dựa vào điều gì trong truyện 9.2'],
        house='nhà số {}', none='khỏi dán tem', steps='bước dài {}', one='cách 30 một bước', big='nhà số 30 031', pages='cuốn album sáu trang', notin='không có trong album',
        album='album: đóng kín', letter=['Kính gửi căn nhà có số', 'bằng tích của tất cả', 'các con tem trong album', 'của bà, cộng thêm 1.'], n='{} trang', plus='còn thiếu:', also='{} và {}',
        ask='lá thư', boxes=[('Chương 7', 'mỗi số từ 2 trở lên là', 'tích các số nguyên tố'), ('Thêm một bước', 'tích cộng 1', 'chia thì dư 1'),
                             ('Con tem còn thiếu', 'ít nhất một số nguyên tố', 'không có trong album'), ('Vô hạn', 'không danh sách hữu hạn', 'nào là đầy đủ')]),
}


def letters(t, num):
    s, x = Sheet(700, 176), 14
    for n in (12, 35, 1):
        s.rect(x, 16, 216, 136, SAND, INK, r=6)
        primes = recipe(n)
        for i, p in enumerate(primes):
            stamp(s, x + 206 - 62 * (len(primes) - i), 26, p, 54, 46, ORANGE)
        if not primes:
            s.text(x + 200, 56, t['none'], SOFT, 'end', 16)
        s.text(x + 108, 122, t['house'].format(n), size=19, bold=True)
        x += 228
    return s


def steps(t, num):
    s = Sheet(700, 246)
    x0, u = 150, 47

    def at(n):
        return x0 + (n - 25) * u

    for i, p in enumerate((2, 3, 5)):
        y = 62 + 54 * i
        s.text(118, y + 5, t['steps'].format(p), at='end', size=16)
        s.line(at(24.7), y, at(35.4), y, GREY, 1)
        for n in range(25, 36):
            if n % p == 0:
                s.dot(at(n), y, BLUE, 8)
                if n + p <= 35:
                    s.path(f'M{at(n) + 6:.1f} {y - 8}Q{at(n + p / 2):.1f} {y - 30} {at(n + p) - 6:.1f} {y - 8}', stroke=BLUE, width=2)
    s.rect(at(31) - 17, 26, 34, 188, 'none', ORANGE, 2.5, 8)
    s.rect(at(30) - 17, 26, 34, 188, 'none', INK, 1.5, 8)
    for n in range(25, 36):
        s.text(at(n), 204, n, ORANGE if n == 31 else INK, size=17, bold=n in (30, 31))
    s.text(at(31), 238, t['one'], ORANGE, size=16, bold=True)
    return s


def big(t, num):
    s, album = Sheet(700, 226), [2, 3, 5, 7, 11, 13]
    assert house(album) == 30031
    s.rect(20, 40, 316, 150, SAND, INK, r=6)
    for i, p in enumerate(album):
        stamp(s, 48 + 92 * (i % 3), 54 + 68 * (i // 3), p, 66, 50, BLUE)
    s.text(178, 216, t['pages'], size=17)
    s.rect(364, 40, 316, 150, '#fff', INK, r=6)
    for i, p in enumerate(recipe(house(album))):
        stamp(s, 496 + 88 * i, 52, p, 76, 54, ORANGE)
    s.text(522, 160, t['big'], size=20, bold=True)
    s.text(522, 216, t['notin'], ORANGE, size=17)
    return s


def closed(t, num):
    s = Sheet(700, 210)
    s.rect(30, 24, 180, 150, BLUE, INK, 2, 8, .35)
    s.rect(30, 24, 22, 150, BLUE, INK, 2, 4)
    s.text(130, 108, '?', size=54, bold=True)
    s.text(120, 200, t['album'], size=17)
    s.rect(330, 24, 340, 150, SAND, INK, r=6)
    stamp(s, 596, 34, '?', 62, 50, ORANGE)
    for i, words in enumerate(t['letter']):
        s.text(350, 62 + 27 * i, words, at='start', size=17)
    s.arrow(222, 99, 318, 99, INK, 2.5)
    return s


def again(t, num):
    s, x = Sheet(700, 196), 20
    for i, n in enumerate((3, 4, 5)):
        if i == 2:
            s.text(x + 24, 88, '. . .', size=26, bold=True)
            break
        for k in range(n):
            stamp(s, x + 50 * k, 60, (2, 3, 5, 31)[k], 44, 44, ORANGE if k == 3 else BLUE, size=17)
        s.text(x + 25 * n - 3, 44, t['n'].format(n), size=17)
        x += 50 * n + 8
        s.arrow(x, 82, x + 112, 82, INK, 2.5)
        new = sorted(set(recipe(house((2, 3, 5, 31)[:n]))))
        s.text(x + 54, 70, t['ask'], size=16)
        s.text(x + 56, 126, t['plus'], ORANGE, size=15, bold=True)
        s.text(x + 56, 150, new[0] if len(new) == 1 else t['also'].format(*new), ORANGE, size=17, bold=True)
        x += 124
    return s


def chain(t, num):
    s, b = Sheet(700, 330), t['boxes']
    spots = {'recipe': (80, 14), 'near': (400, 14), 'gap': (240, 130), 'many': (240, 246)}
    colour = {'recipe': BLUE, 'many': ORANGE}
    for (name, (x, y)), (title, one, two) in zip(spots.items(), b, strict=True):
        s.rect(x, y, 220, 78, colour.get(name, SAND), INK, r=9, opacity=.25 if name in colour else 1)
        s.text(x + 110, y + 23, title, bold=True, size=15)
        s.text(x + 110, y + 45, one, size=14)
        s.text(x + 110, y + 65, two, size=14)
    s.arrow(210, 94, 300, 128, INK, 2)
    s.arrow(490, 94, 400, 128, INK, 2)
    s.arrow(350, 210, 350, 244, INK, 2)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((letters, steps, big, closed, again, chain), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
