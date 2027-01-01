"""The pictures of S4 5.4: the new quay, 305 x 42 tiles, from above with A pixels for a tile.

Pictures 1 and 3 have the same quay at the same place. The cut floor of picture 5 is a plan and has no scale, but its middle part has no width at all.
"""
# ruff: noqa: E501
import sys
from pathlib import Path

from landing import BOATS, CREAM, DARK, INK, RUST, waves
from lighthouse import TINTS, guest, rectangle, room, square
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from flooring import above, button, written  # noqa: E402

LONG, WIDE, TIDY = 305, 42, 35
A, X = 2, 44
STRIP = '#d98a7b'                                                                  # the cloth that is as long as 100 tiles
FIRST = X + TIDY * A                                                               # where the first boat begins
SAND, BLUE, GREEN, PINK = TINTS
assert LONG * 2 == 610 and LONG * 40 == 12200 and 610 + 12200 == LONG * WIDE == 12810 and TIDY * WIDE == 1470
assert 300 * 40 + 5 * 40 + 300 * 2 + 5 * 2 == 12810 and LONG - TIDY == 270

TEXT = {
    'en': dict(quay='The bare quay from above with three long strips of cloth, and at its end a magnifying glass over five tiles', cards='A card with the 3 and a long strip, a card with the 5 and a tile, and a gap between them; William looks at them',
               short='The same quay: the tiles reach only to the first boat, and the rest is bare', three='Three cards in a row: 3 with a long strip, 0 with nothing, 5 with a tile', cut='A plan of the quay in parts; between the large part and the small part there is a part without any width',
               sum='The sum 305 times 42 in columns with two lines and the result 12 810', home='Three cups in a row: two buttons, nothing, four buttons; above them the digits of 204'),
    'vi': dict(quay='Bến tàu chưa lát nhìn từ trên xuống, dọc bến có ba dải vải dài, cuối bến có chiếc kính lúp soi năm viên gạch', cards='Tấm thẻ số 3 có dải vải dài, tấm thẻ số 5 có một viên gạch, ở giữa là khoảng trống; ông William đang nhìn',
               short='Vẫn bến tàu ấy: gạch chỉ lát đến chiếc thuyền đầu tiên, phần còn lại để trơ', three='Ba tấm thẻ xếp thành hàng: số 3 có dải vải dài, số 0 không có gì, số 5 có một viên gạch', cut='Bến tàu vẽ phác thành từng phần; giữa phần lớn và phần nhỏ có một phần không có chút chiều dài nào',
               sum='Phép nhân 305 nhân 42 đặt theo cột với hai tích riêng và kết quả 12 810', home='Ba chiếc cốc xếp thành hàng: hai khuy áo, không có gì, bốn khuy áo; phía trên là các chữ số của 204'),
}


def hull(x, y, colour):
    """A boat from above beside the quay, 84 long. (x, y) is its upper left corner."""
    return (f'<g transform="translate({x} {y})" stroke="{DARK}" stroke-width="2" stroke-linejoin="round"><path d="M0 4 H56 Q78 8 84 22 Q78 36 56 40 H0 Q-6 22 0 4 Z" fill="{colour}"/><path d="M6 11 H54 Q68 14 72 22 Q68 30 54 33 H6 Z" fill="#f0dcb4" stroke-width="1.4"/>'
            f'<path d="M18 11 V33 M38 11 V33" stroke-width="4" stroke="#a87b4a"/><circle cx="54" cy="22" r="4.5" fill="{DARK}"/></g>')


def quay(s, y, laid):
    """The quay from above with the sea under it. laid: how many tiles of its length have a floor."""
    w, h = LONG * A, WIDE * A
    s.rect(0, 0, s.w, s.h, '#e7e0c8')
    s.rect(0, y + h, s.w, s.h - y - h, '#9dcbd8')
    waves(s, [(60 + (i * 173) % 560, y + h + 62 + (i % 3) * 16) for i in range(7)])
    s.rect(X, y, w, h, '#cfc6b4')
    for i, top in enumerate(range(21, h, 21)):
        s.line(X, y + top, X + w, y + top, '#b3a890', 1.4)
        for u in range(30 + (i * 37) % 60, w, 90):
            s.line(X + u, y + top - 21, X + u, y + top, '#b3a890', 1.4)
    if laid:
        rectangle(s, X, y, laid, WIDE, A, tints=[SAND])
    s.rect(X, y, w, h, 'none', INK, 4)
    for i, name in enumerate(('red', 'blue', 'yellow', 'purple')):
        s.add(hull(FIRST + i * 138, y + h + 6, BOATS[name]))


def card(s, x, y, digit, thing):
    """A card of 130 x 190 with a digit, and under it what it counts."""
    s.rect(x + 5, y + 6, 130, 190, '#00000022', r=10)
    s.rect(x, y, 130, 190, '#fffdf7', DARK, 3, r=10)
    s.text(x + 65, y + 112, digit, size=100, bold=True)
    if thing == 'strip':
        s.rect(x + 12, y + 148, 106, 20, STRIP, DARK, 2)
        s.text(x + 65, y + 165, 100, size=20, bold=True)
    if thing == 'tile':
        s.add(square('tile', x + 51, y + 142, 30))


