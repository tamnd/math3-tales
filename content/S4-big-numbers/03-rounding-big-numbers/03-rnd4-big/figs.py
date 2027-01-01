"""The pictures of S4 3.3: one ship at 648 300 metres on four maps, and each map has its lines at other distances."""
# ruff: noqa: E501
import sys
from pathlib import Path

import kit
from lighthouse import CREAM, DARK, GOLD, INK, WOOD, coast, quay_lamp, room
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from rounding import FAR, NEAR, big, near, paper_ship, sandwich, sea_map  # noqa: E402

SHIP, HOME = 648300, 853400
MAPS = (('oliver', 1000), ('sorrel', 10000), ('alice', 100000), ('abel', 1000000))       # who, and how far from line to line
assert [near(SHIP, p) for _, p in MAPS] == [648000, 650000, 600000, 1000000]
assert [near(HOME, p) for _, p in MAPS] == [853000, 850000, 900000, 1000000]

TEXT = {
    'en': dict(four='A room at the harbour. Oliver lies on a sea map as large as a carpet, Sorrel has one on the table, Alice has one on her knees, and Professor Abel holds one that is as small as a stamp',
               where='Four strips of sea, one for each person, each with the two lines beside the ship: 648 000 and 649 000, 640 000 and 650 000, 600 000 and 700 000, 0 and 1 000 000. The ship is at 648 300 in each of them',
               middle='The sea from 600 000 to 700 000 on the map of Alice in ten equal pieces. The middle is at 650 000, and the ship is a little before it',
               moved='The same four strips of sea. An arrow goes from the ship to the nearest line in each of them, and there the pin of the paper ship stands',
               digits='The number 648 300 four times, once for each person. The digits that the map shows are blue, and the next digit has a yellow box: 3, 8, 4 and 6. In the row of the professor a dashed box with a 0 stands before the 6',
               lunch='Professor Abel has a stamp and a large lunch box with many sandwiches. Oliver carries a rolled map that is longer than he is, and one small sandwich',
               home='Four paper cards with a little map on each, with lines close together, farther apart, far apart and very far apart, and a slip with the number 853 400'),
    'vi': dict(four='Căn phòng ở bến cảng. Oliver nằm trên tấm bản đồ biển to như chiếc thảm, bà Sorrel trải bản đồ trên bàn, Alice đặt bản đồ trên đùi, còn giáo sư Abel cầm tấm bản đồ bé như con tem',
               where='Bốn dải biển của bốn người, mỗi dải có hai vạch ở hai bên con tàu: 648 000 và 649 000, 640 000 và 650 000, 600 000 và 700 000, 0 và 1 000 000. Trên dải nào con tàu cũng ở chỗ 648 300',
               middle='Đoạn biển từ 600 000 đến 700 000 trên bản đồ của Alice, chia thành mười khúc bằng nhau. Chính giữa là 650 000, con tàu ở trước chỗ ấy một chút',
               moved='Vẫn bốn dải biển ấy. Trên mỗi dải có mũi tên đi từ con tàu tới vạch gần nhất, và chiếc ghim của con tàu giấy cắm ở đó',
               digits='Số 648 300 viết bốn lần, mỗi người một lần. Các chữ số có trên bản đồ màu xanh dương, chữ số ngay bên cạnh nằm trong ô vàng: 3, 8, 4 và 6. Ở hàng của giáo sư, trước số 6 có một ô nét đứt ghi số 0',
               lunch='Giáo sư Abel cầm con tem và một hộp đồ ăn lớn có nhiều bánh kẹp. Oliver vác tấm bản đồ cuộn dài hơn cả người cậu và cầm một chiếc bánh kẹp nhỏ',
               home='Bốn tấm thẻ giấy vẽ bốn bản đồ nhỏ: vạch sát nhau, vạch thưa hơn, vạch xa nhau, vạch rất xa nhau, và mảnh giấy ghi số 853 400'),
}


