"""The pictures of S2 9.3: a string of two centimetres, a string of two metres, and five metres and nine centimetres.

One metre is 100 steps of the white line, as one big bundle is 100 rods. 5 m and 9 cm are 509 cm, not 59.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from building import BOARD_EDGE, CREAM, INK, long_cat, pencil, ruler, site, string
from lane import guest, heap, heap_width, wall
from sheet import Sheet, both

METRE, SHORT, LONG = 100, 2, 200
FRONT = (5, 9)                                           # the front of the house: metres and centimetres
RIGHT, WRONG = FRONT[0] * METRE + FRONT[1], 59
assert LONG == 2 * METRE and RIGHT == 509 and WRONG < METRE
SCENE = 1.44                                             # one centimetre in the pictures with people
OLIVER, ALICE = 131, 118

TEXT = {
    'en': dict(call='Two!', hole='Alice and Oliver stand before a wall, and a voice comes out of a hole', short='A red string lies on a ruler from 0 to 2', beard='William from near, with a very short red string in his beard', line='A red string lies along the white line from 0 to 200',
               door='The red string with a stone hangs in the doorway, and the stone is just above the floor', rods='Two heaps of rods: five bundles of ten and nine rods, and five bundles of a hundred and nine rods', shake='William shakes his beard, and a short string and a pencil fall out', home='Two hands hold a red string beside Alice, one end on the floor and the knot at the height of her eyes'),
    'vi': dict(call='Hai!', hole='Alice và Oliver đứng trước bức tường, có tiếng gọi vọng ra từ một cái lỗ', short='Sợi dây đỏ nằm trên thước từ số 0 đến số 2', beard='Bác William nhìn gần, trong râu có một mẩu dây đỏ ngắn tí', line='Sợi dây đỏ nằm dọc đường sơn trắng từ 0 đến 200',
               door='Sợi dây đỏ buộc hòn đá treo trong khung cửa, từ trên xuống sát sàn', rods='Hai đống que: năm bó mười với chín que, và năm bó một trăm với chín que', shake='Bác William giũ râu, một mẩu dây và một cây bút chì rơi ra', home='Hai bàn tay giữ sợi dây đỏ cạnh Alice, một đầu dây ở sàn, nút thắt ở ngang mắt cô bé'),
}


def planks(s, x, w, bottom):
    """The new wall: boards from the ceiling to the floor."""
    s.rect(x, 0, w, bottom, '#e6cf9f', BOARD_EDGE, 3)
    for a in range(int(x) + 62, int(x + w), 62):
        s.line(a, 2, a, bottom - 2, '#c9ad74', 2.4)


def hole(s, x, y, r=24):
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .9}" fill="#4a3523" stroke="{BOARD_EDGE}" stroke-width="4"/>')


def draw(lang, t, num):
    s = Sheet(700, 380)                                                          # 1: a voice in the wall
    site(s, 250, window=(60, 40, 130, 84))
    planks(s, 420, 290, 262)
    hole(s, 480, 150)
    s.path('M452 150 L404 128 Q396 96 340 92 Q262 90 262 130 Q262 172 340 172 Q392 170 406 146 Z', CREAM, INK, 2.6)
    s.text(334, 143, t['call'], size=34, bold=True)
    s.add(kit.person('alice', 130, 344, 1.6, 1, -30), kit.person('oliver', 240, 344, 1.6, 1, -20))
    s.save('01', lang, t['hole'])

    s = Sheet(700, 220)                                                          # 2: two centimetres
    s.rect(0, 0, 700, 220, '#e9d2a4')
    at = ruler(s, 70, 104, 56, 0, 10, h=70, size=26, zero=24)
    string(s, f'M{at(0)} 82 H{at(SHORT)}', 1.9)
    s.save('02', lang, t['short'])

    s = Sheet(700, 400)                                                          # 3: the beard
    site(s, 396)
    planks(s, 0, 190, 400)
    hole(s, 120, 180, 34)
    k, x, y = 3.3, 380, 590
    s.add(guest('william', x, y, k, -1, -20))
    string(s, f'M{x - 12} {y - 84 * k} l13 24', 1.3)
    s.save('03', lang, t['beard'])

    s = Sheet(700, 230)                                                          # 4: two metres on the white line
    s.rect(0, 0, 700, 230, '#b7cf96')
    unit = 2.9
    at = wall(s, 60, 62, 212 * unit, 0, 212, numbers=(0, 50, 100, 150, 200), size=24)
    s.rect(0, 126, 700, 104, '#ecdcb4')
    for n in (0, METRE, LONG):
        s.line(at(n), 118, at(n), 176, '#8a6238', 2.4, dash='5 5')
    string(s, f'M{at(0)} 166 H{at(LONG)}', 1.5)
    s.add(f'<circle cx="{at(LONG)}" cy="166" r="8" fill="#c8321e" stroke="#7d1c10" stroke-width="2.4"/>')
    s.save('04', lang, t['line'])

    s = Sheet(700, 400)                                                          # 5: the string in the doorway
    site(s, 262)
    top, floor, x, w = 362 - LONG * SCENE, 362, 300, 96 * SCENE
    s.rect(x, top, w, floor - top, '#dff0f4')
    s.path(f'M{x} 262 q40 -28 76 -6 t{w - 76:.0f} -8 V{floor} H{x} Z', fill='#b7cf96')
    for a, b, c, d in ((x - 16, top - 16, 16, floor - top + 16), (x + w, top - 16, 16, floor - top + 16), (x - 16, top - 16, w + 32, 16)):
        s.rect(a, b, c, d, '#e0b878', BOARD_EDGE, 2.4)
    string(s, f'M{x + 60} {top - 8} V{floor - 42}')                          # some of the string goes round the nail and round the stone
    s.add(f'<circle cx="{x + 60}" cy="{top - 8}" r="6" fill="#c8321e" stroke="#7d1c10" stroke-width="2"/>')
    s.add(f'<ellipse cx="{x + 60}" cy="{floor - 32}" rx="15" ry="11" fill="#9aa0a0" stroke="{INK}" stroke-width="2.4"/>')
    string(s, f'M{x + 60} {floor - 44} V{floor - 20}', .8)
    s.add(guest('william', 180, 366, 1.6, 1, 50), kit.person('oliver', 530, 366, 1.6, -1, 10), kit.person('alice', 620, 366, 1.6, -1, -30))
    s.save('05', lang, t['door'])

    s = Sheet(700, 300)                                                          # 6: 59 and 509
    s.rect(0, 0, 700, 300, '#f3e4c8')
    s.line(0, 150, 700, 150, '#d8bd88', 3)
    k = .58
    for y, big, red in ((120, 0, 5), (270, 5, 0)):
        s.add(heap(20, y, big, red, FRONT[1], k))
        assert 20 + heap_width(big, red, FRONT[1], k) < 610
        s.text(652, y - 24, str(big * 100 + red * 10 + FRONT[1]), size=38, bold=True)
    s.save('06', lang, t['rods'])

    s = Sheet(700, 380)                                                          # 7: the evening
    site(s, 250, window=(70, 40, 150, 100))
    s.add(guest('william', 360, 344, 1.6, 1, 70))
    for a, b in ((-40, -6), (-44, 12), (44, -6), (48, 12)):
        s.path(f'M{366 + a} {206 + b} q{-5 if a < 0 else 5} 8 0 16', stroke=INK, width=2.6, opacity=0)
    string(s, 'M420 270 q10 -10 18 0 t18 0', 1.1)
    pencil(s, 430, 510, 310, 15)
    s.add(long_cat(120, 346, 40 * SCENE, .9))
    s.save('07', lang, t['shake'])

    s = Sheet(700, 360)                                                          # 8: at home
    s.rect(0, 0, 700, 310, '#f3e4c8')
    for a in range(50, 700, 100):
        s.line(a, 0, a, 300, '#e4cfa6', 2.4)
    s.rect(0, 310, 700, 50, '#cfa673')
    s.rect(0, 296, 700, 14, '#b98a50', BOARD_EDGE, 2)
    k, floor = 2.35, 330
    unit = k * 104 / ALICE
    knot = floor - METRE * unit
    s.line(262, knot, 340, knot, '#8a6238', 2.4, dash='7 6')
    string(s, f'M262 {knot - 22} V{floor - 4}', 1.3)
    s.add(f'<circle cx="262" cy="{knot}" r="10" fill="#c8321e" stroke="#7d1c10" stroke-width="2.6"/>')
    for hand, start in ((knot - 26, 172), (floor - 4, 214)):                      # the two hands of the one who helps
        s.path(f'M-20 {start} L238 {hand:.0f}', stroke=INK, width=33, opacity=0)
        s.path(f'M-20 {start} L238 {hand:.0f}', stroke='#8a5a83', width=28, opacity=0)
        s.add(f'<circle cx="254" cy="{hand}" r="17" fill="{kit.SKIN}" stroke="{INK}" stroke-width="2.6"/>')
    s.add(kit.person('alice', 380, floor, k, -1, -62))
    s.save('08', lang, t['home'])

both(draw, TEXT)
