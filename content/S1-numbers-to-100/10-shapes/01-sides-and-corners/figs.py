"""The pictures of S1 10.1: one striped sail in many positions, the walk of a finger, a round cloth, a napkin and nine scraps.

A flat shape is a list of corners. The sail is the same list each time, only turned, and the asserts count corners and angles.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from landing import INK, guest, rope
from loft import (
    BLUE,
    GREEN,
    RED,
    SAIL,
    SHOW,
    WHITE,
    YELLOW,
    cap,
    cloth,
    corner_angles,
    finger,
    hang,
    oliver,
    oliver_bent,
    ring,
    room,
    sail,
    sand,
    table,
    turned,
    walk,
)
from sheet import Sheet, both

HANGS = [(0,), (1, 2), (2,), (2, 0)]                                                # four other ways to hang the sail: the corners that are at the rope
assert len(SAIL) == 3
for pins in [(1,), *HANGS]:
    assert corner_angles(hang(SAIL, pins, 0, 0)) == corner_angles(SAIL)            # turning changes no corner

# nine scraps on the floor: a name, the shape and its place. Five of them are triangles.
TRIANGLES = {
    'A': ([(-58, 44), (58, 44), (0, -56)], 90, 92, RED, 0),
    'C': ([(-64, 6), (70, -8), (70, 8)], 372, 76, BLUE, -14),                      # very thin
    'E': ([(-44, -46), (52, -28), (-6, 60)], 92, 250, GREEN, 0),                   # on a corner
    'F': ([(-72, 42), (-20, 42), (74, -48)], 250, 262, YELLOW, 0),                 # leans far over
    'H': ([(-17, 13), (17, 13), (0, -17)], 490, 288, RED, 24),                     # small
}
OTHERS = {'B': (230, 92), 'D': (560, 84), 'G': (392, 262), 'I': (606, 252)}         # a round side, a cut corner, a gap, no corner
assert len(TRIANGLES) == 5 and len(OTHERS) == 4 and all(len(p) == 3 for p, *_ in TRIANGLES.values())

TEXT = {
    'en': dict(hang='A striped sail hangs on a rope in a light room, two corners at the rope and one point down. Alma sits at the table, and behind the window two boats have sails with the point up',
               bent='Oliver bends down and looks through his own legs at the sail, and his cap lies on the sand upside down', walk='The sail lies on the sand. A dotted line with an arrow goes round it beside its sides, and a hand points at the corner where it begins',
               round='A black cat sits on a round red cloth, a dotted line goes round its edge, and Alma holds up a brass ring', one='Alice has hung the sail on the rope by one ring only, and it hangs askew. Oliver has no cap on, his cap lies in the sand upside down',
               four='The same striped sail four times on the rope, by one ring or by two, and each time another way round', home='A square napkin with a line from corner to corner, and the folded napkin with a finger and a spoon at one corner. Three more spoons lie beside it',
               scraps='Nine scraps with the letters A to I lie on the sand, some thin, small or askew, one with a round side, one with a gap'),
    'vi': dict(hang='Trong căn phòng sáng, cánh buồm kẻ sọc treo trên dây, hai góc ở phía trên, một góc chúc xuống. Cô Alma ngồi bên bàn, ngoài cửa sổ hai chiếc thuyền có buồm chĩa góc nhọn lên trời',
               bent='Oliver cúi xuống nhìn cánh buồm qua hai chân mình, chiếc mũ nằm ngửa trên cát', walk='Cánh buồm nằm trên cát. Một đường chấm có mũi tên đi vòng quanh, sát các cạnh, ngón tay chỉ vào góc bắt đầu',
               round='Chú mèo đen ngồi trên tấm vải tròn màu đỏ, một đường chấm chạy quanh mép vải, cô Alma giơ một chiếc khuyên đồng', one='Alice treo cánh buồm lên dây bằng một chiếc khuyên, cánh buồm nghiêng hẳn sang một bên. Oliver để đầu trần, chiếc mũ nằm ngửa trên cát',
               four='Vẫn cánh buồm kẻ sọc ấy treo bốn lần trên dây, khi móc một khuyên, khi móc hai khuyên, mỗi lần một kiểu', home='Chiếc khăn ăn vuông có một đường nối hai góc, và chiếc khăn đã gấp, một góc có ngón tay chỉ vào và một cái thìa. Ba cái thìa nữa nằm bên cạnh',
               scraps='Chín mảnh vải mang chữ A đến I nằm trên cát, có mảnh gầy, mảnh bé, mảnh xiêu, một mảnh có cạnh cong, một mảnh bị hở'),
}


def spoon(x, y, turn):
    return (f'<g transform="translate({x} {y}) rotate({turn})" stroke="{INK}" stroke-width="1.8"><path d="M0 12 V62" stroke-width="9" stroke-linecap="round"/><path d="M0 12 V62" stroke="#c9ced2" stroke-width="5.6" stroke-linecap="round"/>'
            '<ellipse rx="12" ry="17" fill="#c9ced2"/><ellipse cx="-2" cy="-1" rx="7" ry="11" fill="#e9edef" stroke="none"/></g>')


def draw(lang, t, num):
    # 1: the sail on its head
    s = Sheet(700, 420)
    room(s, 300, (478, 84))
    rope(s, 'M0 52 Q350 66 700 48', .8)
    points = turned(SAIL, 0, 300, 152, 1.0)
    s.add(guest('alma', 88, 372, 1.0, 1, -12), oliver(470, 394, .96, -1, 30), kit.cat(600, 392, .8, '#26241f', -1))
    table(s, 28, 306, 168, 84)
    s.path('M112 306 q20 -16 42 -3 q16 9 34 3 v6 h-76 Z', fill='#fffdf6', stroke=INK, width=1.8)
    sail(s, points, rings=False)
    for x, y in points[:2]:
        s.line(x, y + 3, x, y - 12, '#8a6238', 4)
    s.save('01', lang, t['hang'])

    # 2: through his own legs
    s = Sheet(700, 420)
    room(s, 284, None)
    rope(s, 'M0 30 Q350 42 700 28', .8)
    points = turned(SAIL, 0, 480, 134, 1.0)
    sail(s, points, rings=False)
    for x, y in points[:2]:
        s.line(x, y + 3, x, y - 10, '#8a6238', 4)
    s.path('M176 372 L426 226', stroke=SHOW, width=3.6, opacity=0, extra='stroke-linecap="round" stroke-dasharray="1 9"')
    s.add(oliver_bent(196, 402, 1.3), cap(66, 390, 1.15, 172))
    s.save('02', lang, t['bent'])

    # 3: the finger walks round the edge
    s = Sheet(700, 400)
    sand(s, 0, lines=False)
    points = turned(SAIL, 0, 350, 184, 1.35)
    s.poly([(x + 6, y + 7) for x, y in points], '#cdb37a')
    sail(s, points, rings=False)
    walk(s, points)
    s.save('03', lang, t['walk'])

    # 4: the round cloth
    s = Sheet(700, 400)
    room(s, 92, None)
    sand(s, 92)
    s.add(f'<circle cx="296" cy="252" r="112" fill="#cdb37a"/><circle cx="290" cy="245" r="112" fill="{RED}" stroke="{INK}" stroke-width="2.5"/><circle cx="290" cy="245" r="99" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="6 5"/>')
    s.add(kit.cat(290, 276, 1.2, '#26241f'))
    s.path('M156 245 A134 134 0 1 1 168 301', stroke=SHOW, width=4.5, opacity=0, extra='stroke-linecap="round" stroke-dasharray="1 9"')
    s.poly([(160, 283), (180, 297), (161, 306)], SHOW)
    s.add(finger(148, 245, 82, .85), guest('alma', 560, 372, 1.25, -1, 24))
    ring(s, 560 - 1.25 * (7 + 42 * .9135) - 4, 372 - 1.25 * (102 - 6 + 42 * .4067) - 12, 1.25)
    s.save('04', lang, t['round'])

    # 5: by one ring only
    s = Sheet(700, 420)
    room(s, 300, (486, 84))
    rope(s, 'M0 40 Q350 54 700 38', .8)
    points = hang(SAIL, (1,), 320, 62, 1.05)
    sail(s, points)
    s.line(320, 46, 320, 56, '#8a6238', 4)
    s.add(kit.person('alice', 470, 396, 1.0, -1, 46), kit.person('oliver', 128, 396, .96, 1, 8), cap(222, 388, 1.0, 172))
    s.save('05', lang, t['one'])

    # 6: four more ways
    s = Sheet(700, 270)
    s.rect(0, 0, 700, 270, '#fbf1dc')
    rope(s, 'M0 30 Q350 42 700 28', .8)
    sails = [hang(SAIL, pins, 0, 62, .75) for pins in HANGS]
    wide = [max(x for x, _ in p) - min(x for x, _ in p) for p in sails]
    gap = (700 - sum(wide)) / 5
    x = gap
    for pins, points, w in zip(HANGS, sails, wide, strict=True):
        move = x - min(a for a, _ in points)
        points = [(a + move, b) for a, b in points]
        for i in pins:
            s.line(points[i][0], 36, points[i][0], points[i][1] - 4, '#8a6238', 4)
        sail(s, points, k=.85)
        assert len(points) == 3 and gap > 14 and all(6 < a < 694 and b < 262 for a, b in points)
        x += w + gap
    s.save('06', lang, t['four'])

    # 7: a napkin at home
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#fbf3e2')
    s.rect(14, 14, 672, 302, '#ecd2a8', '#c9a878', 2, 16)
    cloth(s, [(84, 84), (244, 84), (244, 244), (84, 244)], BLUE)
    s.line(84, 84, 244, 244, INK, 2.5, '9 7')
    s.path('M232 74 Q282 130 210 178', stroke=SHOW, width=3.5)
    s.poly([(198, 186), (204, 166), (219, 179)], SHOW)
    fold = [(300, 228), (480, 228), (390, 138)]
    cloth(s, fold, BLUE)
    s.add(spoon(390, 112, 180), finger(422, 122, -62, .8))
    for i in range(3):                                                             # three spoons wait beside the napkin, so there are four
        s.add(spoon(540 + 46 * i, 136, 0))
    assert len(fold) == 3
    s.save('07', lang, t['home'])

    # 8: nine scraps
    s = Sheet(700, 350)
    sand(s, 0, lines=False)
    for points, x, y, colour, turn in TRIANGLES.values():
        cloth(s, turned(points, turn, x, y), colour, seam=max(abs(a) for p in points for a in p) > 50 and colour != BLUE)
    x, y = OTHERS['B']
    s.path(f'M{x - 54} {y + 40} H{x + 54} L{x} {y - 58} Q{x - 74} {y - 34} {x - 54} {y + 40} Z', fill=YELLOW, stroke=INK, width=2.5)
    x, y = OTHERS['D']
    cloth(s, [(x - 62, y + 46), (x + 62, y + 46), (x + 20, y - 42), (x - 20, y - 42)], WHITE)
    x, y = OTHERS['G']
    s.path(f'M{x + 18} {y + 44} H{x - 50} L{x} {y - 48} L{x + 52} {y + 44}', stroke=INK, width=11)
    s.path(f'M{x + 18} {y + 44} H{x - 50} L{x} {y - 48} L{x + 52} {y + 44}', stroke='#d9614c', width=6.5)
    x, y = OTHERS['I']
    s.path(f'M{x - 54} {y + 2} Q{x - 40} {y - 52} {x + 4} {y - 46} Q{x + 62} {y - 36} {x + 50} {y + 10} Q{x + 34} {y + 56} {x - 14} {y + 44} Q{x - 58} {y + 36} {x - 54} {y + 2} Z', fill=GREEN, stroke=INK, width=2.5)
    for name, at in dict(A=(90, 106), B=(222, 110), C=(398, 52), D=(560, 106), E=(92, 242), F=(200, 330), G=(392, 284), H=(524, 304), I=(604, 256)).items():
        s.text(*at, name, INK, size=22, bold=True)
    s.save('08', lang, t['scraps'])


both(draw, TEXT)