def small_map(x, y, w, h, gap, turn=0):
    """A little map in the hand or on a table, its middle at (x, y), with a line at each gap, the first and the last near its edges."""
    lines = ''.join(f'<path d="M{u:.1f} {-h / 2 + 2} V{h / 2 - 2}"/>' for u in [-w / 2 + 3 + gap * i for i in range(int((w - 6) / gap + .01) + 1)])
    return f'<g transform="translate({x} {y}) rotate({turn})"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="#cfe6ee" stroke="{DARK}" stroke-width="2"/><g stroke="#2b5f86" stroke-width="1.8">{lines}</g></g>'


def four_rows(s, moved):
    """The sea beside the ship on each map, and who has the map."""
    for i, (who, place) in enumerate(MAPS):
        low = SHIP // place * place
        y = 12 + i * 112
        s.add(f'<clipPath id="r{i}"><rect x="0" y="{y - 10}" width="96" height="104"/></clipPath><g clip-path="url(#r{i})">{kit.person(who, 46, y + (134 if who != "abel" else 160), 1.02, 1)}</g>')
        at = sea_map(s, 100, y, 588, 98, low, low + place, place, size=22)
        x, line = at(SHIP)
        goal = at(near(SHIP, place))[0]
        if moved:
            s.dot(x, line, FAR if goal < x else NEAR, 6)
            s.arrow(x, line, goal, line, FAR if goal < x else NEAR, 5, head=16)
            s.add(paper_ship(goal, line, .8, 18))
        else:
            s.add(paper_ship(x, line, .9, 14))
            s.dot(x, line, NEAR, 5)


