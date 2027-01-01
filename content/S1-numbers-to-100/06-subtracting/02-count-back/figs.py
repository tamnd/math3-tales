"""The pictures of S1 6.2: nine flags with numbers on a line between the lighthouse and the oak tree, and the wind.

The line of flags is the number line. A picture says which flags hang, which ones fly and where; the asserts compare that with the words of the tale.
"""
import kit
from landing import CREAM, DARK, GOLD, INK, RUST, WOOD, bucket, cloud, crate, guest, jump, lighthouse, oak, waves
from sheet import Sheet, both

FLAGS = list(range(1, 10))
X0, STEP = 92, 64.5
TINT = ('#f0b3a8', '#f7dd86', '#b9d3ea')                                                   # three light colours, one after another
BLUE = '#1f5fa8'

FIRST, SECOND = (8, 9), (1, 2, 3, 4, 5, 6)                                                 # what the two gusts take
HANG_1, HANG_2 = [n for n in FLAGS if n not in FIRST], [n for n in FLAGS if n not in SECOND]
BACK_1, BACK_2 = [9 - k for k in range(1, len(FIRST) + 1)], [9 - k for k in range(1, len(SECOND) + 1)]
assert len(HANG_1) == BACK_1[-1] == HANG_1[-1] == 7                                        # eight, seven
assert len(HANG_2) == BACK_2[-1] == 3 and HANG_2 == [7, 8, 9]                              # eight, seven, six, five, four, three
assert BACK_1[0] == 8 and 9 not in BACK_1 + BACK_2                                         # nobody says "nine"

TEXT = {
    'en': dict(all='Nine flags with the numbers 1 to 9 hang on a line from the lighthouse to the oak tree. Farlo stands on a crate, and Oliver holds a big basket', first='Two flags fly off the end of the line at the oak tree, and one of them falls into the basket',
               back='The line twice. Above, flag nine has gone, and a jump goes from its empty place to the next flag. Below, one more flag has gone, and one more jump goes back', second='Flags fly off the line at the lighthouse, and the others hang on at the oak tree',
               ways='The line after the wind. Above each empty place stands a red number, and below each flag that still hangs stands a blue number', fish='Professor Abel on the landing with a wet flag on his hook', home='A string with pegs, and the numbers 1 to 9 on slips of paper'),
    'vi': dict(all='Chín lá cờ ghi số từ 1 đến 9 treo trên dây, từ ngọn hải đăng đến cây sồi. Chú Farlo đứng trên thùng gỗ, Oliver ôm chiếc giỏ to', first='Hai lá cờ ở đầu dây phía cây sồi bay lên, một lá rơi vào giỏ',
               back='Sợi dây vẽ hai lần. Dây trên vừa mất lá số chín, một bước nhảy đi từ chỗ trống sang lá bên cạnh. Dây dưới mất thêm một lá, lại thêm một bước nhảy lùi', second='Cờ ở phía hải đăng bay khỏi dây, những lá phía cây sồi vẫn còn treo',
               ways='Dây cờ sau trận gió. Trên mỗi chỗ trống có một số màu đỏ, dưới mỗi lá còn treo có một số màu xanh', fish='Giáo sư Abel trên cầu tàu, lưỡi câu móc một lá cờ ướt', home='Sợi dây có những chiếc kẹp và các mẩu giấy ghi số từ 1 đến 9'),
}


def at(n):
    return X0 + STEP * (n - 1)


def flag(n, x, y, turn=0, k=1.0, peg=True):
    """Flag n hangs from (x, y)."""
    g = (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})"><path d="M-23 0 H23 V66 L0 54 L-23 66 Z" fill="{TINT[n % 3]}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
         f'<text x="0" y="42" font-size="34" font-weight="700" text-anchor="middle" fill="{INK}" font-family="Helvetica, Arial, Liberation Sans, sans-serif">{n}</text>')
    return g + (f'<rect x="-4" y="-9" width="8" height="18" rx="2" fill="{GOLD}" stroke="{DARK}" stroke-width="1.5"/>' if peg else '') + '</g>'


def line_of_flags(s, y, hang, gone=(), left=40, right=660, pale=False):
    """The line with the flags that hang. gone: the places that get an empty outline. pale: with the number that hung there."""
    assert not set(hang) & set(gone)
    s.line(left, y, right, y, '#7a5a2c', 4)
    for n in gone:
        s.path(f'M{at(n) - 23} {y} V{y + 66} L{at(n)} {y + 54} L{at(n) + 23} {y + 66} V{y}', stroke='#8a8a8a', width=2, opacity=0, extra='stroke-dasharray="5 5"')
        if pale:
            s.text(at(n), y + 42, str(n), size=34, bold=True, colour='#b9b2a2')
    for n in hang:
        s.add(flag(n, at(n), y))


