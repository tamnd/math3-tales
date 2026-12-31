"""Pictures of D1 8.2. All numbers come from sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import FIFTEEN, bell, triangle

TEXT = {
    'en': dict(
        good=['pier', 'sea', 'clear', 'free'], bad=['pier', 'clear', 'near'], yes='yes', no='no?', sung='It can be sung.', stuck='The boat turns round.',
        sounds=['1 sound: 1 way', '2 sounds: 7 ways', '3 sounds: 6 ways', '4 sounds: 1 way'],
        line='line', last='the last line', apart='they do not rhyme with line 5', choose='6 ways to choose them', own='2 patterns among them', either='or',
        rows=['three lines', 'four lines'], may='Line 4 may rhyme with:', who=['nobody', '1', '1, 2', '1, 2, 3'], lines='lines', numbers='Bell numbers',
        steps=[('64 answers', 'six pairs, yes or no'), ('The sound goes on', 'three rules'), ('15 patterns', '1 + 7 + 6 + 1'), ('The last line', '1 + 4 + 12 + 20 + 15'), ('The triangle', '7 + 3 = 10'), ('Many lines', '190 899 322 sonnets')],
        titles=['A verse that can be sung and one that cannot', 'The fifteen patterns of four lines', 'Lines 2 and 4 do not rhyme with line 5', 'The step from the row of three lines to the row of four', 'The Bell numbers from one to eight', 'The road of the tale']),
    'vi': dict(
        good=['bến', 'xa', 'đến', 'ta'], bad=['thôi', 'ngồi', 'đôi'], yes='có', no='không?', sung='Hát được.', stuck='Thuyền xoay tròn.',
        sounds=['1 vần: 1 cách', '2 vần: 7 cách', '3 vần: 6 cách', '4 vần: 1 cách'],
        line='câu', last='câu cuối', apart='hai câu này không vần với câu 5', choose='6 cách chọn hai câu', own='2 kiểu của riêng chúng', either='hoặc',
        rows=['ba câu', 'bốn câu'], may='Câu 4 được phép vần với:', who=['không câu nào', '1', '1, 2', '1, 2, 3'], lines='số câu', numbers='số Bell',
        steps=[('64 câu trả lời', 'sáu cặp, có hoặc không'), ('Vần được chuyền', 'ba quy tắc'), ('15 kiểu', '1 + 7 + 6 + 1'), ('Hỏi câu cuối', '1 + 4 + 12 + 20 + 15'), ('Bảng tam giác', '7 + 3 = 10'), ('Nhiều câu', '190 899 322 bài sonnet')],
        titles=['Một khổ hát được và một khổ không hát được', 'Mười lăm kiểu gieo vần của bốn câu', 'Câu 2 và câu 4 không vần với câu 5', 'Từ hàng của ba câu đến hàng của bốn câu', 'Các số Bell từ một đến tám', 'Con đường của câu chuyện']),
}
COLOURS = [BLUE, ORANGE, INK, GREY]


def bow(s, x, y1, y2, colour, width=2.5, dash='', deep=.42):
    """A bow to the right that joins the ends of two lines of a verse."""
    d = (y2 - y1) * deep + 5
    extra = f'stroke-dasharray="{dash}"' if dash else ''
    s.path(f'M{x} {y1} C{x + d:.1f} {y1} {x + d:.1f} {y2} {x} {y2}', 'none', colour, width, 1, extra)


def rhymes(s, x, ys, word):
    """The bows of a pattern: each line is joined to the next line with the same letter."""
    for i, c in enumerate(word):
        j = word.find(c, i + 1)
        if j > 0:
            bow(s, x, ys[i], ys[j], COLOURS[sorted(set(word), key=word.index).index(c)])


def two(t, num):
    s = Sheet(700, 230)
    s.line(350, 14, 350, 216, PALE, 2)
    for x, words in ((30, t['good']), (372, t['bad'])):
        for i, w in enumerate(words):
            y = 40 + 40 * i
            s.text(x, y + 5, str(i + 1), GREY, 'start')
            s.line(x + 20, y, x + 130, y, INK, 2)
            s.text(x + 142, y + 5, w, INK, 'start', 18)
    ys = [40, 80, 120, 160]
    rhymes(s, 232, ys, 'abab')
    bow(s, 572, 40, 76, BLUE)
    bow(s, 572, 84, 120, BLUE)
    bow(s, 572, 36, 124, ORANGE, 2.5, '6 5', .84)
    s.text(593, 63, t['yes'], BLUE, 'start', 15)
    s.text(593, 107, t['yes'], BLUE, 'start', 15)
    s.text(666, 85, t['no'], ORANGE, 'middle', 15)
    s.text(150, 208, t['sung'], INK, bold=True)
    s.text(520, 208, t['stuck'], ORANGE, bold=True)
    return s


def fifteen(t, num):
    s = Sheet(700, 420)
    places = {1: [(0, 0)], 2: [(i, 1) for i in range(7)], 3: [(i, 2) for i in range(6)], 4: [(3, 0)]}
    seen = dict.fromkeys(places, 0)
    for k, (x, y) in {1: (14, 22), 2: (14, 158), 3: (14, 294), 4: (300, 22)}.items():
        s.text(x, y, t['sounds'][k - 1], INK, 'start', bold=True)
    for w in sorted(FIFTEEN, key=lambda w: (len(set(w)), sorted(map(w.count, set(w)), reverse=True) == [2, 2], w)):
        k = len(set(w))
        i, row = places[k][seen[k]]
        seen[k] += 1
        x, y = 20 + 96 * i, 36 + 136 * row
        ys = [y + 6 + 18 * j for j in range(4)]
        for yy in ys:
            s.line(x, yy, x + 40, yy, INK, 2)
        rhymes(s, x + 43, ys, w)
        s.text(x + 30, y + 88, w, INK, size=18, italic=True)
    return s


def last(t, num):
    s = Sheet(700, 260)
    ys = [30 + 40 * i for i in range(5)]
    for i, y in enumerate(ys):
        other = i in (1, 3)
        s.text(20, y + 5, f"{t['line']} {i + 1}", ORANGE if other else INK, 'start', bold=i == 4)
        s.line(80, y, 200, y, ORANGE if other else BLUE, 3)
    s.text(140, 222, t['last'], BLUE, size=15)
    bow(s, 204, ys[0], ys[2], BLUE)
    bow(s, 204, ys[2], ys[4], BLUE)
    s.text(300, 32, t['apart'], ORANGE, 'start', bold=True)
    for x, word in ((310, 'aa'), (482, 'ab')):
        s.rect(x, 62, 110, 84, SAND, ORANGE, 1.5, 6)
        for j, n in enumerate((2, 4)):
            s.text(x + 12, 91 + 36 * j, str(n), INK, 'start')
            s.line(x + 30, 86 + 36 * j, x + 74, 86 + 36 * j, ORANGE, 3)
        if word == 'aa':
            bow(s, x + 77, 86, 122, ORANGE)
    s.text(451, 109, t['either'], INK, size=15)
    s.text(300, 180, t['choose'], INK, 'start')
    s.text(300, 204, t['own'], INK, 'start')
    s.text(300, 240, '6 · 2 = 12', ORANGE, 'start', 20, True)
    return s


def grow(t, num):
    s = Sheet(700, 270)
    rows = triangle(4)
    x0, w = 160, 130
    for r, (row, y) in enumerate(((rows[2], 20), (rows[3], 124))):
        s.text(20, y + 26, t['rows'][r], INK, 'start', bold=True)
        for i, v in enumerate(row):
            last_one = i == len(row) - 1
            s.cell(x0 + i * w, y, 74, 40, str(v), BLUE if r == 0 else ORANGE, .3 if last_one else .12, INK, last_one)
    for i, v in enumerate(rows[2]):
        s.arrow(x0 + i * w + 60, 62, x0 + (i + 1) * w + 20, 121, BLUE, 2)
        s.arrow(x0 + i * w + 76, 144, x0 + (i + 1) * w - 3, 144, INK, 2)
        s.text(x0 + i * w + 102, 136, f'+ {v}', BLUE, size=16, bold=True)
    s.text(20, 214, t['may'], INK, 'start', 16)
    for i, who in enumerate(t['who']):
        s.text(x0 + i * w + 37, 244, who, INK, size=16)
    return s


def sizes(t, num):
    s = Sheet(700, 300)
    s.text(16, 24, t['numbers'], INK, 'start', bold=True)
    top = bell(8)
    for n in range(1, 9):
        x, v = 30 + 80 * (n - 1), bell(n)
        h = max(1.5, 210 * v / top)
        s.rect(x, 262 - h, 48, h, BLUE, INK, 1, 0, .6)
        s.text(x + 24, 254 - h, str(v), INK, bold=True)
        s.text(x + 24, 284, str(n), GREY)
    s.text(684, 284, t['lines'], GREY, 'end', 14)
    s.line(16, 262, 684, 262, INK, 1.5)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['steps'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((two, fifteen, last, grow, sizes, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
