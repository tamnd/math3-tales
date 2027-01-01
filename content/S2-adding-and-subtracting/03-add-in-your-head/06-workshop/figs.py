"""The pictures of the workshop of S2 chapter 3: an evening and two mornings with Jonas's baskets, the still picture of the play, the cards, the bead string, the puzzles and the next door."""
import sys
from pathlib import Path

import kit
from lane import CREAM, GOLD, INK, RED, RUST, apple, basket, open_line
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from orchard import board, crate, flats, grass, grove, hops, jonas, on_mark, peg, table_top, tag, thumb  # noqa: E402

NIGHTS = ((50, 50), (49, 51), (48, 52))
assert all(a + b == 100 for a, b in NIGHTS) and 47 + 53 == 100
PLAY = (27, 8)                                           # the first task of play.js, and the task for the table
assert 27 + 8 == 30 + 5 == 25 + 10 == 35
CARDS = ((35, 65), (30, 70), (20, 80), (10, 90), (40, 60), (50, 50), (15, 85), (25, 75))
assert all(a + b == 100 for a, b in CARDS) and len(CARDS) == 8
UP = (35, 75)                                            # the two open cards: 110, and not 100
assert sum(UP) == 110
BEADS, SHOWN = 40, 27
assert 28 + 6 == 30 + 4 == 34
START, MORE, KNOWN = 67, 25, (3, 20)
assert MORE - sum(KNOWN) == 2 and START + MORE == 92
assert 2 + 20 + 5 == 65 - 38 == 27
assert 370 // 10 + 6 == 43
THREE = (25, 38, 75)
assert sum(THREE) == 138 and 25 + 75 == 100
NEAR = (18, 9, 19, 29)
assert sum(NEAR) == 20 + 10 + 20 + 30 - 5 == 75
FIVE = (38, 47, 55, 61, 66)
PAIRS = sorted((abs(a + b - 100), a, b) for i, a in enumerate(FIVE) for b in FIVE[i + 1:])
assert PAIRS[0] == (1, 38, 61) and PAIRS[1][0] == 2
assert 700 // 10 - 2 == 68
TREES = ((60, .95), (640, 1.0))

TEXT = {
    'en': dict(nights='One evening and the two mornings after it, one above the other: the labels on the round and the tall basket say 50 and 50, then 49 and 51, then 48 and 52; a black cat looks out of the round basket, between the apples', days=('in the evening', 'one night later', 'two nights later'),
               play='In the round basket lie 27 red apples in tens, in the tall one 8 yellow apples', cards='Sixteen cards in four rows, face down; two of them are open and show 35 and 75',
               beads='A string with forty beads, ten red, ten white, ten red, ten white; a clothes peg sits in a gap behind a bead in the third ten', room='Three small baskets: two are full, the third has two free places; beside them lie six yellow apples',
               line='A green frog on the open line: from 67 a hop of 3 and a hop of 20, and then a hop with a question mark to a place with a question mark', slip='From 38 to 65 there are hops of 2, 20 and 5, and Oliver stands on 65 and calls', board='The board with a thumb on the 0, so that one reads 37; below it stand six small baskets with yellow apples',
               three='Three round baskets with the numbers 25, 38 and 75', four='Apples in small baskets of ten, in four groups with the numbers 18, 9, 19 and 29; the last small basket of each group has one or two empty places', five='Five cards with the numbers 38, 47, 55, 61 and 66', door='Two large boards with the numbers 368 and 274, and between them Jonas with his two baskets and one eye open'),
    'vi': dict(nights='Một buổi tối và hai buổi sáng sau đó, từ trên xuống: nhãn trên giỏ tròn và giỏ cao ghi 50 và 50, rồi 49 và 51, rồi 48 và 52; một con mèo đen ló đầu ra giữa đám táo trong giỏ tròn', days=('buổi tối', 'sau một đêm', 'sau hai đêm'),
               play='Giỏ tròn có 27 quả táo đỏ xếp thành từng chục, giỏ cao có 8 quả táo vàng', cards='Mười sáu lá bài úp thành bốn hàng; hai lá đã lật, ghi 35 và 75',
               beads='Chuỗi bốn mươi hạt: mười hạt đỏ, mười hạt trắng, mười hạt đỏ, mười hạt trắng; một cái kẹp cặp vào khoảng dây trống, sau một hạt ở chục thứ ba', room='Ba giỏ nhỏ: hai giỏ đầy, giỏ thứ ba còn hai chỗ trống; bên cạnh có sáu quả táo vàng',
               line='Chú ếch xanh trên đường kẻ trống: từ 67 nhảy 3, nhảy 20, rồi một lần nhảy có dấu hỏi đến một chỗ có dấu hỏi', slip='Từ 38 đến 65 có các bước nhảy 2, 20 và 5, Oliver đứng ở số 65 và đang hô', board='Tấm bảng có ngón cái đè lên số 0 nên đọc thành 37; phía dưới có sáu giỏ nhỏ đựng táo vàng',
               three='Ba giỏ tròn ghi 25, 38 và 75', four='Táo xếp trong các giỏ nhỏ, mỗi giỏ mười chỗ, thành bốn nhóm ghi 18, 9, 19 và 29; giỏ cuối của mỗi nhóm còn một hoặc hai chỗ trống', five='Năm lá bài ghi 38, 47, 55, 61 và 66', door='Hai tấm bảng to ghi 368 và 274, bác Jonas đeo hai giỏ đứng ở giữa, mở hé một mắt'),
}


