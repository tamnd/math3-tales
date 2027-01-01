"""The pictures of tale S3 8.3: a tray of 6 rows with 17 nests in a row, and the two pieces that it becomes.

The data of the scene stand below, and the asserts hold the numbers of the text.
"""
import runpy
from pathlib import Path

import kit
from market import BED, CREAM, DARK, INK, NEST, cart, cloth, donkey, frame, guest, squares, tray, tray_size, yard
from sheet import Sheet, both

F = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'loading.py'))
slate, tray_side = (F[n] for n in 'slate tray_side'.split())

ROWS, COLUMNS, CUT = 6, 17, 10
REST = COLUMNS - CUT
assert REST == 7 and ROWS * CUT == 60 and ROWS * REST == 42 and ROWS * COLUMNS == 102
WRONG = ROWS * 1
assert WRONG == 6 and WRONG + 42 == 48 and 102 - 48 == 54
HOME = (4, 16)
assert HOME[0] * 10 + HOME[0] * 6 == 64 == HOME[0] * HOME[1]

TEXT = {'en': dict(t1='A cart with a tray that is much too long. Its end knocks against the corner of a wall, and Oliver holds it up', t2='The long tray from above, with six rows. It is made of narrow strips, and pins hold them together', t3='The tray in two pieces',
                   t4='The two pieces, and a slate below each of them', t5='The left piece, and a line round its first row', t6='The donkey pulls one cart, and Quin pulls the other',
                   t7='Squared paper with four rows', t8='A box with two fields. Above them stand 10 and 7, at the side stands 6, and 60 and 42 stand inside', wrong='6 × 1 = 6', right='6 × 7 = 42'),
        'vi': dict(t1='Chiếc xe chở một cái khay dài quá cỡ. Đầu khay mắc vào góc tường, Oliver đang đỡ', t2='Chiếc khay dài nhìn từ trên xuống, có sáu hàng. Khay ghép từ nhiều thanh gỗ hẹp, giữa các thanh có chốt', t3='Chiếc khay tháo thành hai khúc',
                   t4='Hai khúc khay, dưới mỗi khúc có một tấm bảng con', t5='Khúc bên trái, hàng đầu tiên được khoanh lại', t6='Chú lừa kéo một xe, bác Quin kéo xe kia',
                   t7='Tờ giấy kẻ ô có bốn hàng', t8='Cái khung có hai ô. Bên trên ghi 10 và 7, bên cạnh ghi 6, trong khung ghi 60 và 42', wrong='1 × 6 = 6', right='7 × 6 = 42')}


def strips(s, at, columns, k):
    """Each column of a tray is one strip of wood. Thin lines show where two strips meet, and a pin above and one below go through both."""
    for c in range(1, columns):
        (x, top), low = at(1, c), at(ROWS, c)[1]
        x += NEST * k / 2
        s.line(x, top - 29 * k, x, low + 29 * k, '#b98f5e', 1.5)
        for y in (top - 23.5 * k, low + 23.5 * k):
            s.rect(x - 9 * k, y - 3 * k, 18 * k, 6 * k, DARK, r=3 * k)


