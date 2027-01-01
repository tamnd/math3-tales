"""The pictures of S2 12.4: what the graph of the school can say, and what it cannot.

The graph, the votes and the looks of the children come from school.py. The asserts say what sticks out and how many children there are in all.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from landing import CREAM, INK
from lane import apple, room
from school import (
    CHALK,
    CHILDREN,
    LOOKS,
    NAMES,
    SKINS,
    START,
    TITLE,
    VOTES,
    animal,
    banana,
    board,
    door,
    graph,
    half_cat,
    key,
    kid,
    pear,
    row,
    sheet_of_paper,
    squares,
    tally,
    voter,
)
from sheet import Sheet, both

MORE = VOTES['cat'] - VOTES['donkey']
assert MORE == 3 == 2 * 1 + 1                                                     # one whole picture and a half one stick out
WHOLE, HALF = sum(n // 2 for n in VOTES.values()), sum(n % 2 for n in VOTES.values())
assert (WHOLE, HALF) == (15, 1) and 2 * WHOLE == 30 and 2 * WHOLE + HALF == CHILDREN   # in twos up to thirty, and one more
FRUIT = dict(apple=8, pear=5, banana=2)
assert sum(FRUIT.values()) == 15 and FRUIT['apple'] - FRUIT['pear'] == 3

TEXT = {
    'en': dict(wall='A picture graph hangs beside the blue door. Oliver bows to it, and Alice stands behind him', rows='The rows of the cat and the donkey. A dashed line stands where the donkeys end', three='One cat with two children above it, and half a cat with one child above it',
               school='The whole graph: six cats and half a cat, five donkeys, three parrots and one snail. Alice and Oliver stand beside it, and Alice points at the cats', ear='Oliver lays his ear on the snail of the graph', marks='The blackboard of the school with the marks for the cat, the donkey, the parrot and the snail. Two marks stand beside the snail. Four children stand in front of it', fruit='A picture graph with apples, pears and a banana',
               fruits='What is in the basket?', one='One picture is 2 pieces of fruit.'),
    'vi': dict(wall='Biểu đồ tranh treo cạnh cánh cửa xanh. Oliver cúi chào tờ giấy, Alice đứng sau lưng cậu', rows='Dãy mèo và dãy lừa. Một vạch đứt đứng ở chỗ dãy lừa kết thúc', three='Một con mèo, ở trên có hai bạn. Nửa con mèo, ở trên có một bạn',
               school='Cả biểu đồ: sáu con mèo rưỡi, năm con lừa, ba con vẹt và một con ốc sên. Alice và Oliver đứng bên cạnh, Alice chỉ vào dãy mèo', ear='Oliver áp tai vào con ốc sên trên biểu đồ', marks='Tấm bảng của trường với các vạch của mèo, lừa, vẹt và ốc sên. Cạnh ốc sên có hai vạch. Bốn bạn đứng trước bảng', fruit='Biểu đồ tranh có táo, lê và một quả chuối',
               fruits='Trong giỏ có quả gì?', one='Một hình là 2 quả.'),
}


def draw(lang, t, num):
    # 1: the graph beside the door
    s = Sheet(700, 400)
    room(s, 300)
    s.add(door(110, 312, .98, 'cat'))
    sheet_of_paper(s, 226, 12, 462, 280)
    s.text(457, 42, TITLE[lang], size=23)
    graph(s, 342, 56, 42, lang)
    key(s, 457, 258, lang)
    s.add(kit.person('alice', 96, 388, 1.2, 1), f'<g transform="rotate(20 196 392)">{kit.person("oliver", 196, 392, 1.2, 1, -60)}</g>')
    s.save('01', lang, t['wall'])

    # 2: two rows
    s = Sheet(700, 230)
    s.rect(0, 0, 700, 230, '#fffdf7')
    squares(s, 112, 34, 7, 2, 80)
    for i, kind in enumerate(('cat', 'donkey')):
        whole, half = divmod(VOTES[kind], 2)
        row(s, kind, whole, 112, 34 + 80 * i, 80, half == 1)
        s.text(98, 82 + 80 * i, NAMES[lang][kind], at='end', size=25)
    s.path(f'M{112 + 80 * (VOTES["donkey"] // 2)} 12 V216', stroke='#2f66ad', width=5, extra='stroke-dasharray="12 8"')
    s.save('02', lang, t['rows'])

    # 3: three children
    s = Sheet(700, 310)
    s.rect(0, 0, 700, 310, CREAM)
    for j, x in enumerate((196, 284, 480)):
        s.add(voter('cat', 10 + j, x, 146, 1.75))
    for x, w in ((240, 84), (480, 40)):
        s.rect(x - 56, 192, 112, 112, '#fffdf7', INK, 2.5)
        s.path(f'M{x - w} 152 V166 H{x + w} V152 M{x} 166 V188', stroke='#2f66ad', width=4)
    s.add(animal('cat', 240, 248, 1.75), half_cat(480, 248, 1.75))
    s.save('03', lang, t['three'])

    # 4: the whole graph, to count in twos
    s = Sheet(700, 420)
    room(s, 330)
    sheet_of_paper(s, 186, 12, 500, 346)
    s.text(436, 48, TITLE[lang], size=25)
    graph(s, 300, 66, 52, lang)
    key(s, 436, 316, lang)
    s.add(kit.person('oliver', 58, 410, 1.35, 1, -58), kit.person('alice', 142, 410, 1.45, 1, 46))
    s.save('04', lang, t['school'])

    # 5: the ear
    s = Sheet(700, 380)
    room(s, 330)
    s.rect(166, -20, 524, 296, '#fffdf7', '#a89c80', 2.5)
    for i, kind in enumerate(('parrot', 'snail')):
        y = 8 + 120 * i
        s.text(286, y + 70, NAMES[lang][kind], at='end', size=30)
        for j in range(3):
            s.rect(300 + 120 * j, y, 120, 120, 'none', '#bfb59c', 2)
            if j < VOTES[kind] // 2:
                s.add(animal(kind, 360 + 120 * j, y + 60, 1.85))
    s.line(300, -10, 300, 256, START, 6)
    s.add(kit.person('alice', 78, 374, 1.45, 1), f'<g transform="rotate(-7 454 374)">{kit.person("oliver", 454, 374, 1.72, 1, -62)}'
          f'<ellipse cx="431" cy="201" rx="7.5" ry="10" fill="{SKINS[0]}" stroke="#8a6238" stroke-width="1.6"/><path d="M429 196 q6 4 1 9" fill="none" stroke="#8a6238" stroke-width="1.6"/></g>')
    s.save('05', lang, t['ear'])

    # 6: two marks without a name
    s = Sheet(700, 400)
    room(s, 300)
    board(s, 130, 14, 440, 236)
    for i, (kind, n) in enumerate(VOTES.items()):
        y = 44 + 58 * i
        s.rect(154, y - 24, 48, 48, CHALK, r=6)
        s.add(animal(kind, 178, y, .74), tally(244, y + 20, n, .88, CHALK))
    front = (41, 8, 22, 47)
    assert not set(front) & set(LOOKS['snail'])                                   # nobody sees here who the two are
    for x, i in zip((150, 285, 420, 555), front, strict=True):
        s.add(kid(x, 390, 1.5, i))
    s.save('06', lang, t['marks'])

    # 7: a graph for the questions at home
    s = Sheet(700, 390)
    s.rect(0, 0, 700, 390, '#f3e4c8')
    sheet_of_paper(s, 110, 12, 480, 364)
    s.text(350, 54, t['fruits'], size=27, bold=True)
    squares(s, 160, 78, 5, 3, 76)
    place = [[(198 + 76 * j, 116 + 76 * i) for j in range(5)] for i in range(3)]
    s.add(*(apple(x, y, 2.1) for x, y in place[0][:FRUIT['apple'] // 2]), *(pear(x, y - 2, 1.2) for x, y in place[1][:2]), pear(place[1][2][0], place[1][2][1] - 2, 1.2, True), banana(*place[2][0], 1.25))
    s.text(350, 350, t['one'], size=24)
    s.save('07', lang, t['fruit'])


both(draw, TEXT)
