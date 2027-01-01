"""The pictures of S3 7.4: 47 eggs, eight open boxes, sleeping hens, and the line of sixes on which one goes back to 42."""
import kit
from landing import GOLD, INK, WOOD, bucket, jump
from market import chalk_line, cloth, egg, egg_box, hen
from sheet import Sheet, both

EGGS, BOX = 47, 6
FULL, REST = divmod(EGGS, BOX)
LINE = list(range(0, 49, BOX))
assert (FULL, REST) == (7, 5) and LINE[FULL] == 42 and LINE[FULL + 1] == 48
HENS = (('brown', 236), ('white', 340), ('grey', 444))


def sitting_oliver(x, y, k=1.0):
    """Oliver sits on the floor and looks to the right. His seat is at (x, y)."""
    return (f'<defs><clipPath id="up"><rect x="{x - 60 * k}" y="{y - 120 * k}" width="{130 * k}" height="{112 * k}"/></clipPath></defs>'
            f'<path d="M{x - 2 * k} {y - 9 * k} H{x + 46 * k} v{-9 * k}" fill="none" stroke="#4a4a55" stroke-width="{9 * k}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<g clip-path="url(#up)">{kit.person("oliver", x, y + 36 * k, k, 1, -30)}</g>')


def perch(s, asleep):
    """Oliver with the open box before three hens on a perch. In the second picture it is night."""
    s.rect(0, 0, 700, 330, '#e9d3ab')
    for x in range(0, 700, 70):
        s.line(x, 0, x, 270, '#cfb283', 2)
    s.rect(0, 270, 700, 60, '#c9a877')
    s.line(0, 270, 700, 270, WOOD, 3)
    s.rect(470 - 80, 36, 130, 96, '#33415f' if asleep else '#dff0f4', INK, 3, r=4)
    if asleep:
        s.add('<path d="M470 62 A24 24 0 1 0 476 104 A19 19 0 0 1 470 62 Z" fill="#fdf1c4"/>')
    s.line(376, 206, 676, 206, WOOD, 11)
    for x in (392, 660):
        s.line(x, 206, x, 270, WOOD, 9)
    for colour, x in HENS:
        s.add(hen(x + 180, 203, 1.02, -1, colour, asleep=asleep, sit=True))
    s.add(sitting_oliver(78, 310, 1.5))
    egg_box(s, 250, 272, .84, REST)
    if asleep:
        s.rect(0, 0, 700, 330, '#1f2b4a', opacity=.3)


TEXT = {
    'en': dict(p1='Eight open egg boxes: seven are full, and the last one has five eggs and one empty nest', p2='Oliver sits on the floor with an open box of five eggs, before three hens on a perch',
               p3='It is night: the three hens are asleep, and the box still has five eggs and one empty nest', p4='A chalk line with the numbers 0, 6, 12 and so on to 48, and an egg just before 48',
               p8='The piece of the line from 42 to 48, drawn larger: five small marks after 42, and the egg lies at the fifth one',
               p5='Oliver stands at 42 and points ahead to the egg. Seven jumps lead from 0 to 42, and a step back goes from 48 to 42', p6='Professor Abel fishes in the moonlight, beside him a bucket, and Oliver and Alice look on',
               p7='Nine slips with the numbers 0, 6, 12 and so on to 48 lie in a row, and a teddy bear stands at the beginning'),
    'vi': dict(p1='Tám hộp trứng mở nắp: bảy hộp đầy, hộp cuối có năm quả và một ổ trống', p2='Oliver ngồi dưới đất, bên cạnh là hộp mở nắp có năm quả trứng, trước mặt là ba cô gà mái đậu trên sào',
               p3='Đêm xuống: ba cô gà mái đã ngủ, trong hộp vẫn năm quả trứng và một ổ trống', p4='Vạch phấn có các số 0, 6, 12 cứ thế đến 48, và một quả trứng nằm ngay trước số 48',
               p8='Đoạn vạch phấn từ 42 đến 48 vẽ to ra: sau số 42 có năm vạch nhỏ, quả trứng nằm ở vạch nhỏ thứ năm',
               p5='Oliver đứng ở số 42, tay chỉ về phía trước, phía trước là quả trứng. Bảy bước nhảy đi từ 0 đến 42, và một bước lùi từ 48 về 42', p6='Giáo sư Abel câu cá dưới trăng, bên cạnh là chiếc xô, Oliver và Alice đứng xem',
               p7='Chín mẩu giấy ghi các số 0, 6, 12 cứ thế đến 48 xếp thành hàng, một chú gấu bông đứng ở đầu hàng'),
}


def small_marks(s, at, y):
    """One small mark for each number between 42 and 48."""
    for n in range(43, 48):
        s.path(f'M{at(n):.1f} {y - 6} v12', stroke='#fffdf7', width=2.4, opacity=0, extra='stroke-linecap="round"')


def teddy(x, y, k=1.0):
    """A teddy bear that stands at (x, y), about 80 high."""
    f = f'fill="#b9834c" stroke="{INK}" stroke-width="2"'
    return (f'<g transform="translate({x} {y}) scale({k})"><circle cx="-13" cy="-70" r="7" {f}/><circle cx="13" cy="-70" r="7" {f}/><ellipse cx="-11" cy="-7" rx="10" ry="8" {f}/><ellipse cx="11" cy="-7" rx="10" ry="8" {f}/>'
            f'<ellipse cx="-20" cy="-32" rx="7" ry="11" {f}/><ellipse cx="20" cy="-32" rx="7" ry="11" {f}/><ellipse cx="0" cy="-25" rx="18" ry="20" {f}/><circle cx="0" cy="-56" r="19" {f}/><ellipse cx="0" cy="-50" rx="8" ry="6" fill="#f0d9b5"/>'
            f'<circle cx="-7" cy="-60" r="2.2" fill="{INK}"/><circle cx="7" cy="-60" r="2.2" fill="{INK}"/><circle cx="0" cy="-52" r="2.6" fill="{INK}"/></g>')


