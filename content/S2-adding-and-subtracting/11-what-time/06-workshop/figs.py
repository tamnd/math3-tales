"""The pictures of the workshop of S2 11: bread in the oven, a game with slips, a day as a strip, and the puzzles.

The same five things are in play.js and in the table of the text. The asserts hold their times and the answers of the puzzles.
"""
from math import cos, pi, sin

from landing import jump
from lane import BLUE, CREAM, DARK, GOLD, INK, RED, RUST, guest, town_clock
from sheet import Sheet, both

minutes = lambda h, m: 60 * h + m                                                 # noqa: E731
THINGS = (((1, 10), 25, (1, 35)), ((8, 40), 35, (9, 15)), ((6, 45), 20, (7, 5)), ((11, 20), 50, (12, 10)), ((4, 55), 45, (5, 40)))
assert all(minutes(*a) + n == minutes(*b) for a, n, b in THINGS)
GAME, SLIPS = (1, 40), (10, 15, 20, 30, 35, 45)
assert minutes(*GAME) + 35 == minutes(2, 15)
CLOCKS = dict(A=(9, 45), B=(8, 45), C=(9, 15), D=(8, 15))                         # puzzle 1: a quarter to nine
SIGNS = dict(A='5:07', B='3:72', C='11:11', D='10:60')                            # puzzle 2: B and D are never shown
assert [n for n, t in SIGNS.items() if int(t.split(':')[1]) > 59] == ['B', 'D']
assert minutes(10, 10) - minutes(9, 25) == 45 == 35 + 10                          # puzzle 3
assert minutes(8, 20) - 25 == minutes(7, 55)                                      # puzzle 5
assert [d for d in range(1, 32) if (d - 1) % 7 == 0] == [1, 8, 15, 22, 29] and (31 - 1) % 7 == 2   # puzzle 6: five Mondays, and the 31st is a Wednesday
assert minutes(10, 25) - minutes(9, 40) == 45 == 20 + 25                          # Rosamund on the tower
assert minutes(3, 33) - minutes(2, 22) == 71                                      # puzzle 7
HOURS = (7, 8, 9, 10, 11, 12, 1, 2, 3)
assert len(HOURS) == 8 + 1                                                        # three folds make eight parts
LETTERS = dict(en=('Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa', 'Su'), vi=('T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN'))


def spot(cx, cy, r, turn):
    return cx + r * sin(2 * pi * turn), cy - r * cos(2 * pi * turn)


def label(s, x, y, words, w=170, h=74, size=48, colour=RUST):
    s.rect(x - w / 2, y - h / 2, w, h, CREAM, INK, 2.6, r=6)
    s.text(x, y + size * .36, words, colour=colour, size=size, bold=True)


def loaf(x, y, k=1.0):
    return f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"><path d="M-46 16 Q-58 -24 -18 -28 H18 Q58 -24 46 16 Z" fill="#cf8a3c"/><path d="M-22 -24 L-10 -6 M-2 -26 L10 -8 M18 -24 L30 -8" fill="none" stroke="#f3cf95" stroke-width="5"/></g>'


def broad_hands(x, y, r, hour, minute):
    """Both hands once more over a clock. The short one is so broad that the long one cannot hide it at a quarter to nine."""
    g = ''
    for turn, far, width, colour in (((hour % 12 + minute / 60) / 12, .36, .17, RUST), (minute / 60, .57, .045, INK)):
        a, b = spot(x, y, r * far, turn)
        g += f'<path d="M{x} {y} L{a:.1f} {b:.1f}" stroke="{colour}" stroke-width="{r * width:.1f}" stroke-linecap="round"/>'
    return g + f'<circle cx="{x}" cy="{y}" r="{r * .1:.1f}" fill="{INK}"/>'


def wood(s, colour='#cba06b'):
    s.rect(0, 0, s.w, s.h, colour)