def draw(lang, t, num):
    number = lambda n: f'{n // 1000} {n % 1000:03}'                                # noqa: E731
    # 1: how long is the quay?
    s = Sheet(700, 400)
    quay(s, 176, 0)
    for i in range(3):
        s.rect(X + i * 100 * A, 148, 100 * A, 24, STRIP, DARK, 2.4)
        s.text(X + (i + .5) * 100 * A, 167, 100, size=22, bold=True)
    s.add(above('william', 560, 222, .9, 170), above('oliver', 150, 220, .9, 190))
    s.add(f'<circle cx="620" cy="70" r="62" fill="{CREAM}" stroke="{DARK}" stroke-width="6"/><path d="M559 52 L492 32" stroke="{DARK}" stroke-width="15" stroke-linecap="round"/><path d="M552 50 L492 32" stroke="#a87b4a" stroke-width="9" stroke-linecap="round"/>')
    s.rect(X + 300 * A, 148, 5 * A, 24, SAND, DARK, 2)
    s.path(f'M594 127 L{X + 300 * A} 148 M665 113 L{X + LONG * A} 148', stroke=DARK, width=2, opacity=0)
    for i in range(5):
        s.add(square('tile', 565 + i * 22, 59, 22))
    s.save('01', lang, t['quay'])

    # 2: two cards and a gap
    s = Sheet(700, 360)
    room(s, None, 250, None)
    s.rect(40, 292, 440, 26, '#a87b4a', DARK, 2.4)
    card(s, 60, 102, 3, 'strip')
    card(s, 330, 102, 5, 'tile')
    s.add(guest('william', 592, 342, 1.75, -1, 14))
    s.save('02', lang, t['cards'])

    # 3: a quay that ends at the first boat
    s = Sheet(700, 330)
    quay(s, 106, TIDY)
    s.add(above('william', FIRST + 46, 148, .9, 90))
    u, v = X + LONG * A - 26, 106 + WIDE * A
    s.line(u + 18, v + 10, u + 18, v + 70, '#a87b4a', 4)
    s.line(u + 18, v + 70, u + 18, v + 96, CREAM, 1.6)
    s.dot(u + 18, v + 98, RUST, 5)
    s.add(above('abel', u, v - 24, .9, 0))
    s.save('03', lang, t['short'])

    # 4: three cards
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#dcbb8c')
    for x, digit, thing in ((110, 3, 'strip'), (285, 0, ''), (460, 5, 'tile')):
        card(s, x, 48, digit, thing)
    s.save('04', lang, t['three'])

    # 5: the cut quay, a plan without scale
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#f6ead0')
    x, y, w, h = 84, 70, (430, 120), (170, 60)
    middle = x + w[0]
    for (i, j), n, tint in (((0, 0), number(12000), SAND), ((1, 0), 200, BLUE), ((0, 1), 600, GREEN), ((1, 1), 10, PINK)):
        left, top = x + w[0] * i, y + h[0] * j
        s.rect(left, top, w[i], h[j], tint, DARK, 2.4)
        s.text(left + w[i] / 2, top + h[j] / 2 + 12, n, size=34, bold=True)
    s.line(middle, y - 6, middle, y + sum(h) + 10, RUST, 6)
    for u, n, c in ((x + w[0] / 2, 300, INK), (middle, 0, RUST), (middle + w[1] / 2 + 8, 5, INK)):
        s.text(u, y - 16, n, c, size=32, bold=True)
    for v, n in ((y + h[0] / 2, 40), (y + h[0] + h[1] / 2, 2)):
        s.text(x - 14, v + 11, n, at='end', size=32, bold=True)
    s.save('05', lang, t['cut'])

    # 6: the written sum
    s = Sheet(700, 420)
    room(s, None, 320, None)
    s.rect(52, 24, 420, 372, '#35433c', DARK, 9, r=5)
    s.rect(70, 42, 384, 336, '#fffdf7', r=3)
    second = ('12200', 0) if lang == 'en' else ('1220', 1)
    written(s, 408, 104, LONG, WIDE, [('610', 0), second], LONG * WIDE, lang, 58, places=5.2, lines=1.04, colours=[SAND, BLUE])
    s.add(guest('william', 588, 404, 1.8, -1, 26))
    s.save('06', lang, t['sum'])

    # 7: at home
    s = Sheet(700, 320)
    s.rect(0, 0, 700, 320, '#dfe8d2')
    for i, n in enumerate((2, 0, 4)):
        x = 130 + i * 190
        s.text(x, 58, n, size=46, bold=True)
        s.add(f'<g stroke="{DARK}" stroke-width="3" stroke-linejoin="round"><path d="M{x + 62} 130 q42 4 34 44 q-8 30 -46 26" fill="none" stroke-width="11"/><path d="M{x - 68} 92 H{x + 68} L{x + 54} 240 Q{x + 50} 252 {x + 36} 252 H{x - 36} Q{x - 50} 252 {x - 54} 240 Z" fill="#fffdf7"/></g>')
        for j in range(n):
            s.add(button(x - 24 + (j % 2) * 48, 200 - (j // 2) * 50, 1.5, ('#c2603c', '#2a6fbb')[i // 2]))
    s.save('07', lang, t['home'])


both(draw, TEXT)
