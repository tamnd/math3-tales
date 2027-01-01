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
               back='Jumps go back from flag nine along the line, and empty outlines show where flags hung', second='Flags fly off the line at the lighthouse, and the others hang on at the oak tree',
               ways='Above the line a row of jumps goes back from nine, and below it a row of jumps goes on to nine', fish='Professor Abel on the landing with a wet flag on his hook', home='A string with pegs, and the numbers 1 to 9 on slips of paper',
               words=('eight', 'seven')),
    'vi': dict(all='Chín lá cờ ghi số từ 1 đến 9 treo trên dây, từ ngọn hải đăng đến cây sồi. Chú Farlo đứng trên thùng gỗ, Oliver ôm chiếc giỏ to', first='Hai lá cờ ở đầu dây phía cây sồi bay lên, một lá rơi vào giỏ',
               back='Những bước nhảy lùi từ lá cờ số chín, chỗ cờ đã mất chỉ còn nét đứt', second='Cờ ở phía hải đăng bay khỏi dây, những lá phía cây sồi vẫn còn treo',
               ways='Phía trên dây là các bước nhảy lùi từ chín, phía dưới là các bước nhảy tiến tới chín', fish='Giáo sư Abel trên cầu tàu, lưỡi câu móc một lá cờ ướt', home='Sợi dây có những chiếc kẹp và các mẩu giấy ghi số từ 1 đến 9',
               words=('tám', 'bảy')),
}


def at(n):
    return X0 + STEP * (n - 1)


def flag(n, x, y, turn=0, k=1.0, peg=True):
    """Flag n hangs from (x, y)."""
    g = (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})"><path d="M-23 0 H23 V66 L0 54 L-23 66 Z" fill="{TINT[n % 3]}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
         f'<text x="0" y="42" font-size="34" font-weight="700" text-anchor="middle" fill="{INK}" font-family="Helvetica, Arial, Liberation Sans, sans-serif">{n}</text>')
    return g + (f'<rect x="-4" y="-9" width="8" height="18" rx="2" fill="{GOLD}" stroke="{DARK}" stroke-width="1.5"/>' if peg else '') + '</g>'


def line_of_flags(s, y, hang, gone=(), left=40, right=660):
    """The line with the flags that hang. gone: the places that get an empty outline."""
    assert not set(hang) & set(gone)
    s.line(left, y, right, y, '#7a5a2c', 4)
    for n in gone:
        s.path(f'M{at(n) - 23} {y} V{y + 66} L{at(n)} {y + 54} L{at(n) + 23} {y + 66} V{y}', stroke='#8a8a8a', width=2, opacity=0, extra='stroke-dasharray="5 5"')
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


def gust(s, places):
    """The wind, as curls."""
    for x, y, side in places:
        s.path(f'M{x} {y} h{70 * side} q{20 * side} -2 {18 * side} -16 q{-4 * side} -12 {-15 * side} -6', stroke='#fff', width=4, opacity=0, extra='stroke-linecap="round"')


