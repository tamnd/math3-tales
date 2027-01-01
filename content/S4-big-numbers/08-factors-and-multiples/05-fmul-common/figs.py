"""The pictures of tale S4 8.5. The small lamp flashes every 4 seconds, the big one every 6, and the program draws each flash and each shadow from that."""
# ruff: noqa: E501
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
import kit  # noqa: E402
from lighthouse import CREAM, DARK, FLASH, INK, NIGHT, RUST, lantern, quay_lamp  # noqa: E402
from mirrors import card, shadow, spark  # noqa: E402
from sheet import Sheet, both  # noqa: E402

SMALL, BIG = 4, 6
SHORT, LONG = 12, 18

TEXT = {
    'en': dict(small='small', big='big', t1='Night on the quay: both lamps flash, and a cat has two shadows', t2='Two pictures: at second 4 the shadow lies on one side, at second 6 on the other', t3='Oliver writes on a sheet with his back to the cat, and Alice looks at the cat',
               t4='The seconds from 0 to 24 with a line for each lamp', t5='Two rows of numbers: 4 to 36 in fours, and 6 to 36 in sixes', t6='A short ribbon of 12 centimetres, a long ribbon of 18 centimetres and a pair of scissors'),
    'vi': dict(small='đèn bé', big='đèn to', t1='Bến cảng ban đêm: hai ngọn đèn cùng nháy, và con mèo có hai cái bóng', t2='Hai bức hình: giây thứ 4 bóng ngả về một bên, giây thứ 6 bóng ngả về bên kia', t3='Oliver quay lưng lại con mèo mà viết lên giấy, còn Alice nhìn con mèo',
               t4='Các giây từ 0 đến 24, mỗi ngọn đèn một hàng', t5='Hai hàng số: từ 4 đến 36 cách nhau bốn, và từ 6 đến 36 cách nhau sáu', t6='Dải ruy băng ngắn 12 xăng-ti-mét, dải dài 18 xăng-ti-mét và một cái kéo'),
}


def lies(x, y, k, side):
    """The shadow on the stones; side 1: it lies to the right."""
    return f'<g transform="matrix({-.1 * side} .74 {-1.3 * side} -.12 {x + 12 * k * side:.1f} {y + 2 * k:.1f})">{shadow(0, 0, k, "#343945")}</g>'


def night(s, x, w, h, second, k=1.0, look=1, lamp_at=None, cat_at=None):
    """The quay from x to x + w. Each lamp flashes if the second is a number of its row."""
    small, big = second % SMALL == 0, second % BIG == 0
    g = h - 104 * k
    s.rect(x, 0, w, h, NIGHT)
    for i in range(int(w / 22)):
        s.dot(x + (i * i * 37 + i * 97 + 12) % (w - 8) + 4, (i * i * 29 + i * 53 + 10) % (g - 60 * k), '#fdf3d0', 1.5 + (i % 3) * .5)
    s.rect(x, g - 42 * k, w, 42 * k, '#1b2a44')
    s.rect(x, g, w, h - g, '#8b909a')
    s.line(x, g, x + w, g, DARK, 2.4)
    top = 142 * k
    tx, lx, cx = x + 84 * k, x + (lamp_at or w - 96 * k), x + (cat_at or w * .5)
    if big:
        s.poly([(tx, top - 40 * k), (x + w * .92, g + 8 * k), (x + w * .34, g + 30 * k)], fill=FLASH, opacity=.28)
    s.path(f'M{tx - 50 * k:.1f} {top:.1f} L{tx - 66 * k:.1f} {g + 14 * k:.1f} H{tx + 66 * k:.1f} L{tx + 50 * k:.1f} {top:.1f} Z', fill='#e6e9f0', stroke=INK, width=2.4)
    s.path(f'M{tx - 18 * k:.1f} {g + 14 * k:.1f} v{-46 * k:.1f} q{18 * k:.1f} {-26 * k:.1f} {36 * k:.1f} 0 v{46 * k:.1f} Z', fill='#b3402f', stroke=DARK, width=2)
    s.add(lantern(round(tx, 1), round(top, 1), round(.86 * k, 3), False))
    if big:
        s.add(f'<circle cx="{tx:.1f}" cy="{top - 45 * k:.1f}" r="{34 * k:.1f}" fill="{FLASH}" opacity=".8"/>', spark(tx, top - 45 * k, 17 * k))
    s.add(quay_lamp(round(lx, 1), round(g + 30 * k, 1), 1.15 * k, False) if not small else f'<g transform="translate({lx:.1f} 0) scale(-1 1) translate({-lx:.1f} 0)">' + quay_lamp(round(lx, 1), round(g + 30 * k, 1), 1.15 * k, True) + '</g>')
    if not small:                                                           # the same lamp, turned to the cat, when it is dark
        s.body[-1] = f'<g transform="translate({lx:.1f} 0) scale(-1 1) translate({-lx:.1f} 0)">' + s.body[-1] + '</g>'
    cy = g + 26 * k
    if small:
        s.add(lies(cx, cy, 1.25 * k, -1))
    if big:
        s.add(lies(cx, cy, 1.25 * k, 1))
    s.add(kit.cat(round(cx, 1), round(cy, 1), 1.25 * k, '#0f1218', look))


