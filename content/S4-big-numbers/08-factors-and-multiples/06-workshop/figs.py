"""The pictures of the workshop of S4 chapter 8. Rows, lists and lengths are drawn from the numbers."""
# ruff: noqa: E501
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
import kit  # noqa: E402
from lighthouse import CREAM, DARK, GOLD, INK, NIGHT, RED, RUST, STONE  # noqa: E402
from mirrors import box, card, glass, loaf  # noqa: E402
from sheet import Sheet, both  # noqa: E402

FLOOR, BOARD = '#dcb98a', '#c49b66'

TEXT = {
    'en': dict(t1='One row of 6 mirrors and a stack with the other 14', t2='A card with 24, and a list with the pairs 1 and 24, 3 and 8', t3='A strip of paper with the numbers 1, 2, 3, 4, 6 and 12, and below it the strip half folded', t4='The white sides of five photos with the seconds 18, 26, 30, 44 and 60',
               t5='An empty place on the wall beside a staircase, 6 mirrors wide and 6 mirrors high, and a stack of 20 mirrors', t6='A strip with the numbers 1, 2, a brown spot, 6, 9, a brown spot', t7='Euclid lies on four slips, and only the last digits 5, 0, 2 and 7 can be seen', t8='Five music boxes with the numbers 40, 49, 56, 64 and 72', t9='Two ribbons above a ruler, 16 cm and 24 cm long', sec='second', cm='cm', more='14 more', all='20 mirrors'),
    'vi': dict(t1='Một hàng 6 tấm gương và một chồng 14 tấm còn lại', t2='Tấm thẻ số 24 và danh sách có hai đôi 1 và 24, 3 và 8', t3='Một băng giấy ghi 1, 2, 3, 4, 6 và 12, bên dưới là băng giấy đang gấp dở', t4='Mặt sau của năm tấm ảnh, ghi giây thứ 18, 26, 30, 44 và 60',
               t5='Một chỗ trống trên tường cạnh cầu thang, rộng 6 tấm gương, cao 6 tấm gương, và một chồng 20 tấm gương', t6='Một băng giấy ghi 1, 2, một vết ố, 6, 9, một vết ố', t7='Euclid nằm trên bốn tờ giấy, chỉ thấy các chữ số cuối 5, 0, 2 và 7', t8='Năm chiếc hộp nhạc mang số 40, 49, 56, 64 và 72', t9='Hai dải ruy băng trên một cây thước, dài 16 cm và 24 cm', sec='giây', cm='cm', more='còn 14 tấm', all='20 tấm gương'),
}


def ground(s, colour=FLOOR, line=BOARD, step=56):
    s.rect(0, 0, s.w, s.h, colour)
    for y in range(30, s.h, step):
        s.line(0, y, s.w, y, line, 2)


def stack(s, x, y, n, a=70):
    """n mirrors on a heap, seen from the front; (x, y) is the lower left corner. Each one is a thin slab."""
    for i in range(n):
        s.rect(x + (i * 5) % 7 - 3, y - (i + 1) * 9, a, 9, '#d3e6ee' if i % 2 else '#bcd6e2', DARK, 1.6, r=2)


def strip(s, x, y, words, w, h, spots=()):
    """Boxes of paper in a row. spots: places with tea on them."""
    for i, n in enumerate(words):
        s.rect(x + i * w, y, w, h, '#fffdf4', DARK, 2.2)
        if i in spots:
            c, d = x + (i + .5) * w, y + h / 2
            s.path(f'M{c - 24} {d - 4} q2 -20 20 -17 q20 -8 24 9 q10 14 -8 22 q-16 12 -28 2 q-14 -4 -8 -16 Z', fill='#8a5a3a', stroke=DARK, width=1.6)
        else:
            s.text(x + (i + .5) * w, y + h / 2 + 11, n, size=30, bold=True)


