"""The pictures of the workshop of S4 Chapter 11. The numbers come from sums.py."""
import sys
from pathlib import Path

import kit
from cakes import cake, shop
from landing import GOLD, RUST, WOOD, boat, waves
from lighthouse import guest, quay
from sheet import INK, Sheet, both
from sums import BOATS, DICE, EACH, FIELDS, LIST, SEATS, SLIPS, TIN, up

sys.path.append(str(Path(__file__).parents[1]))
from office import BLUE, YELLOW, bundle, cat, chairs, coin, desk, eleanor, letters, machine, rug, sheet, small_lantern

TEXT = {
    'en': dict(tin='{} biscuits', heads=('about', 'exactly', 'enough?'), things=('milk', 'honey', 'eggs'), days=('Saturday', 'Sunday'), ask='More than 8000?', titles=(
        'Vesta with a tin of 250 biscuits, and a plate with four of them', '28 rows of 43 chairs, with a small blue rug and a big yellow rug', 'Four dice with 3, 4, 5 and 2, and two hidden guesses', 'A paper slip with three columns: about, exactly, enough', 'Three doors with 98, 987 and 9870', 'Three bags with 62, 602 and 6020', 'The calculating machine shows 2450 for 49 times 5',
        'Eight boats with 45 seats each', 'Two slips with 4872 and 3195', 'Three slips from the machine', 'A lock with three digits, a crowd, a pot of soup and a box of coins', 'Five small pictures: a front page, two rugs, a pile of bundles, a machine and a lantern', 'The people of the lighthouse stand on the quay and wave', 'A long cake on the counter, with Alice and Oliver')),
    'vi': dict(tin='{} bánh', heads=('khoảng', 'chính xác', 'đủ không?'), things=('sữa', 'mật ong', 'trứng'), days=('Thứ bảy', 'Chủ nhật'), ask='Có hơn 8000 không?', titles=(
        'Bà Vesta với hộp 250 chiếc bánh quy và một đĩa bốn chiếc', '28 hàng ghế, mỗi hàng 43 ghế, với tấm thảm bé màu xanh dương và tấm thảm lớn màu vàng', 'Bốn con xúc xắc ra 3, 4, 5, 2 và hai mẩu giấy úp', 'Mẩu giấy có ba cột: khoảng, chính xác, đủ không', 'Ba cánh cửa ghi 98, 987 và 9870', 'Ba chiếc túi ghi 62, 602 và 6020', 'Máy tính hiện 2450 cho 49 nhân 5',
        'Tám chiếc thuyền, mỗi thuyền 45 chỗ', 'Hai mẩu giấy ghi 4872 và 3195', 'Ba mẩu giấy của chiếc máy', 'Ổ khóa ba chữ số, đám đông, nồi súp và hộp tiền', 'Năm bức hình nhỏ: trang báo, hai tấm thảm, chồng báo, chiếc máy và đèn lồng', 'Mọi người ở hải đăng đứng trên bến vẫy tay', 'Một chiếc bánh dài trên quầy, cạnh đó là Alice và Oliver')),
}
GROUND = '#ece6dc'


def biscuit(x, y, r=12):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dba860" stroke="#8a5a2b" stroke-width="2"/>' + ''.join(f'<circle cx="{x + a * r / 12:.1f}" cy="{y + b * r / 12:.1f}" r="{1.6 * r / 12:.1f}" fill="#8a5a2b"/>' for a, b in ((-4, -3), (4, -4), (0, 3), (-5, 5), (6, 4)))


PIPS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}


def die(s, x, y, n, a=84):
    s.rect(x - a / 2, y - a / 2, a, a, '#fff', INK, 3, r=14)
    for u, v in PIPS[n]:
        s.dot(x + u * a * .27, y + v * a * .27, INK, a * .085)


def front_door(s, x, y, number):
    s.path(f'M{x - 74} {y} V{y - 170} Q{x - 74} {y - 236} {x} {y - 236} Q{x + 74} {y - 236} {x + 74} {y - 170} V{y} Z', fill='#3f78b5', stroke=INK, width=4)
    s.rect(x - 62, y - 172, 124, 56, '#fffdf7', INK, 2.4, r=4)
    s.text(x, y - 131, number, size=40, bold=True)
    s.dot(x + 54, y - 76, GOLD, 7)


def pot(x, y, k=1.0):
    return f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="3"><path d="M-46 -52 H46 L40 0 H-40 Z" fill="{RUST}"/><path d="M-62 -42 h14 M48 -42 h14" stroke-width="8"/><ellipse cy="-52" rx="48" ry="9" fill="#f0c46a"/><path d="M-16 -72 q-8 -9 0 -18 t0 -16 M16 -72 q-8 -9 0 -18 t0 -16" fill="none" stroke="#8f897b"/></g>'


