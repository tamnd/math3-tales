"""The pictures of S1 9.1: nine strings of ten buttons, nine loose ones, and the button of the professor that fills the last string.

The buttons are data: STRINGS has the colours of the ten strings from left to right. The asserts compare them with the words of the tale.
"""
import kit
from landing import CREAM, DARK, GOLD, INK, WOOD, bucket, guest, rope_ring
from sheet import Sheet, both

COLOURS = ['#cf4a3c', '#3f78b5', '#ffffff', '#5f8f5b', '#8161ab', '#ee9dba', '#4a5560', '#c98f4e']
LAST = GOLD                                                                        # only the button of the professor is golden
STRINGS = [[COLOURS[(3 * i + j * (1 + i % 3)) % 8] for j in range(10)] for i in range(9)]
LOOSE = ['#8161ab', '#cf4a3c', '#5f8f5b', '#ffffff', '#3f78b5', '#ee9dba', '#c98f4e', '#4a5560', '#cf4a3c']
FULL = [*STRINGS, [*LOOSE, LAST]]

assert len(STRINGS) == len(LOOSE) == 9 and all(len(one) == 10 for one in STRINGS)
assert sum(map(len, STRINGS)) + len(LOOSE) == 99
assert len(FULL) == 10 and all(len(one) == 10 for one in FULL) and sum(map(len, FULL)) == 100
assert sum(one.count(LAST) for one in FULL) == 1


def button(x, y, r, colour):
    holes = ''.join(f'<circle cx="{x + a * r * .28:.1f}" cy="{y + b * r * .28:.1f}" r="{max(r * .12, 1.2):.1f}" fill="{INK}"/>' for a in (-1, 1) for b in (-1, 1))
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{colour}" stroke="{INK}" stroke-width="{max(r * .09, 1.3):.1f}"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * .68:.1f}" fill="none" stroke="{INK}" stroke-width="{max(r * .05, .8):.1f}" opacity=".45"/>{holes}')


def room(s, floor):
    """The wall and the floor of Flora's room."""
    s.rect(0, 0, s.w, s.h, '#f6ecd8')
    s.rect(0, floor, s.w, s.h - floor, '#d9c09a')
    s.line(0, floor, s.w, floor, DARK, 2)


def hooks(s, strings, x0=48, step=52, y=52):
    """The pole with its ten hooks, and the strings that hang there."""
    s.rect(x0 - 30, y - 16, 9 * step + 60, 12, WOOD, DARK, 1.6, r=4)
    for i in range(10):
        x = x0 + step * i
        s.path(f'M{x} {y - 4} v7 q0 6 6 4', stroke=INK, width=2.4, opacity=0)
        if i < len(strings):
            s.line(x, y + 4, x, y + 274, INK, 1.6)
            for j, colour in enumerate(strings[i]):
                s.add(button(x, y + 26 + 25.5 * j, 11, colour))


def table(s, y):
    s.rect(0, y, s.w, 78, '#ecd2a8', DARK, 2)


def coat(s, x, y, k):
    """The front of the professor from the neck to the knees, with three buttons and a loose thread where the fourth one was."""
    s.add(f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">'
          '<path d="M-46 0 Q-62 6 -66 24 L-76 150 H-52 L-50 200 H50 L52 150 H76 L66 24 Q62 6 46 0 Z" fill="#6b5b8c"/>'
          f'<path d="M-26 0 L-4 74 H8 L32 0 Z" fill="{CREAM}"/><path d="M-26 0 L-4 74 L0 200 M32 0 L8 74 L6 76" fill="none"/><path d="M-26 0 L-44 14 L-14 48 Z M32 0 L48 14 L18 48 Z" fill="#857aa5"/>'
          '<path d="M-54 52 L-50 150 M54 52 L50 150" fill="none" opacity=".6"/></g>')
    for d in (100, 134, 168):
        s.add(button(x + 15 * k, y + d * k, 7.5 * k, LAST))
    s.path(f'M{x + 15 * k} {y + 62 * k} q{-9 * k} {7 * k} {-3 * k} {13 * k} q{6 * k} {5 * k} {2 * k} {11 * k}', stroke='#cf4a3c', width=3.4, opacity=0)   # the thread hangs in the line of the buttons
    s.line(x - 30 * k, y + 64 * k, x - 16 * k, y + 64 * k, INK, 3.4)                # the empty buttonhole