def draw(lang, t, num):
    s = Sheet(700, 250)                                                     # the play: 20 mirrors, 6 in a row
    ground(s)
    for i in range(6):
        glass(s, 40 + i * 62, 60, 60)
    stack(s, 530, 196, 20 - 6, 90)
    s.text(575, 228, t['more'], size=24, bold=True)
    s.save('01', lang, t['t1'])

    s = Sheet(700, 290)                                                     # the game
    ground(s)
    assert all(24 % n == 0 for n in (1, 3)) and 24 % 5
    s.rect(206, 20, 288, 236, '#fffdf4', DARK, 2.2, r=4)
    for i, (a, b) in enumerate(((1, 24), (3, 8))):
        y = 72 + i * 64
        card(s, 270, y, a, 72, 46, '#fff', 28)
        card(s, 430, y, b, 72, 46, '#fff', 28)
        s.line(312, y, 388, y, RUST, 4)
    for i in (2,):
        s.line(234, 72 + i * 64 + 20, 466, 72 + i * 64 + 20, '#c8bfa8', 2)
    card(s, 350, 268, 24, 84, 40, GOLD, 28)
    s.add(kit.person('oliver', 96, 274, 1.5, 1, 20), kit.person('alice', 604, 274, 1.5, -1, 8))
    s.save('02', lang, t['t2'])

    s = Sheet(700, 320)                                                     # the strip, flat and half folded
    ground(s)
    names = [n for n in range(1, 13) if 12 % n == 0]
    assert names == [1, 2, 3, 4, 6, 12]
    strip(s, 110, 34, names, 80, 66)
    s.line(350, 20, 350, 114, RED, 3, '8 6')
    strip(s, 110, 222, names[:3], 80, 66)
    for i in range(3):                                                      # the right half comes over; one sees its white back
        x0, x1, y0, y1 = 350 - 16 * i, 350 - 16 * (i + 1), 222 - 34 * i, 222 - 34 * (i + 1)
        s.poly([(x0, y0), (x1, y1), (x1, y1 + 66), (x0, y0 + 66)], '#efe7d2', DARK, 2.2)
    s.path('M470 250 Q500 150 372 140', stroke=RED, width=5, opacity=0)
    s.poly([(374, 126), (350, 138), (374, 154)], RED, RED, 1)
    s.save('03', lang, t['t3'])

    s = Sheet(700, 180)                                                     # the white sides of the photos
    s.rect(0, 0, 700, 180, NIGHT)
    for i, n in enumerate((18, 26, 30, 44, 60)):
        x = 76 + i * 137
        s.add(f'<g transform="translate({x} 90) rotate({(-5, 4, -2, 6, -4)[i]})"><rect x="-54" y="-62" width="108" height="122" rx="4" fill="#fff" stroke="{DARK}" stroke-width="2.2"/><text x="0" y="-12" font-size="25" text-anchor="middle" fill="{INK}">{t["sec"]}</text><text x="0" y="32" font-size="38" font-weight="600" text-anchor="middle" fill="{INK}">{n}</text></g>')
    s.save('04', lang, t['t4'])

    s = Sheet(700, 360)                                                     # the place beside the stairs
    s.rect(0, 0, 700, 360, '#ead9bd')
    a, x0, y0 = 40, 230, 40
    s.rect(x0, y0, 6 * a, 6 * a, '#f8f0dc', DARK, 2.4)
    for i in range(1, 6):
        s.line(x0 + i * a, y0, x0 + i * a, y0 + 6 * a, '#cdbb97', 1.6, '5 5')
        s.line(x0, y0 + i * a, x0 + 6 * a, y0 + i * a, '#cdbb97', 1.6, '5 5')
    s.size(x0, y0 - 2, x0 + 6 * a, y0 - 2, '', gap=10)
    s.text(x0 + 3 * a, y0 - 16, '6', size=26, bold=True)
    s.text(x0 - 26, y0 + 3 * a + 9, '6', size=26, bold=True)
    for y in (y0, y0 + 6 * a):
        s.line(x0 - 16, y, x0 - 4, y, INK, 1.5)
    s.line(x0 - 10, y0, x0 - 10, y0 + 6 * a, INK, 1.5)
    s.rect(0, 322, 700, 38, '#8d7a5e', DARK, 2)
    for i in range(6):                                                      # stairs that go down at the left
        s.rect(0, 322 - (i + 1) * 30, 170 - i * 28, 30, STONE, DARK, 2)
    stack(s, 560, 322, 20, 84)
    s.text(602, 120, t['all'], size=22, bold=True)
    s.save('05', lang, t['t5'])

    s = Sheet(700, 130)                                                     # the list with two spots of tea
    ground(s)
    strip(s, 62, 30, (1, 2, '', 6, 9, ''), 96, 70, spots=(2, 5))
    s.save('06', lang, t['t6'])

    s = Sheet(700, 260)                                                     # four slips under the cat
    ground(s)
    for i, n in enumerate((5, 0, 2, 7)):
        x, y = 570 + (0, 14, 6, 18)[i], 64 + i * 45
        s.rect(x - 180, y, 180, 42, '#fffdf4', DARK, 2.2, r=3)
        s.text(x - 30, y + 34, n, size=38, bold=True)
    s.add(loaf(270, 246, 2.5))
    s.save('07', lang, t['t7'])

    s = Sheet(700, 180)                                                     # five music boxes
    ground(s)
    for i, n in enumerate((40, 49, 56, 64, 72)):
        s.add(box(66 + i * 137, 156, .82, n))
    s.save('08', lang, t['t8'])

    s = Sheet(700, 230)                                                     # ribbons of 16 and 24 cm
    ground(s)
    u, x = 26, 38
    for y, n, c in ((36, 16, '#cf4a3c'), (92, 24, '#2f6f8f')):
        s.rect(x, y, n * u, 34, c, DARK, 2)
        s.line(x, y + 8, x + n * u, y + 8, '#ffffff', 2, '7 6')
    s.rect(x - 14, 150, 24 * u + 28, 62, CREAM, DARK, 2, r=4)
    for i in range(25):
        s.line(x + i * u, 150, x + i * u, 172 if i % 4 == 0 else 162, INK, 2)
        if i % 4 == 0:
            s.text(x + i * u, 200, i, size=23)
    s.text(x + 2 * u, 200, t['cm'], size=23)
    s.save('09', lang, t['t9'])


both(draw, TEXT)
