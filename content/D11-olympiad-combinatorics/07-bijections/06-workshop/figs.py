"""The eight pictures of the workshop of D11 7: paper strips, the wheel of seven arrows, beans in rows, and a floor."""
from math import cos, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import STRIP, WHEELS, heights, lists, move, pieces, stair, strips, ways

WET, UP, DOWN, BEAN = '#7fb2d9', '#2f7d5b', '#b4442e', '#f3ead2'
TEXT = {
    'en': dict(
        cut='cut', no='no', before='before', after='after half a turn', turn='half a turn', alone='their own partners', pairs='two pairs',
        place='start', height='height', floor='floor', arrows='arrows', stair='stair', bottom='bottom row', rows='rows', beans='beans', up='up', down='down',
        alice='Alice: even number of rows', oliver='Oliver: odd number of rows', nobody='no partner', water='water', board='one of 17 boards',
        next='did not grow', equal='two equal rows', room='no row for it', down3='the stair comes down', up3='the bottom row goes up',
        titles=['A strip of eight squares cut into the pieces 2, 3, 1, 2, its message of seven answers, and the strip after half a turn, with the pieces 2, 1, 3, 2',
                'The eight strips of four squares: two pairs joined by arrows, and four strips that half a turn does not change',
                'A wheel with seven arrows, and the climb that begins at place 1. It is at height -1 twice and ends at height 1',
                'Nine beans as 5 + 4 and as 4 + 3 + 2. One arrow brings the stair down, the other sends the bottom row up',
                'Fourteen beans as 5 + 4 + 3 + 2 and as 6 + 5 + 3. The two beans of the bottom row go to the ends of the two top rows, and the same two come back',
                'The ways for seven beans with different rows: 6 + 1 is joined to 7, 5 + 2 to 4 + 2 + 1, and 4 + 3 has no partner',
                '4 + 3 becomes 3 + 2 + 2 with two equal rows. 5 + 4 + 3 becomes 6 + 5, and one bean has no row',
                'A floor of six by six squares in two colours. Two opposite corners are missing, and a board of two squares lies beside it']),
    'vi': dict(
        cut='cắt', no='không', before='trước', after='sau nửa vòng', turn='xoay nửa vòng', alone='làm bạn với chính mình', pairs='hai cặp',
        place='bắt đầu', height='độ cao', floor='mặt sàn', arrows='mũi tên', stair='cầu thang', bottom='hàng đáy', rows='hàng', beans='hạt', up='lên', down='xuống',
        alice='Alice: số hàng chẵn', oliver='Oliver: số hàng lẻ', nobody='không có bạn', water='nước', board='một trong 17 tấm ván',
        next='không dài thêm', equal='hai hàng bằng nhau', room='không có hàng cho nó', down3='cầu thang đi xuống', up3='hàng đáy đi lên',
        titles=['Dải giấy tám ô được cắt thành các khúc 2, 3, 1, 2, bức thư gồm bảy câu trả lời, và dải giấy sau nửa vòng xoay, với các khúc 2, 1, 3, 2',
                'Tám dải giấy bốn ô: hai cặp được nối bằng mũi tên, và bốn dải không thay đổi khi xoay nửa vòng',
                'Bánh xe có bảy mũi tên, và đường leo bắt đầu từ vị trí 1. Đường ấy hai lần ở độ cao -1 và kết thúc ở độ cao 1',
                'Chín hạt đậu xếp thành 5 + 4 và 4 + 3 + 2. Một mũi tên đưa cầu thang xuống, mũi tên kia đưa hàng đáy lên',
                'Mười bốn hạt đậu xếp thành 5 + 4 + 3 + 2 và 6 + 5 + 3. Hai hạt của hàng đáy lên nằm ở cuối hai hàng trên cùng, rồi chính hai hạt ấy quay về',
                'Các cách xếp bảy hạt đậu thành những hàng dài khác nhau: 6 + 1 nối với 7, 5 + 2 nối với 4 + 2 + 1, còn 4 + 3 không có bạn',
                '4 + 3 thành 3 + 2 + 2 có hai hàng bằng nhau. 5 + 4 + 3 thành 6 + 5, và một hạt không có hàng nào để nằm',
                'Mặt sàn sáu nhân sáu ô hai màu. Hai góc đối diện bị khuyết, và một tấm ván dài hai ô nằm bên cạnh']),
}