def draw(lang, t, num):
    # 1: four people and four maps
    s = Sheet(700, 470)
    room(s, None, 250, window=(76, 110))
    s.poly([(96, 300), (622, 300), (676, 456), (40, 456)], fill='#cfe6ee', stroke=DARK, width=2.6)
    for i in range(1, 24):
        s.line(round(96 + 526 * i / 24, 1), 302, round(40 + 636 * i / 24, 1), 454, '#2b5f86', 1.8)
    s.line(46, 436, 670, 436, '#6d98ad', 2, '8 7')
    s.add(f'<g transform="translate(240 372) rotate(90)">{kit.person("oliver", 0, 0, 1.5, 1, 10)}</g>')
    s.add(paper_ship(410, 436, .8, 14))
    s.add(kit.person('sorrel', 222, 270, 1.45, 1, -48))
    s.rect(150, 218, 220, 12, WOOD, DARK, 2, r=3)
    s.rect(164, 230, 10, 62, WOOD, DARK, 2)
    s.rect(346, 230, 10, 62, WOOD, DARK, 2)
    s.poly([(182, 204), (318, 204), (334, 217), (168, 217)], fill='#cfe6ee', stroke=DARK, width=2)
    for i in range(1, 9):
        s.line(182 + 136 * i / 9, 205, round(168 + 166 * i / 9, 1), 216, '#2b5f86', 1.6)
    s.rect(414, 234, 62, 12, WOOD, DARK, 2, r=4)
    s.line(424, 246, 420, 288, DARK, 6)
    s.line(466, 246, 470, 288, DARK, 6)
    s.add(f'<clipPath id="a1"><rect x="380" y="60" width="130" height="178"/></clipPath><g clip-path="url(#a1)">{kit.person("alice", 440, 272, 1.4, 1, -32)}</g>')
    s.path('M436 230 H486 V284 H496', stroke=INK, width=16, extra='stroke-linecap="round" stroke-linejoin="round"')
    s.path('M436 230 H486 V284 H496', stroke='#7a4a2b', width=12, extra='stroke-linecap="round" stroke-linejoin="round"')
    s.add(small_map(478, 214, 62, 42, 56 / 3, -14))
    s.add(kit.person('abel', 586, 290, 1.4, 1, 8), small_map(656, 131, 24, 18, 18, 6))
    s.add(sandwich(352, 210, .55))
    s.save('01', lang, t['four'])

    # 2: the lines beside the ship on each map
    s = Sheet(700, 458)
    four_rows(s, False)
    s.save('02', lang, t['where'])

    # 3: is the ship past the middle?
    s = Sheet(700, 180)
    at = sea_map(s, 10, 22, 680, 148, 600000, 700000, 100000, size=24)
    u, line = at(650000)
    for n in range(610000, 700000, 10000):
        s.line(at(n)[0], line - 10, at(n)[0], line + 10, '#2b5f86', 2)
    s.line(u, 6, u, 136, NEAR, 3, '8 6')
    s.text(u, 160, big(650000), size=24, bold=True)
    x = at(SHIP)[0]
    assert x < u
    s.add(paper_ship(x, line, .9, 26, turn=-38))
    s.dot(x, line, NEAR, 4.5)
    s.save('03', lang, t['middle'])

    # 4: each ship at its nearest line
    s = Sheet(700, 458)
    four_rows(s, True)
    s.save('04', lang, t['moved'])

    # 5: which digit does each map ask?
    s = Sheet(700, 420)
    digits = str(SHIP)
    for i, (who, place) in enumerate(MAPS):
        y, keep = 10 + i * 102, len(digits) - len(str(place)) + 1
        s.add(f'<clipPath id="d{i}"><rect x="30" y="{y - 8}" width="130" height="100"/></clipPath><g clip-path="url(#d{i})">{kit.person(who, 90, y + (134 if who != "abel" else 160), 1.02, 1)}</g>')
        if keep == 0:                                                       # no digit in the place of the millions: a 0 in thought
            s.add(f'<rect x="182" y="{y + 6}" width="58" height="78" rx="5" fill="#ffffff" stroke="{FAR}" stroke-width="2.4" stroke-dasharray="7 6"/>')
            s.text(211, y + 62, '0', FAR, size=50, bold=True)
        for j, d in enumerate(digits):
            x = 262 + j * 66 + (14 if j > 2 else 0)
            asked = j == keep
            s.rect(x, y + 6, 58, 78, GOLD if asked else CREAM, DARK if asked else '#c9bda3', 3.4 if asked else 1.6, r=5)
            s.text(x + 29, y + 62, d, FAR if j < keep else INK if asked else '#8f8878', size=50, bold=True)
    s.save('05', lang, t['digits'])

    # 6: the room for sandwiches
    s = Sheet(700, 400)
    coast(s, 190)
    s.rect(0, 340, 700, 60, '#d9cfba', DARK, 2)
    s.add(quay_lamp(372, 352, 1.15, on=False))
    s.add(kit.person('abel', 130, 356, 1.55, 1, 20), small_map(206, 187, 24, 18, 18, 6))
    s.rect(206, 282, 130, 72, '#9a6a3a', DARK, 2.6, r=6)
    for i in range(3):
        s.add(sandwich(238 + 33 * i, 276 - 2 * (i % 2), .62, (-12, 4, 12)[i]))
        if i < 2:
            s.add(sandwich(254 + 33 * i, 258, .62, 5 - 9 * i))
    s.rect(206, 290, 130, 64, '#9a6a3a', DARK, 2.6, r=6)
    s.add(kit.person('oliver', 560, 356, 1.55, -1, 38), sandwich(500, 200, .5))
    s.add(f'<g transform="translate(560 256) rotate(-7)"><rect x="-132" y="-17" width="264" height="34" fill="#cfe6ee" stroke="{DARK}" stroke-width="2.6"/><ellipse cx="132" cy="0" rx="8" ry="17" fill="#eef7fa" stroke="{DARK}" stroke-width="2.4"/><ellipse cx="132" cy="0" rx="3.4" ry="8" fill="none" stroke="{DARK}" stroke-width="1.8"/></g>')
    s.save('06', lang, t['lunch'])

    # 7: at home
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#eadcc4')
    for i, gap in enumerate((9, 22, 48, 128)):
        x = 26 + i * 168
        s.rect(x, 20, 144, 160, '#fffdf7', DARK, 2.4, r=6)
        s.rect(x + 8, 28, 128, 144, '#dcecf2')
        n = 0
        while 8 + gap * n <= 136 + .1:
            s.line(x + 8 + gap * n, 28, x + 8 + gap * n, 172, '#2b5f86', 2.4)
            n += 1
    s.rect(232, 208, 236, 62, '#fffdf7', DARK, 2.4, r=3)
    s.text(350, 253, big(HOME), size=42, bold=True)
    s.save('07', lang, t['home'])


both(draw, TEXT)
