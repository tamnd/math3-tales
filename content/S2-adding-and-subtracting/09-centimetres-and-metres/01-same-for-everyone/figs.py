"""The pictures of S2 9.1: eight hands of Oliver, eight hands of William, and the steps of the white line.

Oliver's hand is 15 steps and William's is 24. The gap is 120, so it is eight small hands or five big ones. The wrong table is 192.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from building import BOARD_EDGE, CREAM, INK, SPAN, board, long_cat, saw, sawdust, site, span, spans, table
from lane import guest, wall
from sheet import Sheet, both

HANDS, GAP = 8, 120
WRONG = HANDS * SPAN['william']
assert HANDS * SPAN['oliver'] == GAP == 5 * SPAN['william'] and WRONG == 192

TEXT = {
    'en': dict(gap="Oliver's hands lie one behind the other in the gap between two walls", plank="William's hands lie one behind the other on a long plank, and a saw waits at the end", bump='The table is longer than the gap, and the cat sleeps on the end that is left over',
               two='Two hands on the white line, both begin at 0', line="Oliver's hands lie along the white line from 0", fits='The table stands in the gap, and the cat is on it', rows='The same table with small hands on one edge and big hands on the other', home='A spread hand on a table, with a small paper at the thumb and one at the little finger'),
    'vi': dict(gap='Những gang tay của Oliver đặt nối nhau trong khoảng trống giữa hai bức tường', plank='Những gang tay của William đặt nối nhau trên một tấm ván dài, cái cưa chờ ở cuối', bump='Cái bàn dài hơn khoảng trống trong bếp, con mèo ngủ trên đầu bàn thừa ra',
               two='Hai bàn tay xòe trên đường sơn trắng, cùng bắt đầu từ số 0', line='Những gang tay của Oliver đặt nối nhau trên đường sơn trắng từ số 0', fits='Cái bàn đứng vừa trong khoảng trống, con mèo ở trên bàn', rows='Vẫn cái bàn ấy, một mép có gang tay nhỏ, mép kia có gang tay to', home='Một bàn tay xòe trên bàn, có mẩu giấy ở đầu ngón cái và ở đầu ngón út'),
}
CLOSE = 3.3                                              # one centimetre in the pictures with hands on wood
SCENE = 1.44                                             # one centimetre in the pictures with people


def kitchen(s, x):
    """The kitchen from the front: two walls that stand out, and between them the gap, 120 centimetres wide from x."""
    site(s, 236, window=(x + 42, 40, GAP * SCENE - 84, 84))
    for a, w in ((0, x), (x + GAP * SCENE, s.w - x - GAP * SCENE)):
        s.rect(a, 0, w, 258, '#e6cf9f', BOARD_EDGE, 2.6)
        for y in range(43, 258, 43):
            s.line(a + 2, y, a + w - 2, y, '#cdb27a', 2)


def draw(lang, t, num):
    s = Sheet(700, 300)                                                          # 1: eight small hands in the gap
    left = (700 - GAP * CLOSE) / 2
    site(s, 120, window=(290, 16, 120, 74))
    for a, w in ((-4, left + 4), (700 - left, left + 4)):
        s.rect(a, -4, w, 308, '#e6cf9f', BOARD_EDGE, 3)
        for y in range(46, 300, 46):
            s.line(a + 2, y, a + w - 2, y, '#cdb27a', 2)
    assert abs(spans(s, left, 160, HANDS, SPAN['oliver'] * CLOSE, 'oliver', numbers=False) - (700 - left)) < .01
    s.save('01', lang, t['gap'])

    s = Sheet(700, 260)                                                          # 2: eight big hands on a plank
    s.rect(0, 0, 700, 260, '#dcc096')
    board(s, 30, 46, 676, 150)
    end = spans(s, 30, 84, HANDS, SPAN['william'] * CLOSE, 'william', numbers=False)
    assert abs(end - 30 - WRONG * CLOSE) < .01
    s.line(end, 48, end, 194, INK, 3, dash='8 7')
    s.add(saw(end + 10, 30, .8, 0))
    sawdust(s, 560, 226, 90)
    s.save('02', lang, t['plank'])

    s = Sheet(700, 380)                                                          # 3: the table that does not go in
    x = 262
    kitchen(s, x)
    wide, high = WRONG * SCENE, 72 * SCENE
    tx = x - 30
    table(s, tx, 340 - high, wide, high)
    assert wide > GAP * SCENE
    s.add(long_cat(tx + wide - 74, 340 - high, 40 * SCENE, .9, awake=False))
    s.add(guest('william', 150, 344, 1.6, 1, -28), kit.person('oliver', 590, 344, 1.6, -1, -10))
    for dx, dy in ((-26, -50), (-8, -60), (12, -54)):
        s.line(x + 6 + dx * .4, 340 - high - 14, x + 6 + dx, 340 - high + dy, INK, 3)
    s.save('03', lang, t['bump'])

    s = Sheet(700, 560)                                                          # 4: one hand of each at the same white line
    unit, x0, y = 7.5, 90, 222
    s.rect(0, 0, 700, y, '#b7cf96')
    s.rect(0, y, 700, 560 - y, '#ecdcb4')
    at = wall(s, x0, y, 70 * unit, 0, 70, numbers=range(0, 71, 10))
    for who, tip, down in (('oliver', y - 42 - 7 - .38 * SPAN['oliver'] * unit, False), ('william', y + 64 + 8 + .38 * SPAN['william'] * unit, True)):
        s.add(span(at(0), tip, SPAN[who] * unit, who, below=down))
        for n in (0, SPAN[who]):
            s.line(at(n), tip + (12 if not down else -12) - (0 if n else (1 if not down else -1) * .2 * SPAN[who] * unit), at(n), y + (-9 if not down else 9 if n else 52), INK if not down else '#7d1c10', 3, dash='7 6')
    s.save('04', lang, t['two'])

    s = Sheet(700, 250)                                                          # 5: eight small hands along the line
    s.rect(0, 0, 700, 250, '#b7cf96')
    unit = 5
    at = wall(s, 46, 64, 125 * unit, 0, 125, numbers=range(0, 121, 20))
    s.rect(0, 128, 700, 122, '#ecdcb4')
    for i in range(HANDS + 1):
        s.line(at(i * SPAN['oliver']), 116, at(i * SPAN['oliver']), 168, '#8a6238', 2, dash='5 5')
    assert spans(s, at(0), 170, HANDS, SPAN['oliver'] * unit, 'oliver', numbers=False) == at(GAP)
    s.save('05', lang, t['line'])

    s = Sheet(700, 380)                                                          # 6: the table that fits
    kitchen(s, x)
    wide = GAP * SCENE
    table(s, x + 1, 326 - high, wide - 2, high)
    s.add(long_cat(x + 60, 326 - high, 40 * SCENE, .9))
    s.add(guest('william', 150, 352, 1.6, 1, 20), kit.person('oliver', 530, 352, 1.6, -1, 40), kit.person('alice', 610, 352, 1.6, -1, 20))
    s.save('06', lang, t['fits'])

    s = Sheet(700, 330)                                                          # 7: one table, two rows of hands
    s.rect(0, 0, 700, 330, '#dcc096')
    unit = 5
    left = (700 - GAP * unit) / 2
    board(s, left, 24, GAP * unit, 268)
    for i in range(HANDS):
        s.add(span(left + i * SPAN['oliver'] * unit, 62, SPAN['oliver'] * unit, 'oliver'))
    for i in range(5):
        s.add(span(left + i * SPAN['william'] * unit, 206, SPAN['william'] * unit, 'william'))
    s.save('07', lang, t['rows'])

    s = Sheet(700, 270)                                                          # 8: at home
    s.rect(0, 0, 700, 270, '#f3e4c8')
    board(s, -10, 40, 720, 240)
    a, w = 90, 190
    s.add(span(a, 120, w, 'oliver'))
    for b in (a, a + w, a + 2 * w):
        s.poly([(b, 100), (b - 11, 66), (b + 11, 66)], CREAM, INK, 2.2)
    s.path(f'M{a + w + 14} 84 H{a + 2 * w - 14}', stroke=INK, width=3, opacity=0, extra='stroke-dasharray="2 9" stroke-linecap="round"')
    s.save('08', lang, t['home'])

both(draw, TEXT)