def strip(s, x, y, sizes, u, h, gap=0, dot=None, size=18, flip=False):
    """The pieces of a strip, each square u wide. After half a turn (flip) each piece keeps its colour. Returns the middles of the folds."""
    folds, left, first = [], x, (len(sizes) - 1) * flip
    for i, p in enumerate(sizes):
        s.rect(x, y, p * u, h, SAND if (i + first) % 2 == 0 else PALE, INK, 1.8, r=2)
        for k in range(1, p):
            s.line(x + k * u, y + 2, x + k * u, y + .22 * h, GREY, 1.8)
            s.line(x + k * u, y + .78 * h, x + k * u, y + h - 2, GREY, 1.8)
            folds.append(x + k * u)
        s.text(x + p * u / 2, y + h / 2 + 6, p, size=size, bold=True)
        x += p * u + gap
        folds.append(x - gap / 2)
    if dot == 'first':
        s.dot(left + 13, y + 13, BLUE, 5)
    if dot == 'last':
        s.dot(x - gap - 13, y + h - 13, BLUE, 5)
    return sorted(folds)[:-1]


def turned(t, num):
    s = Sheet(700, 300)
    for y, m, word, dot in ((52, STRIP, 'before', 'first'), (196, STRIP[::-1], 'after', 'last')):
        s.text(38, y - 18, t[word], at='start', size=16, bold=True)
        folds = strip(s, 38, y, pieces(m), 74, 48, 10, dot, flip=dot == 'last')
        for x, a in zip(folds, m, strict=True):
            s.line(x, y + 51, x, y + 61, UP if a else GREY, 2)
            s.text(x, y + 78, t['cut'] if a else t['no'], UP if a else GREY, size=15, bold=bool(a))
    s.path('M632 108 C 692 128 692 170 640 184', stroke=ORANGE, width=3)
    s.arrow(648, 181, 634, 186, ORANGE, 3)
    s.text(616, 156, t['turn'], ORANGE, at='end', size=15)
    return s


def short(t, num):
    s = Sheet(700, 264)
    _, alone, pairs = strips(4)
    u, h = 52, 34
    s.text(175, 26, t['pairs'], size=16, bold=True)
    s.text(556, 26, t['alone'], size=16, bold=True)
    s.line(418, 14, 418, 250, GREY, 1.2)
    for i, p in enumerate(pairs):
        y = 62 + i * 96
        strip(s, 20, y, p, u - 14, h, 5)
        strip(s, 226, y, p[::-1], u - 14, h, 5, flip=True)
        s.arrow(206, y + h / 2, 192, y + h / 2, ORANGE, 2.6)
        s.arrow(206, y + h / 2, 220, y + h / 2, ORANGE, 2.6)
    for i, p in enumerate(sorted(alone, key=len)):
        strip(s, 556 - 2 * 38 - 2.5 * (len(p) - 1), 44 + i * 54, p, 38, h, 5)
    return s


