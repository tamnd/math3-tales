"""The seven pictures of T1 6.6: ropes and socks, a dial, halves, a map to 100, cubes, a long list."""
from math import cos, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import least

GREEN, LILAC = '#398d76', '#9670b5'
FOUR = {1: SAND, 2: BLUE, 3: GREEN, 4: ORANGE}
RENNAGRUN = ('edmund', dict(coat='#8a5a3c', hair='#b9b4a8'))
TEXT = {
    'en': dict(
        ropes='three ropes', shed='the fourth rope', one='one square', three='three squares', never='never', tray='28 tiles, if three were enough', big='7 blocks of four',
        cannot='impossible', key=['one floor', 'two floors', 'three floors', 'four floors'], eights='two cubes with 8 blocks', singles='seven cubes with 1 block', total='2 + 7 = 9 cubes',
        load='load', cubes='cubes', road=[('Remainder by 8', 'a square: 0, 1, 4'), ('Remainder 7', 'three are not enough'), ('Multiple of 4', 'halve all sides'),
                                          ('Everything else', 'a hard theorem'), ('Nine cubes', 'because of 23'), ('From some place on', '4 to 7 cubes')],
        titles=['Three ropes stretched as squares on the green, and a fourth rope between two posts with seven socks, Rennagrun beside it',
                'Two dials with eight marks. One square stops at 0, 1 or 4. Three squares stop everywhere except at 7',
                'An even floor in blocks of two by two tiles. Twenty-eight tiles would become seven blocks',
                'The numbers from 1 to 100 in ten rows, coloured by the number of floors. Fifteen of them are orange',
                'Two cubes of eight wooden blocks and seven single blocks',
                'Bars for the least number of cubes for the loads 1 to 249. The bars at 23 and 239 have the height 9',
                'Six steps: remainder by 8, remainder 7, multiple of 4, everything else; nine cubes, from some place on']),
    'vi': dict(
        ropes='ba sợi dây', shed='sợi dây thứ tư', one='một bình phương', three='ba bình phương', never='không bao giờ', tray='28 viên, giả sử ba sàn là đủ', big='7 ô bốn viên',
        cannot='không thể', key=['một sàn', 'hai sàn', 'ba sàn', 'bốn sàn'], eights='hai khối lập phương, mỗi khối 8 viên', singles='bảy khối lập phương 1 viên', total='2 + 7 = 9 khối lập phương',
        load='xe', cubes='số khối lập phương', road=[('Chia cho 8', 'bình phương dư 0, 1, 4'), ('Số dư 7', 'ba sàn không đủ'), ('Bội của 4', 'chia đôi mọi cạnh'),
                                          ('Mọi xe còn lại', 'một định lý khó'), ('Chín lập phương', 'vì số 23'), ('Từ một chỗ nào đó', '4 đến 7 lập phương')],
        titles=['Ba sợi dây căng thành hình vuông trên bãi cỏ, và sợi thứ tư giữa hai cây cột phơi bảy chiếc tất, bên cạnh là bác Rennagrun',
                'Hai mặt đồng hồ tám vạch. Một bình phương dừng ở 0, 1 hoặc 4. Ba bình phương dừng ở mọi vạch trừ vạch 7',
                'Một sàn cạnh chẵn chia thành các ô hai nhân hai viên. Hai mươi tám viên sẽ thành bảy ô',
                'Các số từ 1 đến 100 xếp thành mười hàng, tô màu theo số sàn. Mười lăm số có màu cam',
                'Hai khối lập phương gồm tám viên gỗ và bảy viên gỗ lẻ',
                'Các cột cho số khối lập phương ít nhất của các xe từ 1 đến 249. Cột ở 23 và 239 cao bằng 9',
                'Sáu bước: chia cho 8, số dư 7, bội của 4, mọi xe còn lại; chín lập phương, từ một chỗ nào đó']),
}


def ropes(t, num):
    s = Sheet(700, 270)
    for x, w in ((40, 105), (165, 72), (257, 40)):
        s.rect(x, 200 - w, w, w, GREEN, None, opacity=.1)
        s.rect(x, 200 - w, w, w, 'none', '#8a5a3c', 3)
        for cx in (x, x + w):
            for cy in (200, 200 - w):
                s.dot(cx, cy, INK, 4)
    s.text(168, 236, t['ropes'])
    s.line(360, 60, 360, 200, '#8a5a3c', 6)
    s.line(610, 60, 610, 200, '#8a5a3c', 6)
    s.path('M360 72Q485 96 610 72', stroke='#8a5a3c', width=3)
    for i in range(7):
        x = 380 + i * 32
        q = (x - 360) / 250
        y = 72 + 4 * 12 * q * (1 - q)
        colour = [BLUE, ORANGE, GREEN, LILAC][i % 4]
        s.path(f'M{x} {y:.1f}h14v34h10q6 0 6 6t-6 6h-18q-6 0 -6 -6z', colour, INK, 1.5)
        s.line(x + 7, y - 5, x + 7, y + 7, INK, 3)
    s.text(485, 236, t['shed'])
    s.add(kit.person(RENNAGRUN, 655, 206, .95, -1))
    return s


def dials(t, num):
    s = Sheet(700, 300)
    for x0, allowed, words in ((190, (0, 1, 4), t['one']), (510, range(7), t['three'])):
        y0, r = 145, 92
        s.ring(x0, y0, r, colour=GREY, width=2, dash='')
        for m in range(8):
            a = radians(90 - 45 * m)
            x, y = x0 + r * cos(a), y0 - r * sin(a)
            on = m in allowed
            colour = BLUE if on else ORANGE if m == 7 and len(allowed) == 7 else '#fff'
            s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="19" fill="#fff"/>')
            s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="19" fill="{colour}" fill-opacity=".35" stroke="{INK if on or colour == ORANGE else GREY}" stroke-width="1.5"/>')
            s.text(x, y + 6, m, INK if on or colour == ORANGE else GREY, bold=on or colour == ORANGE)
        s.text(x0, 285, words, bold=True)
    s.text(415, 50, t['never'], ORANGE, 'end', bold=True)
    return s


