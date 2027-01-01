"""The pictures of S2 12.1: the blue door with a white round place, 34 hands and 31 children, one mark for each child, and the fifth mark across.

The hands are worked out from the children: three of them put up a hand for the cat and for the donkey too.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from landing import CREAM, DARK, INK, WOOD
from lane import guest, room
from school import CHALK, CHILDREN, VOTES, animal, board, cat, door, ida, kid, sheet_of_paper, tally
from sheet import Sheet, both

BOTH = 3                                                        # children who love the cat and the donkey
ONLY = dict(cat=11, donkey=9, parrot=6, snail=2)
HANDS = dict(cat=ONLY['cat'] + BOTH, donkey=ONLY['donkey'] + BOTH, parrot=6, snail=2)
assert sum(ONLY.values()) + BOTH == CHILDREN and sum(HANDS.values()) == 34 == CHILDREN + BOTH
assert VOTES['cat'] == ONLY['cat'] + 2 and VOTES['donkey'] == ONLY['donkey'] + 1     # two of the three take the cat in the end, one takes the donkey

BENCH = [dict(i=0), dict(i=13), dict(i=7), dict(hat=True), dict(i=9)]                # the five children on the first bench; the fourth one is the girl with the red hat
UP = dict(cat=(0, 1, 3, 4), donkey=(2, 3))
assert len(UP['cat']) + len(UP['donkey']) == 6 == len(BENCH) + 1 and set(UP['cat']) & set(UP['donkey']) == {3}
assert divmod(VOTES['cat'], 5) == (2, 3)
SO_FAR = 8                                                      # the marks of the cat when Alice has her idea; the vote still goes on
assert divmod(SO_FAR, 5) == (1, 3) and SO_FAR < VOTES['cat']

TEXT = {
    'en': dict(door='The blue door of the school with an empty white circle. Ida stands beside it with chalk in her hand, Alice and Oliver look at the circle, and a black cat sits in front', two='Oliver stands on a chair. On the board the number 34 is written in chalk. A sign beside it says 31 children', children='31 children',
               bench='The same five children, drawn twice. Above, four of them put up a hand for the cat. Below, two of them put up a hand for the donkey', first='The blackboard with a cat, a donkey, a parrot and a snail. The girl with the red hat holds the chalk, and children wait behind her',
               ways='Two rows of chalk marks: above, all marks stand side by side; below, each fifth mark lies across the four before it', full='The blackboard with the marks of the whole school in four rows: cat, donkey, parrot, snail',
               done='A cat is painted in the white circle of the blue door. The real cat sits in front of it', home='A sheet of paper with a bowl of noodle soup, a bowl of rice and a loaf of bread. Beside each there is room for marks, and a pencil lies beside it'),
    'vi': dict(door='Cánh cửa xanh của trường có một vòng tròn trắng để trống. Cô Ida cầm phấn đứng bên cạnh, Alice và Oliver ngắm vòng tròn, chú mèo đen ngồi phía trước', two='Oliver đứng trên ghế. Trên bảng có số 34 viết bằng phấn. Tấm biển bên cạnh ghi 31 bạn', children='31 bạn',
               bench='Vẫn năm bạn ấy, vẽ hai lần. Hình trên có bốn bạn giơ tay chọn mèo. Hình dưới có hai bạn giơ tay chọn lừa', first='Bảng đen có hình mèo, lừa, vẹt và ốc sên. Cô bé đội mũ đỏ cầm viên phấn, các bạn khác xếp hàng phía sau',
               ways='Hai dãy vạch phấn: dãy trên các vạch đều đứng cạnh nhau, dãy dưới cứ vạch thứ năm lại nằm vắt ngang bốn vạch trước', full='Bảng đen có vạch của cả trường, chia làm bốn dãy: mèo, lừa, vẹt, ốc sên',
               done='Trong vòng tròn trắng trên cửa xanh đã có hình một chú mèo. Mèo thật ngồi ngay phía trước', home='Tờ giấy có hình bát phở, bát cơm và ổ bánh mì. Cạnh mỗi hình có chỗ trống để vạch, bên cạnh là cây bút chì'),
}


def bowl(x, y, kind):
    """Soup, rice or bread, about 70 wide; (x, y) is the middle."""
    if kind == 'bread':
        return f'<path d="M{x - 36} {y + 20} Q{x - 46} {y - 24} {x - 12} {y - 20} Q{x} {y - 30} {x + 14} {y - 20} Q{x + 46} {y - 22} {x + 36} {y + 20} Z" fill="#d99a4a" stroke="{DARK}" stroke-width="2.5" stroke-linejoin="round"/><path d="M{x - 18} {y - 8} l8 12 M{x} {y - 10} l8 12 M{x + 17} {y - 8} l8 12" stroke="{DARK}" stroke-width="2.5" stroke-linecap="round"/>'
    top = (f'<path d="M{x - 32} {y - 6} Q{x - 26} {y - 32} {x} {y - 32} Q{x + 26} {y - 32} {x + 32} {y - 6} Z" fill="#fff" stroke="#a89c80" stroke-width="2"/>' + ''.join(f'<ellipse cx="{x + a}" cy="{y + b}" rx="3.4" ry="1.7" fill="#e6dfcd"/>' for a, b in ((-16, -14), (-4, -24), (8, -14), (18, -18), (-8, -11))) if kind == 'rice'
           else f'<ellipse cx="{x}" cy="{y - 6}" rx="33" ry="9" fill="#d9b06a"/><path d="M{x - 24} {y - 5} q7 -6 14 0 t14 0 t14 0 M{x - 18} {y - 9} q7 -5 14 0 t14 0 t10 -1" fill="none" stroke="#fff8e2" stroke-width="3" stroke-linecap="round"/><path d="M{x - 6} {y - 3} l7 -3 M{x + 14} {y - 10} l6 3" stroke="#4f8a4a" stroke-width="3" stroke-linecap="round"/><path d="M{x - 10} {y - 22} q-6 -7 0 -14 M{x + 8} {y - 22} q-6 -7 0 -14" fill="none" stroke="#9aa3a8" stroke-width="2.6" stroke-linecap="round"/>')
    return f'{top}<path d="M{x - 36} {y - 6} H{x + 36} Q{x + 32} {y + 24} {x + 12} {y + 26} H{x - 12} Q{x - 32} {y + 24} {x - 36} {y - 6} Z" fill="#5b8fce" stroke="{DARK}" stroke-width="2.5" stroke-linejoin="round" fill-opacity="{1 if kind == "rice" else .9}"/>'


def draw(lang, t, num):
    # 1: the door with the empty circle
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#f0dfc0')
    for y in range(40, 340, 50):
        s.line(0, y, 700, y, '#dcc8a0', 1.6)
    s.rect(0, 346, 700, 54, '#cdb98c')
    s.add(door(330, 350, 1.22), guest('ida', 520, 372, 1.25, -1), kit.person('oliver', 120, 378, 1.15, 1, -20), kit.person('alice', 190, 384, 1.15, 1, 40), cat(420, 386, .95, -1))
    s.save('01', lang, t['door'])

    # 2: 34 hands, 31 children
    s = Sheet(700, 380)
    room(s, 262)
    board(s, 60, 40, 330, 176)
    s.text(225, 168, sum(HANDS.values()), CHALK, size=110, bold=True)
    s.rect(470, 60, 180, 92, CREAM, DARK, 4, r=6)
    s.line(560, 36, 490, 60, DARK, 3)
    s.line(560, 36, 630, 60, DARK, 3)
    s.add(kid(498, 138, .62, 2), kid(622, 138, .62, 12))
    s.text(560, 104, CHILDREN, size=44, bold=True)
    s.text(560, 136, t['children'].split()[1], size=20)
    s.rect(402, 296, 72, 10, WOOD, DARK, 2, r=3)
    for a in (408, 468):
        s.line(a, 306, a, 356, DARK, 6)
    s.add(kit.person('oliver', 438, 297, 1.2, 1, 64), guest('ida', 330, 366, 1.2, -1, 50), kit.person('alice', 578, 364, 1.2, -1))
    s.save('02', lang, t['two'])

    # 3: five children, six hands
    s = Sheet(700, 470)
    for p, kind in enumerate(('cat', 'donkey')):
        y = 10 + 232 * p
        s.rect(10, y, 680, 216, ('#f8ecd2', '#e6eef4')[p], DARK, 2, r=10)
        s.rect(30, y + 52, 112, 112, CREAM, DARK, 3, r=8)
        s.add(animal(kind, 86, y + 108, 1.6))
        for j, who in enumerate(BENCH):
            s.add(kid(222 + 100 * j, y + 188, 1.45, hand=j in UP[kind], **who))
        s.rect(176, y + 190, 496, 12, WOOD, DARK, 2, r=3)
    s.save('03', lang, t['bench'])

    # 4: who makes the first mark?
    s = Sheet(700, 400)
    room(s, 300)
    board(s, 30, 24, 300, 262, chalk=False)
    for i, kind in enumerate(VOTES):
        s.rect(46, 36 + 61 * i, 54, 54, CREAM, r=6)
        s.add(animal(kind, 73, 63 + 61 * i, .8))
        if i:
            s.line(44, 33 + 61 * i, 316, 33 + 61 * i, '#6f8a82', 1.6)
    s.add(kid(368, 372, 1.5, hat=True, hand=True), '<rect x="389" y="214" width="8" height="18" rx="2" fill="#fff" stroke="#3b3a36" stroke-width="1.4"/>')
    for j, i in enumerate((0, 13, 7, 9)):
        s.add(kid(462 + 66 * j, 372, 1.4, i))
    s.add(cat(118, 378, .9, 1), ida(236, 380, 1.15, 1, -50))
    s.save('04', lang, t['first'])

    # 5: the same marks in two ways
    s = Sheet(700, 330)
    board(s, 20, 20, 660, 276)
    for y, grouped in ((138, False), (262, True)):
        s.rect(40, y - 76, 72, 72, CREAM, r=6)
        s.add(animal('cat', 76, y - 40, 1.05), tally(190, y - 6, SO_FAR, 1.45, CHALK, grouped))
    s.line(40, 164, 660, 164, '#6f8a82', 1.6)
    s.save('05', lang, t['ways'])

    # 6: the marks of the whole school
    s = Sheet(700, 430)
    board(s, 20, 20, 660, 376)
    for i, (kind, n) in enumerate(VOTES.items()):
        y = 32 + 89 * i
        s.rect(40, y, 76, 76, CREAM, r=6)
        s.add(animal(kind, 78, y + 38, 1.12), tally(170, y + 70, n, 1.4, CHALK))
        if i:
            s.line(36, y - 6, 664, y - 6, '#6f8a82', 1.6)
    s.save('06', lang, t['full'])

    # 7: the cat on the door, and the cat in front of it
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#f0dfc0')
    for y in range(40, 340, 50):
        s.line(0, y, 700, y, '#dcc8a0', 1.6)
    s.rect(0, 346, 700, 54, '#cdb98c')
    s.add(door(350, 350, 1.22, 'cat'), cat(368, 372, 1.7, 1), kit.person('alice', 190, 380, 1.15, 1, 20), kid(520, 376, 1.45, hat=True), kid(590, 378, 1.4, 7))
    s.save('07', lang, t['done'])

    # 8: at home
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#dcc193')
    sheet_of_paper(s, 110, 20, 480, 320, pins=False)
    for i, kind in enumerate(('soup', 'rice', 'bread')):
        s.add(bowl(176, 82 + 98 * i, kind))
        s.line(240, 110 + 98 * i, 560, 110 + 98 * i, '#a89c80', 2)
    s.add(tally(256, 104, 1, 1.0), f'<g transform="translate(640 190) rotate(14)"><rect x="-8" y="-90" width="16" height="150" fill="#f2c230" stroke="{INK}" stroke-width="2"/><path d="M-8 60 L0 88 L8 60 Z" fill="{CREAM}" stroke="{INK}" stroke-width="2"/></g>')
    s.save('08', lang, t['home'])


both(draw, TEXT)