def still(t, num):
    s = Sheet(700, 300)
    w, cx, cy, r = WHEELS[0], 160, 158, 100
    s.ring(cx, cy, r, r, INK, 6, None)
    for k in range(7):
        spoke, mid = radians(-90 + 360 * (k + .5) / 7), radians(-90 + 360 * k / 7)
        s.line(cx + 12 * cos(spoke), cy + 12 * sin(spoke), cx + (r - 6) * cos(spoke), cy + (r - 6) * sin(spoke), GREY, 3)
        x, y, a = cx + .68 * r * cos(mid), cy + .68 * r * sin(mid), w[k]
        s.arrow(x, y + 15 * a, x, y - 15 * a, UP if a > 0 else DOWN, 3.5)
        s.text(cx + (r + 17) * cos(mid), cy + (r + 17) * sin(mid) + 5, k + 1, size=16, bold=True)
    s.dot(cx, cy, INK, 10)
    s.ring(cx, cy - r - 17, 14, 14, ORANGE, 2.6, None)
    s.text(cx + 24, cy - r - 20, t['place'], ORANGE, at='start', size=15)
    x0, y0, u, v, h = 366, 176, 42, 42, heights(w)
    for k in (-2, -1, 1, 2, 3):
        s.line(x0, y0 - k * v, x0 + 7 * u, y0 - k * v, '#dddddd', 1.2)
    for k in range(-2, 4):
        s.text(x0 - 12, y0 - k * v + 5, str(k).replace('-', '−'), at='end', size=15)
    s.line(x0, y0, x0 + 7 * u, y0, WET, 6)
    s.text(x0 + 7 * u - 4, y0 - 2.5 * v, t['floor'] + ' = 0', BLUE, at='end', size=15)
    for i in range(7):
        s.line(x0 + i * u, y0 - h[i] * v, x0 + (i + 1) * u, y0 - h[i + 1] * v, INK, 2.8)
        s.text(x0 + (i + 1) * u, y0 + 2 * v + 24, i + 1, size=14)
    for i in range(8):
        s.dot(x0 + i * u, y0 - h[i] * v, INK, 5)
    s.text(x0 - 12, 30, t['height'], at='end', size=14, italic=True)
    s.text(x0 - 12, y0 + 2 * v + 24, t['arrows'], at='end', size=14, italic=True)
    return s


def beans(s, x, y, w, u, mark=()):
    """The rows of w. The beans in mark, given as (row, place), are dark orange with a ring."""
    for i, n in enumerate(w):
        for k in range(n):
            X, Y, on = x + (k + .5) * u, y + (i + .5) * u, (i, k) in mark
            s.ring(X, Y, .4 * u, .31 * u, INK, 1.3, None)
            s.add(f'<ellipse cx="{X:g}" cy="{Y:g}" rx="{.4 * u:g}" ry="{.31 * u:g}" fill="{ORANGE if on else BEAN}" stroke="{INK}" stroke-width="{2.4 if on else 1.3}"/>')


def nine(t, num):
    s = Sheet(700, 236)
    a = (5, 4)
    b, u, x1, x2, y = move(a), 40, 62, 456, 62
    assert move(b) == a and stair(a) == 2
    beans(s, x1, y, a, u, {(i, a[i] - 1) for i in range(2)})
    beans(s, x2, y, b, u, {(2, k) for k in range(2)})
    s.text(x1 + 2.5 * u, 36, '5 + 4', size=18, bold=True)
    s.text(x2 + 2 * u, 36, '4 + 3 + 2', size=18, bold=True)
    s.arrow(290, 92, 430, 92, BLUE, 3)
    s.text(360, 80, t['down'], BLUE, size=16, bold=True)
    s.arrow(430, 138, 290, 138, UP, 3)
    s.text(360, 162, t['up'], UP, size=16, bold=True)
    s.text(x1, y + 2 * u + 28, f"{t['stair']}: 2 {t['rows']}", at='start', size=15)
    s.text(x1, y + 2 * u + 50, f"{t['bottom']}: 4 {t['beans']}", at='start', size=15)
    s.text(x2, y + 3 * u + 22, f"{t['stair']}: 3 {t['rows']}", at='start', size=15)
    s.text(x2, y + 3 * u + 44, f"{t['bottom']}: 2 {t['beans']}", at='start', size=15)
    return s


def home(t, num):
    s = Sheet(700, 246)
    a = (5, 4, 3, 2)
    b, u, x1, x2, y = move(a), 36, 50, 434, 56
    assert b == (6, 5, 3) and move(b) == a and stair(b) == 2
    beans(s, x1, y, a, u, {(3, 0), (3, 1)})
    beans(s, x2, y, b, u, {(0, 5), (1, 4)})
    s.text(x1 + 2.5 * u, 32, '5 + 4 + 3 + 2', size=18, bold=True)
    s.text(x2 + 3 * u, 32, '6 + 5 + 3', size=18, bold=True)
    s.arrow(266, 92, 400, 92, UP, 3)
    s.text(333, 80, t['up'], UP, size=16, bold=True)
    s.arrow(400, 138, 266, 138, BLUE, 3)
    s.text(333, 162, t['down'], BLUE, size=16, bold=True)
    s.text(x1, y + 4 * u + 26, f"{t['bottom']}: 2 {t['beans']}", at='start', size=15)
    s.text(x2, y + 4 * u + 26, f"{t['stair']}: 2 {t['rows']}", at='start', size=15)
    s.text(x2 + 3 * u + 10, y + 2.5 * u + 5, '← ' + t['next'], at='start', size=15)
    return s


