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
               mark='The short yellow strip with 27 lies on the right end of the long white strip', fold='The right end of the strip, with the yellow 27, is folded under, and the white part that one still sees has a question mark', open='One strip has a white part with 54 and a yellow part with 27, and the bracket over both says 81',
               paw='Euclid the cat stretches out a paw in front of the tray, and a brown button has rolled under the cupboard', home='A strip of paper with six buttons drawn on it, and its right end is folded under'),
    'vi': dict(found='Nell cầm cây gậy dài đứng cạnh tủ, trên sàn có những hàng cúc áo', all='Một khay đầy cúc nâu xếp thành từng hàng mười chiếc', two='Một băng giấy dài ghi 81 và một băng ngắn ghi 27 nằm trên sàn',
               mark='Băng ngắn màu vàng ghi 27 nằm chồng lên đầu bên phải của băng dài màu trắng', fold='Đầu bên phải của băng giấy, phần màu vàng ghi 27, đã gập xuống dưới, phần trắng còn nhìn thấy có dấu hỏi', open='Một băng giấy gồm phần trắng ghi 54 và phần vàng ghi 27, dấu ngoặc phía trên ghi 81',
               paw='Mèo Euclid thò chân ra trước khay cúc, một chiếc cúc nâu đã lăn vào gầm tủ', home='Băng giấy có vẽ sáu chiếc cúc, đầu bên phải đã gập xuống dưới'),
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

    # 4: the short strip lies on the end of the long one
    s = studio(270, 30, scraps=((40, 230),))
    strips(s, 66, 92, [NOW], 7, labels=[''], h=62, whole=NOW, size=30)
    edges = strips(s, 66 + 7 * BEFORE, 98, [FOUND], 7, h=62, size=30, colours=(2,))
    hand(s, edges[0] + 38, 146, 'oliver', -8, 1.2)
    s.save('04', lang, t['mark'])

    # 5: the end is folded under
    s = studio(270, 40, scraps=((40, 230),))
    edges = strips(s, 66, 92, [BEFORE, FOUND], 7, labels=['?', str(FOUND)], h=62, folded=(1,), size=30, colours=(0, 2))
    hand(s, edges[1] - 50, 142, 'oliver', -8, 1.2)
    s.save('05', lang, t['fold'])

    # 6: open again
    s = paper_sheet(210)
    strips(s, 66, 104, [BEFORE, FOUND], 7, h=66, whole=NOW, size=30, colours=(0, 2))
    s.save('06', lang, t['open'])

    # 7: one button has rolled from the tray to the dark place under the cupboard
    s = studio(290, 110)
    cupboard(s, 40, 222, 1.1)
    s.rect(496, 196, 186, 76, WOOD, INK, 3, r=10)
    s.rect(506, 206, 166, 56, '#e9d3a8', DARK, 2, r=5)
    for i in range(12):
        s.add(button(526 + 25 * (i % 6) + i // 6 * 3, 222 + 24 * (i // 6), 10, BROWN_BUTTON))
    for i in range(8):
        s.path(f'M{206 + 27 * i} {224 - 4 * (i % 2)} q8 -7 16 0', stroke=DARK, width=2.4, opacity=0, extra='stroke-linecap="round"')
    s.path('M462 232 Q434 246 428 248', stroke='#26241f', width=13, opacity=0, extra='stroke-linecap="round"')
    s.add(button(160, 208, 13, BROWN_BUTTON), kit.cat(474, 254, 1.9, '#26241f', -1))
    s.save('07', lang, t['paw'])

    # 8: at home
    s = table_top(190)
    edges = strips(s, 75, 62, [SHOWN, HIDDEN], 55, labels=['', ''], h=62, folded=(1,), colours=(0, 0))
    for i in range(SHOWN):
        s.add(button(75 + 54 * i + 25, 93, 15, BROWN_BUTTON))
    assert edges[1] == 75 + 55 * SHOWN
    s.save('08', lang, t['home'])


both(draw, TEXT)
