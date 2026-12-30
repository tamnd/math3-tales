"""The nine pictures of A1 2.2, drawn from the three notes."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import NOTES, OTHER, STEPS, add

KIND = ['#c98a2b', '#5b6470', '#7a4a2c']  # each sack also has its letter
PIVOT, ZERO = (BLUE, .45), ('#398d76', .22)
TEXT = {
    'en': dict(
        s=['G', 'P', 'C'], note='Note', names=['ginger', 'pepper', 'coffee', 'weight'], left='left over',
        ops=['the three notes', 'row 2 − 2 × row 1', 'row 3 − row 1', 'row 3 + row 2'], pivot='pivot (not 0)', zero='made to 0',
        put='put in',
        rows=['x + y + z = 12', '−y − z = −7', 'z = 4'], got=['x = 12 − 3 − 4 = 5', '−y = −7 + 4, so y = 3', 'z = 4'],
        old='the old notes', alice='Alice: row 2 − row 1', oliver='Oliver: row 1 − row 2', same='the same fact, two times', lost='pepper and coffee are gone',
        before='row 2 has no pepper', after='after the swap', swap='swap', any='any number', below='zero',
        road=[('Notes', 'three weighings'), ('Augmented matrix', 'rows and a fence'), ('Down the stairs', 'zeros below the pivots'),
              ('Up the stairs', 'back substitution'), ('Check', 'ask the first notes')],
        titles=['Three notes with sacks: 1 ginger, 1 pepper, 1 coffee is 12; 2, 1, 1 is 17; 1, 2, 3 is 23',
                'Note 2 above note 1. The pepper and the coffee are crossed out on both, and one ginger of 5 kilograms is left',
                'The augmented matrix with the rows 1 1 1 12, 2 1 1 17 and 1 2 3 23', 'Four tables, from the three notes to the triangle',
                'Three steps of a staircase, from z = 4 at the bottom right to x = 5 at the top left',
                'From two old rows come two new rows, 1 0 0 5 and −1 0 0 −5, which say the same thing',
                'A table with a zero in the place of the second pivot, and the same table after the swap of rows 2 and 3',
                'A table with five steps: pivots on the diagonal, any numbers above and zeros below',
                'Five steps: notes, augmented matrix, down the stairs, up the stairs, check']),
    'vi': dict(
        s=['G', 'T', 'C'], note='Phiếu', names=['gừng', 'tiêu', 'cà phê', 'khối lượng'], left='còn lại',
        ops=['ba tờ phiếu', 'hàng 2 − 2 × hàng 1', 'hàng 3 − hàng 1', 'hàng 3 + hàng 2'], pivot='phần tử trụ (khác 0)', zero='đã thành số 0',
        put='thay vào',
        rows=['x + y + z = 12', '−y − z = −7', 'z = 4'], got=['x = 12 − 3 − 4 = 5', '−y = −7 + 4, nên y = 3', 'z = 4'],
        old='hai phiếu cũ', alice='Alice: hàng 2 − hàng 1', oliver='Oliver: hàng 1 − hàng 2', same='hai phiếu nói cùng một điều', lost='mất tiêu và cà phê',
        before='hàng 2 không có tiêu', after='sau khi đổi hàng', swap='đổi', any='số bất kỳ', below='số 0',
        road=[('Các tờ phiếu', 'ba lần cân'), ('Ma trận mở rộng', 'hàng và vạch ngăn'), ('Xuống cầu thang', 'số 0 dưới các trụ'),
              ('Lên cầu thang', 'thế ngược'), ('Thử lại', 'hỏi phiếu ban đầu')],
        titles=['Ba tờ phiếu vẽ các bao: 1 gừng, 1 tiêu, 1 cà phê là 12; 2, 1, 1 là 17; 1, 2, 3 là 23',
                'Phiếu 2 ở trên, phiếu 1 ở dưới. Tiêu và cà phê bị gạch trên cả hai phiếu, còn lại một bao gừng 5 ki-lô-gam',
                'Ma trận mở rộng có ba hàng 1 1 1 12, 2 1 1 17 và 1 2 3 23', 'Bốn bảng số, từ ba tờ phiếu đến dạng tam giác',
                'Ba bậc thang, từ z = 4 ở dưới cùng bên phải đến x = 5 ở trên cùng bên trái',
                'Từ hai hàng cũ có hai hàng mới, 1 0 0 5 và −1 0 0 −5, nói cùng một điều',
                'Bảng có số 0 ở chỗ phần tử trụ thứ hai, và bảng ấy sau khi đổi hàng 2 với hàng 3',
                'Bảng có năm bậc: phần tử trụ trên đường chéo, số bất kỳ ở trên, số 0 ở dưới',
                'Năm bước: các tờ phiếu, ma trận mở rộng, xuống cầu thang, lên cầu thang, thử lại']),
}


def sack(s, x, y, kind, t, k=1.0):
    """A sack that stands at (x, y)."""
    s.add(f'<g transform="translate({x} {y}) scale({k})"><path d="M-17 0q-9 -20 6 -36l-6 -10h34l-6 10q15 16 6 36z" fill="{KIND[kind]}" stroke="{INK}" '
          'stroke-width="1.5" stroke-linejoin="round"/></g>')
    s.text(x, y - 9 * k, t['s'][kind], '#fff', size=15, bold=True)


def sacks(s, x, y, counts, t, step=46):
    """The sacks of one note in a row. It returns the places."""
    places, k = [], 0
    for kind, count in enumerate(counts):
        for _ in range(count):
            sack(s, x + k * step, y, kind, t)
            places.append((kind, x + k * step))
            k += 1
    return places


def table(s, x, y, rows, num, w=40, h=34, fill=None):
    """An augmented matrix. It returns its width."""
    n = len(rows[0]) - 1
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            colour, opacity = (fill or {}).get((i, j), (SAND, 1))
            s.cell(x + j * (w + 4) + (12 if j == n else 0), y + i * (h + 4), w, h, num(v) if not isinstance(v, str) else v, colour, opacity)
    wide, high = (n + 1) * (w + 4) + 8, len(rows) * (h + 4) - 4
    s.line(x + n * (w + 4) + 4, y - 3, x + n * (w + 4) + 4, y + high + 3, INK, 1.5)
    for side, turn in ((x - 6, 6), (x + wide + 6, -6)):
        s.path(f'M{side + turn} {y - 5}H{side}V{y + high + 5}H{side + turn}', stroke=INK, width=2)
    return wide


def three_notes(t, num):
    s = Sheet(700, 270)
    for i, row in enumerate(NOTES):
        y = 14 + i * 84
        s.rect(60, y, 580, 72, SAND, GREY, 1.2, r=6)
        s.text(80, y + 42, f"{t['note']} {i + 1}", at='start', bold=True)
        sacks(s, 200, y + 60, row[:3], t)
        s.text(616, y + 43, f'{row[3]} kg', at='end', size=18, bold=True)
    return s


def company(t, num):
    s = Sheet(700, 290)
    for i, row, y in ((1, NOTES[1], 14), (0, NOTES[0], 98)):
        s.rect(60, y, 580, 72, SAND, GREY, 1.2, r=6)
        s.text(80, y + 42, f"{t['note']} {i + 1}", at='start', bold=True)
        for k, (kind, count) in enumerate(((0, row[0]), (1, 1), (2, 1))):
            for c in range(count):
                x = 280 - 46 * c if k == 0 else 340 + 70 * (k - 1)
                sack(s, x, y + 60, kind, t)
                if k or not (i and c):
                    s.line(x - 24, y + 62, x + 24, y + 10, ORANGE, 4)
        s.text(616, y + 43, f'{row[3]} kg', at='end', size=18, bold=True)
    s.text(40, 142, '−', size=24, bold=True)
    s.line(60, 184, 640, 184, INK, 2)
    s.rect(60, 198, 580, 72, '#fff', INK, 1.6, r=6)
    s.text(80, 240, t['left'], at='start', bold=True)
    sack(s, 234, 258, 0, t)
    s.text(616, 241, '17 − 12 = 5 kg', at='end', size=18, bold=True)
    return s


def augmented(t, num):
    s = Sheet(700, 230)
    x, w = 210, 84
    table(s, x, 56, NOTES, num, w, 42)
    for j, word in enumerate(t['names']):
        s.text(x + j * (w + 4) + w / 2 + (12 if j == 3 else 0), 36, word, size=15, bold=True)
    for i in range(3):
        s.text(x - 26, 83 + i * 46, f"{t['note']} {i + 1}", at='end', size=15)
    return s


def four_tables(t, num):
    s = Sheet(700, 410)
    marks = [{(0, 0): PIVOT}, {(0, 0): PIVOT, (1, 0): ZERO}, {(0, 0): PIVOT, (1, 1): PIVOT, (1, 0): ZERO, (2, 0): ZERO},
             {(0, 0): PIVOT, (1, 1): PIVOT, (2, 2): PIVOT, (1, 0): ZERO, (2, 0): ZERO, (2, 1): ZERO}]
    for k, rows in enumerate(STEPS):
        x, y = (70, 440)[k % 2], (46, 226)[k // 2]
        s.text(x + 96, y - 18, f"{k}. {t['ops'][k]}" if k else t['ops'][k], bold=True, size=15)
        table(s, x, y, [[int(v) for v in r] for r in rows], num, fill=marks[k])
    s.arrow(290, 101, 410, 101, INK, 2)
    s.path('M536 168V182H166V186', stroke=INK, width=2)
    s.arrow(166, 182, 166, 194, INK, 2, head=8)
    s.arrow(290, 281, 410, 281, INK, 2)
    s.rect(200, 372, 20, 20, *PIVOT[:1], opacity=PIVOT[1], r=3)
    s.text(228, 388, t['pivot'], at='start', size=15)
    s.rect(380, 372, 20, 20, *ZERO[:1], opacity=ZERO[1], r=3)
    s.text(408, 388, t['zero'], at='start', size=15)
    return s


def ladder(t, num):
    s = Sheet(700, 300)
    for k in range(3):
        x, y = 460 - 210 * k, 216 - 84 * k
        s.rect(x, y, 200, 62, SAND, INK, r=6)
        s.text(x + 100, y + 27, t['rows'][2 - k], bold=True)
        s.text(x + 100, y + 49, t['got'][2 - k] if k else t['names'][2], size=14)
        if k < 2:
            s.path(f'M{x + 100} {y - 4}V{y - 50}H{x + 4}', stroke=BLUE, width=2.5)
            s.arrow(x + 10, y - 50, x - 6, y - 50, BLUE, 2.5)
            s.text(x + 104, y - 60, ('z = 4', 'y = 3')[k], at='middle', bold=True)
            s.text(x + 108, y - 26, t['put'], at='start', size=14)
    return s


def both_at_once(t, num):
    s = Sheet(700, 260)
    s.text(120, 60, t['old'], bold=True)
    table(s, 30, 88, NOTES[:2], num)
    s.arrow(232, 98, 428, 66, INK, 2)
    s.arrow(232, 130, 428, 162, INK, 2)
    for y, rows, word in ((48, add(NOTES, 1, -1, 0)[1], t['alice']), (146, add(NOTES, 0, -1, 1)[0], t['oliver'])):
        s.text(546, y - 14, word, bold=True, size=15)
        table(s, 450, y, [rows], num, fill={(0, 1): (ORANGE, .3), (0, 2): (ORANGE, .3)})
    s.text(546, 212, t['same'], size=15)
    s.rect(420, 228, 20, 20, ORANGE, opacity=.3, r=3)
    s.text(448, 244, t['lost'], at='start', size=15)
    return s


def swap(t, num):
    s = Sheet(700, 210)
    late = add(add(OTHER, 1, -1, 0), 2, -1, 0)
    done = [late[0], late[2], late[1]]
    s.text(146, 28, t['before'], bold=True)
    table(s, 50, 50, late, num, fill={(1, 1): (ORANGE, .4)})
    s.text(546, 28, t['after'], bold=True)
    table(s, 450, 50, done, num, fill={(0, 0): PIVOT, (1, 1): PIVOT, (2, 2): PIVOT})
    s.arrow(256, 104, 430, 144, INK, 2.5)
    s.arrow(256, 144, 430, 104, INK, 2.5)
    s.text(343, 92, t['swap'], size=15)
    s.rect(400, 178, 20, 20, *PIVOT[:1], opacity=PIVOT[1], r=3)
    s.text(428, 194, t['pivot'], at='start', size=15)
    return s


def staircase(t, num):
    s = Sheet(700, 270)
    rows = [['•' if j >= i else '0' for j in range(5)] + ['•'] for i in range(5)]
    table(s, 60, 24, rows, num, 48, 38, {(i, i): PIVOT for i in range(5)})
    for k in range(5):
        x, y = 58 + 52 * k, 22 + 42 * k
        s.line(x, y, x, y + 42, INK, 3)
        s.line(x, y + 42, x + 52, y + 42, INK, 3) if k < 4 else None
    for k, (word, key) in enumerate(((t['pivot'], PIVOT), (t['any'], (SAND, 1)), (t['below'], (SAND, 1)))):
        s.cell(440, 50 + 58 * k, 48, 38, ('•', '•', '0')[k], *key)
        s.text(502, 75 + 58 * k, word, at='start')
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


PICTURES = [three_notes, company, augmented, four_tables, ladder, both_at_once, swap, staircase, road]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
