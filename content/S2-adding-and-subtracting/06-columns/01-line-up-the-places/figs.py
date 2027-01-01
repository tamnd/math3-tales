"""The pictures of S2 6.1: the strip with the 46 that slid one square to the left in Luka's book.

MORNING and NEW are the numbers of the tale, and the asserts say what the slid strip is worth and what really lies on the counting table.
"""
import kit
from lane import DARK, INK, RED, RED_EDGE, RUST, bundle, columns, digits_of, guest, heap, knot, raft, rod, room, small_book, squares, table
from sheet import Sheet, both

MORNING, NEW = 307, 46
SLID = NEW * 10
assert SLID == 460 and MORNING + SLID == 767 and MORNING + NEW == 353
assert (3 + 0, 0 + 4, 7 + 6) == (3, 4, 13) and 300 + 40 + 13 == 353
HOME, STRIPS = 512, (46, 7, 130)
assert [HOME + n for n in STRIPS] == [558, 519, 642]
BIG = 36


def put(s, at, row, n, slid=0, size=BIG, colour=INK):
    """The digits of n in the squares of a row; slid: how many squares too far to the left."""
    for place, d in enumerate(digits_of(n)):
        x, y = at(row, place + slid)
        s.text(x, y + size * .36, str(d), colour, size=size, bold=True)


def strip(s, at, row, n, slid=0.0, size=54):
    """A yellow strip of paper with the number n, as many squares long as n has digits. slid can be a part of a square."""
    places = len(digits_of(n))
    x0, y = at(row, 0)
    right = x0 + size / 2 - slid * size
    left = right - places * size
    s.rect(left + 4, y - size * .4 + 5, places * size, size * .8, '#5d4a33', r=2, opacity=.3)
    s.rect(left + 1, y - size * .4, places * size - 2, size * .8, '#f9dc8b', DARK, 2.4, r=2)
    for place, d in enumerate(digits_of(n)):
        s.text(right - size * (place + .5), y + BIG * .36, str(d), size=BIG, bold=True)
    return left, right, y


def page(s, x, y, lang, slid=0.0, answer=None, sign=True):
    """Luka's page with the 307 and the strip. The sign stands where the school of the language puts it."""
    at = squares(s, x, y, 4)
    put(s, at, 1, MORNING)
    edges = strip(s, at, 2, NEW, slid)
    px, py = at(2, 3)
    if sign:
        s.text(px, py + (13 if lang == 'en' else -14), '+', size=BIG, bold=True)
    s.line(x + 7, y + 162, x + 213, y + 162, INK, 4)
    if answer is not None:
        put(s, at, 3, answer)
    return at, edges


TEXT = {
    'en': dict(table='The counting table: three big bundles in the blue tray, four bundles in the red tray, seven rods in the plain tray and six more in front of it',
               slid='A page with three coloured columns: 307 above, a paper strip with 46 under the 3 and the 0, and the answer 767',
               two='Two pages. At the left the strip with 46 reaches the right edge, with four bundles and six rods below. At the right it lies one square farther left, with four big bundles and six bundles below',
               push='Alice pushes the strip with 46 to the right, and the squares under the 307 are free',
               sum='Ten rods side by side in a red band, three loose rods, and the finished addition 307 + 46 = 353 in the squared book', tied='The counting table with three big bundles, five bundles and three rods',
               luka='Luka stretches out his hand for a pencil, and Oliver looks at the two pencils behind his ears', home='Squared paper with 512 and three paper strips with 46, 7 and 130'),
    'vi': dict(table='Bàn đếm: khay xanh có ba bó to, khay đỏ có bốn bó, khay gỗ có bảy que và sáu que nữa nằm phía trước',
               slid='Trang giấy có ba cột màu: số 307 ở trên, băng giấy ghi 46 nằm dưới chữ số 3 và chữ số 0, kết quả ghi 767',
               two='Hai trang giấy. Bên trái, băng giấy 46 sát lề phải, bên dưới là bốn bó và sáu que. Bên phải, băng giấy lệch sang trái một ô, bên dưới là bốn bó to và sáu bó',
               push='Alice đẩy băng giấy ghi 46 sang phải, các ô dưới số 307 còn trống',
               sum='Mười que nằm cạnh nhau trong sợi dây đỏ, ba que lẻ, và phép cộng 307 + 46 = 353 đặt tính xong trong cuốn sổ ô vuông', tied='Bàn đếm có ba bó to, năm bó và ba que lẻ',
               luka='Chú Luka đưa tay tìm bút chì, Oliver nhìn hai cây bút chì gài sau tai chú', home='Giấy kẻ ô ghi số 512 và ba băng giấy ghi 46, 7 và 130'),
}


