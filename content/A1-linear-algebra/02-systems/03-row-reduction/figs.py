"""The eight pictures of A1 2.3, drawn from the notes and their row operations."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import FOURTH, NOTES, OLIVER, TIDY, TRIANGLE, reduced, stairs

PIVOT, HOT = (BLUE, .45), (ORANGE, .35)
TEXT = {
    'en': dict(
        three=['everything × 3', 'add another pair', 'swap'], added='added', old='old notes', new='changed notes',
        down='row 2 − 2 × row 1', back='row 2 + 2 × row 1', truth='true stays true', any='x, y, z: any numbers', nowback='no way back', times='× 0',
        panels=['x + y = 10, 2x + y = 16', 'x + y = 10, y = 4', 'x = 6, y = 4'], x='tea', y='cinnamon',
        ops=['the staircase', 'row 2 × (−1)', 'row 2 − row 3', 'row 1 − row 3 − row 2'], pivot='pivot', alice='Alice starts with note 1',
        oliver='Oliver starts with note 3', same='the same reduced form', note='note', sum='note 4 = note 1 + note 2', r='rank 3',
        road=[('Old notes', 'three weighings'), ('Row operations', 'each has a way back'), ('Staircase', 'depends on the route'),
              ('Reduced form', 'only one'), ('Answer', 'the same as before'), ('Rank', 'count the pivots')],
        titles=['Three pictures of level scales: all blocks three times, blocks from another pair added, and two pairs that change places',
                'The old notes on the left and the changed notes on the right, with an arrow in each direction',
                'A note times 0 becomes 0 = 0. The arrow back is crossed out',
                'Three small pictures of two lines. The lines turn, and the crossing stays at (6, 4)',
                'Four tables, from the staircase to the reduced form with 5, 3 and 4 in the last column',
                'Two different staircases with arrows to the same reduced table',
                'A table with four rows becomes a staircase with three pivots and a row of zeros',
                'Six steps: old notes, row operations, staircase, reduced form, answer, rank']),
    'vi': dict(
        three=['nhân cả hai bên với 3', 'thêm một chiếc cân khác', 'đổi chỗ'], added='phần thêm vào', old='phiếu cũ', new='phiếu đã sửa',
        down='hàng 2 − 2 × hàng 1', back='hàng 2 + 2 × hàng 1', truth='đúng thì vẫn đúng', any='x, y, z: số nào cũng được', nowback='không có đường về',
        times='× 0', panels=['x + y = 10, 2x + y = 16', 'x + y = 10, y = 4', 'x = 6, y = 4'], x='trà', y='quế',
        ops=['bậc thang', 'hàng 2 × (−1)', 'hàng 2 − hàng 3', 'hàng 1 − hàng 3 − hàng 2'], pivot='phần tử trụ', alice='Alice bắt đầu từ phiếu 1',
        oliver='Oliver bắt đầu từ phiếu 3', same='cùng một dạng bậc thang rút gọn', note='phiếu', sum='phiếu 4 = phiếu 1 + phiếu 2', r='hạng 3',
        road=[('Phiếu cũ', 'ba lần cân'), ('Biến đổi hàng', 'bước nào cũng lùi được'), ('Bậc thang', 'tùy lối đi'),
              ('Bậc thang rút gọn', 'chỉ có một'), ('Đáp số', 'vẫn như trước'), ('Hạng', 'đếm phần tử trụ')],
        titles=['Ba hình cân thăng bằng: mọi khối nhân ba, thêm khối của một chiếc cân khác, và hai chiếc cân đổi chỗ',
                'Phiếu cũ ở bên trái, phiếu đã sửa ở bên phải, có mũi tên đi cả hai chiều',
                'Tờ phiếu nhân 0 thành 0 = 0. Mũi tên quay về bị gạch chéo',
                'Ba hình nhỏ vẽ hai đường thẳng. Các đường quay, giao điểm vẫn ở (6; 4)',
                'Bốn bảng số, từ dạng bậc thang đến dạng bậc thang rút gọn có 5, 3 và 4 ở cột cuối',
                'Hai bậc thang khác nhau, có mũi tên cùng chỉ đến một bảng rút gọn',
                'Bảng bốn hàng trở thành bậc thang có ba phần tử trụ và một hàng toàn số 0',
                'Sáu bước: phiếu cũ, biến đổi hàng, bậc thang, bậc thang rút gọn, đáp số, hạng']),
}


def table(s, x, y, rows, num, w=40, h=34, fill=None):
    """An augmented matrix. It returns its width."""
    n = len(rows[0]) - 1
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            colour, opacity = (fill or {}).get((i, j), (SAND, 1))
            whole = v == int(v)
            words = num(int(v)) if whole else f'{num(int(v.numerator))}/{v.denominator}'
            s.cell(x + j * (w + 4) + (12 if j == n else 0), y + i * (h + 4), w, h, words, colour, opacity)
    wide, high = (n + 1) * (w + 4) + 8, len(rows) * (h + 4) - 4
    s.line(x + n * (w + 4) + 4, y - 3, x + n * (w + 4) + 4, y + high + 3, INK, 1.5)
    for side, turn in ((x - 6, 6), (x + wide + 6, -6)):
        s.path(f'M{side + turn} {y - 5}H{side}V{y + high + 5}H{side + turn}', stroke=INK, width=2)
    return wide


def pivots(rows):
    return {(i, next(j for j, v in enumerate(r[:-1]) if v)): PIVOT for i, r in enumerate(rows) if any(r[:-1])}


def scales(s, x, y, left, right, k=1.0):
    """A level balance. left and right are the colours of the blocks, from the bottom to the top."""
    s.line(x, y, x, y + 118 * k, INK, 3)
    s.poly([(x - 20 * k, y + 124 * k), (x, y + 112 * k), (x + 20 * k, y + 124 * k)], fill=INK)
    s.line(x - 62 * k, y, x + 62 * k, y, INK, 3)
    for side, blocks in ((-62 * k, left), (62 * k, right)):
        for d in (-30, 30):
            s.line(x + side, y, x + side + d * k, y + 84 * k, GREY, 1.2)
        s.line(x + side - 34 * k, y + 85 * k, x + side + 34 * k, y + 85 * k, INK, 3)
        for i, (colour, wide) in enumerate(blocks):
            s.rect(x + side - wide * k / 2, y + (66 - 19 * i) * k, wide * k, 17 * k, colour, INK, 1, r=2)


def allowed(t, num):
    s = Sheet(700, 230)
    grey = '#b9b9b9'
    for k in range(3):
        s.text((116, 350, 584)[k], 24, f"{k + 1}. {t['three'][k]}", bold=True)
    scales(s, 116, 56, [('#398d76', 34), (grey, 34), (grey, 34)], [('#5b6470', 34), (grey, 34), (grey, 34)], 1.05)
    scales(s, 350, 56, [('#398d76', 34), (grey, 22)], [('#5b6470', 34), (grey, 22)], 1.05)
    scales(s, 521, 96, [('#398d76', 34)], [('#5b6470', 34)], .58)
    scales(s, 639, 96, [(ORANGE, 34)], [(ORANGE, 34)], .58)
    s.path('M521 82Q580 48 634 77', stroke=INK, width=2)
    s.arrow(629, 74, 640, 82, INK, 2, head=9)
    s.path('M639 180Q580 212 526 185', stroke=INK, width=2)
    s.arrow(531, 188, 520, 180, INK, 2, head=9)
    s.rect(180, 206, 18, 14, grey, INK, 1, r=2)
    s.text(206, 219, t['added'], at='start', size=15)
    return s


def there_and_back(t, num):
    s = Sheet(700, 210)
    s.text(116, 30, t['old'], bold=True)
    s.text(584, 30, t['new'], bold=True)
    table(s, 24, 56, NOTES, num, fill={(1, j): HOT for j in range(4)})
    table(s, 492, 56, [NOTES[0], [0, -1, -1, -7], NOTES[2]], num, fill={(1, j): HOT for j in range(4)})
    s.arrow(232, 92, 468, 92, INK, 2.5)
    s.text(350, 80, t['down'], bold=True, size=15)
    s.arrow(468, 134, 232, 134, INK, 2.5)
    s.text(350, 158, t['back'], bold=True, size=15)
    s.text(350, 119, t['truth'], size=15)
    return s


def nought(t, num):
    s = Sheet(700, 190)
    for i, word in enumerate(('x + y + z = 12', '2x + y + z = 17', 'x + 2y + 3z = 23')):
        s.rect(30, 24 + i * 50, 190, 40, SAND, GREY, 1.2, r=5)
        s.text(125, 50 + i * 50, word)
        s.rect(450, 24 + i * 50, 80, 40, SAND, GREY, 1.2, r=5)
        s.text(490, 50 + i * 50, '0 = 0')
    s.arrow(236, 66, 436, 66, INK, 2.5)
    s.text(336, 54, t['times'], bold=True)
    s.arrow(436, 120, 236, 120, GREY, 2.5, '7 6')
    s.line(324, 106, 348, 134, ORANGE, 5)
    s.line(348, 106, 324, 134, ORANGE, 5)
    s.text(336, 160, t['nowback'], size=15)
    s.text(616, 92, t['any'].split(': ')[0], bold=True)
    s.text(616, 114, t['any'].split(': ')[1], size=14)
    return s


def turning(t, num):
    s = Sheet(700, 270)
    for k in range(3):
        x0 = 40 + k * 228
        s.text(x0 + 90, 22, t['panels'][k], bold=True, size=15)
        p = s.plane(x0, 232, 15, (0, 11), (0, 11), step=2, names=('', ''))
        s.text(x0 + 160, 225, t['x'], at='start', size=14)
        s.text(x0 + 8, 52, t['y'], at='start', size=14)
        s.line(*(p(6, 0) if k == 2 else p(0, 10)), *(p(6, 10.4) if k == 2 else p(10, 0)), BLUE, 3)
        s.line(*(p(2.8, 10.4) if k == 0 else p(0, 4)), *(p(8, 0) if k == 0 else p(10.6, 4)), ORANGE, 3)
        s.dot(*p(6, 4), INK, 6)
    return s


def tidy(t, num):
    s = Sheet(700, 390)
    for k, rows in enumerate(TIDY):
        x, y = (70, 440)[k % 2], (46, 226)[k // 2]
        s.text(x + 96, y - 18, f"{k}. {t['ops'][k]}" if k else t['ops'][k], bold=True, size=15)
        table(s, x, y, rows, num, fill=pivots(rows))
    s.arrow(290, 101, 410, 101, INK, 2)
    s.path('M536 168V182H166V186', stroke=INK, width=2)
    s.arrow(166, 182, 166, 194, INK, 2, head=8)
    s.arrow(290, 281, 410, 281, INK, 2)
    s.rect(290, 360, 20, 20, PIVOT[0], opacity=PIVOT[1], r=3)
    s.text(318, 376, t['pivot'], at='start', size=15)
    return s


def routes(t, num):
    s = Sheet(700, 370)
    s.text(150, 26, t['alice'], bold=True)
    table(s, 56, 48, TRIANGLE, num, fill=pivots(TRIANGLE))
    s.text(540, 26, t['oliver'], bold=True)
    table(s, 426, 48, OLIVER, num, 50, fill=pivots(OLIVER))
    s.arrow(150, 172, 250, 262, INK, 2.5)
    s.arrow(540, 172, 450, 262, INK, 2.5)
    last = reduced(NOTES)
    table(s, 258, 226, last, num, fill=pivots(last))
    s.text(350, 362, t['same'], bold=True)
    return s


def fourth(t, num):
    s = Sheet(700, 230)
    four = [*NOTES, FOURTH]
    done = stairs(four)
    for i in range(4):
        s.text(82, 43 + i * 38, f"{t['note']} {i + 1}", at='end', size=15)
    table(s, 100, 20, four, num)
    s.arrow(306, 94, 440, 94, INK, 2.5)
    table(s, 466, 20, done, num, fill={**pivots(done), **{(3, j): HOT for j in range(4)}})
    s.text(192, 204, t['sum'], bold=True, size=15)
    s.rect(466, 189, 20, 20, PIVOT[0], opacity=PIVOT[1], r=3)
    s.text(494, 205, f"{t['pivot']}: {t['r']}", at='start', size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


PICTURES = [allowed, there_and_back, nought, turning, tidy, routes, fourth, road]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
