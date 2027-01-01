"""The pictures of S2 8.2: 27 brown buttons come out from under the cupboard, 81 are there now, and the strip shows what was there before."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
import kit
from floor import BROWN_BUTTON, button, cupboard, hand, paper_sheet, rows, studio, table_top
from lane import DARK, INK, WOOD, guest, hand_of, strips
from sheet import both

NOW, FOUND = 81, 27
BEFORE = NOW - FOUND
assert BEFORE == 54 and NOW + FOUND == 108 and NOW - 20 == 61 and 61 - 7 == BEFORE and 50 + 20 == 70 and 4 + 7 == 11 and 70 + 11 == NOW
SHOWN, HIDDEN = 6, 4
assert SHOWN + HIDDEN == 10

TEXT = {
    'en': dict(found='Nell stands beside a cupboard with a long stick, and buttons lie on the floor in rows', all='A tray full of brown buttons in rows of ten', two='A long strip with 81 and a short strip with 27 lie on the floor',
               fold='The right end of the long strip, with 27, is folded under, and the part that one still sees has a question mark', open='One strip has the parts 54 and 27, and the bracket over both says 81',
               paw='Euclid the cat gives a brown button a push, and it rolls towards the cupboard', home='A strip of paper with six buttons drawn on it, and its right end is folded under'),
    'vi': dict(found='Nell cầm cây gậy dài đứng cạnh tủ, trên sàn có những hàng cúc áo', all='Một khay đầy cúc nâu xếp thành từng hàng mười chiếc', two='Một băng giấy dài ghi 81 và một băng ngắn ghi 27 nằm trên sàn',
               fold='Đầu bên phải của băng dài, phần ghi 27, đã gập xuống dưới, phần còn nhìn thấy có dấu hỏi', open='Một băng giấy gồm hai phần 54 và 27, dấu ngoặc phía trên ghi 81',
               paw='Mèo Euclid khều một chiếc cúc nâu, chiếc cúc lăn về phía cái tủ', home='Băng giấy có vẽ sáu chiếc cúc, đầu bên phải đã gập xuống dưới'),
}


def draw(lang, t, num):
    # 1: what lay under the cupboard
    s = studio(390, 170, window=420)
    cupboard(s, 24, 226)
    s.add(guest('nell', 226, 250, 1.2, -1, -20, holding=False))
    x, y = hand_of('nell', 226, 250, 1.2, -1, -20)
    s.line(x + 14, y - 22, x - 44, y + 72, DARK, 7)
    s.add(kit.person('alice', 500, 250, 1.2, -1), kit.person('oliver', 590, 252, 1.2, -1))
    rows(s, 190, 288, FOUND, 35, 13)
    s.save('01', lang, t['found'])

    # 2: all the buttons that there are
    s = studio(392, 20)
    s.rect(140, 34, 420, 346, WOOD, INK, 3, r=12)
    s.rect(154, 48, 392, 318, '#e9d3a8', DARK, 2, r=6)
    rows(s, 192, 69, NOW, 35, 13)
    s.save('02', lang, t['all'])

    # 3: two strips
    s = studio(300, 40, scraps=((640, 250), (420, 262)))
    strips(s, 66, 82, [NOW], 7, h=62, size=30)
    strips(s, 66, 192, [FOUND], 7, h=62, size=30, colours=(2,))
    s.save('03', lang, t['two'])

    # 4: the end is folded under
    s = studio(270, 40, scraps=((40, 230),))
    edges = strips(s, 66, 92, [BEFORE, FOUND], 7, labels=['?', str(FOUND)], h=62, folded=(1,), size=30, colours=(0, 0))
    hand(s, edges[1] - 50, 142, 'oliver', -8, 1.2)
    s.save('04', lang, t['fold'])

    # 5: open again
    s = paper_sheet(210)
    strips(s, 66, 104, [BEFORE, FOUND], 7, h=66, whole=NOW, size=30, colours=(0, 0))
    s.save('05', lang, t['open'])

    # 6: one button rolls away
    s = studio(290, 110)
    cupboard(s, 60, 212, 1.0)
    for i in range(4):
        s.path(f'M{322 + 22 * i} {226 - 4 * (i % 2)} q7 -6 14 0', stroke=DARK, width=2.4, opacity=0, extra='stroke-linecap="round"')
    s.path('M452 222 Q424 236 418 238', stroke='#26241f', width=13, opacity=0, extra='stroke-linecap="round"')
    s.add(button(300, 226, 15, BROWN_BUTTON), kit.cat(470, 244, 1.9, '#26241f', -1))
    s.save('06', lang, t['paw'])

    # 7: at home
    s = table_top(190)
    edges = strips(s, 75, 62, [SHOWN, HIDDEN], 55, labels=['', ''], h=62, folded=(1,), colours=(0, 0))
    for i in range(SHOWN):
        s.add(button(75 + 54 * i + 25, 93, 15, BROWN_BUTTON))
    assert edges[1] == 75 + 55 * SHOWN
    s.save('07', lang, t['home'])


both(draw, TEXT)