def draw(lang, t, num):
    s = Sheet(700, 380)
    night(s, 0, 700, 380, 0, 1.15)
    s.save('01', lang, t['t1'])

    s = Sheet(700, 270)
    for i, n in enumerate((SMALL, BIG)):
        night(s, i * 354, 346, 270, n, .8, 1 - 2 * i)
        card(s, i * 354 + 200, 36, n, 62, 44, CREAM, 28)
    s.save('02', lang, t['t2'])

    s = Sheet(700, 320)
    night(s, 0, 700, 320, 1, lamp_at=474, cat_at=318)
    s.add(kit.person('alice', 206, 290, 1.25, 1, -20), kit.person('oliver', 566, 290, 1.25, 1, 12))
    s.rect(604, 148, 88, 78, '#fffdf4', DARK, 2)
    s.text(648, 178, f'{SMALL} × {BIG}', size=24, bold=True)
    s.text(648, 208, SMALL * BIG, size=24, bold=True)
    s.line(630, 215, 666, 215, RUST, 3)
    s.save('03', lang, t['t3'])

    s = Sheet(700, 246)                                                     # the seconds from 0 to 24
    x = lambda n: 120 + n * 22.6                                              # noqa: E731
    for y, each, name in ((62, SMALL, t['small']), (146, BIG, t['big'])):
        s.rect(92, y - 34, 598, 68, NIGHT, DARK, 2, r=10)
        s.text(44, y + 7, name, size=20, bold=True)
        for n in range(0, 25, each):
            s.add(spark(x(n), y, 11))
    for n in range(25):
        s.line(x(n), 180, x(n), 204 if n % 2 == 0 else 192, INK, 2)
        if n % 2 == 0:
            s.text(x(n), 230, n, size=20, bold=True)
    s.save('04', lang, t['t4'])

    fours, sixes = list(range(SMALL, 37, SMALL)), list(range(BIG, 37, BIG))
    assert [n for n in fours if n in sixes] == [12, 24, 36]
    s = Sheet(700, 220)
    s.rect(0, 0, 700, 220, '#efe2c8')
    for y, row, name, fill in ((62, fours, t['small'], '#fff'), (156, sixes, t['big'], CREAM)):
        s.text(44, y + 8, name, size=22, bold=True)
        for i, n in enumerate(row):
            card(s, 124 + i * 66, y, n, 56, 52, fill, 27)
    s.save('05', lang, t['t5'])

    s = Sheet(700, 220)
    s.rect(0, 0, 700, 220, '#e7edf0')
    u = 35
    for y, n, c in ((32, SHORT, '#e39a8c'), (124, LONG, '#8fb9d6')):
        s.rect(34, y, n * u, 44, c, DARK, 2.4)
        for i in range(1, n):
            s.line(34 + i * u, y + 30, 34 + i * u, y + 44, INK, 1.8)
        s.text(34 + n * u / 2, y + 74, f'{n} cm', size=24, bold=True)
    s.add(f'<g transform="translate(590 58) rotate(-70)" stroke="#8c989f" stroke-width="8" stroke-linecap="round" fill="none"><path d="M-6 10 L16 -52 M6 10 L-16 -52"/><g stroke="{RUST}" stroke-width="6"><circle cx="-12" cy="22" r="11"/><circle cx="12" cy="22" r="11"/></g></g>')
    s.save('06', lang, t['t6'])


both(draw, TEXT)
