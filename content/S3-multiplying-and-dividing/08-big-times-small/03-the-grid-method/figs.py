"""The pictures of tale S3 8.3: a tray of 6 rows with 17 nests in a row, and the two pieces that it becomes.

The data of the scene stand below, and the asserts hold the numbers of the text.
"""
import runpy
from pathlib import Path

import kit
from market import BED, CREAM, cart, cloth, donkey, frame, guest, squares, tray, tray_size, yard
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

TEXT = {'en': dict(t1='A cart with a tray that is much too long, and Oliver holds up the end of it', t2='The long tray from above, with six rows', t3='The tray in two pieces',
                   t4='The two pieces, and a slate below each of them', t5='The left piece, and a line round its first row', t6='The donkey pulls one cart, and Quin pulls the other',
                   t7='Squared paper with four rows', wrong='6 × 1 = 6', right='6 × 7 = 42'),
        'vi': dict(t1='Chiếc xe chở một cái khay dài quá cỡ, Oliver đỡ một đầu khay', t2='Chiếc khay dài nhìn từ trên xuống, có sáu hàng', t3='Chiếc khay tháo thành hai khúc',
                   t4='Hai khúc khay, dưới mỗi khúc có một tấm bảng con', t5='Khúc bên trái, hàng đầu tiên được khoanh lại', t6='Chú lừa kéo một xe, bác Quin kéo xe kia',
                   t7='Tờ giấy kẻ ô có bốn hàng', wrong='1 × 6 = 6', right='7 × 6 = 42')}


def pieces(s, y, k, gap=34):
    """Both pieces beside each other, with the same middle as the sheet. Returns their middles and the at of each one."""
    a, b = tray_size(ROWS, CUT, k)[0], tray_size(ROWS, REST, k)[0]
    left = (s.w - a - b - gap) / 2
    x1, x2 = left + a / 2, left + a + gap + b / 2
    return (x1, tray(s, x1, y, ROWS, CUT, k)), (x2, tray(s, x2, y, ROWS, REST, k, dot=False))


def draw(lang, t, num):
    # 1: too long
    s = Sheet(700, 320)
    yard(s, 240)
    s.add(cart(430, 296, 1.05), donkey(594, 296, .9), tray_side(286, 296 - BED * 1.05, .6, COLUMNS), kit.person('oliver', 32, 306, 1.0, 1, -28))
    s.save('01', lang, t['t1'])

    # 2: from above
    s = Sheet(700, 290)
    cloth(s)
    tray(s, 350, 145, ROWS, COLUMNS, .84)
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
    at = tray(s, 350, 165, ROWS, CUT, .98)
    frame(s, at, (1, 1), (1, CUT), .98)
    s.save('05', lang, t['t5'])

    # 6: two carts, one donkey
    s = Sheet(760, 320)
    yard(s, 240)
    s.add(cart(480, 290, .96), donkey(636, 290, .9), tray_side(474, 290 - BED * .96, .42, CUT))
    s.add(cart(118, 300, .96), tray_side(118, 300 - BED * .96, .42, REST), guest('quin', 292, 304, 1.08, 1, -52))
    s.save('06', lang, t['t6'])

    # 7: at home
    s = Sheet(700, 210)
    cloth(s, '#f0dfc0')
    squares(s, 350, 105, *HOME, size=39, colour=CREAM)
    s.save('07', lang, t['t7'])


both(draw, TEXT)
