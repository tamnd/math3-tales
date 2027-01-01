"""The eight pictures of D11 2.1, drawn from the games of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import START, SUMS1, TRY1, play, recipe

TEXT = {
    'en': dict(
        before='before', after='after', gone='7 and 4 go', new='3 comes', sum='sum', moves='moves played', odd='all odd',
        longrow='7', shortrow='4', out='four couples leave the table', stay='3 stay', start='begin with', yes='a way is known', no='the sum is odd, so these never come',
        keep='kept', rest='these use one another up', last='last number', ends='the end',
        road=[('Three games', 'no 0, no proof'), ('Add it up', '55, 37, 23, ...'), ('Beans in couples', 'an even part goes'),
              ('Invariant', 'the sum stays odd'), ('Never 0', 'for all games'), ('A way to each', '1, 3, 5, 7, 9')],
        titles=['A board with the numbers 1 to 10. After one move 7 and 4 are gone and a new 3 stands at the end',
                'The first game as a tree of differences: ten numbers, five ones, then 0, 0 and 1, and at last 1',
                'Ten bars for the sums of the first game: 55, 37, 23, 13, 7, 5, 3, 1, 1, 1',
                'Seven beans above four beans. Four couples are ringed, three beans are left',
                'The map of all games with 1, 2 and 3. The sums are 6, then 4, 4 and 2, then 2 and 0',
                'A game that ends with 9: eight numbers become 0, then 10 minus 1 is 9 and 9 minus 0 is 9',
                'The numbers 0 to 10 in two rows: the odd ones can come, the even ones cannot',
                'Six steps: three games, add it up, beans in couples, invariant, never 0, a way to each odd number']),
    'vi': dict(
        before='trước', after='sau', gone='7 và 4 ra đi', new='3 đến thay', sum='tổng', moves='số nước đã đi', odd='đều là số lẻ',
        longrow='7', shortrow='4', out='bốn đôi rời khỏi bàn', stay='còn lại 3 hạt', start='bắt đầu với', yes='đã có cách làm', no='tổng luôn lẻ nên các số này không bao giờ xuất hiện',
        keep='giữ lại', rest='các số này tự triệt tiêu', last='số cuối cùng', ends='kết thúc',
        road=[('Ba ván chơi', 'không có 0, chưa có lí do'), ('Cộng cả bảng', '55, 37, 23, ...'), ('Đậu đi từng đôi', 'phần mất đi là chẵn'),
              ('Bất biến', 'tổng vẫn là số lẻ'), ('Không bao giờ là 0', 'đúng cho mọi ván'), ('Chỉ cách làm', '1, 3, 5, 7, 9')],
        titles=['Tấm bảng có các số từ 1 đến 10. Sau một nước, 7 và 4 đã mất, một số 3 mới đứng ở cuối',
                'Ván đầu vẽ thành cây các hiệu: mười số, năm số 1, rồi 0, 0 và 1, cuối cùng là 1',
                'Mười cột cho các tổng của ván đầu: 55, 37, 23, 13, 7, 5, 3, 1, 1, 1',
                'Bảy hạt đậu ở trên, bốn hạt ở dưới. Bốn đôi được khoanh lại, ba hạt còn lại',
                'Bản đồ tất cả các ván với 1, 2 và 3. Các tổng là 6, rồi 4, 4 và 2, rồi 2 và 0',
                'Một ván kết thúc ở 9: tám số trở thành 0, rồi 10 trừ 1 là 9 và 9 trừ 0 là 9',
                'Các số từ 0 đến 10 xếp thành hai hàng: số lẻ xuất hiện được, số chẵn thì không',
                'Sáu bước: ba ván chơi, cộng cả bảng, đậu đi từng đôi, bất biến, không bao giờ là 0, chỉ cách đến từng số lẻ']),
}


def slip(s, x, y, n, fill=SAND, opacity=1, w=44, bold=False):
    """A number on a slip of paper; (x, y) is the middle."""
    s.rect(x - w / 2, y - 19, w, 38, fill, INK, 1.2, 5, opacity)
    s.text(x, y + 6, n, bold=bold, size=17)


def tree(s, rows, x0, x1, y0, dy, paint=lambda i, j: SAND):
    """Rows of numbers: each number of a row is the difference of two neighbours above it. An odd one out goes straight down."""
    xs = [x0 + (x1 - x0) * k / (len(rows[0]) - 1) for k in range(len(rows[0]))]
    for i, row in enumerate(rows):
        if i:
            up, xs = xs, [(xs[2 * k] + xs[min(2 * k + 1, len(xs) - 1)]) / 2 for k in range(len(row))]
            for j, x in enumerate(up):
                s.line(x, y0 + (i - 1) * dy + 20, xs[j // 2], y0 + i * dy - 20, GREY, 1.5)
        for j, n in enumerate(row):
            slip(s, xs[j], y0 + i * dy, n, paint(i, j), .25 if paint(i, j) == ORANGE else 1)
    return xs


def first(t, num):
    s = Sheet(700, 200)
    now = play([(7, 4)])[1]
    for y, name, row in ((52, t['before'], START), (142, t['after'], now)):
        s.text(16, y + 6, name, at='start')
        for k, n in enumerate(row):
            hit, new = name == t['before'] and n in (7, 4), name == t['after'] and k == len(row) - 1
            x = 120 + 56 * k
            slip(s, x, y, n, ORANGE if hit else BLUE if new else SAND, .3 if hit or new else 1, bold=hit or new)
            if hit:
                s.line(x - 20, y + 17, x + 20, y - 17, INK, 2)
    s.text(372, 98, t['gone'], bold=True, size=15)
    s.text(568, 186, t['new'], bold=True, size=15)
    return s


def game1(t, num):
    s = Sheet(700, 430)
    rows = [[10, 9, 8, 7, 6, 5, 4, 3, 2, 1], [1] * 5, [0, 0, 1], [0, 1], [1]]
    end = tree(s, rows, 50, 650, 40, 84, lambda i, j: ORANGE if i == 4 else SAND)
    s.text(end[0] + 40, 40 + 4 * 84 + 6, t['last'], at='start')
    return s


def sums(t, num):
    s = Sheet(700, 290)
    s.line(60, 220, 672, 220, GREY, 1.5)
    for k, v in enumerate(SUMS1):
        x = 72 + 60 * k
        s.rect(x, 220 - 3.2 * v, 40, 3.2 * v, BLUE, opacity=.55)
        s.text(x + 20, 212 - 3.2 * v, v, bold=True)
        s.text(x + 20, 241, k, size=15)
    s.text(366, 272, t['moves'], size=15)
    s.text(16, 130, t['sum'], at='start', size=15)
    s.text(520, 90, t['odd'], bold=True)
    return s


def beans(t, num):
    s = Sheet(700, 210)
    s.text(70, 62, t['longrow'], bold=True, size=20)
    s.text(70, 132, t['shortrow'], bold=True, size=20)
    for k in range(7):
        x = 130 + 74 * k
        s.ring(x, 56, 17, 12, INK, 1.5, '')
        s.add(f'<ellipse cx="{x}" cy="56" rx="17" ry="12" fill="{ORANGE if k > 3 else BLUE}" fill-opacity=".6"/>')
        if k < 4:
            s.ring(x, 126, 17, 12, INK, 1.5, '')
            s.add(f'<ellipse cx="{x}" cy="126" rx="17" ry="12" fill="{BLUE}" fill-opacity=".6"/>')
            s.ring(x, 91, 30, 62)
    s.text(241, 190, t['out'])
    s.text(500, 104, t['stay'], bold=True)
    return s


def small(t, num):
    """All games with 1, 2, 3."""
    s = Sheet(700, 290)
    state = {'a': (100, 145, (1, 2, 3)), 'b': (310, 45, (3, 1)), 'c': (310, 145, (2, 2)), 'd': (310, 245, (1, 1)), 'e': (580, 45, (2,)), 'f': (580, 195, (0,))}
    for p, q in ('ab', 'ac', 'ad', 'be', 'cf', 'df'):
        (x, y, m), (u, v, n) = state[p], state[q]
        s.arrow(x + 23 * len(m) + 8, y, u - 23 * len(n) - 8, v, GREY, 2)
    for x, y, board in state.values():
        for k, n in enumerate(board):
            slip(s, x + (k - (len(board) - 1) / 2) * 46, y, n, w=40)
        s.text(x, y + 38, f"{t['sum']} {sum(board)}", size=15, bold=True)
    return s


def way(t, num):
    s = Sheet(700, 420)
    top = [n for pair in recipe(9) for n in sorted(pair)]
    end = tree(s, [top, [1] * 4, [0, 0], [0]], 40, 460, 64, 84)
    s.text(250, 26, t['rest'])
    s.text(610, 26, t['keep'])
    for x, n in ((575, 10), (645, 1)):
        slip(s, x, 64, n, ORANGE, .3)
        s.line(x, 84, 610, 296, GREY)
    slip(s, 610, 316, 9, ORANGE, .3)
    s.line(end[0], 336, 430, 376, GREY)
    s.line(610, 336, 430, 376, GREY)
    slip(s, 430, 396, 9, BLUE, .35, bold=True)
    s.text(470, 402, t['last'], at='start')
    return s


def rooms(t, num):
    s = Sheet(700, 230)
    for y, row, words in ((40, range(1, 10, 2), t['yes']), (150, range(0, 11, 2), t['no'])):
        odd = y == 40
        for n in row:
            x = 50 + 60 * n
            if odd:
                s.rect(x - 24, y - 22, 48, 44, BLUE, INK, 1.5, 22, .25)
            s.text(x, y + 7, n, bold=odd, size=19)
            if not odd:
                s.ring(x, y, 22, 22, GREY, 1.5)
        s.text(350, y + 50, words)
    return s


def road(t, num):
    s = Sheet(700, 220)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((first, game1, sums, beans, small, way, rooms, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


assert SUMS1 == [sum(b) for b in play(TRY1)]
both(draw, TEXT)