def wall(s, x, y, w, h):
    """The corner of a brick wall: the front is w wide, and the side goes away to the left. (x, y) is the foot of its edge."""
    s.rect(x - w, y - h, w, h, '#cb8064', '#8a4632', 2.4)
    for i in range(1, h // 20):
        s.line(x - w, y - 20 * i, x, y - 20 * i, '#8a4632', 1.5)
    for i in range(h // 20):
        for a in range(12 + 22 * (i % 2), w, 44):
            s.line(x - w + a, y - 20 * i, x - w + a, y - 20 * (i + 1), '#8a4632', 1.5)
    s.rect(x - w - 5, y - h - 12, w + 10, 13, '#b5654b', '#8a4632', 2.4, r=2)


def tray_side_width(columns, k):
    """The width of tray_side in loading.py."""
    return (NEST * columns + 32) * k


def pieces(s, y, k, gap=34):
    """Both pieces beside each other, with the same middle as the sheet. Returns their middles and the at of each one."""
    a, b = tray_size(ROWS, CUT, k)[0], tray_size(ROWS, REST, k)[0]
    left = (s.w - a - b - gap) / 2
    x1, x2 = left + a / 2, left + a + gap + b / 2
    one, two = tray(s, x1, y, ROWS, CUT, k, dot=False), tray(s, x2, y, ROWS, REST, k, dot=False)
    strips(s, one, CUT, k)
    strips(s, two, REST, k)
    return (x1, one), (x2, two)


def draw(lang, t, num):
    # 1: too long. The end of the tray knocks against the corner of the wall
    s = Sheet(760, 320)
    yard(s, 240, False)
    wall(s, 76, 300, 76, 180)
    # Oliver stands behind the tray, so that one sees all the eggs of the row
    s.add(cart(466, 296, 1.05), donkey(634, 296, .95), kit.person('oliver', 160, 300, 1.1, 1, -50), tray_side(312, 296 - BED * 1.05, .6, COLUMNS))
    s.path('M84 208 l6 -20 M94 212 l16 -14', stroke='#a5401c', width=3.4, opacity=0, extra='stroke-linecap="round"')
    s.save('01', lang, t['t1'])

    # 2: from above
    s = Sheet(700, 290)
    cloth(s)
    strips(s, tray(s, 350, 145, ROWS, COLUMNS, .84, dot=False), COLUMNS, .84)
    s.save('02', lang, t['t2'])

    # 3: two pieces
    s = Sheet(700, 270)
    cloth(s)
    pieces(s, 135, .76)
    s.save('03', lang, t['t3'])

    # 4: with the slates
    s = Sheet(700, 370)
    cloth(s)
    (x1, _), (x2, _) = pieces(s, 135, .76)
    slate(s, x1, 304, t['wrong'], 220, 74, 36)
    slate(s, x2, 304, t['right'], 220, 74, 36)
    s.save('04', lang, t['t4'])

    # 5: one row
    s = Sheet(700, 330)
    cloth(s)
    at = tray(s, 350, 165, ROWS, CUT, .98, dot=False)
    strips(s, at, CUT, .98)
    frame(s, at, (1, 1), (1, CUT), .98)
    s.save('05', lang, t['t5'])

    # 6: two carts, one donkey
    s = Sheet(800, 320)
    yard(s, 240)
    assert tray_side_width(CUT, .42) < 190 * 1.14                 # nothing sticks out any more
    s.add(cart(500, 290, 1.14), donkey(688, 290, .92), tray_side(500, 290 - BED * 1.14, .42, CUT))
    s.add(cart(122, 300, 1.04), tray_side(122, 300 - BED * 1.04, .42, REST), guest('quin', 310, 304, 1.1, 1, -52))
    s.save('06', lang, t['t6'])

    # 7: at home
    s = Sheet(700, 210)
    cloth(s, '#f0dfc0')
    squares(s, 350, 105, *HOME, size=39, colour=CREAM)
    s.save('07', lang, t['t7'])

    # 8: the same tray as a box of numbers
    s = Sheet(700, 260)
    cloth(s)
    u, x, y, h = 27, 150, 82, 140
    for a, n, product, colour in ((x, CUT, ROWS * CUT, '#fdf1d3'), (x + u * CUT, REST, ROWS * REST, '#dff0f4')):
        s.rect(a, y, u * n, h, colour, INK, 3.4)
        s.text(a + u * n / 2, y - 18, str(n), size=34, bold=True)
        s.text(a + u * n / 2, y + h / 2 + 16, str(product), size=46, bold=True)
    s.text(x - 34, y + h / 2 + 12, str(ROWS), size=34, bold=True)
    s.save('08', lang, t['t8'])


both(draw, TEXT)
