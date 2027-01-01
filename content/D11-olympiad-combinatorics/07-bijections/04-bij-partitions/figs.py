"""The eight pictures of D11 7.4: heaps of marbles on saucers, and a machine with a way back, all from sums.py."""
from collections import Counter
from math import cos, pi, sin

from sheet import GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ALICE, NINE, OLIVER, TWOS, end, pushes, trail

BALL = '#4a8a52'
NO = '#b4442e'
THREE = ((2, 2, 2), (2, 1, 1, 1, 1), (1,) * 6)
TEXT = {
    'en': dict(
        oliver='Oliver', alice='Alice', yes='allowed', no='not allowed', by=['three people can share it', 'a size three times'], ol="Oliver's list", al="Alice's list", push='push three together', back='share out in three', self='its own partner', same='three equal heaps',
        twos='twos first', ones='ones first', start="Oliver's seven ways", stop='where the machine stops',
        steps=['fourteen 1s: four threes and 2 over', 'four 3s: one three of them and 1 over', 'the end: 9 + 3 + 1 + 1'], stay='must stay',
        loop=["Oliver's list", 'only the smallest', 'heaps of a family', "Alice's list", 'no size', 'three times', 'push three equal heaps', 'share out in three'],
        facts=['It stops: each push', 'takes two heaps away', 'Families keep their', 'number of marbles', 'In each family only', 'one end is possible'],
        titles=['3 + 3 breaks the rule of Oliver, 2 + 2 + 2 breaks the rule of Alice', 'Two lists of seven ways, joined straight across',
                'Three chains: 2+2+2 to 6, 2+1+1+1+1 to 3+2+1, and six ones over 3+1+1+1 to 3+3',
                'Seven ways on the left, seven on the right, joined by the machine. Four are joined to themselves',
                'From 2+2+2+1+1+1 two roads lead over 6+1+1+1 and over 3+2+2+2 to 6+3',
                'Fourteen heaps of 1 with four rings around three each, then four heaps of 3 with one ring around three, then one heap of 9, one of 3 and two of 1',
                'Seven ways on the left. Six arrows end at 4+2 and one at 5+1', 'A round trip between the two lists, and three facts below it']),
    'vi': dict(
        oliver='Oliver', alice='Alice', yes='được phép', no='không được phép', by=['ba người chia đều được', 'một cỡ có mặt ba lần'], ol='Danh sách của Oliver', al='Danh sách của Alice', push='gom ba đống thành một', back='chia một đống thành ba', self='bạn của chính mình', same='ba đống bằng nhau',
        twos='đống 2 trước', ones='đống 1 trước', start='Bảy cách của Oliver', stop='chỗ máy dừng',
        steps=['mười bốn đống 1: bốn nhóm ba, dư 2', 'bốn đống 3: một nhóm ba, dư 1', 'kết quả: 9 + 3 + 1 + 1'], stay='phải ở lại',
        loop=['Danh sách của Oliver', 'chỉ có đống nhỏ nhất', 'của mỗi họ', 'Danh sách của Alice', 'không cỡ nào', 'có mặt ba lần', 'gom ba đống bằng nhau', 'chia một đống thành ba'],
        facts=['Máy dừng: mỗi lần gom', 'số đống giảm đi hai', 'Mỗi họ giữ nguyên', 'số bi của mình', 'Trong mỗi họ chỉ có', 'một kết quả'],
        titles=['3 + 3 phạm luật của Oliver, 2 + 2 + 2 phạm luật của Alice', 'Hai danh sách bảy cách, nối thẳng ngang',
                'Ba dãy: 2+2+2 đến 6, 2+1+1+1+1 đến 3+2+1, và sáu đống 1 qua 3+1+1+1 đến 3+3',
                'Bảy cách bên trái, bảy cách bên phải, nối bằng cái máy. Bốn cách nối với chính mình',
                'Từ 2+2+2+1+1+1 có hai đường, qua 6+1+1+1 và qua 3+2+2+2, cùng đến 6+3',
                'Mười bốn đống 1, cứ ba đống khoanh một vòng, được bốn vòng. Rồi bốn đống 3 với một vòng khoanh ba đống. Cuối cùng là một đống 9, một đống 3 và hai đống 1',
                'Bảy cách bên trái. Sáu mũi tên đến 4+2 và một mũi tên đến 5+1', 'Chuyến đi và về giữa hai danh sách, bên dưới là ba điều']),
}