TEXT = {
    'en': dict(need='35 minutes', bread='The clock of the tower shows twenty to nine. Beside it are a loaf of bread, a sign 8:40 and an empty sign with a question mark', game='A paper clock that shows twenty to two, and six slips of paper. Five lie face down, and one shows the number 35',
               strip='A strip of paper with seven folds. Under it stand 7, 8, 9, 10, 11, 12, and then three empty squares. A cup stands between 7 and 8, a book between 9 and 10, a bowl of soup between 12 and the first empty square, and a paper clip sits at 10', four='Four clocks A, B, C and D. A shows 9:45, B shows 8:45, C shows 9:15 and D shows 8:15',
               signs='Four signs: A 5:07, B 3:72, C 11:11, D 10:60', month='The page of a month with seven columns. Only the first row is written: 1 to 7. In the other rows the squares are empty, and the last row has three squares',
               notes='Five small pictures: a clock on stones, a plate with three yellow quarters, a poster 9:05, a line with two hops, and a ring of seven hooks', door='Ida stands with a piece of chalk beside a green door. There is an empty white square on the door'),
    'vi': dict(need='35 phút', bread='Đồng hồ trên tháp chỉ 8 giờ 40 phút. Bên cạnh có ổ bánh mì, tấm biển ghi 8:40 và một tấm biển ghi dấu hỏi', game='Một chiếc đồng hồ giấy chỉ 1 giờ 40 phút và sáu mẩu giấy. Năm mẩu úp xuống, một mẩu ghi số 35',
               strip='Một dải giấy có bảy nếp gập. Ở dưới ghi 7, 8, 9, 10, 11, 12, rồi tới ba ô trống. Giữa 7 và 8 có cái cốc, giữa 9 và 10 có quyển sách, giữa 12 và ô trống đầu tiên có bát canh, chiếc kẹp giấy ở số 10', four='Bốn chiếc đồng hồ A, B, C, D. Đồng hồ A chỉ 9:45, B chỉ 8:45, C chỉ 9:15, D chỉ 8:15',
               signs='Bốn tấm biển: A 5:07, B 3:72, C 11:11, D 10:60', month='Tờ lịch tháng có bảy cột. Chỉ hàng đầu có số, từ 1 tới 7. Các hàng sau để trống, hàng cuối có ba ô',
               notes='Năm hình nhỏ: đồng hồ trên nền đá, chiếc đĩa có ba phần màu vàng, áp phích 9:05, vạch dài có hai bước nhảy, và vòng bảy cái móc', door='Cô Ida cầm phấn đứng cạnh cánh cửa màu xanh. Trên cửa có một ô vuông trắng còn trống'),
}


