"""The pictures of D11 6.2: the poster, the third judge, the splits of five, and the sheet of the pairs."""
from itertools import combinations
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ACTS, MARKS, PAIRS, SAME, THREE

TEXT = {
    'en': dict(
        judges=['admiral', 'barber', 'cook', 'dentist', 'reporter'], word=['no', 'yes'], poster=['TWO JUDGES', 'OF ONE MIND', 'at least four times', 'in eight acts,', 'OR YOUR COIN BACK'],
        act='act', differ='the first two always differ', agree='the first two agree three times', counts=['cook and admiral', 'cook and barber', 'admiral and barber'], times='times',
        splits=['5 against 0', '4 against 1', '3 against 2'], lines=['10 pairs agree', '6 pairs agree', '4 pairs agree'], atleast='at least 32 in all', row='Row', three='three in each row: 30', over='2 left over',
        lost='loses 3', found='finds 1', before='before', after='after',
        road=[('Poster', 'some two agree 4 times'), ('Two who differ', 'nobody promised them'), ('One act', 'at least 4 pairs agree'),
              ('Eight acts', 'at least 32 strokes'), ('Ten rows', 'three each hold only 30'), ('One evening', 'five is not sure')],
        titles=['A poster with a promise, and five judges who hold up the words yes, no, no, yes, yes',
                'Two sheets of words for admiral, barber and cook at eight acts. On the left the first two always differ. On the right the pairs agree 3, 3 and 2 times',
                'Five judges in three splits, with lines between those who say the same word: ten, six and four lines',
                'An empty sheet with ten pairs of judges and eight acts. Below each column stands at least 4, and on the right are question marks',
                'Ten rows with three strokes each, and two strokes beside them that are left over',
                'The words of five judges at eight acts. At each act two judges stand against three',
                'The sheet of the ten pairs and the eight acts. Sums across 2, 3, 3, 4, 3, 3, 4, 4, 3, 3. Each sum down is 4, and the total is 32',
                'Four judges against one, then one judge has changed sides, and it is three against two',
                'Six steps: poster, two who differ, one act, eight acts, ten rows, one evening']),
    'vi': dict(
        judges=['đô đốc', 'thợ cạo', 'đầu bếp', 'nha sĩ', 'nhà báo'], word=['dở', 'hay'], poster=['HAI GIÁM KHẢO', 'CÙNG Ý VỚI NHAU', 'ít nhất bốn lần', 'trong tám tiết mục,', 'SAI THÌ TRẢ LẠI TIỀN'],
        act='tiết mục', differ='hai người đầu luôn trái ý', agree='hai người đầu cùng ý ba lần', counts=['đầu bếp và đô đốc', 'đầu bếp và thợ cạo', 'đô đốc và thợ cạo'], times='lần',
        splits=['5 chọi 0', '4 chọi 1', '3 chọi 2'], lines=['10 cặp cùng ý', '6 cặp cùng ý', '4 cặp cùng ý'], atleast='tất cả ít nhất 32', row='Hàng', three='mỗi hàng ba nét: 30', over='thừa 2 nét',
        lost='mất 3', found='được 1', before='trước', after='sau',
        road=[('Tờ quảng cáo', 'có hai người cùng ý 4 lần'), ('Hai người trái ý', 'không ai hứa là có'), ('Một tiết mục', 'ít nhất 4 cặp cùng ý'),
              ('Tám tiết mục', 'ít nhất 32 nét gạch'), ('Mười hàng', 'mỗi hàng ba chỉ được 30'), ('Một buổi tối', 'năm lần thì không chắc')],
        titles=['Tờ quảng cáo có một lời hứa, và năm giám khảo giơ các chữ hay, dở, dở, hay, hay',
                'Hai bảng chữ của đô đốc, thợ cạo và đầu bếp ở tám tiết mục. Bên trái hai người đầu luôn trái ý. Bên phải các cặp cùng ý 3, 3 và 2 lần',
                'Năm giám khảo chia phe theo ba kiểu, những người nói cùng một chữ được nối với nhau: mười, sáu và bốn đoạn',
                'Bảng trống có mười cặp giám khảo và tám tiết mục. Dưới mỗi cột ghi ít nhất 4, bên phải là các dấu hỏi',
                'Mười hàng, mỗi hàng ba nét gạch, và hai nét bị thừa ở bên cạnh',
                'Chữ của năm giám khảo ở tám tiết mục. Ở tiết mục nào cũng có hai người chọi ba người',
                'Bảng mười cặp và tám tiết mục. Tổng ngang 2, 3, 3, 4, 3, 3, 4, 4, 3, 3. Tổng dọc nào cũng bằng 4, tất cả là 32',
                'Bốn giám khảo chọi một, rồi một người đổi phe và thành ba chọi hai',
                'Sáu bước: tờ quảng cáo, hai người trái ý, một tiết mục, tám tiết mục, mười hàng, một buổi tối']),
}