def draw(lang, t, num):
    line, ground = 104, 372
    # 1: the line is full
    s = shore()
    line_of_flags(s, line, FLAGS)
    s.add(crate(530, ground, 1.05), guest('farlo', 553, ground - 48, .96, 1, 78))
    s.add(kit.person('oliver', 300, ground, 1.15, 1, -8), basket(322, ground - 86, 1.2), kit.person('alice', 190, ground, 1.15, 1), kit.cat(428, ground, 1.05, '#26241f'))
    s.save('01', lang, t['all'])

    # 2: two are off
    s = shore()
    line_of_flags(s, line, HANG_1)
    gust(s, [(604, 156, -1), (470, 226, -1), (604, 250, -1)])
    flying = {9: (462, 196, 30), 8: (350, 160, 16)}
    assert set(flying) == set(FIRST)
    for n, (x, y, turn) in flying.items():
        s.add(flag(n, x, y, turn, peg=False))
    s.add(crate(530, ground, 1.05), guest('farlo', 553, ground - 48, .96, -1, 40))
    s.add(kit.person('oliver', 300, ground, 1.15, 1, -8), basket(322, ground - 86, 1.2), kit.person('alice', 190, ground, 1.15, 1, 50), kit.cat(428, ground, 1.05, '#26241f'))
    s.save('02', lang, t['first'])

    # 3: the jumps back
    s = Sheet(700, 230)
    s.rect(0, 0, 700, 230, CREAM)
    y = 128
    line_of_flags(s, y, HANG_1, FIRST, 24, 676)
    for a, b, word in zip([9, *BACK_1], BACK_1, t['words'], strict=False):
        jump(s, at(a) - 4, at(b) + 6, y - 14, 30)
        s.text((at(a) + at(b)) / 2 + (12 if a == 9 else -12), y - 62, word, size=24, bold=True, colour=RUST)
    s.save('03', lang, t['back'])

    # 4: six are off
    s = shore()
    line_of_flags(s, line, HANG_2)
    gust(s, [(70, 190, 1), (250, 200, 1), (60, 300, 1)])
    flying = {1: (118, 132, -30), 2: (202, 118, -18), 3: (282, 124, -35), 4: (336, 210, -14), 5: (380, 122, -22), 6: (424, 214, -40)}
    assert set(flying) == set(SECOND)
    for n, (x, y, turn) in flying.items():
        s.add(flag(n, x, y, turn, peg=False))
    s.add(crate(530, ground, 1.05), guest('farlo', 553, ground - 48, .96, -1, 20))
    s.add(kit.person('oliver', 300, ground, 1.15, 1, -8), basket(342, ground - 52, 1.15), kit.person('alice', 190, ground, 1.15, 1, 40), kit.cat(428, ground, 1.05, '#26241f'))
    s.save('04', lang, t['second'])

    # 5: six jumps back, or three jumps on
    s = Sheet(700, 320)
    s.rect(0, 0, 700, 320, CREAM)
    y = 128
    line_of_flags(s, y, HANG_2, SECOND, 24, 676)
    for a, b in zip([9, *BACK_2], BACK_2, strict=False):
        jump(s, at(a) - 4, at(b) + 6, y - 14, 30)
        s.text((at(a) + at(b)) / 2, y - 62, str(b), size=26, bold=True, colour=RUST)
    for a, b in ((6, 7), (7, 8), (8, 9)):
        x1, x2, low = at(a) + 4, at(b) - 6, y + 80
        s.path(f'M{x1} {low} Q{(x1 + x2) / 2} {low + 60} {x2 - 3} {low + 6}', stroke=BLUE, width=3.6, opacity=0, extra='stroke-linecap="round" stroke-dasharray="1 7.5"')
        s.poly([(x2, low), (x2 - 14, low + 9), (x2 - 3, low + 17)], fill=BLUE, stroke=CREAM, width=1.5)
        s.text((at(a) + at(b)) / 2, low + 64, str(b), size=26, bold=True, colour=BLUE)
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
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#fbf3e2')
    for x in (34, 666):
        s.rect(x - 12, 52, 24, 198, WOOD, DARK, 2)
        s.rect(x - 18, 40, 36, 14, WOOD, DARK, 2)
    s.line(34, 92, 666, 92, '#7a5a2c', 4)
    for n in FLAGS:
        s.rect(at(n) - 22, 92, 44, 60, '#fff', INK, 2)
        s.text(at(n), 142, str(n), size=32, bold=True)
        s.rect(at(n) - 6, 74, 12, 32, GOLD, DARK, 1.8, r=2)
        s.line(at(n), 76, at(n), 104, DARK, 1.2)
    s.add('<ellipse cx="350" cy="214" rx="70" ry="18" fill="#dcb98a"/><ellipse cx="350" cy="208" rx="70" ry="18" fill="#ecd2a8"/><ellipse cx="350" cy="208" rx="52" ry="11" fill="#dcb98a"/>')
    s.save('07', lang, t['home'])


both(draw, TEXT)