def abel(x, y, k, arm):
    """The professor in his coat with the three buttons that are left."""
    return kit.person('abel', x, y, k, 1, arm) + ''.join(button(x + 3.5 * k, y - d * k, 3.6 * k, LAST) for d in (78, 60, 42))


def ring_of_strings(s, x, y, k=1.0):
    """All ten strings on one large ring."""
    for i, colours in enumerate(FULL):
        a = x + (i - 4.5) * 25 * k
        top = y + 62 * k * (1 - ((i - 4.5) / 6.2) ** 2) ** .5
        s.line(a, top, a, top + 222 * k, INK, 1.4)
        for j, colour in enumerate(colours):
            s.add(button(a, top + (18 + 21.5 * j) * k, 9.4 * k, colour))
    rope_ring(s, x, y, 142 * k, 62 * k, k)


def board(s, x, y, digits=('', '', '')):
    """A slate with three places: the rings with ten strings, the strings with ten buttons and the loose buttons."""
    s.rect(x, y, 318, 236, '#3f4a4d', DARK, 8, r=8)
    for i, digit in enumerate(digits):
        a = x + 58 + 101 * i
        s.rect(a - 42, y + 126, 84, 96, '#3f4a4d', CREAM, 2.5, r=6)
        if digit:
            s.text(a, y + 200, digit, CREAM, size=72, bold=True)
    for i, colours in enumerate(FULL):
        a = x + 58 + (i - 4.5) * 7.6
        top = y + 26 + 11 * (1 - ((i - 4.5) / 5.6) ** 2) ** .5
        s.line(a, top, a, top + 80, CREAM, 1)
        for j, colour in enumerate(colours):
            s.dot(a, top + 9 + 7.6 * j, colour, 3.1)
    s.ring(x + 58, y + 26, 38, 11, '#e9cf97', 5, dash='')
    s.line(x + 159, y + 10, x + 159, y + 118, CREAM, 2)
    for j, colour in enumerate(FULL[0]):
        s.add(button(x + 159, y + 18 + 10.4 * j, 5, colour))
    s.add(button(x + 260, y + 64, 16, FULL[0][0]))


TEXT = {
    'en': dict(strings='Ten hooks. Nine strings with ten buttons each hang on them, one hook is free, and nine loose buttons lie on the table in front of Flora', last='The last string has nine buttons, and then there is a gap before the knot',
               coat='The coat of the professor. Three golden buttons are there, and over them only a red thread hangs out. His bucket stands beside him', bucket='The professor turns his bucket upside down. One golden button rolls over the floor to the cat, and there is no fish',
               full='Ten strings with ten buttons each hang on the ten hooks. The last button of the last string is golden', ring='Ten strings of buttons hang on one ring of rope. Beside them is a board with three empty boxes: under a ring with ten strings, under a string with ten buttons and under one button',
               home='The board says 1, 0 and 0 under the ring, the string and the button. The professor walks away and holds his coat together', strips='Ten paper strips with dots. Each has ten dots, but the last strip has only nine, and a pencil lies beside it'),
    'vi': dict(strings='Mười cái móc. Chín móc treo chín xâu, mỗi xâu mười chiếc cúc, một móc còn trống, và chín chiếc cúc rời nằm trên bàn trước mặt cô Flora', last='Xâu cuối cùng có chín chiếc cúc, rồi đến một chỗ trống trước nút thắt',
               coat='Chiếc áo khoác của giáo sư. Còn ba chiếc cúc vàng, phía trên chỉ có một sợi chỉ đỏ thò ra. Chiếc xô đặt bên cạnh ông', bucket='Giáo sư dốc ngược chiếc xô. Một chiếc cúc vàng lăn trên sàn về phía chú mèo, không có con cá nào',
               full='Mười xâu treo trên mười cái móc, mỗi xâu mười chiếc cúc. Chiếc cuối cùng của xâu cuối cùng màu vàng', ring='Mười xâu cúc treo chung trên một vòng dây. Bên cạnh là tấm bảng có ba ô trống: dưới hình chiếc vòng có mười xâu, dưới hình xâu cúc mười chiếc và dưới hình một chiếc cúc',
               home='Trên bảng có các số 1, 0 và 0 dưới hình chiếc vòng, xâu cúc và chiếc cúc. Giáo sư đi về, tay giữ vạt áo', strips='Mười dải giấy có chấm tròn. Dải nào cũng mười chấm, riêng dải cuối mới có chín, bên cạnh là cây bút chì'),
}


