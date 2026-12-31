"""The seven pictures of P1 1.1: lists, two dice, and events on the map of 36 pairs."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import FOUR, PAIRS, RED6, SEVEN, WAYS

RED = '#b8322a'
PIPS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, 1), (-1, 1), (1, -1)],
        5: [(-1, -1), (1, 1), (-1, 1), (1, -1), (0, 0)], 6: [(-1, -1), (1, 1), (-1, 1), (1, -1), (-1, 0), (1, 0)]}
TEXT = {
    'en': dict(
        lists=['a line is missing', 'a line too many', 'a good list'], even='even', none='no hand', two='two hands', one='one hand',
        sum2='sum 2: one way', sum3='sum 3: two ways', red='red die', white='white die', ways='number of cells', sums='sum of the two dice',
        a='the sum is 7', b='red shows a 6', both_='both',
        parts=[('and', '1 cell'), ('or', '6 + 6 − 1 = 11 cells'), ('not seven', '36 − 6 = 30 cells'), ('seven or four', '6 + 3 = 9 cells')],
        road=[('Experiment', 'one throw'), ('Sample space', 'one hand goes up'), ('Weights', 'with a reason'), ('Event', 'coloured cells'), ('Chance', 'add the weights')],
        titles=['A die that shows a 6, and three lists: on the first no line raises its hand, on the second two lines, on the third one',
                'For the sum 2 both dice show 1. For the sum 3 there are two ways: red 1 and white 2, or red 2 and white 1',
                'A map with 6 rows for the red die and 6 columns for the white die, with the sum in each cell. The six cells with sum 7 are coloured',
                'Bars for the sums 2 to 12 with the heights 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1',
                'The map with a slanted line of six cells for the sum 7 and the bottom row for a red 6. The cell in the bottom left corner belongs to both',
                'Four small maps: the overlap with 1 cell, the union with 11, the complement with 30, and two events without a common cell with 9',
                'Five steps: experiment, sample space, weights, event, chance']),
    'vi': dict(
        lists=['thiếu một dòng', 'thừa một dòng', 'danh sách tốt'], even='chẵn', none='không tay nào', two='hai tay', one='một tay',
        sum2='tổng 2: một cách', sum3='tổng 3: hai cách', red='con đỏ', white='con trắng', ways='số ô', sums='tổng của hai con xúc xắc',
        a='tổng bằng 7', b='con đỏ ra mặt 6', both_='cả hai',
        parts=[('và', '1 ô'), ('hoặc', '6 + 6 − 1 = 11 ô'), ('không phải bảy', '36 − 6 = 30 ô'), ('bảy hoặc bốn', '6 + 3 = 9 ô')],
        road=[('Phép thử', 'một lần gieo'), ('Không gian mẫu', 'một tay giơ lên'), ('Phần nặng', 'phải có lý do'), ('Biến cố', 'các ô tô màu'), ('Xác suất', 'cộng phần nặng')],
        titles=['Một con xúc xắc ra mặt 6 và ba danh sách: danh sách đầu không dòng nào giơ tay, danh sách thứ hai có hai dòng, danh sách thứ ba có một dòng',
                'Muốn có tổng 2 thì cả hai con phải ra 1. Muốn có tổng 3 thì có hai cách: đỏ 1 trắng 2, hoặc đỏ 2 trắng 1',
                'Tấm bản đồ có 6 hàng cho con đỏ và 6 cột cho con trắng, mỗi ô ghi tổng. Sáu ô có tổng 7 được tô màu',
                'Các cột cho tổng từ 2 đến 12, cao lần lượt 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1',
                'Tấm bản đồ với đường chéo sáu ô của tổng 7 và hàng dưới cùng của mặt 6 đỏ. Ô ở góc dưới bên trái thuộc về cả hai',
                'Bốn bản đồ nhỏ: phần chung có 1 ô, phần gộp có 11 ô, phần còn lại có 30 ô, và hai biến cố không có ô chung có 9 ô',
                'Năm bước: phép thử, không gian mẫu, phần nặng, biến cố, xác suất']),
}


def die(s, x, y, n, red, a=44):
    s.rect(x, y, a, a, RED if red else '#fff', RED if red else INK, 2, r=8)
    for i, j in PIPS[n]:
        s.dot(x + a / 2 + i * a * .27, y + a / 2 + j * a * .27, '#fff' if red else INK, a * .085)


def hand(s, x, y):
    """A raised hand: an arm and four fingers."""
    s.path(f'M{x} {y + 13}V{y}', stroke=INK, width=6)
    s.rect(x - 6, y - 5, 12, 11, INK, r=4)
    for k in (-4.6, -1.5, 1.6, 4.7):
        s.line(x + k, y - 3, x + k * 1.35, y - 13 + abs(k) * .6, INK, 2.4)
    s.line(x + 5, y + 3, x + 10, y - 3, INK, 2.4)


def lists(s, t):
    die(s, 28, 96, 6, True, 74)
    rows = [['1', '2', '3', '4', '5'], ['1', '2', '3', '4', '5', '6', t['even']], ['1', '2', '3', '4', '5', '6']]
    for k, (names, title, hands) in enumerate(zip(rows, t['lists'], [t['none'], t['two'], t['one']], strict=True)):
        x = 150 + k * 190
        s.text(x + 60, 26, title, bold=True)
        for i, name in enumerate(names):
            on = name in ('6', t['even'])
            s.cell(x, 40 + i * 32, 120, 28, name, ORANGE if on else BLUE, .4 if on else .12)
            if on:
                hand(s, x + 138, 56 + i * 32)
        s.text(x + 60, 290, hands)


def ways(s, t):
    s.text(130, 30, t['sum2'], bold=True)
    s.text(480, 30, t['sum3'], bold=True)
    die(s, 75, 60, 1, True, 50)
    die(s, 135, 60, 1, False, 50)
    s.line(260, 20, 260, 160, PALE, 2)
    for x, (r, w) in ((330, (1, 2)), (520, (2, 1))):
        die(s, x, 60, r, True, 50)
        die(s, x + 60, 60, w, False, 50)
    for x, words in ((130, '1 + 1'), (385, '1 + 2'), (575, '2 + 1')):
        s.text(x, 142, words)


def board(s, x0, y0, w, h, fill, words=None, gap=3):
    """The map. fill(pair) gives (colour, opacity)."""
    for r, c in PAIRS:
        colour, opacity = fill((r, c))
        x, y = x0 + (c - 1) * (w + gap), y0 + (r - 1) * (h + gap)
        s.rect(x, y, w, h, colour, r=3, opacity=opacity)
        if words:
            s.text(x + w / 2, y + h / 2 + 6, words((r, c)))


def heads(s, t, x0, y0, w, h, gap=3):
    s.text(x0 + 3 * (w + gap), y0 - 62, t['white'], bold=True)
    s.text(x0 - 60, y0 + 3 * (h + gap) + 5, t['red'], at='end', bold=True)
    for i in range(1, 7):
        die(s, x0 + (i - 1) * (w + gap) + w / 2 - 15, y0 - 44, i, False, 30)
        die(s, x0 - 44, y0 + (i - 1) * (h + gap) + h / 2 - 15, i, True, 30)


def the_map(s, t):
    heads(s, t, 200, 82, 60, 36)
    board(s, 200, 82, 60, 36, lambda p: (BLUE, .5) if p in SEVEN else (SAND, 1), lambda p: str(sum(p)))


def bars(s, t):
    for total, n in WAYS.items():
        x = 70 + (total - 2) * 54
        for k in range(n):
            s.rect(x, 210 - 30 * k, 44, 27, BLUE if total == 7 else ORANGE if total == 2 else GREY, r=3, opacity=.75 if total in (2, 7) else .3)
        s.text(x + 22, 200 - 30 * (n - 1), n, bold=True)
        s.text(x + 22, 262, total)
    s.line(60, 240, 668, 240, INK, 1.5)
    s.text(364, 290, t['sums'], size=15)
    s.text(70, 30, t['ways'], at='start', size=15)


def split(s, x, y, w, h):
    """A cell that belongs to both events: one half blue, one half orange."""
    s.poly([(x, y), (x + w, y), (x, y + h)], BLUE, opacity=.6)
    s.poly([(x + w, y), (x + w, y + h), (x, y + h)], ORANGE, opacity=.6)


def two(s, t):
    x0, y0, w, h = 200, 82, 60, 36
    heads(s, t, x0, y0, w, h)
    def fill(p):
        return (BLUE, .5) if p in SEVEN else (ORANGE, .5) if p in RED6 else (SAND, 1)
    board(s, x0, y0, w, h, fill)
    x, y = x0, y0 + 5 * (h + 3)
    s.rect(x, y, w, h, '#fff')
    split(s, x, y, w, h)
    s.rect(x, y, w, h, stroke=INK, width=2.5, r=3)
    s.text(x + 3 * (w + 3), 342, t['b'], bold=True)
    s.text(588, 98, t['a'], at='start', bold=True)
    s.text(x + w / 2, 342, t['both_'])


def small(s, t):
    only = [SEVEN & RED6, SEVEN | RED6, set(PAIRS) - SEVEN, SEVEN | FOUR]
    for k, ((title, line), chosen) in enumerate(zip(t['parts'], only, strict=True)):
        x0 = 16 + k * 172
        s.text(x0 + 76, 24, title, bold=True)

        def fill(p, k=k, chosen=chosen):
            if k == 0 and p in SEVEN ^ RED6:
                return (BLUE if p in SEVEN else ORANGE), .22
            if p not in chosen:
                return PALE, .7
            return (ORANGE if (k == 3 and p in FOUR) or (k == 1 and p not in SEVEN) else BLUE), .6
        board(s, x0, 38, 23, 23, fill)
        if k < 2:
            s.rect(x0, 38 + 5 * 26, 23, 23, '#fff')
            split(s, x0, 38 + 5 * 26, 23, 23)
        s.text(x0 + 76, 222, line, size=15)


def draw(lang, t, _num):
    for i, (make, height) in enumerate([(lists, 305), (ways, 165), (the_map, 325), (bars, 305), (two, 358), (small, 238)]):
        s = Sheet(700, height)
        make(s, t)
        s.save(f'0{i + 1}', lang, t['titles'][i])
    s = Sheet(700, 215)
    s.road(t['road'])
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
