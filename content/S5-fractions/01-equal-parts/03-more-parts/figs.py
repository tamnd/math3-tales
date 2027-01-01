"""The pictures of S5 1.3. All lengths come from sums.py."""
import sys
from pathlib import Path

from cakes import BRASS, CREAM, DARK, GOLD, INK, OAK, OAK_TOP, PAPER_A, RUST, TIN, WOOD, cake, cloth, corner, guest, shop, tag
from sheet import Sheet, both
from sums import CAKE, LEFT, ONE, PARTS, READ

sys.path.append(str(Path(__file__).parents[1]))
from doorway import who

TEXT = {
    'en': dict(five='Berta stands behind a cake in five equal pieces. Beside it stand a pot of blue paint, a piece of chalk and a tag with 5 above and 5 below its line', four='Four pieces are on the tray, and the place of the fifth one is empty. The tag says 4 above and 5 below',
               wrong='Three pieces are on the tray, and two places are empty. Oliver stands beside a tag with 3 above and 2 below', read='A man with a long box under his arm thinks of a cake of three halves, 90 cm long. On the counter stands a tray of 60 cm with three small pieces',
               right='Three pieces are on the tray, and two places are empty. One piece is 12 cm long. The tag says 3 above and 5 below', blank='Two trays with five places. Two pieces are on the first one, and one piece is on the second one. On both tags only the 5 below the line is there',
               zero='The tray has five empty places. The tag says 0 above and 5 below. Professor Abel sits at his table with a cup of tea, and the cat sleeps', home='Five cards lie side by side. Three are pink, and two are turned over. Beside them lies a paper with a 5 below the line and an empty field above it', cm=' cm'),
    'vi': dict(five='Bác Berta đứng sau chiếc bánh cắt thành năm miếng bằng nhau. Bên cạnh có lọ sơn xanh, viên phấn và tấm thẻ có số 5 ở trên, số 5 ở dưới dấu gạch ngang', four='Trên khay có bốn miếng, chỗ của miếng thứ năm để trống. Tấm thẻ có số 4 ở trên, số 5 ở dưới',
               wrong='Trên khay có ba miếng, hai chỗ để trống. Oliver đứng bên tấm thẻ có số 3 ở trên, số 2 ở dưới', read='Một ông khách cắp chiếc hộp dài, nghĩ đến chiếc bánh gồm ba nửa, dài 90 cm. Trên quầy là chiếc khay 60 cm với ba miếng nhỏ',
               right='Trên khay có ba miếng, hai chỗ để trống. Một miếng dài 12 cm. Tấm thẻ có số 3 ở trên, số 5 ở dưới', blank='Hai chiếc khay, mỗi chiếc có năm chỗ. Khay thứ nhất có hai miếng, khay thứ hai có một miếng. Trên hai tấm thẻ mới chỉ có số 5 ở dưới dấu gạch ngang',
               zero='Trên khay có năm chỗ trống. Tấm thẻ có số 0 ở trên, số 5 ở dưới. Ông Abel ngồi bên bàn với tách trà, con mèo đang ngủ', home='Năm tấm bìa xếp cạnh nhau. Ba tấm màu hồng, hai tấm lật úp. Bên cạnh là tờ giấy có số 5 ở dưới dấu gạch ngang, ô ở trên để trống', cm=' cm'),
}


def room(high, top, lamp=False):
    s = Sheet(700, high)
    shop(s, ground=top + 60, rail=False, lamp=lamp)
    return s


def table_top(s, top):
    s.rect(0, top, 700, 24, OAK_TOP, DARK, 2.4)
    s.rect(0, top + 24, 700, s.h - top - 24, OAK, DARK, 2)


