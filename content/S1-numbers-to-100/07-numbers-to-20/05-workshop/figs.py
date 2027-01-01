"""The pictures of the workshop of S1 7. Each puzzle is data, and the answers of the text are asserted here.

The program also computes who is favoured in the game "Carla's ferry": with two people on board at the start, each player wins almost exactly half of the games.
"""
import sys
from pathlib import Path

from landing import DARK, INK, ferry, jetty, rope
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from quay import bow, closed_box, dish, frame, lemon, paper_person, pear, peg, posts, sea_side, seats, table, two_plates, water  # noqa: E402

FIRST, SECOND = 7, 5                                                              # the start of the play
READ = {'a': 12, 'b': 16, 'c': 19}
LOST = (12, 15, 17, 20)
TWINS = 8
PAIRS = {'a': (10, 3), 'b': (9, 4), 'c': (7, 7), 'd': (8, 5)}
RIBBONS = {'a': (10, 5, 3), 'b': (10, 2, 4), 'c': (10, 6, 6)}                     # in the box, beside it, plates
assert [k for k, (a, b) in PAIRS.items() if a + b != 13] == ['c']
assert [k for k, (_, b, w) in RIBBONS.items() if w > b] == ['b']
assert [a + b - w for a, b, w in RIBBONS.values()] == [12, 8, 10]
assert [n for n in range(11, 20) if n - 10 == 10 - (n - 10)] == [15]              # as many people as free seats
assert [n for n in range(21) if 13 < n < 16 and n != 15] == [14]
ABOARD, SLIP = 7, 8
BESIDE, WANTED = 5, 7                                                             # the game with the bow
assert (10 - ABOARD, ABOARD + SLIP - 10) == (3, 5)
assert [n for n in range(4, 10) if n <= BESIDE] == [4, 5] and {n: 10 + BESIDE - n for n in (7, 9)} == {7: 8, 9: 6} and max(range(4, 10)) < 10


def chance(start, goal=3, slips=range(4, 10)):
    """The chance of the player who begins, if `start` people sit in the ferry at the start and `goal` lemons win."""
    value = {}
    for lemons in range(2 * goal - 2, -1, -1):
        level = [(a, m, lemons - m) for a in range(10) for m in range(goal) if 0 <= lemons - m < goal]
        now = dict.fromkeys(level, .5)
        for _ in range(200):
            now = {(a, m, o): sum((1 if m + 1 == goal else 1 - value[a + r - 10, o, m + 1]) if a + r >= 10 else 1 - now[a + r, o, m] for r in slips) / 6 for a, m, o in level}
        value |= now
    return value[start, 0, 0]


assert abs(chance(2) - .5) < .002 and .34 < chance(0) < .36

TEXT = {
    'en': dict(play='Two ferries one above the other: seven people sit in the first, five in the second', make='A strip of paper is folded in the middle and stands; beside it a paper ferry with six standing paper people', game='A hat with slips of paper, one slip with the number 8 in front of it, five lemons, and two paper ferries: seven paper people stand on the first, and the second is empty',
               bow='A closed box with ten things and a bow, five clothes pegs beside it, and a slip of paper with the number 7',
               read='Three pairs of paper ferries: ten and two, ten and six, ten and nine', lost='The jetty with the posts 10 to 20; four posts have no number, and the plates 17, 12, 20 and 15 lie below', twins='Two ferries with eight people each; each person has a twin with the same hat in the other ferry',
               odd='Four pairs of paper ferries: ten and three, nine and four, seven and seven, eight and five', boxes='Three closed boxes of ten pears: five pears beside the first and three plates, two beside the second and four plates, six beside the third and six plates'),
    'vi': dict(play='Hai con đò, đò trước ở trên, đò sau ở dưới: đò trước có bảy người, đò sau có năm người', make='Một mảnh giấy gấp đôi và đứng được; bên cạnh là con đò giấy có sáu người giấy đang đứng', game='Một chiếc mũ đựng các mảnh giấy, trước mũ có mảnh ghi số 8, năm quả chanh và hai con đò giấy: đò trước có bảy người giấy, đò sau chưa có ai',
               bow='Một chiếc hộp đựng mười thứ, đậy kín và thắt nơ, bên cạnh có năm cái kẹp quần áo và mảnh giấy ghi số 7',
               read='Ba cặp đò giấy: mười với hai, mười với sáu, mười với chín', lost='Cầu tàu từ cột 10 đến cột 20; bốn cột mất số, bốn tấm biển 17, 12, 20 và 15 nằm phía dưới', twins='Hai con đò, mỗi đò tám người; ai cũng có một người sinh đôi đội mũ giống hệt ở đò bên kia',
               odd='Bốn cặp đò giấy: mười với ba, chín với bốn, bảy với bảy, tám với năm', boxes='Ba hộp lê đóng kín, mỗi hộp mười quả: hộp đầu có năm quả bên ngoài và ba cái đĩa, hộp thứ hai có hai quả và bốn cái đĩa, hộp cuối có sáu quả và sáu cái đĩa'),
}
RED, BLUE = '#cf4a3c', '#3f78b5'


def round_hat(x, y, c, r=10):
    mark = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * .36:.1f}" fill="#fff"/>' if c == RED else f'<path d="M{x - r * .5:.1f} {y:.1f} h{r:.1f} M{x:.1f} {y - r * .5:.1f} v{r:.1f}" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/>'
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="1.5"/>{mark}'


def pair(s, x, y, size, first, second, gap=22):
    """Two paper ferries side by side; the people of the second have another colour and another sign."""
    frame(s, x, y, size, first, lambda a, b, i: round_hat(a, b, RED, size * .33))
    frame(s, x + 5 * size + gap, y, size, second, lambda a, b, i: round_hat(a, b, BLUE, size * .33))


