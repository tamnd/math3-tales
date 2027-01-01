"""The pictures of S5 1.2. All lengths come from sums.py."""
import sys
from pathlib import Path

import kit
from cakes import BRASS, DARK, FRAMES, GOLD, INK, OAK, OAK_TOP, PAPER_A, RUST, TIN, WOOD, cake, cloth, corner, counter, frame, frames, guest, point, shop, strip, tag
from sheet import Sheet, both
from sums import CAKE, GUESTS, HOME, PIECE, STRIP

sys.path.append(str(Path(__file__).parents[1]))
from doorway import bell, door, who

TEXT = {
    'en': dict(wall='Eight frames with wires hang on the wall, and below them stand the numbers 2, 3, 4, 5, 6, 8, 10 and 12. One uncut cake stands on the counter between Berta and Oliver and Alice', three='The cake from above, two times. On the first one lies the frame for 2, on the second one the frame for 3. Below the first piece stands 30 cm and 20 cm',
               rows='Four equal cakes stand over each other, for 2, 3, 4 and 6 guests. The first piece of each cake is pink. Dashed lines go from its end down to the counter, which has a 0 at the left and a 1 at the right', hold='Oliver stands on a box and holds the bell. Six people come in through the open door on tiptoe',
               twelve='Above lies one half of the cake. Under it stands the whole cake in twelve equal pieces, and the first one is pink', tag='A wooden tag with a 1 above and a 12 below its line. Beside it a cake in twelve pieces, and one of them is pink',
               end='Oliver, Alice and some guests look at the door with open mouths. Berta stands in the door, and the bell rings', home='A strip of 24 squares. Pencil marks with the numbers 2, 3 and 4 stand over the ends of 12, 8 and 6 squares', cm=' cm'),
    'vi': dict(wall='Tám khung dây treo trên tường, bên dưới ghi các số 2, 3, 4, 5, 6, 8, 10 và 12. Trên quầy có một chiếc bánh chưa cắt, một bên là bác Berta, bên kia là Oliver và Alice', three='Chiếc bánh nhìn từ trên xuống, vẽ hai lần. Lần đầu đặt khung số 2, lần sau đặt khung số 3. Dưới miếng đầu tiên ghi 30 cm và 20 cm',
               rows='Bốn chiếc bánh bằng nhau xếp trên dưới, cho 2, 3, 4 và 6 người. Miếng đầu tiên của mỗi chiếc màu hồng. Từ đầu miếng ấy có đường gạch đứt chạy xuống quầy, bên trái quầy ghi số 0, bên phải ghi số 1', hold='Oliver đứng trên chiếc thùng, giữ chặt cái chuông. Sáu người nhón chân bước vào qua cánh cửa mở',
               twelve='Ở trên là một nửa chiếc bánh. Ở dưới là cả chiếc bánh cắt thành mười hai miếng bằng nhau, miếng đầu tiên màu hồng', tag='Tấm thẻ gỗ có số 1 ở trên và số 12 ở dưới dấu gạch ngang. Bên cạnh là chiếc bánh cắt mười hai miếng, một miếng màu hồng',
               end='Oliver, Alice và mấy người khách há miệng nhìn ra cửa. Bác Berta đứng ở cửa, chuông đang reo', home='Dải giấy 24 ô vuông. Các vạch bút chì có ghi số 2, 3 và 4 nằm ở cuối ô thứ 12, thứ 8 và thứ 6', cm=' cm'),
}
RINGERS = [('dealer', dict(coat='#3f6f9f', hair='#8a5a2b')), ('nell', dict(coat='#b8693a', hair='#3a2c22')), ('edmund', dict(coat='#55753a', hair='#c9a25a')),
           ('clara', dict(coat='#8a3f5f', hair='#e3ded2')), ('dealer', dict(coat='#7c5aa6', hair='#26211f', h=142)), ('nell', dict(coat='#33807c', hair='#b5622d', h=124))]


def first(n):
    return {i: 'rose' if i == 1 else 'vanilla' for i in range(1, n + 1)}