def halves(t, num):
    s, k = Sheet(700, 250), 25
    def even(x, side, bottom):
        for i in range(side):
            for j in range(side):
                s.rect(x + i * k, bottom - (j + 1) * k, k - 2, k - 2, BLUE, BLUE, 1, 2, .22)
        for i in range(0, side, 2):
            for j in range(0, side, 2):
                s.rect(x + i * k - 1, bottom - (j + 2) * k - 1, 2 * k, 2 * k, 'none', INK, 2.5, 3)
    even(40, 4, 160)
    even(160, 2, 160)
    even(230, 2, 160)
    s.text(300, 142, '?', size=26, bold=True)
    s.text(170, 200, t['tray'])
    s.arrow(345, 130, 415, 130, INK, 2.5)
    for i in range(7):
        x, y = 450 + i % 4 * 50, 84 + i // 4 * 50
        s.rect(x, y, 46, 46, ORANGE, INK, 2, 3, .35)
    s.text(548, 212, t['big'], bold=True)
    s.text(548, 236, t['cannot'], ORANGE, bold=True)
    return s


def map100(t, num):
    s = Sheet(700, 400)
    need = least(100, 2)
    for n in range(1, 101):
        i, j = (n - 1) % 10, (n - 1) // 10
        four = need[n] == 4
        s.rect(40 + i * 44, 16 + j * 37, 41, 34, FOUR[need[n]], INK if need[n] == 1 else None, 1, 4, .85 if four else 1 if need[n] == 1 else .2 if need[n] == 2 else .3)
        s.text(60 + i * 44, 39 + j * 37, n, size=15, bold=four)
    for i, words in enumerate(t['key'], 1):
        y = 90 + i * 42
        s.rect(510, y - 20, 30, 28, FOUR[i], INK if i == 1 else None, 1, 4, .85 if i == 4 else 1 if i == 1 else .2 if i == 2 else .3)
        s.text(552, y, words, at='start', bold=i == 4)
    return s


def block(s, x, y, k, colour):
    """One wooden block with its lower front corner on the left at (x, y)."""
    d = k * .42
    s.poly([(x, y), (x + k, y), (x + k, y - k), (x, y - k)], colour, INK, 1.3, .45)
    s.poly([(x, y - k), (x + d, y - k - d), (x + k + d, y - k - d), (x + k, y - k)], colour, INK, 1.3, .25)
    s.poly([(x + k, y), (x + k + d, y - d), (x + k + d, y - k - d), (x + k, y - k)], colour, INK, 1.3, .65)


def cubes23(t, num):
    s, k = Sheet(700, 230), 38
    d = k * .42
    for x0 in (40, 170):
        for back in (1, 0):
            for up in (0, 1):
                for i in (0, 1):
                    x, y = x0 + i * k + back * d, 160 - up * k - back * d
                    s.poly([(x, y), (x + k, y), (x + k, y - k), (x, y - k)], '#fff')
                    s.poly([(x, y - k), (x + d, y - k - d), (x + k + d, y - k - d), (x + k, y - k)], '#fff')
                    s.poly([(x + k, y), (x + k + d, y - d), (x + k + d, y - k - d), (x + k, y - k)], '#fff')
                    block(s, x, y, k, BLUE)
    for i in range(7):
        block(s, 322 + i * 52, 160, 32, ORANGE)
    s.text(155, 192, t['eights'])
    s.text(500, 192, t['singles'])
    s.text(350, 220, t['total'], bold=True)
    return s


def long_list(t, num):
    s = Sheet(700, 270)
    need = least(249, 3)
    x0, y0, w, h = 50, 215, 2.5, 20
    for m in range(1, 10):
        s.line(x0 - 4, y0 - m * h, x0 + 249 * w + 6, y0 - m * h, GREY, .7, '3 5')
        s.text(x0 - 10, y0 - m * h + 5, m, at='end', size=14)
    for n in range(1, 250):
        nine = need[n] == 9
        s.rect(x0 + (n - 1) * w - (1 if nine else 0), y0 - need[n] * h, w - .5 + (2 if nine else 0), need[n] * h, ORANGE if nine else BLUE, opacity=1 if nine else .5)
    s.line(x0 - 4, y0, x0 + 249 * w + 6, y0, INK, 1.5)
    for n in (1, 50, 100, 150, 200):
        s.text(x0 + (n - .5) * w, y0 + 20, n, size=15)
    for n in (23, 239):
        s.text(x0 + (n - .5) * w, y0 - 9 * h - 10, n, ORANGE, bold=True)
    s.text(x0 + 249 * w, y0 + 42, t['load'], at='end', size=15)
    s.text(x0 + 82, 25, t['cubes'], at='start', size=15)
    return s


def map_of_steps(t, num):
    s = Sheet(700, 215)
    first, last = t['road'][3:4], t['road'][4:]
    s.road(t['road'][:3])
    s.road(last, y=132)
    s.arrow(590, 86, 590, 128, INK, 2)
    s.rect(492, 132, 196, 68, SAND, INK, r=9)
    s.text(590, 161, first[0][0], bold=True)
    s.text(590, 183, first[0][1], size=14)
    return s


def draw(lang, t, num):
    pictures = (ropes, dials, halves, map100, cubes23, long_list, map_of_steps)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