def draw(lang, t, num):
    # 1: eight boxes for 47 eggs
    s = Sheet(700, 360)
    cloth(s)
    boxes = [BOX] * FULL + [REST]
    assert sum(boxes) == EGGS and len(boxes) == 8
    for i, eggs in enumerate(boxes):
        egg_box(s, 100 + 167 * (i % 4), 120 + 164 * (i // 4), .9, eggs)
    s.save('01', lang, t['p1'])

    # 2 and 3: before the hens, in the evening and at night
    for name, asleep, words in (('02', False, t['p2']), ('03', True, t['p3'])):
        s = Sheet(700, 330)
        perch(s, asleep)
        s.save(name, lang, words)

    # 4: where is 47?
    s = Sheet(700, 220)
    s.rect(0, 0, 700, 220, '#6f7f86')
    at = chalk_line(s, 44, 140, 12.6, 48, 6, size=26, floor=False)
    small_marks(s, at, 140)
    s.path(f'M{at(EGGS)} 126 v-20', stroke=GOLD, width=4, opacity=0)
    s.add(egg(at(EGGS), 74, 1.4))
    s.save('04', lang, t['p4'])

    # 5: one step back
    s = Sheet(700, 372)
    s.rect(0, 0, 700, 372, '#6f7f86')
    at = chalk_line(s, 44, 270, 12.6, 48, 6, size=26, floor=False)
    s.add(kit.person('oliver', at(42), 240, 1.35, 1, -18))
    for n in range(FULL):
        jump(s, at(6 * n), at(6 * n + 6) - (4 if n < FULL - 1 else 0), 254, 26, '#fffdf7')
    s.path(f'M{at(48)} 322 Q{at(45)} 366 {at(42) + 4} 326', stroke=GOLD, width=5, opacity=0, extra='stroke-linecap="round"')
    s.poly([(at(42), 318), (at(42) - 3, 338), (at(42) + 15, 331)], GOLD)
    small_marks(s, at, 270)
    s.path(f'M{at(EGGS)} 256 v-12', stroke=GOLD, width=4, opacity=0)
    s.add(egg(at(EGGS), 220, 1.05))
    s.save('05', lang, t['p5'])

    # 8: the last piece of the line, drawn larger, between pictures 5 and 6
    s = Sheet(700, 230)
    s.rect(0, 0, 700, 230, '#6f7f86')
    near = lambda n: 90 + 88 * (n - 42)
    s.path('M20 146 H684', stroke='#fffdf7', width=6, opacity=0, extra='stroke-linecap="round"')
    for n in range(42, 49):
        big = n % BOX == 0
        s.path(f'M{near(n)} {146 - (18 if big else 10)} v{36 if big else 20}', stroke='#fffdf7', width=6 if big else 4, opacity=0, extra='stroke-linecap="round"')
        if big:
            s.text(near(n), 206, n, '#fffdf7', size=34, bold=True)
    assert EGGS - 42 == REST
    for n in range(42, EGGS):
        jump(s, near(n), near(n + 1) - 3, 128, 26, GOLD)
    s.add(egg(near(EGGS), 78, 1.6))
    s.save('08', lang, t['p8'])

    # 6: nearly a fish
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#33415f')
    s.add('<path d="M600 38 A36 36 0 1 0 609 101 A29 29 0 0 1 600 38 Z" fill="#fdf1c4"/>')
    s.rect(0, 250, 700, 110, '#3d6a86')
    for x, y in ((470, 284), (590, 306), (500, 338), (640, 268)):
        s.path(f'M{x} {y} q12 -8 24 0 t24 0', stroke='#cfe2e3', width=2.6, opacity=0)
    for x in (30, 200, 350):
        s.rect(x, 262, 18, 98, '#6e4b2a')
    s.rect(0, 246, 400, 18, WOOD, INK, 2)
    s.add(kit.person('alice', 64, 246, 1.35, 1), kit.person('oliver', 138, 246, 1.35, 1), bucket(218, 246, .8), kit.person('abel', 306, 246, 1.35, 1, 10))
    hx, hy = 306 + 1.35 * (7 + 41), 246 - 1.35 * 111.5
    s.line(hx - 12, hy + 6, 520, 48, '#caa06a', 5)
    s.line(520, 48, 520, 270, '#e9e6de', 1.6)
    s.dot(520, 268, '#cf4a3c', 7)
    s.save('06', lang, t['p6'])

    # 7: at home
    s = Sheet(700, 270)
    s.rect(0, 0, 700, 270, '#dcc098')
    for y in (90, 180):
        s.line(0, y, 700, y, '#b9986a', 1.8)
    for i, n in enumerate(LINE):
        x = 62 + 72 * i
        s.add(f'<g transform="rotate({(i * 7) % 9 - 4} {x} 190)"><rect x="{x - 29}" y="162" width="58" height="56" rx="3" fill="#fffdf7" stroke="{INK}" stroke-width="1.8"/><text x="{x}" y="200" text-anchor="middle" font-size="28" font-weight="600" fill="{INK}">{n}</text></g>')
    s.add(teddy(62, 148, 1.3))
    s.save('07', lang, t['p7'])


both(draw, TEXT)