def fail(t, num):
    s = Sheet(700, 222)
    u, y, red = 25, 74, '#b4442e'
    assert move((4, 3)) is None and move((5, 4, 3)) is None
    s.line(340, 14, 340, 208, GREY, 1.2)
    s.text(160, 30, '4 + 3: ' + t['down3'], size=15, bold=True)
    beans(s, 18, y, (4, 3), u, {(0, 3), (1, 2)})
    s.arrow(140, y + 1.2 * u, 180, y + 1.2 * u, BLUE, 3)
    beans(s, 198, y, (3, 2, 2), u, {(2, 0), (2, 1)})
    s.rect(194, y + u - 1, 2 * u + 8, 2 * u + 2, None, red, 2.2, r=6)
    s.text(226, y + 3 * u + 28, t['equal'], red, size=15, bold=True)
    s.text(520, 30, '5 + 4 + 3: ' + t['up3'], size=15, bold=True)
    beans(s, 358, y, (5, 4, 3), u, {(2, 0), (2, 1), (2, 2)})
    s.arrow(498, y + 1.2 * u, 532, y + 1.2 * u, UP, 3)
    beans(s, 538, y, (6, 5), u, {(0, 5), (1, 4)})
    beans(s, 538 + 1.9 * u, y + 2.6 * u, (1,), u, {(0, 0)})
    s.text(538 + 2.4 * u, y + 3.6 * u + 22, t['room'], red, size=15, bold=True)
    return s


def seven(t, num):
    s = Sheet(700, 318)
    even = [w for w in ways(7) if len(w) % 2 == 0]
    odd = [w for w in ways(7) if len(w) % 2]
    assert (len(even), len(odd)) == lists(7)[:2]
    u, xs, tops = 24, (118, 480), {}
    s.text(150, 28, t['alice'], size=16, bold=True)
    s.text(540, 28, t['oliver'], size=16, bold=True)
    for col, group in enumerate((even, odd)):
        for i, w in enumerate(group):
            y = 52 + i * 92
            tops[w] = y + len(w) * u / 2
            beans(s, xs[col], y, w, u)
            s.text(xs[col] - 12, tops[w] + 6, ' + '.join(map(str, w)), at='end', size=16)
    for w in even:
        if move(w):
            s.line(xs[0] + w[0] * u + 10, tops[w], 388 if len(move(w)) > 1 else 440, tops[move(w)], ORANGE, 3)
        else:
            s.text(xs[0] + w[0] * u + 18, tops[w] + 6, t['nobody'], ORANGE, at='start', size=16, bold=True)
    return s


def floor(t, num):
    s = Sheet(700, 292)
    u, x0, y0 = 42, 110, 20
    for r in range(6):
        for c in range(6):
            x, y = x0 + c * u, y0 + r * u
            if (r, c) in ((0, 0), (5, 5)):
                s.rect(x, y, u, u, '#d8e8f4', WET, 1.6)
                s.path(f'M{x + 8} {y + 22} q 6.5 -8 13 0 t 13 0', stroke=BLUE, width=2)
            else:
                s.rect(x, y, u, u, '#555555' if (r + c) % 2 == 0 else '#ffffff', INK, 1.4)
    s.text(x0 - 10, y0 + 27, t['water'], BLUE, at='end', size=15)
    s.text(x0 + 6 * u + 10, y0 + 5 * u + 27, t['water'], BLUE, at='start', size=15)
    s.rect(470, 100, 2 * u, u, '#d9b27c', INK, 2, r=3)
    s.curve([(480, 114), (510, 112), (544, 115)], '#a67c45', 1.5)
    s.curve([(480, 130), (515, 128), (544, 131)], '#a67c45', 1.5)
    s.text(470 + u, 168, t['board'], size=15)
    return s


PICTURES = [turned, short, still, nine, home, seven, fail, floor]


def draw(lang, t, num):
    for n, f in enumerate(PICTURES, 1):
        f(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