def shore(height=430, ground=372):
    """The landing with the lighthouse at the left end and the oak at the right end, both near and high."""
    s = Sheet(700, height)
    s.rect(0, 0, 700, height, '#dff0f4')
    s.add(cloud(210, 38, .8), cloud(470, 50, .7))
    s.rect(0, ground - 74, 700, height, '#9dcbd8')
    waves(s, [(150, ground - 40), (290, ground - 54), (430, ground - 36), (540, ground - 52)])
    s.add(lighthouse(30, ground, 2.25), oak(668, ground, 2.25))
    s.rect(0, ground, 700, height - ground, WOOD)
    s.line(0, ground, 700, ground, DARK, 2)
    for x in range(20, 700, 60):
        s.line(x, ground + 1, x, height, DARK, 1.2)
    return s


def basket(x, y, k=1.0):
    """(x, y) is the middle of its base."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{DARK}" stroke-width="2.2" stroke-linejoin="round"><ellipse cy="-46" rx="36" ry="9" fill="#8d7434"/><path d="M-36 -46 L-27 0 H27 L36 -46 Q0 -32 -36 -46 Z" fill="#dcc177"/>'
            '<path d="M-33 -28 Q0 -18 33 -28 M-30 -14 Q0 -5 30 -14 M-18 -39 L-14 0 M0 -37 V0 M18 -39 L14 0" fill="none" stroke-width="1.4"/></g>')


def pegs(x, y, k, look):
    """Three pegs in the mouth of Farlo, who stands at (x, y)."""
    return (f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{DARK}" stroke-width="1.3" stroke-linejoin="round">'
            + ''.join(f'<path d="M0 -3 H19 V-.8 H6 V.8 H19 V3 H0 Z" fill="{GOLD}" transform="translate(11 {-113 + d}) rotate({turn})"/>' for d, turn in ((0, -24), (1, 4), (2, 32))) + '</g>')


def chair(s, x, side):
    """A chair from the side. side: 1 if its back is at the left."""
    for d in (f'M{x} 58 V286', f'M{x} 196 H{x + side * 62}', f'M{x + side * 62} 196 V286', f'M{x} 242 H{x + side * 62}'):
        s.path(d, stroke=DARK, width=13, opacity=0, extra='stroke-linecap="round"')
        s.path(d, stroke=WOOD, width=9, opacity=0, extra='stroke-linecap="round"')


def gust(s, places):
    """The wind, as curls."""
    for x, y, side in places:
        s.path(f'M{x} {y} h{70 * side} q{20 * side} -2 {18 * side} -16 q{-4 * side} -12 {-15 * side} -6', stroke='#fff', width=4, opacity=0, extra='stroke-linecap="round"')


def draw(lang, t, num):
    line, ground = 104, 372
    # 1: the line is full
    s = shore()
    line_of_flags(s, line, FLAGS)
    s.add(crate(530, ground, 1.05), guest('farlo', 553, ground - 48, .96, 1, 78), pegs(553, ground - 48, .96, 1))
    s.add(kit.person('oliver', 300, ground, 1.15, 1, -8), basket(322, ground - 86, 1.2), kit.person('alice', 190, ground, 1.15, 1), kit.cat(428, ground, 1.05, '#26241f'))
    s.save('01', lang, t['all'])

    # 2: two are off
    s = shore()
    line_of_flags(s, line, HANG_1)
    gust(s, [(604, 156, -1), (470, 226, -1), (604, 250, -1)])
    flying = {9: (462, 196, 30), 8: (338, 179, 8)}
    assert set(flying) == set(FIRST)
    for n, (x, y, turn) in flying.items():
        s.add(flag(n, x, y, turn, peg=False))
    s.add(crate(530, ground, 1.05), guest('farlo', 553, ground - 48, .96, -1, 40), pegs(553, ground - 48, .96, -1))
    s.add(kit.person('oliver', 300, ground, 1.15, 1, -8), basket(322, ground - 77, 1.2), kit.person('alice', 190, ground, 1.15, 1, 50), kit.cat(428, ground, 1.05, '#26241f'))
    s.save('02', lang, t['first'])

    # 3: two steps back, one line for each
    s = Sheet(700, 350)
    s.rect(0, 0, 700, 350, CREAM)
    for k, (a, b) in enumerate(zip([9, *BACK_1], BACK_1, strict=False)):
        y = 76 + 168 * k
        hang = [n for n in FLAGS if n <= b]
        assert hang[-1] == b                                                               # the jump lands on the last flag that still hangs
        line_of_flags(s, y, hang, [n for n in FLAGS if n > b], 24, 676, pale=True)
        jump(s, at(a) - 2, at(b) + 10, y - 14, 34)
    s.line(40, 168, 660, 168, '#d8cfb8', 2)
    s.save('03', lang, t['back'])

    # 4: six are off
    s = shore()
    line_of_flags(s, line, HANG_2)
    gust(s, [(70, 190, 1), (250, 200, 1), (60, 300, 1)])
    flying = {1: (118, 132, -30), 2: (202, 118, -18), 3: (282, 124, -35), 4: (336, 210, -14), 5: (380, 122, -22), 6: (424, 214, -40)}
    assert set(flying) == set(SECOND)
    for n, (x, y, turn) in flying.items():
        s.add(flag(n, x, y, turn, peg=False))
    s.add(crate(530, ground, 1.05), guest('farlo', 553, ground - 48, .96, -1, 20), pegs(553, ground - 48, .96, -1))
    s.add(kit.person('oliver', 300, ground, 1.15, 1, -8), basket(342, ground - 52, 1.15), kit.person('alice', 190, ground, 1.15, 1, 40), kit.cat(428, ground, 1.05, '#26241f'))
    s.save('04', lang, t['second'])

    # 5: a word for each flag that is gone, or a word for each flag that still hangs
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, CREAM)
    y = 92
    line_of_flags(s, y, HANG_2, SECOND, 24, 676)
    for n, left in zip(SECOND, BACK_2, strict=True):
        s.dot(at(n), y - 46, '#fbe3d6', 25)
        s.text(at(n), y - 34, str(left), size=34, bold=True, colour=RUST)
    for i, n in enumerate(HANG_2):
        s.dot(at(n), y + 108, '#d9e6f5', 25)
        s.text(at(n), y + 120, str(i + 1), size=34, bold=True, colour=BLUE)
    assert len(HANG_2) == BACK_2[-1] == 3
    s.save('05', lang, t['ways'])

    # 6: the catch of the day
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#fdeccb')
    s.dot(610, 118, '#f6b65c', 44)
    s.rect(0, 196, 700, 204, '#9dcbd8')
    waves(s, [(470, 240), (600, 262), (500, 330), (630, 352), (440, 372)], 2.6)
    s.rect(0, 302, 400, 20, WOOD)
    s.line(0, 302, 400, 302, DARK, 2.5)
    for x in (40, 160, 280, 384):
        s.rect(x - 8, 322, 16, 78, DARK)
    s.add(kit.person('abel', 330, 302, 1.35, 1, 12), kit.person('alice', 130, 302, 1.35, 1, 20), bucket(232, 302, 1))
    s.line(394, 158, 500, 62, DARK, 5)
    s.line(500, 62, 500, 136, INK, 1.6)
    s.path('M500 136 v12 q-2 12 -12 8', stroke=INK, width=2.4, opacity=0)
    s.add(flag(6, 500, 142, 8, 1.35, peg=False))
    for x, y in ((478, 236), (504, 246), (524, 232)):
        s.path(f'M{x} {y} q-6 10 0 13 q6 -3 0 -13 Z', fill='#5fa3bb')
    s.add(kit.cat(54, 302, 1.3, '#26241f'))
    s.save('06', lang, t['fish'])

    # 7: now you
    s = Sheet(700, 310)
    s.rect(0, 0, 700, 310, '#fbf3e2')
    s.rect(0, 262, 700, 48, '#ecd2a8')
    chair(s, 34, 1)
    chair(s, 666, -1)
    s.line(34, 92, 666, 92, '#7a5a2c', 4)
    for n in FLAGS:
        s.rect(at(n) - 22, 92, 44, 60, '#fff', INK, 2)
        s.text(at(n), 142, str(n), size=32, bold=True)
        s.rect(at(n) - 6, 74, 12, 32, GOLD, DARK, 1.8, r=2)
        s.line(at(n), 76, at(n), 104, DARK, 1.2)
    s.save('07', lang, t['home'])


both(draw, TEXT)