def spots(n, d):
    """Places for n marbles in one heap: up to six or nine, in a small cluster."""
    if n == 1:
        return [(0, 0)]
    if n == 5:
        return [(0, 0)] + [(d * 1.18 * cos(pi / 4 + i * pi / 2), d * 1.18 * sin(pi / 4 + i * pi / 2)) for i in range(4)]
    if n == 6:
        return [(x * d, y * d * .55) for y in (-1, 1) for x in (-1, 0, 1)]
    if n == 9:
        return [(x * d, y * d) for y in (-1, 0, 1) for x in (-1, 0, 1)]
    r = {2: 0.55, 3: 0.64, 4: 0.78}[n] * d
    turn = {2: 0, 3: -pi / 2, 4: pi / 4}[n]
    return [(r * cos(turn + i * 2 * pi / n), r * sin(turn + i * 2 * pi / n)) for i in range(n)]


def plate(n, b):
    return b * {1: 1.9, 2: 2.6, 3: 2.8, 4: 3.1, 5: 3.8, 6: 3.9, 9: 4.4}[n]


def heaps(s, x, y, way, b=5, gap=5, at='start', mark=None):
    """One way as saucers with marbles of radius b. mark: a size whose first three heaps get a frame. Returns the width."""
    width = sum(2 * plate(h, b) + gap for h in way) - gap
    x -= {'start': 0, 'middle': width / 2, 'end': width}[at]
    marked = []
    for h in way:
        r = plate(h, b)
        x += r
        s.dot(x, y, GREY, r)
        s.dot(x, y, '#fff', r - 1.3)
        for dx, dy in spots(h, 2.1 * b):
            s.dot(x + dx, y + dy, BALL, b)
        if h == mark and len(marked) < 3:
            marked.append((x, r))
        x += r + gap
    if marked:
        (a, r), (z, _) = marked[0], marked[-1]
        s.rect(a - r - 2.5, y - r - 4, z - a + 2 * r + 5, 2 * r + 8, None, ORANGE, 2.4, r=r + 4)
    return width


def named(way):
    return ' + '.join(map(str, way))


def rules(t, num):
    s = Sheet(700, 250)
    for i, way in enumerate(((3, 3), (2, 2, 2))):
        x = 180 + i * 340
        s.rect(x - 155, 12, 310, 226, '#fff', GREY, r=10)
        heaps(s, x, 66, way, 12, 14, 'middle')
        s.text(x, 128, named(way), size=18, bold=True)
        for j, who in enumerate(('oliver', 'alice')):
            good = i != j
            s.text(x - 138, 164 + j * 42, t[who], at='start', size=16, bold=True)
            s.text(x - 72, 164 + j * 42, ('✓ ' if good else '✗ ') + t['yes' if good else 'no'], INK if good else NO, 'start', 16)
            if not good:
                s.text(x - 72, 182 + j * 42, t['by'][j], NO, 'start', 14)
    return s


def lists(s, t, left, right, dy=46, y0=62):
    s.text(160, 26, t['ol'], size=16, bold=True)
    s.text(545, 26, t['al'], size=16, bold=True)
    for i, (a, b) in enumerate(zip(left, right, strict=True)):
        y = y0 + i * dy
        for way, x, at, side in ((a, 304, 'end', -1), (b, 420, 'start', 1)):
            width = heaps(s, x, y, way, 5, 4, at)
            s.text(x + side * (width + 12), y + 5, named(way), at=at, size=15)


def straight(t, num):
    s = Sheet(700, 372)
    lists(s, t, OLIVER, ALICE)
    for i in range(7):
        s.line(312, 62 + i * 46, 412, 62 + i * 46, GREY, 2)
    return s


def triple(way):
    return max((h for h, k in Counter(way).items() if k >= 3), default=None)


def machine(t, num):
    s = Sheet(700, 300)
    places = (122, 372, 602)
    for i, way in enumerate(THREE):
        y, steps = 42 + i * 84, trail(way)
        for j, w in enumerate(steps):
            heaps(s, places[j], y, w, 7, 5, 'middle', triple(w))
            s.text(places[j], y + 44, named(w), size=15, bold=j == len(steps) - 1)
            if j:
                s.arrow(places[j] - 142 + (j == 2) * 22, y, places[j] - 84 + (j == 2) * 18, y, INK, 2.4)
    s.rect(24, 272, 40, 20, None, ORANGE, 2.4, r=10)
    s.text(74, 287, t['same'] + ': ' + t['push'], at='start', size=15)
    return s