def slip(x, y, words, turn=0, k=1.0):
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({k})"><rect x="-26" y="-32" width="52" height="64" rx="3" fill="#fff" stroke="{INK}" stroke-width="2"/><text y="15" font-size="42" font-weight="600" text-anchor="middle" fill="{INK}">{words}</text></g>'


def draw(lang, t, num):
    # 1: the play
    s = Sheet(480, 420)
    water(s)
    rope(s, 'M240 196 V226', .8)
    for y, n, kind in ((14, FIRST, 1), (216, SECOND, 8)):
        ferry(s, 52, y, 1.14, range(1, n + 1), lambda a, b, k, i, kind=kind: round_hat(a, b, RED if kind == 1 else BLUE, 19))
    s.save('01', lang, t['play'])

    # 2: the thing to make
    s = Sheet(700, 300)
    table(s)
    s.rect(50, 84, 44, 140, '#fff', INK, 2)
    s.line(50, 154, 94, 154, INK, 2, '7 6')
    for x in (116, 212):
        s.arrow(x, 154, x + 34, 154, DARK, 4)
    s.add(f'<g stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M158 118 L196 104 L202 176 L164 186 Z" fill="#d9d2c0"/><path d="M158 118 L150 196 H194 L198 120 Z" fill="#fff"/></g>')
    s.add(paper_person(284, 196, 1.1, 1))
    frame(s, 356, 62, 60, 6, lambda a, b, i: paper_person(a - 3, b + 27, .66, i))
    s.save('02', lang, t['make'])

    # 3: the game
    s = Sheet(700, 400)
    table(s)
    s.add(f'<g transform="translate(150 196)" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"><ellipse cy="-62" rx="62" ry="17" fill="#2e3a40"/>' + ''.join(f'<path d="M{x} -58 L{x - 6} -98 L{x + 24} -102 L{x + 30} -58 Z" fill="#fff"/>' for x in (-44, -14, 14)) + '<path d="M-62 -62 Q-58 -10 -54 10 Q0 32 54 10 Q58 -10 62 -62 Q0 -28 -62 -62 Z" fill="#5f8f5b"/><path d="M-57 -14 Q0 14 57 -14" fill="none" stroke="#fff" stroke-width="6"/></g>')
    s.add(slip(258, 216, str(SLIP), 8))
    for y, n in ((44, ABOARD), (190, 0)):
        frame(s, 330, y, 62, n, lambda a, b, i: paper_person(a - 3, b + 27, .68, i))
    for i in range(5):
        s.add(lemon(190 + 72 * i, 346 + (8, 0, 10, 2, 6)[i], .8, (-14, 10, -6, 16, -20)[i]))
    s.save('03', lang, t['game'])

    # 4: does the bow stay?
    s = Sheet(700, 320)
    table(s)
    s.add(closed_box(96, 250, 220, 106), bow(206, 120, 1.05), slip(600, 150, str(WANTED), 8, 1.2))
    for i in range(BESIDE):
        s.add(peg(372 + 36 * i, 216 + (0, 6, -4, 5, 0)[i], 1, ('#cf4a3c', '#3f78b5', '#edc03e', '#5f8f5b', '#8161ab')[i], (-5, 4, -3, 6, -4)[i]))
    s.save('04', lang, t['bow'])

    # 5: read the ferries
    s = Sheet(700, 330)
    for i, (name, n) in enumerate(READ.items()):
        y = 14 + 106 * i
        s.text(40, y + 52, name, size=30, bold=True)
        pair(s, 86, y, 43, 10, n - 10)
        s.rect(586, y + 8, 92, 70, '#3f4a4d', DARK, 5, r=5)
        s.text(632, y + 56, '?', colour='#fffdf7', size=40, bold=True)
    s.save('05', lang, t['read'])

    # 6: the lost plates
    s = Sheet(700, 300)
    sea_side(s, 86)
    at = jetty(s, 40 - 62 * 10, 72, 62, 20, labels={10}, size=25, shore=False)
    posts(s, at, 72, [n for n in range(11, 20) if n not in LOST], 25)
    for x, n, a in zip((130, 276, 420, 566), (17, 12, 20, 15), (-7, 5, -4, 8), strict=True):
        s.add(two_plates(x, 234, n, .8, a))
    s.save('06', lang, t['lost'])

    # 7: twins
    s = Sheet(700, 210)
    water(s)
    numbers = {i: i + 5 for i in range(1, TWINS + 1)}
    for x in (18, 364):
        ferry(s, x, 20, .97, numbers, seats(numbers))
    s.save('07', lang, t['twins'])

    # 8: the odd one
    s = Sheet(700, 440)
    for i, (name, (a, b)) in enumerate(PAIRS.items()):
        y = 14 + 107 * i
        s.text(60, y + 54, name, size=30, bold=True)
        pair(s, 120, y, 45, a, b, 40)
    s.save('08', lang, t['odd'])

    # 9: three boxes
    s = Sheet(700, 480)
    for i, (name, (ten, beside, plates)) in enumerate(RIBBONS.items()):
        y = 142 + 158 * i
        if i:
            s.line(20, y - 126, 680, y - 126, '#cbbf9f', 2)
        s.text(30, y - 40, name, size=30, bold=True)
        s.add(closed_box(62, y, 128, 66, words=str(ten)), bow(126, y - 78, .6))
        for j in range(beside):
            s.add(pear(232 + 38 * j, y, .78, 0, ('#b9c94f', '#d9b23c')[j % 2]))
        for j in range(plates):
            s.add(dish(504 + 72 * (j % 3), y - 10 - 44 * (1 - j // 3) + (22 if plates < 4 else 0), .7))
    s.save('09', lang, t['boxes'])


both(draw, TEXT)
