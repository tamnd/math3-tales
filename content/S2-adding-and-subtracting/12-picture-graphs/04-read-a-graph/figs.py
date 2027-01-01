"""The pictures of S2 12.4: what the graph of the school can say, and what it cannot.

The graph, the votes and the looks of the children come from school.py. The asserts say what sticks out and how many children there are in all.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from landing import CREAM, DARK, INK
from lane import apple, room
from school import CHALK, CHILDREN, NAMES, START, VOTES, animal, board, door, graph, half_cat, key, kid, row, sheet_of_paper, squares, tally, voter
from sheet import Sheet, both

MORE = VOTES['cat'] - VOTES['donkey']
assert MORE == 3 == 2 * 1 + 1                                                     # one whole picture and a half one stick out
assert VOTES['cat'] + VOTES['donkey'] == 23 and 23 + VOTES['parrot'] == 29 and 29 + VOTES['snail'] == CHILDREN
FRUIT = dict(apple=8, pear=5, banana=2)
assert sum(FRUIT.values()) == 15 and FRUIT['apple'] - FRUIT['pear'] == 3

TEXT = {
    'en': dict(wall='A picture graph hangs beside the blue door. Oliver bows to it, and Alice stands behind him', rows='The rows of the cat and the donkey. A dashed line stands where the donkeys end', three='One cat with two children above it, and half a cat with one child above it',
               school='All the children of the school stand in four rows, each in the row of its animal', ear='Oliver lays his ear on the snail of the graph', marks='A blackboard with two chalk marks beside a snail. Four children stand in front of it', fruit='A picture graph with apples, pears and a banana',
               fruits='What is in the basket?', one='One picture is 2 pieces of fruit.'),
    'vi': dict(wall='Biểu đồ tranh treo cạnh cánh cửa xanh. Oliver cúi chào tờ giấy, Alice đứng sau lưng cậu', rows='Dãy mèo và dãy lừa. Một vạch đứt đứng ở chỗ dãy lừa kết thúc', three='Một con mèo, ở trên có hai bạn. Nửa con mèo, ở trên có một bạn',
               school='Cả trường đứng thành bốn hàng, mỗi bạn đứng cạnh con vật của mình', ear='Oliver áp tai vào con ốc sên trên biểu đồ', marks='Trên bảng có hai vạch phấn cạnh con ốc sên. Bốn bạn đứng trước bảng', fruit='Biểu đồ tranh có táo, lê và một quả chuối',
               fruits='Trong giỏ có quả gì?', one='Một hình là 2 quả.'),
}


def pear(x, y, k=1.0, half=False):
    clip = '<defs><clipPath id="half-pear"><rect x="-30" y="-30" width="30" height="60"/></clipPath></defs>' if half else ''
    g = f'<path d="M0 -14 C-7 -14 -7 -5 -11 1 C-20 15 -11 24 0 24 C11 24 20 15 11 1 C7 -5 7 -14 0 -14 Z" fill="#c9cf57" stroke="{DARK}" stroke-width="2"/><path d="M0 -14 Q1 -21 6 -25" fill="none" stroke="{DARK}" stroke-width="3" stroke-linecap="round"/>'
    if half:
        g = f'<g clip-path="url(#half-pear)">{g}</g><path d="M0 -20 V26" stroke="{START}" stroke-width="2.4" stroke-dasharray="4 3"/>'
    return f'{clip}<g transform="translate({x:.1f} {y:.1f}) scale({k})">{g}</g>'


def banana(x, y, k=1.0):
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><path d="M-22 -14 Q-20 16 18 12 Q24 10 22 5 Q-4 6 -14 -17 Q-19 -21 -22 -14 Z" fill="#f2c230" stroke="{DARK}" stroke-width="2" stroke-linejoin="round"/></g>'


def draw(lang, t, num):
    # 1: the graph beside the door
    s = Sheet(700, 400)
    room(s, 300)
    s.add(door(110, 312, .98, 'cat'))
    sheet_of_paper(s, 226, 12, 462, 280)
    graph(s, 322, 32, 50, lang)
    key(s, 430, 260, lang)
    s.add(kit.person('alice', 196, 388, 1.2, 1), f'<g transform="rotate(20 300 392)">{kit.person("oliver", 300, 392, 1.2, 1, -60)}</g>')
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

    # 4: the whole school
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, CREAM)
    for i, (kind, n) in enumerate(VOTES.items()):
        y = 96 + 105 * i
        s.line(20, y + 6, 690, y + 6, '#dcc9a0', 3)
        s.add(animal(kind, 50, y - 36, 1.15))
        for j in range(n):
            s.add(voter(kind, j, 118 + 45 * j, y, .92))
    s.save('04', lang, t['school'])

    # 5: the ear
    s = Sheet(700, 380)
    room(s, 330)
    s.rect(200, -20, 480, 296, '#fffdf7', '#a89c80', 2.5)
    for i, kind in enumerate(('parrot', 'snail')):
        y = 8 + 120 * i
        for j in range(3):
            s.rect(300 + 120 * j, y, 120, 120, 'none', '#bfb59c', 2)
            if j < VOTES[kind] // 2:
                s.add(animal(kind, 360 + 120 * j, y + 60, 1.85))
    s.line(300, -10, 300, 256, START, 6)
    s.add(kit.person('alice', 78, 374, 1.45, 1), f'<g transform="rotate(7 276 374)">{kit.person("oliver", 276, 374, 1.72, -1, -62)}</g>')
    s.save('05', lang, t['ear'])

    # 6: two marks without a name
    s = Sheet(700, 400)
    room(s, 300)
    board(s, 130, 18, 440, 170)
    s.rect(176, 52, 104, 104, CHALK, r=8)
    s.add(animal('snail', 228, 104, 1.6), tally(360, 146, VOTES['snail'], 1.9, CHALK))
    for x, i in ((150, 41), (285, 16), (420, 8), (555, 19)):
        s.add(kid(x, 388, 1.75, i))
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