def draw(lang, t, num):
    # 1 the wall of frames
    s = Sheet(700, 420)
    shop(s, ground=330, rail=False, lamp=False)
    frames(s, 20, 24, width=660)
    s.add(guest('berta', 350, 340, 1.14, 1))
    s.rect(0, 306, 700, 24, OAK_TOP, DARK, 2.4)
    s.rect(0, 330, 700, 90, OAK, DARK, 2)
    cake(s, 150, 306, 400, 1, k=.8, icing='vanilla')
    s.add(who('oliver', 68, 408, 1.45, 1, 20), who('alice', 634, 408, 1.45, -1))
    s.save('01', lang, t['wall'])

    # 2 the frames for 2 and for 3, from above
    s = Sheet(700, 440)
    s.rect(0, 0, 700, 440, OAK_TOP)
    unit = 540
    for n, y in ((2, 92), (3, 304)):
        cake(s, 130, y + 26, unit, n, k=1, icing=first(n), front=False, tray=False)
        s.rect(118, y - 50, unit + 24, 12, '#a9713d', DARK, 2)          # the frame is square, and one sees the middle of it
        s.rect(118, y + 50, unit + 24, 12, '#a9713d', DARK, 2)
        for i in range(1, n):
            s.line(130 + unit * i / n, y - 38, 130 + unit * i / n, y + 50, '#2f4a5c', 4)
        s.text(62, y + 16, str(n), size=48, bold=True)
        s.size(130, y + 82, 130 + unit / n, y + 82)
        s.text(130 + unit / n / 2, y + 112, f'{PIECE[n]}{t["cm"]}', size=24, bold=True)
    s.save('02', lang, t['three'])

    # 3 the first pieces get shorter
    s = Sheet(700, 470)
    cloth(s)
    at = counter(s, 90, 386, 560, last=1)
    for i, n in enumerate(GUESTS[:4]):
        y = 84 + 86 * i
        ends = cake(s, 90, y, 560, n, k=1.05, icing=first(n))
        s.text(48, y - 14, str(n), size=36, bold=True)
        assert abs(ends(1)[2] - at((1, n))) < 1e-6
    for i, n in enumerate(GUESTS[:4]):
        point(s, at((1, n)), 86 + 86 * i, 386)
    s.save('03', lang, t['rows'])

    # 4 Oliver holds the bell
    s = Sheet(700, 400)
    shop(s, ground=330, rail=False, lamp=False)
    s.add(door(112, 332, 1.3, True))
    s.add(bell(184, 84, 1.15))
    for i, (x, y) in enumerate(((104, 352), (330, 352), (398, 378), (480, 352), (558, 378), (636, 354))):
        s.add(who(RINGERS[i], x, y, 1.3, 1))
    s.rect(188, 292, 84, 92, WOOD, DARK, 2.6)
    s.line(188, 338, 272, 338, DARK, 2.2)
    s.add(who('oliver', 222, 294, 1.3, 1, 86, 'flat'))
    s.save('04', lang, t['hold'])

    # 5 twelve pieces
    s = Sheet(700, 270)
    cloth(s)
    cake(s, 50, 104, 600, 2, 1, k=1.2, icing=first(2))
    cake(s, 50, 232, 600, 12, k=1.2, icing=first(12))
    s.save('05', lang, t['twelve'])

    # 6 the tag
    s = Sheet(700, 300)
    shop(s, ground=290, rail=False, lamp=False)
    s.rect(0, 232, 700, 24, OAK_TOP, DARK, 2.4)
    s.rect(0, 256, 700, 44, OAK, DARK, 2)
    cake(s, 30, 232, 450, 12, k=1.25, icing=first(12))
    s.add(tag(592, 232, 1, 12, 2.3))
    s.save('06', lang, t['tag'])

    # 7 who rings now
    s = Sheet(700, 400)
    shop(s, ground=330, rail=False, lamp=False)
    s.add(door(590, 332, 1.3, True))
    s.add(f'<g transform="translate(516 84) scale(-1 1)">{bell(0, 0, 1.15, True)}</g>')
    s.add(guest('berta', 592, 346, 1.35, -1))
    for name, x, y in (('lady', 60, 352), ('post', 138, 372), ('old', 222, 352), ('dark', 300, 372), ('alice', 378, 366), ('oliver', 446, 378)):
        s.add(who(name, x, y, 1.3, 1, None, 'o'))
    s.save('07', lang, t['end'])

    # 8 the strip at home
    s = Sheet(700, 210)
    cloth(s)
    a, x0 = 25, 50
    for i in range(STRIP):
        s.rect(x0 + a * i, 106, a, 60, '#f3a9b8' if i < HOME[4] else PAPER_A, '#9a8d74', 1.4)
    s.rect(x0, 106, a * STRIP, 60, 'none', DARK, 2.6)
    for n in (2, 3, 4):
        x = x0 + a * int(HOME[n])
        s.line(x, 74, x, 166, '#2b5f8a', 5)
        s.text(x, 64, str(n), '#2b5f8a', size=30, bold=True)
    s.save('08', lang, t['home'])


both(draw, TEXT)