def draw(lang, t, num):
    title = iter(t['titles'])

    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, GROUND)
    desk(s, 40, 232, 440, 76)
    s.rect(90, 112, 190, 120, '#c9d9de', INK, 3, r=8)
    s.rect(82, 98, 206, 24, '#a9c0c8', INK, 3, r=6)
    s.text(185, 188, t['tin'].format(TIN), size=28, bold=True)
    s.ring(388, 212, 78, 20, INK, 2.4)
    s.add('<ellipse cx="388" cy="212" rx="77" ry="19" fill="#fff"/>', *[biscuit(338 + 34 * i, 204, 15) for i in range(EACH)], guest('vesta', 590, 316, 1.7, -1, 10))
    s.save('01', lang, next(title))

    a, (r, c) = 11, FIELDS[0]
    s = Sheet(700, 470)
    s.rect(0, 0, 700, 470, '#f3ecdf')
    rug(s, 20, 15, 40, 60, a, YELLOW, .5, False)
    chairs(s, 20, 15, r, c, a, '#7b5530')
    rug(s, 20, 15, 10, 10, a, BLUE, .42, False)
    s.save('02', lang, next(title))

    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#cfe2e3')
    for x, n in zip((110, 210, 490, 590), DICE, strict=True):
        die(s, x, 84, n)
    s.text(350, 106, '×', size=64, bold=True)
    for x, colour in ((196, BLUE), (504, RUST)):
        sheet(s, x - 74, 172, 148, 96)
        s.text(x, 240, '?', colour, size=58, bold=True)
    s.save('03', lang, next(title))

    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#cfe2e3')
    sheet(s, 24, 20, 652, 356)
    for x in (182, 346, 510):
        s.line(x, 20, x, 376, INK, 2, dash='8 6') if x != 182 else s.line(x, 20, x, 376, INK, 2)
    for x, words in zip((264, 428, 593), t['heads'], strict=True):
        s.text(x, 64, words, RUST, size=28, bold=True)
    s.line(24, 84, 676, 84, INK, 2)
    for i, (thing, p) in enumerate(zip(t['things'], LIST, strict=True)):
        y = 132 + 54 * i
        s.text(44, y, thing, size=28, at='start')
        s.text(310, y, up(p), size=34, bold=True, at='end')
        s.text(474, y, p, size=34, bold=True, at='end')
    s.line(200, 262, 498, 262, INK, 3)
    s.text(310, 310, sum(map(up, LIST)), size=34, bold=True, at='end')
    s.text(456, 310, '?', RUST, size=38, bold=True)
    s.text(593, 310, '?', RUST, size=38, bold=True)
    s.add(coin(72, 312, 17))
    s.text(96, 324, 100, size=34, bold=True, at='start')
    s.save('04', lang, next(title))

    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, GROUND)
    s.rect(0, 262, 700, 28, WOOD)
    for x, n in zip((130, 350, 570), (98, 987, 9870), strict=True):
        front_door(s, x, 262, n)
    s.save('05', lang, next(title))

    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, GROUND)
    for x, n in zip((130, 350, 570), (62, 602, 6020), strict=True):
        s.path(f'M{x - 46} 92 Q{x} 20 {x + 46} 92', stroke='#8a5a2b', width=9)
        s.path(f'M{x - 84} 92 H{x + 84} L{x + 70} 262 H{x - 70} Z', fill='#c99a5c', stroke=INK, width=3)
        s.rect(x - 60, 138, 120, 60, '#fffdf7', INK, 2.4, r=4)
        s.text(x, 181, n, size=38, bold=True)
    s.save('06', lang, next(title))

    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, GROUND)
    s.add(machine(240, 316, 1.45, 2450))
    sheet(s, 474, 110, 190, 96, turn=3)
    s.text(569, 172, '5 × 49' if lang == 'en' else '49 × 5', size=44, bold=True)
    s.save('07', lang, next(title))

    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#9dcbd8')
    waves(s, [(30 + 110 * i, 176 + 160 * (i % 2)) for i in range(6)], 2.4)
    names = ('blue', 'red', 'white', 'yellow')
    for i in range(BOATS):
        x, y = 92 + 172 * (i % 4), 128 + 168 * (i // 4)
        s.add(boat(names[(i + i // 4) % 4], x, y, 0, 1.25))
        s.rect(x - 32, y - 2, 64, 32, '#fffdf7', INK, 2, r=5)
        s.text(x, y + 23, SEATS, size=26, bold=True)
    s.save('08', lang, next(title))

    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, GROUND)
    for x, day, n, turn in ((40, t['days'][0], 4872, -3), (250, t['days'][1], 3195, 2)):
        sheet(s, x, 60, 190, 150, turn=turn)
        s.text(x + 95, 110, day, size=27)
        s.text(x + 95, 174, n, size=54, bold=True)
    s.text(232, 268, t['ask'], RUST, size=34, bold=True)
    s.add(eleanor(590, 276, 1.55, -1, 20))
    s.save('09', lang, next(title))

    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#cfe2e3')
    for i, ((a, b, z), name) in enumerate(zip(SLIPS, 'ABC', strict=True)):
        x = 18 + 226 * i
        sheet(s, x, 46, 210, 176)
        s.text(x + 105, 34, name, RUST, size=30, bold=True)
        s.text(x + 105, 116, f'{a} × {b}', size=44, bold=True)
        s.text(x + 105, 186, f'= {z}', size=44, bold=True)
    s.save('10', lang, next(title))

    s = Sheet(700, 520)
    s.rect(0, 0, 700, 520, '#cfe2e3')
    for i, name in enumerate('ABCD'):
        x, y = 16 + 342 * (i % 2), 14 + 250 * (i // 2)
        sheet(s, x, y, 326, 234)
        s.text(x + 28, y + 42, name, RUST, size=32, bold=True)
    s.path('M134 128 V96 Q134 52 180 52 Q226 52 226 96 V128', stroke='#8f897b', width=14)
    s.rect(104, 126, 152, 88, GOLD, INK, 3, r=12)
    for i in range(3):
        s.rect(118 + 42 * i, 146, 38, 50, '#fffdf7', INK, 2)
        s.text(137 + 42 * i, 182, '?', size=32, bold=True)
    for i in range(96):
        u, v = i % 12, i // 12
        s.dot(412 + 23 * u + (7 * i) % 9 - 4, 74 + 21 * v + (5 * i) % 7 - 3, ('#b5533c', '#3f78b5', '#4d7c5a', '#c79a2b', '#7d5aa0')[(i * 7) % 5], 7.5)
    s.add(pot(184, 468, 1.5))
    s.rect(440, 400, 180, 76, '#8a5a2b', INK, 3, r=5)
    s.rect(440, 400, 180, 16, WOOD, INK, 3, r=3)
    for i in range(24):
        s.add(coin(466 + 24 * (i % 6) + (i // 6 % 2) * 8, 390 - 15 * (i // 6), 12))
    s.save('11', lang, next(title))

    s = Sheet(700, 200)
    s.rect(0, 0, 700, 200, '#fff8df')
    for i in range(5):
        sheet(s, 12 + 138 * i, 24, 124, 150)
    letters(s, 26, 112, 42, 6)
    letters(s, 80, 112, 42, 6)
    s.rect(26, 40, 96, 54, '#fff', RUST, 3.4)
    s.text(74, 82, '?', RUST, size=40, bold=True)
    s.rect(164, 46, 98, 104, YELLOW, YELLOW, 3, opacity=.5)
    s.rect(164, 46, 82, 88, '#fff', '#7b5530', 3, opacity=.6)
    s.rect(164, 46, 64, 66, BLUE, BLUE, 3, opacity=.5)
    for i in range(3):
        s.add(bundle(350, 160 - 33 * i, .96))
    s.add(cat(350, 62, .62))
    s.add(machine(484, 148, .46, '', size=40), small_lantern(626, 150, 1.5, True))
    s.save('12', lang, next(title))

    s = Sheet(700, 360)
    quay(s, 250, night=True, door_at=92)
    people = [('clara', 1.2), ('tibor', 1.15), ('vesta', 1.25), ('yola', 1.25), ('william', 1.2)]
    for i, (who, k) in enumerate(people):
        s.add(guest(who, 190 + 60 * i, 284, k, 1, 58))
    s.add(eleanor(490, 284, 1.2, 1, 58), small_lantern(54, 262, .9, True))
    s.add(kit.person('abel', 566, 340, 1.15, -1, 50), kit.person('oliver', 612, 346, 1.2, -1, 40), kit.person('alice', 656, 350, 1.2, -1, 60), cat(530, 354, .95, -1))
    s.save('13', lang, next(title))

    s = Sheet(700, 360)
    shop(s, 300)
    s.add(kit.person('alice', 110, 306, 1.5, 1, 30), kit.person('oliver', 590, 306, 1.45, -1, 30))
    s.rect(60, 262, 580, 20, WOOD, INK, 2.4, r=3)
    s.rect(60, 282, 580, 78, '#9a6a3c', INK, 2.4)
    cake(s, 170, 262, 360, k=1.1)
    s.save('14', lang, next(title))


both(draw, TEXT)