def strokes(s, x, y, w, h, marks, rows, cols, across=True, down=True, strong=()):
    """A sheet of strokes whose first cell has its corner at (x, y), with the sums of the rows on the right and of the columns below."""
    n, m = len(marks), len(marks[0])
    for i, row in enumerate(marks):
        s.text(x - 12, y + i * h + h / 2 + 5, rows[i], at='end', size=15)
        for j, mark in enumerate(row):
            s.rect(x + j * w, y + i * h, w, h, ORANGE if (i, j) in strong else '#fff', PALE, 1.5, opacity=.25 if (i, j) in strong else 1)
            if mark:
                cx, cy = x + j * w + w / 2, y + i * h + h / 2
                s.line(cx - 3, cy + h * .3, cx + 3, cy - h * .3, INK, 3.5)
        if across:
            s.cell(x + m * w + 12, y + i * h + 3, 34, h - 6, sum(row), BLUE, .18, bold=True)
    for j in range(m):
        s.text(x + j * w + w / 2, y - 10, cols[j], size=15)
        if down:
            s.cell(x + j * w + w / 2 - 15, y + n * h + 10, 30, 28, sum(r[j] for r in marks), ORANGE, .2, bold=True)
    s.rect(x, y, m * w, n * h, 'none', GREY, 1.5)
    if across and down:
        s.cell(x + m * w + 12, y + n * h + 10, 34, 28, sum(map(sum, marks)), INK, .12, bold=True)


def names(t):
    return [f"{t['judges'][p]}, {t['judges'][q]}" for p, q in PAIRS]


def word(s, x, y, w, h, t, yes):
    """One word on a card. Yes is blue with a full frame, no is white."""
    s.rect(x, y, w, h, BLUE if yes else '#fff', GREY, 1, r=3, opacity=.28 if yes else 1)
    s.text(x + w / 2, y + h / 2 + 5, t['word'][yes], size=14, bold=bool(yes))


def poster(t):
    s = Sheet(700, 230)
    s.rect(18, 18, 236, 190, SAND, INK, 2)
    for i, line in enumerate(t['poster']):
        s.text(136, 54 + i * 33, line, bold=i in (0, 1, 4), size=17 if i in (0, 1, 4) else 16)
    for j in range(5):
        x = 312 + j * 86
        s.line(x, 150, x, 92, GREY, 3)
        word(s, x - 27, 62, 54, 32, t, MARKS[j][0])
        s.dot(x, 164, INK, 16)
        s.text(x, 204, t['judges'][j], size=15)
    return s


def third(t):
    s = Sheet(700, 306)
    for side, (x, rows, head) in enumerate(((112, [[1] * 8, [0] * 8, [1, 0, 0, 1, 1, 0, 1, 0]], t['differ']), (424, THREE, t['agree']))):
        s.text(x + 132, 30, head, bold=True, size=15)
        for i, row in enumerate(rows):
            if not side:
                s.text(x - 10, 76 + i * 46, t['judges'][i], at='end', size=15)
            for a, yes in enumerate(row):
                word(s, x + a * 33, 54 + i * 46, 32, 32, t, yes)
        for k, (p, q) in enumerate(((0, 2), (1, 2), (0, 1))):
            n = sum(a == b for a, b in zip(rows[p], rows[q], strict=True))
            s.text(x + 172, 218 + k * 30, t['counts'][k], at='end', size=15)
            s.cell(x + 184, 200 + k * 30, 34, 26, n, ORANGE if n > 3 else BLUE, .2, bold=True)
            s.text(x + 226, 218 + k * 30, t['times'], at='start', size=15)
    return s