def draw(lang, t, num):
    # 1: the still picture of the play
    s = Sheet(700, 390)
    wood(s, '#e8d6b4')
    s.add(town_clock(205, 195, 170, *THINGS[1][0]), loaf(540, 70, 1.25))
    label(s, 540, 160, '8:40')
    s.arrow(540, 212, 540, 262, INK, 5, head=17)
    s.text(624, 247, t['need'], size=27, bold=True)
    label(s, 540, 314, '?')
    s.save('01', lang, t['bread'])

    # 2: the game
    s = Sheet(700, 340)
    wood(s)
    s.add(town_clock(180, 170, 148, *GAME))
    for i in range(6):
        x, y = 435 + 100 * (i % 3), 95 + 150 * (i // 3)
        if i == 4:
            label(s, x, y, '35', 84, 116, 52, INK)
        else:
            s.rect(x - 42, y - 58, 84, 116, '#9fb9cf', INK, 2.4, r=6)
            s.line(x - 30, y - 46, x + 30, y + 46, '#7f9db6', 3)
            s.line(x + 30, y - 46, x - 30, y + 46, '#7f9db6', 3)
    s.save('02', lang, t['game'])

    # 3: the day as a strip
    s = Sheet(700, 270)
    wood(s)
    x0, w = 46, 76
    s.rect(x0, 50, 8 * w, 130, CREAM, INK, 2.4)
    for i, hour in enumerate(HOURS):
        if 0 < i < 8:
            s.line(x0 + i * w, 50, x0 + i * w, 180, '#a79c86', 3, '8 6')
        if i <= 5:
            s.text(x0 + i * w, 222, str(hour), size=32, bold=True)
        else:                                                                    # the child finds these three
            s.rect(x0 + i * w - 20, 194, 40, 38, CREAM, INK, 2, r=5)
    at = lambda part: x0 + part * w                                               # noqa: E731
    s.add(f'<g transform="translate({at(.5)} 120)" stroke="{INK}" stroke-width="2.4"><path d="M16 -12 q18 0 14 14 q-4 10 -17 8" fill="none"/><path d="M-20 -20 H18 L14 20 H-16 Z" fill="{RED}"/></g>',
          f'<g transform="translate({at(2.5)} 118)" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"><path d="M0 -18 Q-14 -28 -30 -20 V18 Q-14 10 0 20 Q14 10 30 18 V-20 Q14 -28 0 -18 Z" fill="#fff"/><path d="M0 -18 V20 M-22 -10 h13 M-22 0 h13 M9 -10 h13 M9 0 h13" fill="none" stroke-width="1.8"/></g>',
          f'<g transform="translate({at(5.5)} 120)" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"><path d="M-30 -4 H30 Q28 24 8 24 H-8 Q-28 24 -30 -4 Z" fill="{BLUE}"/><ellipse cy="-4" rx="30" ry="7" fill="#e7a23c"/><path d="M-10 -18 q-6 -8 0 -16 M8 -18 q-6 -8 0 -16" fill="none" stroke="#8d8a86" stroke-linecap="round"/></g>')
    s.add(f'<path d="M{at(3) - 9} 92 V32 q9 -12 18 0 V78 q-6 9 -12 0 V42" fill="none" stroke="{RUST}" stroke-width="5" stroke-linecap="round"/>')
    s.save('03', lang, t['strip'])

    # 4: puzzle 1
    s = Sheet(700, 230)
    wood(s, '#e8d6b4')
    for i, (name, time) in enumerate(CLOCKS.items()):
        s.add(town_clock(92 + 172 * i, 92, 78, *time), broad_hands(92 + 172 * i, 92, 78, *time))
        s.text(92 + 172 * i, 216, name, size=32, bold=True)
    s.save('04', lang, t['four'])

    # 5: puzzle 2
    s = Sheet(700, 150)
    wood(s, '#e8d6b4')
    for i, (name, time) in enumerate(SIGNS.items()):
        label(s, 92 + 172 * i, 52, time, 148, 72, 44)
        s.text(92 + 172 * i, 134, name, size=32, bold=True)
    s.save('05', lang, t['signs'])

    # 6: puzzle 6, a month of 31 days
    s = Sheet(700, 360)
    wood(s)
    s.rect(70, 14, 560, 332, CREAM, INK, 2.6, r=6)
    for c in range(7):
        s.text(130 + 74 * c, 56, LETTERS[lang][c], colour=RED if c == 6 else INK, size=29, bold=True)
        for r in range(5):
            if 7 * r + c < 31:
                s.rect(95 + 74 * c, 72 + 52 * r, 70, 48, '#fff', INK, 1.8, r=3)
                if r == 0:
                    s.text(130 + 74 * c, 106, str(c + 1), size=29)
    s.save('06', lang, t['month'])

    # 7: the notebook
    s = Sheet(700, 190)
    s.rect(0, 0, 700, 190, '#f7f3e8')
    for i in range(5):
        x = 74 + 138 * i
        s.rect(x - 62, 12, 124, 124, '#fff', INK, 2, r=6)
        s.text(x, 174, str(i + 1), size=30, bold=True)
    s.rect(14, 14, 120, 120, '#8f8577', r=5)
    s.ring(74, 74, 50, colour='#fffdf6', width=3, dash='')
    for n in range(12):
        s.dot(*spot(74, 74, 40, n / 12), '#fffdf6', 2.6)
    s.line(74, 74, *spot(74, 74, 40, 4 / 12), INK, 6)
    s.line(74, 74, *spot(74, 74, 24, (9 + 1 / 3) / 12), RED, 8)
    x = 212
    s.add(f'<circle cx="{x}" cy="74" r="52" fill="#fff" stroke="{INK}" stroke-width="2"/><path d="M{x} 74 V22 A52 52 0 1 1 {x - 52} 74 Z" fill="#f6d77a"/>')
    s.line(x - 52, 74, x + 52, 74, '#a79c86', 2.4, '6 5')
    s.line(x, 22, x, 126, '#a79c86', 2.4, '6 5')
    s.line(x, 74, x - 36, 74, INK, 5)
    s.line(x, 74, *spot(x, 74, 25, 3.75 / 12), RUST, 8)
    label(s, 350, 74, '9:05', 106, 70, 40)
    s.line(436, 108, 540, 108, DARK, 5)
    for a, b in ((440, 494), (494, 536)):
        jump(s, a, b, 102, 34)
    x = 626
    for n in range(7):
        px, py = spot(x, 72, 44, n / 7)
        s.rect(px - 12, py - 6, 24, 12, CREAM, INK, 1.8, r=2)
        if n == 1:
            s.path(f'M{px - 2:.1f} {py + 6:.1f} l-6 22 l8 -5 l8 5 l-6 -22 Z', fill=RED)
    s.save('07', lang, t['notes'])

    # 8: the next door
    s = Sheet(700, 420)
    s.rect(0, 0, 700, 420, '#f0dcb4')
    s.rect(0, 380, 700, 40, '#cdb88d')
    s.rect(330, 60, 220, 322, '#5f8f6a', DARK, 7, r=5)
    s.rect(372, 110, 136, 136, '#fff', INK, 2.4, r=3)
    s.dot(526, 250, GOLD, 8)
    s.add(guest('ida', 210, 402, 2.0, 1, 30))
    s.save('08', lang, t['door'])


both(draw, TEXT)
