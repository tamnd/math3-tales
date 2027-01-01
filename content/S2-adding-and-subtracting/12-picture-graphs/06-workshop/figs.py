"""The pictures of the workshop of S2, Chapter 12: votes for the picnic, a die, a graph for the kitchen door, puzzles, and the goodbye to the lane.

The asserts hold the numbers that the answers of the puzzles name.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
import market
from landing import CREAM, DARK, INK, WOOD
from lane import apple, cart, guest, hanno, kip, lane
from school import CHALK, SLATE, START, animal, banana, cat, kid, pair, pear, place, sheet_of_paper, spot, squares, tally, voter
from sheet import Sheet, both

FRUIT = (9, 4, 2)                                                  # apples, pears, bananas in the play; its still picture is the empty sheet
assert sum(FRUIT) == 15 and FRUIT[0] > 7 >= FRUIT[1]
SO_FAR = (4, 3)                                                    # the marks on the blackboard when Hanno comes
assert sum(SO_FAR) == 7
THROWS = (3, 4, 2, 5, 3, 2)                                        # how often each number of the die has come
assert sum(THROWS) == 19                                           # one throw is missing
SKY = dict(sun=3, cloud=2, rain=2)
assert sum(SKY.values()) == 7
MARKS = dict(A=12, B=9, C=10)
assert sorted(MARKS, key=MARKS.get) == ['B', 'C', 'A']
SIZES = dict(pear=3, apple=5)
EGGS = 6                                                           # on Pim's slate; the next volume says how many that is

TEXT = {
    'en': dict(play='A sheet with three rows of seven empty squares. At the left stand an apple, a pear and a banana', die='Six faces of a die, and beside each one some marks', door='On a kitchen door hangs a graph with sun, cloud and rain', hooves='A blackboard lies in the lane. On it are marks beside an apple and a pear. Beside the banana are four prints of hooves',
               marks='Three rows of marks, A, B and C', sizes='Three large pears in the upper row, five small apples in the lower row', nokey='A graph with five balls and three kites. It has a title and names', notes='Five small pictures: a child with a mark, two rows at a red line, two children with one cat, Oliver at the graph, a graph with its title', lane='All the people of the lane stand in the street and wave, with Alice, Oliver and five children of the school in front. Hanno stands before the cart, and the cat Euclid sits beside Oliver',
               hall='A long open hall with a red roof on posts. An old man with straw in his hair holds a slate with six eggs on it, and two hens sleep', sky='What was the sky like?', skies=('sun', 'cloud', 'rain'), day='One picture is one day.', five='is 5 eggs', today='What do we play today?', games=('ball', 'kite')),
    'vi': dict(play='Tờ giấy có ba dãy, mỗi dãy bảy ô còn trống. Bên trái có quả táo, quả lê và quả chuối', die='Sáu mặt của con xúc xắc, cạnh mỗi mặt có mấy vạch', door='Trên cửa bếp treo một biểu đồ có mặt trời, đám mây và hạt mưa', hooves='Tấm bảng nằm giữa ngõ. Trên bảng có các vạch cạnh quả táo và quả lê. Cạnh quả chuối có bốn dấu móng',
               marks='Ba dãy vạch A, B và C', sizes='Dãy trên có ba quả lê to, dãy dưới có năm quả táo nhỏ', nokey='Biểu đồ có năm quả bóng và ba chiếc diều, có tên biểu đồ và tên các dãy', notes='Năm hình nhỏ: một bạn với một vạch, hai dãy bắt đầu từ vạch đỏ, hai bạn chung một con mèo, Oliver đứng cạnh biểu đồ, một biểu đồ có tên', lane='Cả xóm đứng ngoài đường vẫy tay, đứng trước là Alice, Oliver và năm bạn cùng trường. Hanno đứng trước chiếc xe, mèo Euclid ngồi cạnh Oliver',
               hall='Dãy nhà dài không có tường, mái đỏ trên những cột gỗ. Ông cụ có cọng rơm trên tóc cầm tấm bảng vẽ sáu quả trứng, hai con gà mái đang ngủ', sky='Bầu trời thế nào?', skies=('nắng', 'mây', 'mưa'), day='Một hình là một ngày.', five='là 5 quả', today='Hôm nay chơi gì?', games=('bóng', 'diều')),
}
PIPS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}


def die(x, y, n, k=1.0):
    return f'<g transform="translate({x} {y}) scale({k})"><rect x="-24" y="-24" width="48" height="48" rx="9" fill="#fff" stroke="{INK}" stroke-width="2.5"/>' + ''.join(f'<circle cx="{13 * a}" cy="{13 * b}" r="4.8" fill="{INK}"/>' for a, b in PIPS[n]) + '</g>'


def sky(kind, x, y, k=1.0):
    """Sun, cloud or rain, in a square of 50 k."""
    if kind == 'sun':
        g = ''.join(f'<path d="M0 -15 V-22" transform="rotate({45 * i})" stroke="#d9932b" stroke-width="3.4" stroke-linecap="round"/>' for i in range(8)) + '<circle r="11.5" fill="#f2c230" stroke="#d9932b" stroke-width="2"/>'
    else:
        g = f'<path d="M-15 8 a8.5 8.5 0 0 1 0 -17 a11 11 0 0 1 20 -4 a9 9 0 0 1 10 21 Z" transform="translate(0 {4 if kind == "cloud" else -5})" fill="{"#e9eef0" if kind == "cloud" else "#aab9c2"}" stroke="#6f7a80" stroke-width="2.2" stroke-linejoin="round"/>'
        if kind == 'rain':
            g += '<path d="M-10 9 l-4 10 M0 9 l-4 10 M10 9 l-4 10" stroke="#2f66ad" stroke-width="3.2" stroke-linecap="round"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k})">{g}</g>'


def hoof(x, y):
    return f'<path transform="translate({x} {y})" d="M-12 11 C-18 -16 18 -16 12 11 L5 11 C8 -5 -8 -5 -5 11 Z" fill="#b98f5e" stroke="{CREAM}" stroke-width="1.6"/>'


def ball(x, y, k=1.0):
    return (f'<g transform="translate({x} {y}) scale({k})"><circle r="24" fill="#cf4a3c" stroke="{DARK}" stroke-width="2.5"/>'
            f'<path d="M-22 -8 Q0 4 22 -8 M-22 8 Q0 20 22 8" fill="none" stroke="#fff" stroke-width="5"/></g>')


def kite(x, y, k=1.0):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M0 14 q8 6 0 12 q-8 5 0 11" fill="none" stroke="{DARK}" stroke-width="2.5"/>'
            f'<path d="M0 -32 L21 -10 L0 18 L-21 -10 Z" fill="#8fc0d8" stroke="{DARK}" stroke-width="2.5" stroke-linejoin="round"/><path d="M0 -32 V18 M-21 -10 H21" stroke="{DARK}" stroke-width="2"/></g>')


def draw(lang, t, num):
    # 1: the still picture of the play
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#f3e4c8')
    sheet_of_paper(s, 20, 12, 660, 266, pins=False)
    squares(s, 110, 30, 7, 3, 76)
    s.add(apple(66, 68, 1.7), pear(66, 142, 1), banana(66, 220, 1.05))
    s.save('01', lang, t['play'])

    # 2: the game with the die
    s = Sheet(700, 350)
    s.rect(0, 0, 700, 350, '#dcc193')
    sheet_of_paper(s, 30, 14, 470, 322, pins=False)
    for i, n in enumerate(THROWS):
        y = 44 + 52 * i
        s.add(die(78, y, i + 1, .84), tally(136, y + 17, n, .76))
        s.line(44, y + 26, 486, y + 26, '#d8ceb6', 1.6)
    s.add(f'<g transform="rotate(14 590 150)">{die(590, 150, 4, 1.9)}</g>')
    s.save('02', lang, t['die'])

    # 3: the kitchen door
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#f0dfc0')
    s.rect(70, 8, 560, 422, '#a9c3b6', DARK, 4)
    s.add(f'<circle cx="604" cy="250" r="11" fill="#f2c230" stroke="{DARK}" stroke-width="2.5"/>')
    sheet_of_paper(s, 100, 26, 480, 350)
    s.text(340, 72, t['sky'], size=28, bold=True)
    squares(s, 250, 96, 4, 3, 72)
    for i, (kind, n) in enumerate(SKY.items()):
        s.text(236, 140 + 72 * i, t['skies'][i], at='end', size=25)
        for j in range(n):
            s.add(sky(kind, 286 + 72 * j, 132 + 72 * i, 1.3))
    s.text(340, 350, t['day'], size=24)
    s.save('03', lang, t['door'])

    # 4: four hooves
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#e6cf9f')
    for x, y, r in ((24, 60, 7), (34, 210, 5), (20, 262, 8), (676, 40, 6), (668, 150, 8), (682, 246, 5)):
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="{r * 1.5}" ry="{r}" fill="#cdb684"/>')
    for x, y in ((36, 130), (664, 92), (672, 282), (30, 20)):
        s.path(f'M{x - 9} {y} l-4 -15 M{x} {y} v-19 M{x + 9} {y} l4 -15', stroke='#7c9f4a', width=4)
    s.rect(66, 24, 580, 258, '#000', r=5, opacity=.15)
    s.rect(60, 16, 580, 258, SLATE, DARK, 9, r=4)
    for y in (100, 186):
        s.line(80, y, 620, y, '#6d8a81', 2)
    for (x, y), thing in zip(((120, 58), (120, 143), (120, 230)), (apple(0, 0, 1.7), pear(0, 0, 1.05), banana(0, 0, 1.1)), strict=True):
        s.add(f'<circle cx="{x}" cy="{y}" r="34" fill="{CHALK}"/><g transform="translate({x} {y})">{thing}</g>')
    s.add(tally(210, 82, SO_FAR[0], 1.05, CHALK), tally(210, 168, SO_FAR[1], 1.05, CHALK), *(hoof(x, y) for x, y in ((226, 244), (276, 222), (346, 246), (398, 224))))
    s.save('04', lang, t['hooves'])

    # 5: marks that one reads in fives
    s = Sheet(700, 260)
    s.rect(0, 0, 700, 260, '#fffdf7')
    for i, (name, n) in enumerate(MARKS.items()):
        s.text(60, 64 + 80 * i, name, size=30, bold=True)
        s.add(tally(130, 74 + 80 * i, n, 1.1))
    s.save('05', lang, t['marks'])

    # 6: large pears and small apples
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#fffdf7')
    s.line(60, 12, 60, 238, START, 6)
    for j in range(SIZES['pear']):
        s.add(pear(138 + 150 * j, 88, 2.9))
    for j in range(SIZES['apple']):
        s.add(apple(94 + 58 * j, 204, 2.1))
    s.save('06', lang, t['sizes'])

    # 7: a graph with no key
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#f3e4c8')
    sheet_of_paper(s, 80, 12, 540, 276)
    s.text(350, 58, t['today'], size=28, bold=True)
    squares(s, 210, 86, 5, 2, 76)
    for i, name in enumerate(t['games']):
        s.text(194, 132 + 76 * i, name, at='end', size=25)
    s.add(*(ball(248 + 76 * j, 124, 1.05) for j in range(5)), *(kite(248 + 76 * j, 202, 1) for j in range(3)))
    s.save('07', lang, t['nokey'])

    # 8: one small picture for each tale
    s = Sheet(700, 210)
    s.rect(0, 0, 700, 210, '#f6efe0')
    for i in range(5):
        x = 6 + 138 * i
        s.rect(x, 8, 134, 158, CREAM, DARK, 2.5, r=6)
        s.text(x + 67, 198, str(i + 1), size=26, bold=True)
    s.add(kid(46, 146, 1.2, 1, hat=True), tally(106, 120, 1, 1.4))
    squares(s, 156, 50, 4, 2, 28)
    s.add(*(animal('donkey', 170 + 28 * j, 64, .44) for j in range(4)), *(animal('parrot', 170 + 28 * j, 92, .44) for j in range(2)))
    s.add(pair('cat', 0, 349, 88, 23, .95))
    s.path('M308 94 V102 H390 V94 M349 102 V110', stroke='#2f66ad', width=3)
    s.add(animal('cat', 349, 138, .84))
    s.rect(478, 40, 74, 74, '#fffdf7', INK, 2)
    s.add(animal('snail', 515, 77, 1.12), f'<g transform="rotate(6 462 160)">{kit.person("oliver", 462, 162, .92, -1, -62)}</g>')
    s.rect(570, 24, 110, 126, '#fffdf7', '#a89c80', 2)
    s.line(588, 42, 662, 42, INK, 6)
    squares(s, 602, 58, 3, 3, 24)
    for i, (kind, n) in enumerate((('tray', 3), ('basket', 2), ('wall', 1))):
        s.add(place(kind, 586, 70 + 24 * i, .42), *(spot(614 + 24 * j, 70 + 24 * i, .5) for j in range(n)))
    s.line(596, 140, 654, 140, INK, 3.4)
    s.save('08', lang, t['notes'])

    # 9: goodbye to the lane
    s = Sheet(700, 560)
    lane(s, 130)
    s.add(guest('magnus', 250, 270, .86, 1, 60), guest('boris', 335, 270, .86, 1, 60), guest('rosamund', 412, 268, .86, 1, 50, holding=False), guest('edmund', 482, 268, .86, 1, 60), guest('william', 556, 268, .86, -1, 50), guest('nell', 636, 268, .86, -1, 60, holding=False))
    s.add(cart(572, 404, .62, donkey=False), hanno(372, 408, .95, -1))
    s.add(guest('greta', 64, 300, .9, 1), guest('luka', 160, 300, .92, 1, 55), guest('jonas', 92, 418, .84, 1), kip(575, 365, .6, -1))
    s.add(guest('ida', 206, 414, .9, 1, 62))
    s.add(kit.person('alice', 60, 546, 1.1, 1, 62), kit.person('oliver', 146, 546, 1.1, 1, 62), cat(232, 544, 1.25, 1))
    for j, x in enumerate((320, 400, 480, 560, 640)):
        s.add(voter('donkey', j, x, 546, 1.1, hand=True))
    s.save('09', lang, t['lane'])

    # 10: the hall behind the school
    s = Sheet(700, 400)
    market.hall(s, 290)
    s.add(market.hen(110, 380, 1.1, asleep=True, sit=True), market.hen(232, 360, 1.0, asleep=True, sit=True, colour='brown'), market.guest('pim', 380, 378, 1.5, 1, 20))
    s.rect(440, 130, 232, 190, WOOD, DARK, 3, r=5)
    s.rect(452, 142, 208, 166, '#3d4a4f', DARK, 2)
    for j in range(EGGS):
        s.add(market.egg(470 + 34.4 * j, 196, .8))
    s.add(market.egg(500, 268, .62))
    s.text(524, 277, t['five'], at='start', size=26, colour=CHALK, bold=True)
    s.save('10', lang, t['hall'])


both(draw, TEXT)