def five(s, cx, cy, r, left):
    """Five judges on a circle. The first ones, as many as left says, belong to one group."""
    at = [(cx + r * sin(2 * pi * i / 5), cy - r * cos(2 * pi * i / 5)) for i in range(5)]
    for a, b in combinations(range(5), 2):
        if (a < left) == (b < left):
            s.line(*at[a], *at[b], BLUE if a < left else ORANGE, 3)
    for i, p in enumerate(at):
        if i < left:
            s.dot(*p, BLUE, 13)
        else:
            s.rect(p[0] - 12, p[1] - 12, 24, 24, ORANGE)
    return at


def splits(t):
    s = Sheet(700, 250)
    for k, left in enumerate((5, 4, 3)):
        cx = 122 + k * 228
        five(s, cx, 104, 76, left)
        s.text(cx, 214, t['splits'][k], bold=True)
        s.text(cx, 238, t['lines'][k], size=15)
    return s


def before(t):
    s, x, y, w, h = Sheet(700, 372), 190, 44, 46, 26
    strokes(s, x, y, w, h, [[0] * ACTS for _ in PAIRS], names(t), range(1, 9), across=False, down=False)
    s.text(x - 12, y - 10, t['act'], GREY, at='end', size=14)
    for i in range(10):
        s.cell(x + 8 * w + 12, y + i * h + 2, 34, h - 4, '?', BLUE, .18, bold=True)
    for j in range(8):
        s.cell(x + j * w + 3, y + 10 * h + 10, 40, 28, '≥ 4', ORANGE, .2, bold=True)
    s.text(x + 4 * w, y + 10 * h + 62, t['atleast'], bold=True)
    return s


def share(t):
    s = Sheet(700, 330)
    for i in range(10):
        y = 40 + i * 26
        s.text(168, y + 18, f"{t['row']} {i + 1}", at='end', size=15)
        s.rect(180, y, 200, 26, '#fff', PALE)
        for k in range(3):
            s.line(212 + k * 62, y + 21, 218 + k * 62, y + 5, INK, 3.5)
    s.rect(180, 40, 200, 260, 'none', GREY)
    s.text(280, 26, t['three'], bold=True)
    for k in range(2):
        s.line(516 + k * 40, 180, 526 + k * 40, 150, ORANGE, 5)
    s.text(540, 214, t['over'], bold=True)
    s.arrow(492, 166, 398, 166, ORANGE, dash='6 5')
    return s


def marks(t):
    s, x = Sheet(700, 250), 130
    for a in range(ACTS):
        s.text(x + a * 66 + 29, 30, a + 1, size=15)
    s.text(x - 12, 30, t['act'], GREY, at='end', size=14)
    for j, row in enumerate(MARKS):
        s.text(x - 12, 62 + j * 40, t['judges'][j], at='end', size=15)
        for a, yes in enumerate(row):
            word(s, x + a * 66, 41 + j * 40, 58, 32, t, yes)
    return s


def evening(t):
    s, x, y, w, h = Sheet(700, 360), 190, 44, 46, 26
    full = [(i, a) for i, row in enumerate(SAME) for a in range(ACTS) if sum(row) == 4]
    strokes(s, x, y, w, h, SAME, names(t), range(1, 9), strong=full)
    s.text(x - 12, y - 10, t['act'], GREY, at='end', size=14)
    return s


def moving(t):
    s = Sheet(700, 250)
    for cx, left, words in ((170, 4, 'before'), (530, 3, 'after')):
        at = five(s, cx, 110, 80, left)
        s.ring(*at[3], 22, colour=INK, dash='5 4')
        s.text(cx, 226, t[words], bold=True)
    s.arrow(290, 110, 410, 110, INK)
    s.text(350, 92, t['lost'], bold=True)
    s.text(350, 140, t['found'], bold=True)
    return s


def road(t):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, picture in enumerate((poster, third, splits, before, share, marks, evening, moving, road)):
        picture(t).save(f'{i + 1:02}', lang, t['titles'][i])


both(draw, TEXT)