def card(s, x, y, word='', w=104, h=74):
    s.rect(x, y, w, h, '#fffdf7' if word != '' else '#5f97c9', INK, 2.4, r=8)
    if word != '':
        s.text(x + w / 2, y + h / 2 + 15, word, size=42, bold=True)
    else:
        s.add(apple(x + w / 2, y + h / 2, 1.1, '#dfeaf4'))


def frog(x, y, k=1.0):
    """A toy frog that looks to the right; (x, y) is the ground under its middle."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="#2f5d2a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">'
            '<path d="M-20 0 Q-26 -14 -12 -20 Q0 -32 14 -27 Q24 -22 16 -13 Q10 -8 10 0 Z" fill="#6fae4a"/>'
            '<path d="M-20 0 Q-16 -14 -6 -9 Q-2 -4 -4 0 Z" fill="#8cc665"/><circle cx="9" cy="-29" r="5" fill="#fffdf7"/>'
            f'<circle cx="10.5" cy="-29" r="2" fill="{INK}" stroke="none"/><path d="M8 -18 Q14 -16 18 -20" fill="none"/></g>')


def draw(lang, t, num):
    s = Sheet(700, 420)
    for i, (a, b) in enumerate(NIGHTS):
        y = 8 + 137 * i
        s.rect(8, y, 684, 130, '#dce8c4', r=14)
        s.text(28, y + 36, t['days'][i], size=24, bold=True, at='start')
        s.add(kit.cat(384, y + 84, 1.15, '#26241f', 1), *(apple(x, y + 46, 1.0) for x in (320, 344)), apple(410, y + 47, .95))
        s.add(basket(360, y + 120, .74, 'round', label=a), basket(560, y + 120, .62, 'tall', label=b, heaped=2, colour=GOLD))
    s.save('01', lang, t['nights'])

    s = Sheet(700, 236)
    grass(s, False)
    s.add(basket(130, 110, .62, 'round', label=PLAY[0]), basket(560, 128, .62, 'tall', label=PLAY[1]))
    flats(s, 24, 138, PLAY[0], .74, 3, 0, (8, 6))
    for i in range(PLAY[1]):
        s.add(apple(480 + 40 * (i % 5), 170 + 42 * (i // 5), 1.1, GOLD))
    s.line(440, 20, 440, 216, '#a9c286', 4, '9 9')
    s.save('02', lang, t['play'])

    s = Sheet(560, 372)
    table_top(s)
    for i in range(16):
        card(s, 48 + 120 * (i % 4), 22 + 84 * (i // 4), {5: UP[0], 14: UP[1]}.get(i, ''))
    s.save('03', lang, t['cards'])

    s = Sheet(700, 170)
    table_top(s)
    at = lambda i: 9 + 15.3 * i + (54 if i > SHOWN else 0)                       # noqa: E731
    s.line(4, 80, 696, 80, INK, 3)
    for x in (8, 692):
        s.add(f'<circle cx="{x}" cy="80" r="6" fill="{INK}"/>')
    for i in range(1, BEADS + 1):
        s.add(f'<circle cx="{at(i):.1f}" cy="80" r="7.6" fill="{RED if (i - 1) // 10 % 2 == 0 else CREAM}" stroke="{INK}" stroke-width="1.8"/>')
    s.add(peg((at(SHOWN) + at(SHOWN + 1)) / 2, 96, 1.15))
    s.save('04', lang, t['beads'])

    s = Sheet(700, 210)
    grass(s, False)
    flats(s, 22, 22, 28, .92, 3, 0, (12, 8))
    for i in range(6):
        s.add(apple(170 + 62 * i, 158, 1.4, GOLD))
    s.save('05', lang, t['room'])

    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#ecdcb4', r=16)
    at = open_line(s, 70, 170, 560, 66, 93.5, {67: 67, 70: '', 90: '', 92: ''}, 30, False)
    s.add(frog(at(67), 169, 1.1))
    hops(s, at, [67, 70, 90, 92], 170, RUST, words=['3', '20', '?'])
    tag(s, at(92) + 6, 212, '?', 30)
    s.save('06', lang, t['line'])

    s = Sheet(700, 330)
    grove(s, 110, TREES)
    at = open_line(s, 70, 250, 560, 34, 70, {38: 38, 40: '', 60: '', 65: 65}, 30)
    s.add(on_mark('oliver', at(65), 250, 1.25, 1, -88, 'oh'))
    hops(s, at, [38, 40, 60, 65], 250, RUST)
    s.save('07', lang, t['slip'])

    s = Sheet(700, 228)
    grass(s, False)
    place = board(s, 190, 22, '370')
    thumb(s, *place[-1], 1.0, 1, 712 - place[-1][0])
    flats(s, 46, 160, 60, .62, 6, 60, (2, 0))
    s.save('08', lang, t['board'])

    s = Sheet(700, 210)
    grass(s, False)
    for i, n in enumerate(THREE):
        s.add(basket(122 + 228 * i, 192, 1.1, 'round', label=n, heaped=3))
    s.save('09', lang, t['three'])

    s = Sheet(700, 256)
    grass(s, False)
    for x, y, n in zip((14, 290, 14, 290), (10, 10, 132, 132), NEAR, strict=True):
        tens = -(-n // 10)
        s.rect(x, y, 16 + 118 * tens + (tens == 1) * 4, 114, '#fffaf0', '#a9c286', 2.4, r=12)
        s.text(x + 14, y + 36, n, size=32, bold=True, at='start')
        flats(s, x + 10, y + 50, n, .68, 3, 0, (8, 0))
    s.save('10', lang, t['four'])

    s = Sheet(700, 150)
    table_top(s)
    for i, n in enumerate(FIVE):
        card(s, 24 + 133 * i, 34, n, 118, 84)
    s.save('11', lang, t['five'])

    s = Sheet(700, 360)
    grove(s, 120, TREES)
    for x, n in ((14, 368), (486, 274)):
        crate(s, x + 10, 280)
        board(s, x, 172, str(n), 200, 110, 76)
    s.add(jonas(346, 340, 1.2, eyes='peep'))
    s.save('12', lang, t['door'])


both(draw, TEXT)