def pot(x, y, k=1.0):
    """The pot of blue paint with a brush; it stands on (x, y)."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"><path d="M6 -44 L26 -88" stroke="{WOOD}" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M-24 -44 H24 L21 0 H-21 Z" fill="{TIN}"/><ellipse cy="-44" rx="24" ry="7" fill="#2450a0"/><path d="M-20 -41 v16 q4 6 7 0 v-13 Z" fill="#2450a0" stroke="none"/></g>')


def chalk(x, y, k=1.0):
    return f'<g transform="translate({x} {y}) scale({k})"><rect x="-22" y="-12" width="44" height="12" rx="4" fill="#fffdf7" stroke="{INK}" stroke-width="2"/></g>'


def draw(lang, t, num):
    # 1 five fifths
    s = room(370, 268)
    s.add(guest('berta', 300, 330, 1.5, 1))
    table_top(s, 268)
    cake(s, 26, 268, 440, PARTS, k=1.25)
    s.add(tag(528, 268, 5, 5, 1.5), pot(612, 268, 1.1), chalk(664, 268, 1))
    s.save('01', lang, t['five'])

    # 2 four fifths
    s = room(300, 226)
    table_top(s, 226)
    cake(s, 26, 226, 470, PARTS, 4, k=1.35)
    s.add(tag(592, 226, 4, 5, 2.2, wiped=True))
    s.save('02', lang, t['four'])

    # 3 the tag of Oliver
    s = room(370, 268)
    table_top(s, 268)
    cake(s, 26, 268, 400, PARTS, 3, k=1.25)
    s.add(tag(512, 268, 3, 2, 2))
    s.add(who('oliver', 630, 358, 1.7, -1, 20))
    s.save('03', lang, t['wrong'])

    # 4 what the man reads
    s = room(470, 384)
    u, x0 = 5.4, 166
    cloud = f'M{x0 - 20} 190 C90 176 96 92 158 92 C160 34 262 26 290 52 C330 16 436 18 460 50 C510 22 610 34 616 88 C690 92 690 184 622 194 C600 226 180 226 {x0 - 20} 190 Z'
    s.add(f'<path d="{cloud}" fill="#fff" stroke="{INK}" stroke-width="2.6"/><circle cx="134" cy="218" r="9" fill="#fff" stroke="{INK}" stroke-width="2.4"/><circle cx="118" cy="240" r="6" fill="#fff" stroke="{INK}" stroke-width="2.2"/>')
    cake(s, x0, 138, CAKE * u, 2, 3, k=1.15, tray=False, gone='none')
    s.size(x0, 160, x0 + float(READ) * u, 160)
    s.text(x0 + float(READ) * u / 2, 190, f'{READ}{t["cm"]}', size=24, bold=True)
    table_top(s, 384)
    cake(s, 260, 384, CAKE * u, PARTS, 3, k=1.15)
    s.add(tag(646, 384, 3, 2, 1.25))
    s.rect(4, 352, 196, 34, CREAM, DARK, 2.6, r=3)
    s.line(4, 363, 200, 363, RUST, 3)
    s.add(who('man', 92, 462, 1.55, 1, -38))
    s.save('04', lang, t['read'])

    # 5 three fifths
    s = room(360, 232)
    table_top(s, 232)
    cake(s, 26, 232, 470, PARTS, 3, k=1.35)
    s.add(tag(592, 232, 3, 5, 2.2, wiped=True))
    s.size(26, 286, 26 + 470 / PARTS, 286)
    s.text(26 + 47, 322, f'{ONE}{t["cm"]}', size=24, bold=True)
    s.save('05', lang, t['right'])

    # 6 which number belongs there
    s = Sheet(700, 360)
    cloth(s)
    for n, y in ((2, 160), (1, 326)):
        cake(s, 40, y, 470, PARTS, n, k=1.3)
        s.add(tag(604, y, '', PARTS, 1.55, wiped=True))
    s.save('06', lang, t['blank'])

    # 7 in the evening
    s = room(400, 236, True)
    s.rect(0, 296, 700, 104, '#e9d8bd')
    s.rect(-4, 236, 470, 24, OAK_TOP, DARK, 2.4)
    s.rect(-4, 260, 462, 104, OAK, DARK, 2)
    cake(s, 20, 236, 340, PARTS, 0, k=1.1)
    s.add(tag(416, 236, 0, 5, 1.35, wiped=True))
    corner(s, 618, 380, 1.15, sardine=False)
    s.save('07', lang, t['zero'])

    # 8 at home
    s = Sheet(700, 250)
    cloth(s)
    for i in range(PARTS):
        s.rect(36 + 92 * i, 62, 92, 126, '#f3a9b8' if i < 3 else '#cdbf9f', DARK, 2.6, r=4)
        if i >= 3:
            s.add(f'<path d="M{44 + 92 * i} 76 h76 M{44 + 92 * i} 100 h76 M{44 + 92 * i} 125 h76 M{44 + 92 * i} 150 h76 M{44 + 92 * i} 174 h76" stroke="#a89873" stroke-width="2"/>')
    s.rect(548, 40, 110, 170, PAPER_A, DARK, 2.6, r=4)
    s.rect(566, 52, 74, 62, '#fff', '#7c8a90', 2, r=3, )
    s.line(560, 125, 646, 125, INK, 5)
    s.text(603, 190, '5', '#2450a0', size=58, bold=True)
    s.save('08', lang, t['home'])


both(draw, TEXT)
