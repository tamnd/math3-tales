"""The pictures of the workshop of S2 chapter 3: an evening and two mornings with Jonas's baskets, the still picture of the play, the cards, the bead string, the puzzles and the next door."""
import sys
from pathlib import Path

import kit
from lane import CREAM, GOLD, INK, RED, RUST, apple, basket, open_line
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from orchard import board, flats, grass, grove, hops, jonas, peg, table_top, tag, thumb  # noqa: E402

NIGHTS = ((50, 50), (49, 51), (48, 52))
assert all(a + b == 100 for a, b in NIGHTS) and 47 + 53 == 100
PLAY = (47, 8)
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
    'en': dict(nights='One evening and the two mornings after it, one above the other: the labels on the round and the tall basket say 50 and 50, then 49 and 51, then 48 and 52; the cat sleeps in the round basket', days=('in the evening', 'one night later', 'two nights later'),
               play='In the round basket lie 47 red apples in tens, in the tall one 8 yellow apples', cards='Sixteen cards in four rows, face down; two of them are open and show 35 and 75',
               beads='A string with forty beads, ten red, ten white, ten red, ten white; a clothes peg sits behind a bead in the third ten', room='Three small baskets: two are full, the third has two free places; beside them lie six yellow apples',
               line='The open line: from 67 a hop of 3 and a hop of 20, and then a hop with a question mark to a place with a question mark', slip='From 38 to 65 there are hops of 2, 20 and 5, and Oliver stands on 65', board='The board with a thumb on the 0, so that one reads 37; below it stand six small baskets with yellow apples',
               three='Three round baskets with the numbers 25, 38 and 75', five='Five cards with the numbers 38, 47, 55, 61 and 66', door='Two large boards with the numbers 368 and 274, and between them Jonas with his two baskets'),
    'vi': dict(nights='Một buổi tối và hai buổi sáng sau đó, từ trên xuống: nhãn trên giỏ tròn và giỏ cao ghi 50 và 50, rồi 49 và 51, rồi 48 và 52; con mèo ngủ trong giỏ tròn', days=('buổi tối', 'sau một đêm', 'sau hai đêm'),
               play='Giỏ tròn có 47 quả táo đỏ xếp thành từng chục, giỏ cao có 8 quả táo vàng', cards='Mười sáu lá bài úp thành bốn hàng; hai lá đã lật, ghi 35 và 75',
               beads='Chuỗi bốn mươi hạt: mười hạt đỏ, mười hạt trắng, mười hạt đỏ, mười hạt trắng; một cái kẹp cặp sau một hạt ở chục thứ ba', room='Ba giỏ nhỏ: hai giỏ đầy, giỏ thứ ba còn hai chỗ trống; bên cạnh có sáu quả táo vàng',
               line='Đường kẻ trống: từ 67 nhảy 3, nhảy 20, rồi một bước nhảy có dấu hỏi đến một chỗ có dấu hỏi', slip='Từ 38 đến 65 có các bước nhảy 2, 20 và 5, Oliver đứng ở số 65', board='Tấm bảng có ngón cái đè lên số 0 nên đọc thành 37; phía dưới có sáu giỏ nhỏ đựng táo vàng',
               three='Ba giỏ tròn ghi 25, 38 và 75', five='Năm lá bài ghi 38, 47, 55, 61 và 66', door='Hai tấm bảng to ghi 368 và 274, bác Jonas đeo hai giỏ đứng ở giữa'),
}


def card(s, x, y, word='', w=104, h=74):
    s.rect(x, y, w, h, '#fffdf7' if word != '' else '#5f97c9', INK, 2.4, r=8)
    if word != '':
        s.text(x + w / 2, y + h / 2 + 15, word, size=42, bold=True)
    else:
        s.add(apple(x + w / 2, y + h / 2, 1.1, '#dfeaf4'))


def draw(lang, t, num):
    s = Sheet(700, 420)
    for i, (a, b) in enumerate(NIGHTS):
        y = 8 + 137 * i
        s.rect(8, y, 684, 130, '#dce8c4', r=14)
        s.text(28, y + 36, t['days'][i], size=24, bold=True, at='start')
        s.add(kit.cat(380, y + 84, 1.15, '#26241f', 1))
        s.add(basket(360, y + 120, .74, 'round', label=a), basket(560, y + 120, .62, 'tall', label=b, heaped=2, colour=GOLD))
    s.save('01', lang, t['nights'])

    s = Sheet(700, 282)
    grass(s, False)
    s.add(basket(130, 110, .62, 'round', label=PLAY[0]), basket(560, 128, .62, 'tall', label=PLAY[1]))
    flats(s, 24, 138, PLAY[0], .74, 3, 0, (8, 6))
    for i in range(PLAY[1]):
        s.add(apple(480 + 40 * (i % 5), 170 + 42 * (i // 5), 1.1, GOLD))
    s.line(440, 20, 440, 262, '#a9c286', 4, '9 9')
    s.save('02', lang, t['play'])

    s = Sheet(560, 372)
    table_top(s)
    for i in range(16):
        card(s, 48 + 120 * (i % 4), 22 + 84 * (i // 4), {5: UP[0], 14: UP[1]}.get(i, ''))
    s.save('03', lang, t['cards'])

    s = Sheet(700, 170)
    table_top(s)
    at = lambda i: 20 + 15.3 * i + (22 if i > SHOWN else 0)                      # noqa: E731
    s.line(4, 80, 696, 80, INK, 3)
    for i in range(1, BEADS + 1):
        s.add(f'<circle cx="{at(i):.1f}" cy="80" r="7.6" fill="{RED if (i - 1) // 10 % 2 == 0 else CREAM}" stroke="{INK}" stroke-width="1.8"/>')
    s.add(peg(at(SHOWN) + 18.6, 98, 1.25))
    s.save('04', lang, t['beads'])

    s = Sheet(700, 210)
    grass(s, False)
    flats(s, 22, 22, 28, .92, 3, 0, (12, 8))
    for i in range(6):
        s.add(apple(170 + 62 * i, 158, 1.4, GOLD))
    s.save('05', lang, t['room'])

    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#ecdcb4', r=16)
    at = open_line(s, 70, 170, 560, 64, 95, {67: 67, 70: '', 90: '', 92: ''}, 30, False)
    hops(s, at, [67, 70, 90, 92], 170, RUST, words=['3', '20', '?'])
    tag(s, at(92) + 6, 212, '?', 30)
    s.save('06', lang, t['line'])

    s = Sheet(700, 330)
    grove(s, 110, TREES)
    at = open_line(s, 70, 250, 560, 34, 70, {38: 38, 40: '', 60: '', 65: 65}, 30)
    hops(s, at, [38, 40, 60, 65], 250, RUST)
    s.add(kit.person('oliver', at(65) + 34, 245, 1.3, -1))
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

    s = Sheet(700, 150)
    table_top(s)
    for i, n in enumerate(FIVE):
        card(s, 24 + 133 * i, 34, n, 118, 84)
    s.save('10', lang, t['five'])

    s = Sheet(700, 360)
    grove(s, 120, TREES)
    for x, n in ((14, 368), (486, 274)):
        for a in (22, 164):
            s.rect(x + a, 270, 14, 62, '#a9713f', '#5f3a1c', 2)
        board(s, x, 172, str(n), 200, 110, 76)
    s.add(jonas(346, 340, 1.2))
    s.save('11', lang, t['door'])


both(draw, TEXT)