def pairs(t, num):
    s = Sheet(700, 400)
    lists(s, t, OLIVER, [end(w) for w in OLIVER])
    for i, w in enumerate(OLIVER):
        y = 62 + i * 46
        if end(w) == w:
            s.line(312, y - 2, 412, y - 2, GREY, 1.6)
            s.line(312, y + 2, 412, y + 2, GREY, 1.6)
        else:
            s.arrow(312, y - 5, 412, y - 5, ORANGE, 2.6)
            s.arrow(412, y + 6, 312, y + 6, INK, 2, '5 4')
    y = 386
    s.arrow(20, y - 5, 54, y - 5, ORANGE, 2.6)
    s.text(60, y, t['push'], at='start', size=14)
    s.arrow(294, y - 5, 260, y - 5, INK, 2, '5 4')
    s.text(300, y, t['back'], at='start', size=14)
    s.line(500, y - 7, 534, y - 7, GREY, 1.6)
    s.line(500, y - 3, 534, y - 3, GREY, 1.6)
    s.text(542, y, t['self'], at='start', size=14)
    return s


def doubt(t, num):
    s = Sheet(700, 290)
    ones, twos = sorted(pushes(NINE))
    (last,) = pushes(ones)
    for way, x, y in ((NINE, 120, 136), (twos, 372, 56), (ones, 372, 216), (last, 606, 136)):
        heaps(s, x, y, way, 7, 5, 'middle')
        s.text(x, y + 46, named(way), size=15, bold=way == last)
    for x1, y1, x2, y2 in ((200, 108, 276, 68), (200, 164, 276, 204), (462, 68, 538, 108), (462, 204, 538, 164)):
        s.arrow(x1, y1, x2, y2, INK, 2.4)
    s.text(206, 66, t['twos'], size=15)
    s.text(206, 222, t['ones'], size=15)
    return s


def fourteen(t, num):
    s, gap = Sheet(700, 312), 8
    rows = (((1,) * 14, (0, 3, 6, 9), 12), ((3, 3, 3, 3, 1, 1), (0,), 3), (end((1,) * 14), (), None))
    for i, (way, rings, stay) in enumerate(rows):
        y, x, at = (66, 158, 264)[i], 30, []
        s.text(30, y - (40 if i == 2 else 34), t['steps'][i], at='start', size=15, bold=True)
        for h in way:
            r = plate(h, 7)
            at.append((x, x + 2 * r, r))
            x += 2 * r + gap
        heaps(s, 30, y, way, 7, gap)
        for k in rings:
            (a, _, r), (_, b, _) = at[k], at[k + 2]
            s.rect(a - 2, y - r - 4, b - a + 4, 2 * r + 8, None, ORANGE, 2.4, r=r + 4)
        if stay is not None:
            s.text(at[-1][1] + 12, y + 5, '← ' + t['stay'] + (': 1 + 1' if i == 0 else ': 3 + 1 + 1'), NO, 'start', 15)
    return s


def lost(t, num):
    s = Sheet(700, 384)
    s.text(160, 26, t['start'], size=16, bold=True)
    s.text(560, 26, t['stop'], size=16, bold=True)
    goal = {(5, 1): 62, (4, 2): 246}
    for i, w in enumerate(OLIVER):
        y = 62 + i * 46
        width = heaps(s, 304, y, w, 5, 4, 'end')
        s.text(292 - width, y + 5, named(w), at='end', size=15)
        s.arrow(314, y, 470, goal[TWOS[w]] + (i - 3.5) * 3 * (TWOS[w] == (4, 2)), NO if TWOS[w] == (4, 2) else GREY, 2)
    for w, y in goal.items():
        heaps(s, 486, y, w, 7, 5)
        s.text(600, y + 5, named(w), at='start', size=16, bold=True)
    return s


def trip(t, num):
    s, w = Sheet(700, 268), t['loop']
    for x, a in ((20, 0), (490, 3)):
        s.rect(x, 24, 190, 104, PALE if a else SAND, INK, r=10)
        s.text(x + 95, 56, w[a], size=17, bold=True)
        s.text(x + 95, 84, w[a + 1], size=15)
        s.text(x + 95, 106, w[a + 2], size=15)
    s.arrow(218, 54, 482, 54, ORANGE, 3)
    s.text(350, 42, w[6], size=15)
    s.arrow(482, 100, 218, 100, INK, 2.4, '6 4')
    s.text(350, 124, w[7], size=15)
    for i in range(3):
        x = 20 + i * 224
        s.rect(x, 176, 212, 72, '#fff', GREY, r=10)
        s.text(x + 106, 206, t['facts'][2 * i], size=15)
        s.text(x + 106, 228, t['facts'][2 * i + 1], size=15)
    return s


PICTURES = [rules, straight, machine, pairs, doubt, fourteen, lost, trip]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
