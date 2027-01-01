"""The pictures of S5 1.5. The numbers of the animals come from sums.py."""
import sys
from pathlib import Path

from cakes import BRASS, CREAM, DARK, INK, OAK, OAK_TOP, TIN, cloth, shop
from sheet import Sheet, both
from sums import ALL, ELEPHANTS, FAIR, HEAPS, MICE, ROWS, WEIGHS, count

sys.path.append(str(Path(__file__).parents[1]))
from doorway import button, elephant, mouse, who

TEXT = {
    'en': dict(tray='A tray with three rows. Four elephants stand in the first row, and four mice sit in each of the two other rows', heaps='Three heaps of animals. The first one has 6 animals, the second one has 4, and the third one has 2',
               rows='Three small children stand behind a table. In front of the first one stand four elephants, and in front of each of the others sit four mice', scales='A pair of scales. One elephant stands on the left side, and four mice sit on the right side. Both sides are at the same height',
               fair='The three children again. The first and the second one have two elephants each, and the third one has eight mice. All of them smile', home='Twelve buttons lie together. Below them stand four empty plates'),
    'vi': dict(tray='Một chiếc khay có ba hàng. Hàng đầu có bốn con voi, hai hàng sau mỗi hàng có bốn con chuột', heaps='Ba đống con vật. Đống thứ nhất có 6 con, đống thứ hai có 4 con, đống thứ ba có 2 con',
               rows='Ba em nhỏ đứng sau một chiếc bàn. Trước mặt em thứ nhất có bốn con voi, trước mặt mỗi em kia có bốn con chuột', scales='Một chiếc cân hai đĩa. Đĩa bên trái có một con voi, đĩa bên phải có bốn con chuột. Hai đĩa cao bằng nhau',
               fair='Vẫn ba em nhỏ ấy. Em thứ nhất và em thứ hai mỗi em có hai con voi, em thứ ba có tám con chuột. Cả ba đều cười', home='Mười hai chiếc cúc áo nằm cạnh nhau. Bên dưới có bốn chiếc đĩa trống'),
}
KIDS = [('oliver', dict(coat='#55753a', hair='#b5622d')), ('alice', dict(coat='#a8492e', hair='#c9a25a')), ('oliver', dict(coat='#7c5aa6', hair='#26211f'))]


def herd(s, x, y, share, k=1.0, wide=None):
    """Elephants in rows of two, mice in rows of four, standing on y; x is the middle."""
    elephants, mice = share
    for i in range(elephants):
        s.add(elephant(x + (i % 2 - .5) * 98 * k, y - 74 * k * (1 - i // 2), k) if elephants > 2 else elephant(x + (i - (elephants - 1) / 2) * 98 * k, y, k))
    for i in range(mice):
        row, n = i // 4, min(4, mice - i // 4 * 4)
        s.add(mouse(x + (i % 4 - (n - 1) / 2) * 52 * k, y - 36 * k * ((mice - 1) // 4 - row), k))


def table(s, top):
    s.rect(0, top, 700, 130, OAK_TOP, DARK, 2.4)
    s.rect(0, top + 130, 700, s.h - top - 130, OAK, DARK, 2)


def children(s, top, faces):
    for i, face in enumerate(faces):
        s.add(who(KIDS[i], 122 + 228 * i, top + 46, 1.35, 1, -70, face))


def draw(lang, t, num):
    # 1 the tray
    s = Sheet(700, 400)
    cloth(s)
    s.rect(70, 26, 560, 348, TIN, INK, 2.8, r=14)
    s.rect(84, 40, 532, 320, CREAM, '#5d6a71', 2, r=8)
    for i in range(ELEPHANTS):
        s.add(elephant(152 + 132 * i, 160, 1.15))
    for i in range(MICE):
        s.add(mouse(152 + 132 * (i % 4), 246 + 88 * (i // 4), 1.5))
    s.save('01', lang, t['tray'])

    # 2 the heaps of Oliver
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, OAK_TOP)
    places = (([(74, 160), (172, 160), (270, 160)], [(90, 212), (165, 212), (240, 212)]), ([(430, 150)], [(372, 200), (430, 200), (488, 200)]), ([], [(600, 190), (656, 190)]))
    assert [(len(a), len(b)) for a, b in places] == HEAPS
    for big, small in places:
        for x, y in big:
            s.add(elephant(x, y - 62, 1))
        for x, y in small:
            s.add(mouse(x, y - 62, 1.1))
    for x, w, (a, b) in ((172, 300, HEAPS[0]), (430, 180, HEAPS[1]), (628, 120, HEAPS[2])):
        s.path(f'M{x - w / 2 + 6} 166 Q{x} 196 {x + w / 2 - 6} 166', stroke=DARK, width=3)
        s.text(x, 250, str(a + b), size=44, bold=True)
    s.save('02', lang, t['heaps'])

    # 3 and 5 the children with their shares
    for name, shares, faces, alt in (('03', ROWS, (None, 'down', 'down'), 'rows'), ('05', FAIR, (None, None, None), 'fair')):
        s = Sheet(700, 400)
        shop(s, ground=300, rail=False, lamp=True)
        children(s, 206, faces)
        table(s, 206)
        for i, share in enumerate(shares):
            herd(s, 122 + 228 * i, 322 if count(share) != 2 else 310, share, .78 if share[0] > 2 else .88 if share[1] else 1)
        s.save(name, lang, t[alt])

    # 4 the scales
    s = Sheet(700, 360)
    shop(s, ground=270, rail=False, lamp=False)
    s.rect(0, 306, 700, 24, OAK_TOP, DARK, 2.4)
    s.rect(0, 330, 700, 30, OAK, DARK, 2)
    s.rect(270, 288, 160, 18, BRASS, DARK, 2.4, r=5)
    s.rect(343, 76, 14, 214, BRASS, DARK, 2.4)
    s.rect(140, 82, 420, 11, BRASS, DARK, 2.4, r=5)
    s.add(f'<circle cx="350" cy="76" r="13" fill="{BRASS}" stroke="{DARK}" stroke-width="2.6"/>')
    for x in (150, 550):
        s.path(f'M{x} 90 L{x - 104} 240 M{x} 90 L{x + 104} 240', stroke=DARK, width=2.2)
        s.path(f'M{x - 114} 240 H{x + 114} Q{x + 94} 266 {x} 266 Q{x - 94} 266 {x - 114} 240 Z', fill=BRASS, stroke=DARK, width=2.6)
    s.add(elephant(150, 240, 1.15))
    for i in range(WEIGHS):
        s.add(mouse(550 + (i - 1.5) * 46, 240, .92))
    s.save('04', lang, t['scales'])

    # 6 at home
    s = Sheet(700, 330)
    cloth(s)
    for i in range(ALL):
        s.add(button(75 + 110 * (i % 6), 62 + 76 * (i // 6), 27, '#3f78b5'))
    for i in range(4):
        x = 104 + 164 * i
        s.add(f'<ellipse cx="{x}" cy="258" rx="74" ry="40" fill="#fff" stroke="{INK}" stroke-width="2.6"/><ellipse cx="{x}" cy="256" rx="50" ry="25" fill="none" stroke="#9fb0b8" stroke-width="2"/>')
    s.save('06', lang, t['home'])


both(draw, TEXT)
