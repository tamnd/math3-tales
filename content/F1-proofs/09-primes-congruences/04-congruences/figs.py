"""The 7 pictures of tale 9.4: the clock and the cart, the numbers of each hour, 52 times 27 in four pieces, 2026 by nines, the bill on two clocks, six hours, the map."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from postoffice import BLUE, BRASS, GREY, INK, ORANGE, SAND, SOFT, chart, clock, parcel, place
from sheet import Sheet, both
from sums import RIGHT, SECOND, digits

TEXT = {
    'en': dict(
        titles=['The clock and the cart', 'The numbers of each hour', '52 times 27 in four pieces', '2026 on the clock with nine hours', 'One bill on two clocks', 'Six hours',
                'What lies on what in tale 9.4'],
        cart='on the cart: 3', lever='lever', full='full sevens', left='3 · 6 = 18, that is 4', nine='9 hours', seven='7 hours', true='must be', bill='bill', same='same hour', differ='different hours',
        twice='twice {}', per=['each 1000 = 999 + 1', 'each 10 = 9 + 1'], sum='digits: {}',
        boxes=[('Full rounds', 'n goes into the difference'), ('Remainders first', 'then add or multiply'), ('The test by nines', 'the sum of the digits'), ('Different hours', 'surely a mistake'),
               ('The same hour', 'nothing is proved')]),
    'vi': dict(
        titles=['Đồng hồ và chiếc xe', 'Các số của mỗi giờ', '52 nhân 27 chia làm bốn mảnh', '2026 trên mặt số chín giờ', 'Một hóa đơn, hai mặt số', 'Mặt số sáu giờ',
                'Điều gì dựa vào điều gì trong truyện 9.4'],
        cart='trên xe: 3 kiện', lever='cần gạt', full='nhóm bảy trọn', left='3 · 6 = 18, tức là 4', nine='mặt số 9 giờ', seven='mặt số 7 giờ', true='phải là', bill='hóa đơn', same='cùng một giờ', differ='hai giờ khác nhau',
        twice='hai lần {}', per=['mỗi 1000 = 999 + 1', 'mỗi 10 = 9 + 1'], sum='các chữ số: {}',
        boxes=[('Vòng trọn', 'n chia hết hiệu hai số'), ('Lấy số dư trước', 'rồi mới cộng, mới nhân'), ('Thử bằng số chín', 'tổng các chữ số'), ('Khác giờ', 'chắc chắn có chỗ sai'),
               ('Cùng giờ', 'chưa chứng minh được gì')]),
}


def door(t, num):
    s = Sheet(700, 260)
    clock(s, 190, 126, 104, 7, 3, (3,), size=19)
    s.rect(330, 196, 12, 44, BRASS, INK, 1.5, 3)
    s.line(336, 198, 372, 160, BRASS, 7)
    s.dot(374, 158, INK, 7)
    s.text(352, 140, t['lever'], size=16)
    x = 440
    s.rect(x, 150, 210, 62, SAND, INK, 2, 4)
    for k in range(7):
        if k < 3:
            parcel(s, x + 8 + 28 * k, 122, 25)
        else:
            s.rect(x + 8 + 28 * k, 122, 25, 25, 'none', GREY, 1.2, 3)
    for wx in (x + 46, x + 166):
        s.ring(wx, 222, 21, 21, INK, 4, None)
        s.dot(wx, 222, INK, 4)
    s.text(x + 105, 188, t['cart'], size=17)
    return s


def rays(t, num):
    s, cx, cy = Sheet(700, 416), 350, 206
    s.add(f'<circle cx="{cx}" cy="{cy}" r="46" fill="#fff" stroke="{BRASS}" stroke-width="4"/>')
    for k in range(7):
        (x1, y1), (x2, y2) = (place(cx, cy, r, 7, k) for r in (48, 182))
        s.line(x1, y1, x2, y2, ORANGE if k == 3 else GREY, 2 if k == 3 else 1.2)
    for r in range(3):
        s.ring(cx, cy, 80 + 44 * r, 80 + 44 * r, GREY, 1, None)
    for n in range(28):
        k, turn = n % 7, n // 7
        x, y = place(cx, cy, 30 + (0 if not turn else 6) + 44 * turn, 7, k)
        if turn:
            s.dot(x, y, '#fff', 17)
        s.text(x, y + 6, n, ORANGE if k == 3 else INK, size=18, bold=k == 3 or not turn)
    for k in range(7):
        x, y = place(cx, cy, 192, 7, k)
        s.text(x, y + 6, '...', SOFT, size=18)
    return s


def pieces(t, num):
    s, x, y, u = Sheet(700, 236), 110, 40, 5.6
    s.rect(x, y, 49 * u, 21 * u, BLUE, INK, 1.5, opacity=.25)
    s.rect(x + 49 * u + 4, y, 5 * u, 21 * u, BLUE, INK, 1.5, opacity=.4)
    s.rect(x, y + 21 * u + 4, 49 * u, 8 * u, BLUE, INK, 1.5, opacity=.4)
    s.rect(x + 49 * u + 4, y + 21 * u + 4, 5 * u, 8 * u, ORANGE, INK, 1.5, opacity=.6)
    s.text(x + 24.5 * u, 30, '49', size=18)
    s.text(x + 52.2 * u, 30, '3', size=18, bold=True)
    s.text(x - 14, y + 11 * u, '21', at='end', size=18)
    s.text(x - 14, y + 26 * u + 6, '6', at='end', size=18, bold=True)
    s.text(x + 24.5 * u, y + 10 * u, '49 · 21', size=18)
    s.text(x + 24.5 * u, y + 10 * u + 24, t['full'], size=16)
    s.text(x + 24.5 * u, y + 26 * u + 6, f'49 · 6: {t["full"]}', size=16)
    s.line(x + 54 * u + 8, y + 10 * u, 456, y + 10 * u, SOFT, 1.2)
    s.text(462, y + 10 * u + 5, f'3 · 21: {t["full"]}', at='start', size=16)
    s.line(x + 54 * u + 8, y + 26 * u, 456, y + 26 * u, SOFT, 1.2)
    s.text(462, y + 26 * u + 6, t['left'], ORANGE, 'start', 17, bold=True)
    return s


def nines(t, num):
    s = Sheet(700, 246)
    clock(s, 590, 118, 96, 9, 1, (1,), size=17)
    y = 34
    for words, n, one in ((t['per'][0], 2, 1), (t['per'][1], 2, 1)):
        s.text(24, y + 20, words, at='start', size=17)
        for k in range(n):
            s.rect(236 + 98 * k, y, 66, 30, BLUE, INK, 1.2, 3, .25)
            s.text(269 + 98 * k, y + 21, (999, 9)[y > 40], size=16)
            s.rect(306 + 98 * k, y, 24, 30, ORANGE, INK, 1.2, 3, .6)
            s.text(318 + 98 * k, y + 21, one, size=16, bold=True)
        y += 54
    for k in range(6):
        s.rect(306 + 24 * k, y, 24, 30, ORANGE, INK, 1.2, 3, .6)
        s.text(318 + 24 * k, y + 21, 1, size=16, bold=True)
    s.text(24, y + 20, '6', at='start', size=17)
    s.text(24, 220, t['sum'].format('2 + 0 + 2 + 6 = 10 = 9 + 1'), at='start', size=18, bold=True)
    assert digits(2026) == 10
    return s


def two(t, num):
    s = Sheet(700, 306)
    for cx, n, name in ((180, 9, 'nine'), (520, 7, 'seven')):
        clock(s, cx, 142, 100, n, size=18)
        s.text(cx, 22, t[name], size=17, bold=True)
        a, b = RIGHT % n, SECOND % n
        s.line(cx, 142, *place(cx, 142, 58, n, b), ORANGE, 14)
        s.arrow(cx, 142, *place(cx, 142, 60, n, a), BLUE, 4.5, head=13)
        s.dot(cx, 142, INK, 6)
        s.text(cx - 8, 270, f'{t["true"]} {a}', BLUE, 'end', 17, bold=True)
        s.text(cx + 8, 270, f'{t["bill"]} {b}', ORANGE, 'start', 17, bold=True)
        s.text(cx, 296, t['same'] if a == b else t['differ'], INK if a == b else ORANGE, size=17, bold=True)
    return s


def six(t, num):
    s = Sheet(700, 250)
    for cx, k in ((180, 0), (520, 3)):
        clock(s, cx, 112, 96, 6, None, (0,), size=18)
        x, y = place(cx, 112, 75, 6, k)
        if k:
            s.dot(x, y, BLUE, 13)
            s.text(x, y + 6, k, '#fff', size=18, bold=True)
            s.path(f'M{x - 14} {y - 6}C{cx - 62} {y - 40} {cx - 60} 76 {cx - 20} 48', stroke=BLUE, width=3)
            s.arrow(cx - 26, 52, cx - 15, 44, BLUE, 3)
        s.text(cx, 238, f'{t["twice"].format(k)} = {2 * k}', size=18, bold=True)
    return s


def chain(t, num):
    s = Sheet(700, 372)
    spots = {'round': (235, 12), 'first': (235, 108), 'nines': (235, 204), 'guilty': (60, 300), 'same': (410, 300)}
    colour = {'round': BLUE, 'guilty': ORANGE}
    chart(s, {k: (*spots[k], *box, colour.get(k)) for k, box in zip(spots, t['boxes'], strict=True)},
          [('round', 'first'), ('first', 'nines'), ('nines', 'guilty'), ('nines', 'same')], w=230)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((door, rays, pieces, nines, two, six, chain), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
