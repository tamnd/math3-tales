"""The pictures of S2 9.5: a plank of 2 m that is also 200 cm, the saw at 85, and a gap of 1 m 30 cm in the fence.

200 - 85 = 115, and 130 - 115 = 15, which is one hand of Oliver. The slip is 85 - 2 = 83.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from building import BOARD, BOARD_EDGE, INK, SPAN, STRING, board, long_cat, saw, site, span, trestle
from lane import guest, hand_of, jump, wall, willow
from sheet import Sheet, both

PLANK, SHELF, GAP = 200, 85, 130
REST = PLANK - SHELF
assert REST == (100 - SHELF) + 100 == 115 and GAP - REST == SPAN['oliver'] == 15
RIBBONS = (100, 35)
SCENE = 1.6                                              # one centimetre in the pictures with people

TEXT = {
    'en': dict(metres='2 m', centi='200 cm', door='DOOR', start='A plank lies on two trestles. On it stand 85 cm, a pencil line and 2 m. William holds the saw', tip='The cat has jumped on the end of the plank, and the plank tips over', other='The plank lies on the floor with its other side up. It says 200 cm there',
               hops='The plank lies along the white line from 0 to 200. One hop goes from 85 to 100, and one from 100 to 200', fence='The lowest board of the fence is too short. Oliver holds his spread hand in the hole beside it', cat='The cat sits in the hole of the fence, and the word DOOR stands above him', home='A red ribbon of 1 m and a blue ribbon of 35 cm lie end to end'),
    'vi': dict(metres='2 m', centi='200 cm', door='CỬA', start='Tấm ván gác trên hai giá gỗ, trên ván có ghi 85 cm, một vạch bút chì và 2 m. Bác William cầm cưa', tip='Con mèo nhảy lên đầu tấm ván, tấm ván bênh lên', other='Tấm ván nằm trên sàn, lật mặt kia lên. Mặt này ghi 200 cm',
               hops='Tấm ván nằm dọc đường sơn trắng từ 0 đến 200. Một bước nhảy từ 85 đến 100, một bước nhảy từ 100 đến 200', fence='Tấm ván dưới cùng của hàng rào bị ngắn. Oliver xòe bàn tay đặt vào chỗ hở bên cạnh', cat='Con mèo ngồi trong chỗ hở của hàng rào, phía trên có chữ CỬA', home='Dải ruy băng đỏ 1 m và dải ruy băng xanh 35 cm nằm nối nhau'),
}


def plank(x, y, words, turn=0, line=True, unit=SCENE, h=42):
    """The plank with (x, y) as its upper left corner, turned around the middle of its length."""
    w = PLANK * unit
    g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn} {w * .65:.1f} {h})"><rect width="{w}" height="{h}" rx="2" fill="{BOARD}" stroke="{BOARD_EDGE}" stroke-width="2.6"/><path d="M14 {h * .25:.0f} h40 M{w - 70:.0f} {h * .78:.0f} h46 M{w * .5:.0f} {h * .2:.0f} h26" stroke="#c69a5a" stroke-width="2" stroke-linecap="round"/>'
    if line:
        a = SHELF * unit
        g += f'<path d="M{a} 1 V{h - 1}" stroke="{INK}" stroke-width="3" stroke-dasharray="6 4"/><text x="{a / 2:.0f}" y="{h * .5 + 8:.0f}" font-size="21" text-anchor="middle" fill="{INK}">{SHELF} cm</text>'
    return g + f'<text x="{w * .7:.0f}" y="{h * .5 + 11:.0f}" font-size="32" font-weight="700" text-anchor="middle" fill="{INK}">{words}</text></g>'


def fence(s, ground, unit, left, rows=4, h=20):
    """A fence of boards between two posts. The lowest board is missing: there is a gap, 130 centimetres wide from left. Returns where the centimetre n of the gap stands, and the height of a board."""
    high, right = h * unit, left + GAP * unit
    for i in range(1, rows):
        for a, b in ((-20, left - 9), (left - 4, right + 4), (right + 9, s.w + 20)):
            board(s, a, ground - (i + 1) * (high + 7), b - a, high)
    for a, b in ((-20, left - 9), (right + 9, s.w + 20)):
        board(s, a, ground - high - 7, b - a, high)
    for x in (left - 9, right + 9):
        s.rect(x - 9, ground - rows * (high + 7) - 20, 18, rows * (high + 7) + 30, '#b98a50', BOARD_EDGE, 2.6, r=3)
    return lambda n: left + n * unit, high


STROKES = {                                              # letters 44 high, as a thick pencil writes them, and how wide each one is
    'C': ('M33 9 Q27 0 17 0 Q0 0 0 22 Q0 44 17 44 Q27 44 33 35', 34), 'A': ('M0 44 L17 0 L34 44 M6 29 H28', 34), 'D': ('M0 0 V44 H10 Q32 44 32 22 Q32 0 10 0 Z', 32),
    'Ử': ('M0 0 V28 Q0 44 15 44 Q30 44 30 28 V0 M30 5 Q41 5 40 -8 M8 -22 Q11 -30 18 -27 Q25 -23 16 -16 V-11', 38),
    'O': ('M18 0 Q0 0 0 22 Q0 44 18 44 Q36 44 36 22 Q36 0 18 0 Z', 36), 'R': ('M0 44 V0 H14 Q29 0 29 12 Q29 24 14 24 H0 M14 24 L31 44', 30)}


def written(s, x, y, word):
    """The word that William writes on the fence, letter by letter, so that its marks stay where they belong."""
    for letter in word:
        d, w = STROKES[letter]
        s.add(f'<path transform="translate({x:.1f} {y:.1f})" d="{d}" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>')
        x += w + 18


def draw(lang, t, num):
    s = Sheet(700, 380)                                                          # 1: the plank and the saw
    site(s, 250, window=(208, 26, 120, 76))
    x, y, floor = 210, 246, 350
    for a in (.1, .65):
        trestle(s, x + PLANK * SCENE * a, y + 42, floor - y - 42)
    s.add(kit.person('oliver', 360, 318, 1.6, -1, 10), kit.person('alice', 470, 318, 1.6, -1, -10))
    s.add(plank(x, y, t['metres']))
    s.add(guest('william', 112, 356, 1.6, 1, -24))
    hx, hy = hand_of('william', 112, 356, 1.6, 1, -24)
    s.add(f'<g transform="translate({hx:.1f} {hy:.1f}) scale(-1 1)">{saw(0, 0, .8, -84)}</g>')
    s.add(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{5.4 * 1.6:.1f}" fill="{kit.SKIN}"/>')
    s.save('01', lang, t['start'])

    s = Sheet(700, 380)                                                          # 2: the cat jumps
    site(s, 250, window=(208, 26, 120, 76))
    for a in (.1, .65):
        trestle(s, x + PLANK * SCENE * a, y + 42, floor - y - 42)
    turn = 24
    s.add(plank(x, y, t['metres'], turn))
    s.add(f'<g transform="translate({x + PLANK * SCENE * .65:.1f} {y + 42}) rotate({turn}) translate({PLANK * SCENE * .35 - 74:.1f} -43)">{long_cat(0, 0, 40 * SCENE, 1)}</g>')
    s.add(guest('william', 110, 356, 1.6, 1, 70), kit.person('oliver', 584, 304, 1.6, -1, 60), kit.person('alice', 652, 304, 1.6, -1, 60))
    s.save('02', lang, t['tip'])

    s = Sheet(700, 360)                                                          # 3: the other side
    site(s, 220, window=(250, 30, 130, 84))
    s.add(guest('william', 110, 300, 1.6, 1, -20), kit.person('oliver', 520, 290, 1.6, -1, -30), kit.person('alice', 620, 290, 1.6, -1, -20))
    s.add(plank(190, 306, t['centi'], unit=1.75, line=False))
    s.add(long_cat(300, 306, 40 * 1.75, 1.05))
    s.save('03', lang, t['other'])

    s = Sheet(700, 300)                                                          # 4: two hops along the plank
    s.rect(0, 0, 700, 300, '#b7cf96')
    unit = 3
    at = wall(s, 50, 210, PLANK * unit, 0, PLANK, numbers=(0, SHELF, 100, PLANK), size=24)
    board(s, at(0), 120, PLANK * unit, 52)
    s.rect(at(0), 120, SHELF * unit, 52, '#c9bfae', BOARD_EDGE, 2.4)
    s.line(at(SHELF), 110, at(SHELF), 200, INK, 3, dash='6 4')
    jump(s, at(SHELF), at(100), 114)
    jump(s, at(100), at(PLANK), 114)
    s.save('04', lang, t['hops'])

    for n, unit, left in (('05', 3.7, 60), ('06', 7.6, -520)):                   # 5: a hand is missing; 6: a door
        s = Sheet(700, 400)
        s.rect(0, 0, 700, 400, '#dff0f4')
        s.path('M0 170 q170 -60 340 -14 t360 -16 V400 H0 Z', fill='#b7cf96')
        s.add(willow(560, 180, 1.1))
        ground = 372
        s.rect(0, ground - 8, 700, 60, '#9fbd7c')
        at, high = fence(s, ground, unit, left, rows=3)
        if n == '05':
            board(s, at(0), ground - high - 2, REST * unit, high)
            s.add(span(at(REST), ground - 30, SPAN['oliver'] * unit, 'oliver', below=False))
        else:
            s.rect(at(REST), ground - high - 2, SPAN['oliver'] * unit, high + 2, '#7f9e5f')
            board(s, at(0), ground - high - 2, REST * unit, high)
            s.add(kit.cat((at(REST) + at(GAP)) / 2, ground + 2, 1.7))
            written(s, at(REST) - 250, ground - 1.5 * high - 40, t['door'])
        s.save(n, lang, t['fence' if n == '05' else 'cat'])

    s = Sheet(700, 200)                                                          # 7: two ribbons at home
    s.rect(0, 0, 700, 200, '#cfa673')
    for y in (50, 100, 150):
        s.line(0, y, 700, y, '#b98a50', 2)
    unit, a = 4.7, 33
    for n, colour, edge, words in ((RIBBONS[0], STRING, '#7d1c10', '1 m'), (RIBBONS[1], '#3f78b5', '#23496f', '35 cm')):
        s.rect(a, 74, n * unit, 52, colour, edge, 2.6)
        s.text(a + n * unit / 2, 110, words, '#ffffff', size=30, bold=True)
        a += n * unit
    s.line(33 + 100 * unit, 52, 33 + 100 * unit, 148, INK, 3, dash='6 5')
    s.save('07', lang, t['home'])

both(draw, TEXT)