def draw(lang, t, num):
    # 1: what lies in the storehouse
    s = Sheet(700, 440)
    room(s, 150)
    table(s, 46, 24, .87, 3, 4, 7, front=(0, 0, 6), legs=34)
    s.save('01', lang, t['table'])

    # 2: what stands in the book
    s = Sheet(700, 340)
    room(s, 205)
    s.add(guest('luka', 110, 322, 1.55, 1, 12, holding=False), kit.person('oliver', 606, 322, 1.55, -1, 20))
    page(s, 244, 62, lang, 1, MORNING + SLID)
    s.save('02', lang, t['slid'])

    # 4: what the strip is worth, here and there
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#f7efdc')
    s.line(350, 20, 350, 380, '#cbb98f', 2, '7 7')
    for x, slid in ((62, 0), (412, 1)):
        at = squares(s, x, 34, 2)
        put(s, at, 0, MORNING)
        strip(s, at, 1, NEW, slid)
    s.add(heap(44, 290, 0, 4, 6, .66))
    for i in range(4):
        s.add(raft(414 + 76 * i, 264, .5))
    for i in range(6):
        s.add(bundle(396 + 44 * i, 370, .66))
    s.save('04', lang, t['two'])

    # 3: Alice pushes
    s = Sheet(700, 340)
    room(s, 205)
    _, (left, _, y) = page(s, 262, 62, lang, .55, sign=False)
    s.add(kit.person('alice', left - 90, 330, 1.75, 1, 15))
    s.arrow(left + 6, y + 54, left + 70, y + 54, RUST, 6, head=20)
    s.save('03', lang, t['push'])

    # 5: the sum in the way of each school
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#f7efdc')
    for i in range(13):
        s.add(rod(44 + 18 * i + (34 if i > 9 else 0), 226, .98))
    s.rect(30, 150, 190, 24, RED, RED_EDGE, 2.4, r=4)
    s.add(knot(150, 162, RED, RED_EDGE, 1.5))
    columns(s, 404, 40, MORNING, NEW, way=lang, size=62)
    s.save('05', lang, t['sum'])

    # 6: the table agrees
    s = Sheet(700, 380)
    room(s, 150)
    table(s, 46, 24, .87, 3, 5, 3, legs=34, digits=True)
    s.save('06', lang, t['tied'])

    # 7: where is the pencil?
    s = Sheet(700, 360)
    room(s, 215, window=470)
    s.add(guest('luka', 250, 340, 1.95, 1, -50, holding=False), kit.person('oliver', 470, 340, 1.95, -1, 42))
    s.rect(300, 262, 112, 12, '#c69a68', DARK, 2.6, r=3)
    s.add(small_book(372, 234, 1.5))
    for x in (310, 394):
        s.rect(x, 274, 8, 66, DARK)
    s.save('07', lang, t['luka'])

    # 8: now you
    s = Sheet(700, 320)
    s.rect(0, 0, 700, 320, '#ecd2a8')
    at = squares(s, 70, 56, 4)
    put(s, at, 1, HOME)
    for (cx, cy), n in zip(((470, 84), (570, 160), (480, 236)), STRIPS, strict=True):
        wide = 54 * len(digits_of(n))
        s.rect(cx - wide / 2 + 4, cy - 17, wide, 44, '#5d4a33', r=2, opacity=.3)
        s.rect(cx - wide / 2, cy - 22, wide, 44, '#f9dc8b', DARK, 2.4, r=2)
        for place, d in enumerate(digits_of(n)):
            s.text(cx + wide / 2 - 54 * (place + .5), cy + 13, str(d), size=BIG, bold=True)
    s.save('08', lang, t['home'])


both(draw, TEXT)