def draw(lang, t, num):
    # 1: nine strings, one free hook, nine loose buttons
    s = Sheet(700, 430)
    room(s, 372)
    hooks(s, STRINGS)
    s.add(guest('flora', 628, 366, 1.75, -1, -40))
    table(s, 352)
    for i, colour in enumerate(LOOSE):
        s.add(button(60 + 56 * i, 390 + (6, -8, 3, 9, -5, 7, -7, 4, -3)[i], 15, colour))
    s.save('01', lang, t['strings'])

    # 2: the last string, large
    s = Sheet(700, 150)
    s.rect(0, 0, 700, 150, '#f6ecd8')
    s.line(26, 75, 668, 75, INK, 3)
    s.path('M26 75 q-12 -12 -4 -22', stroke=INK, width=3, opacity=0)
    for i, colour in enumerate(LOOSE):
        s.add(button(66 + 62 * i, 75, 28, colour))
    s.dot(668, 75, INK, 7)
    assert 668 - 7 - (66 + 62 * 8 + 28) > 56                                       # the gap has room for exactly one more button
    assert 668 - 7 - (66 + 62 * 8 + 28) < 2 * 56
    s.save('02', lang, t['last'])

    # 3: the coat
    s = Sheet(700, 400)
    room(s, 372)
    s.rect(60, 30, 190, 342, '#a9805a', DARK, 3)
    s.rect(76, 46, 158, 326, '#dff0f4', DARK, 2)
    s.path('M76 300 Q120 284 160 300 T234 296 V372 H76 Z', fill='#9dcbd8')
    s.add(f'<g transform="translate(362 322) scale(2.1)"><ellipse cx="0" cy="-121" rx="0" ry="0"/>{kit.person("abel", 0, 146, 1.95, 1, -92)}</g>')
    coat(s, 362, 152, 1.28)
    s.add(bucket(500, 372, 1.1), guest('flora', 600, 372, 1.5, -1, 5))
    s.save('03', lang, t['coat'])

    # 4: the bucket
    s = Sheet(700, 360)
    room(s, 250)
    s.add(abel(150, 300, 1.6, 8), f'<g transform="translate(262 120) rotate(168)">{bucket(0, 0, 1.25)}</g>')
    for x, y in ((262, 232), (244, 250), (284, 246), (268, 268)):
        s.path(f'M{x} {y} q-6 9 0 12 q6 -3 0 -12 Z', fill='#8cc0d0')
    s.path('M276 300 q40 -26 76 0 q34 -22 62 0', stroke=INK, width=2.4, opacity=0, extra='stroke-dasharray="2 8" stroke-linecap="round"')
    s.add(button(444, 300, 24, LAST), kit.cat(586, 318, 1.7, '#26241f', -1))
    s.save('04', lang, t['bucket'])

    # 5: ten strings
    s = Sheet(700, 430)
    room(s, 372)
    hooks(s, FULL)
    s.add(guest('flora', 628, 366, 1.75, -1, 40))
    table(s, 352)
    s.save('05', lang, t['full'])

    # 6: one ring, and a board with three empty boxes
    s = Sheet(700, 380)
    room(s, 350)
    ring_of_strings(s, 176, 74, 1)
    board(s, 356, 72)
    s.save('06', lang, t['ring'])

    # 7: one, zero, zero
    s = Sheet(700, 380)
    room(s, 330)
    board(s, 36, 44, ('1', '0', '0'))
    s.add(kit.person('oliver', 424, 352, 1.35, -1, 30), abel(590, 356, 1.6, -115))
    s.save('07', lang, t['home'])

    # 8: ten strips of paper
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#ecd2a8')
    dots = 0
    for i in range(10):
        y = 20 + 37 * i
        s.rect(40, y, 480, 29, '#fffdf7', DARK, 1.4, r=3)
        for j in range(9 if i == 9 else 10):
            s.dot(64 + 48 * j, y + 14.5, '#2a6fbb', 8.5)
            dots += 1
    assert dots == 99
    s.add(f'<g transform="translate(560 356) rotate(-58)" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M0 0 L26 -10 H176 V10 H26 Z" fill="#cf4a3c"/><path d="M0 0 L26 -10 V10 Z" fill="#f0d9b5"/><path d="M0 0 L9 -3.5 V3.5 Z" fill="{INK}"/></g>')
    s.save('08', lang, t['strips'])


both(draw, TEXT)
