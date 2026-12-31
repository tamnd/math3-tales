"""The pictures of D1 6.1, drawn from the paths, the tower and the lines of sums.py."""
from sheet import GREY, INK, ORANGE, SAND, Sheet, both
from sums import P, paths

LONG = '#a9c6e4'
TEXT = {
    'en': dict(
        short='short stone, 1 metre', long='long stone, 2 metres', gate='gate', unit='metres', one='metre', after='the last stone is short', after2='the last stone is long',
        left4='5 paths of 4 metres', left3='3 paths of 3 metres', source='from here', free='to here', rest='the 3 smaller discs', count='pieces', line='line', point='one common point', flat='two parallel lines',
        road=[('City Hall asks', 'paths of 10 metres'), ('Five breaks 1, 2, 3', 'a list is no reason'), ('Look at the end', 'the rest is shorter'),
              ('Start values', 'then the rule runs'), ('Largest disc', 'nobody is faster'), ('Last line', 'it adds n pieces')],
        titles=['A short stone of one metre, a long stone of two metres, and the paths short, long and long, short, which both start at the gate',
                'All paths of one, two, three and four metres: 1, 2, 3 and 5 of them',
                'The eight paths of five metres in two groups: five end with a short stone, three with a long one',
                'Three posts. The largest disc is alone on the first, the second is empty, and the three smaller discs stand on the third',
                'A yard with one, two and three chalk lines: 2, 4 and 7 pieces',
                'Two yards with three lines each: three lines through one point, and two parallel lines with a third across them. Both have 6 pieces',
                'Six steps: the question, the broken list, the last stone, the initial values, the largest disc, the last line']),
    'vi': dict(
        short='viên ngắn, 1 mét', long='viên dài, 2 mét', gate='cổng', unit='mét', one='mét', after='viên cuối ngắn', after2='viên cuối dài',
        left4='5 lối dài 4 mét', left3='3 lối dài 3 mét', source='từ đây', free='sang đây', rest='3 đĩa nhỏ hơn', count='mảnh', line='vạch', point='chung một điểm', flat='hai vạch song song',
        road=[('Tòa Thị chính hỏi', 'lối đi dài 10 mét'), ('Số 5 phá dãy 1, 2, 3', 'dãy chưa phải lý do'), ('Nhìn viên cuối', 'phần còn lại ngắn hơn'),
              ('Giá trị ban đầu', 'rồi quy tắc chạy'), ('Đĩa to nhất', 'không ai nhanh hơn'), ('Vạch cuối', 'thêm n mảnh sân')],
        titles=['Một viên ngắn dài một mét, một viên dài dài hai mét, và hai lối đi ngắn, dài và dài, ngắn, cùng bắt đầu từ cổng',
                'Tất cả các lối đi dài một, hai, ba và bốn mét: có 1, 2, 3 và 5 lối',
                'Tám lối đi năm mét chia thành hai nhóm: năm lối kết thúc bằng viên ngắn, ba lối kết thúc bằng viên dài',
                'Ba chiếc cọc. Đĩa to nhất đứng một mình trên cọc thứ nhất, cọc thứ hai trống, ba đĩa nhỏ hơn ở cọc thứ ba',
                'Một mảnh sân có một, hai và ba vạch phấn: 2, 4 và 7 mảnh',
                'Hai sân, mỗi sân có ba vạch: ba vạch qua một điểm, và hai vạch song song với một vạch cắt ngang. Sân nào cũng có 6 mảnh',
                'Sáu chặng: câu hỏi, dãy số bị hỏng, viên cuối, giá trị ban đầu, đĩa to nhất, vạch cuối']),
}


def path(s, x, y, stones, k, h, gate=True, pale=0):
    """A path from the gate on the left. The last `pale` stones have a heavy frame."""
    if gate:
        s.line(x - 7, y - 4, x - 7, y + h + 4, INK, 4)
    for i, length in enumerate(stones):
        last = i >= len(stones) - pale
        s.rect(x, y, length * k - 2, h, SAND if length == 1 else LONG, ORANGE if last else INK, 3 if last else 1.4, r=4)
        x += length * k


def two_stones(t, num):
    s, k = Sheet(700, 210), 62
    path(s, 90, 36, (1,), k, k - 2, gate=False)
    s.text(90 + k / 2, 124, t['short'], at='middle', size=15)
    path(s, 250, 36, (2,), k, k - 2, gate=False)
    s.text(250 + k, 124, t['long'], size=15)
    for y, w in ((26, (1, 2)), (120, (2, 1))):
        path(s, 470, y, w, k, k - 2)
    s.text(463, 202, t['gate'], size=15)
    return s


def all_small(t, num):
    s, k, x = Sheet(700, 262), 40, 34
    for n in range(1, 5):
        s.text(x + n * k / 2, 24, f"{n} {t['one'] if n == 1 else t['unit']}", bold=True, size=15)
        for i, w in enumerate(sorted(paths(n))):
            path(s, x, 40 + i * 34, w, k, 24)
        s.text(x + n * k / 2, 232, str(P[n]), size=20, bold=True)
        x += n * k + 62
    return s


def sorted_five(t, num):
    s, k = Sheet(700, 292), 40
    for x, last, word, rest in ((60, 1, t['after'], t['left4']), (420, 2, t['after2'], t['left3'])):
        group = sorted(w for w in paths(5) if w[-1] == last)
        s.text(x + 2.5 * k, 26, word, bold=True)
        for i, w in enumerate(group):
            path(s, x, 44 + i * 36, w, k, 26, pale=1)
        low = 44 + len(group) * 36 + 6
        s.size(x, low, x + (5 - last) * k - 2, low, rest)
    return s


def tower(t, num):
    s, floor = Sheet(700, 214), 160
    posts, high = (130, 350, 570), 22
    s.line(30, floor, 670, floor, INK, 3)
    for x in posts:
        s.line(x, floor, x, 40, GREY, 5)
    s.rect(posts[0] - 84, floor - high - 1, 168, high, '#f0c9a4', ORANGE, 2.5, r=6)
    for i, half in enumerate((66, 48, 30)):
        s.rect(posts[2] - half, floor - 1 - (i + 1) * high, 2 * half, high, LONG, INK, 1.5, r=6)
    s.path(f'M{posts[0]} 112C{posts[0] + 50} 84 {posts[1] - 60} 84 {posts[1] - 14} 126', stroke=ORANGE, width=2.5)
    s.poly([(posts[1] - 8, 134), (posts[1] - 21, 126), (posts[1] - 10, 118)], fill=ORANGE)
    for x, word in zip(posts, (t['source'], t['free'], t['rest']), strict=True):
        s.text(x, 190, word)
    return s


def six(t, num):
    s, w, h = Sheet(700, 258), 200, 180
    yards = [([((0, 44), (w, 128)), ((50, h), (150, 0)), ((0, 120), (w, 52))], (100, 86), t['point']),
             ([((0, 30), (w, 90)), ((60, h), (140, 0)), ((0, 100), (w, 160))], None, t['flat'])]
    for (lines, common, word), x in zip(yards, (90, 410), strict=True):
        s.rect(x, 20, w, h, SAND, INK, 2)
        for i, ((a, b), (c, d)) in enumerate(lines):
            s.line(x + a, 20 + b, x + c, 20 + d, ORANGE if i == 2 else INK, 3.5 if i == 2 else 2.5)
        if common is None:
            # the one crossing of the third line with the second
            (a, b), (c, d) = lines[2]
            (e, f), (g, k) = lines[1]
            u = side((e, f), (g, k), (a, b)) / (side((e, f), (g, k), (a, b)) - side((e, f), (g, k), (c, d)))
            common = a + u * (c - a), b + u * (d - b)
        s.dot(x + common[0], 20 + common[1], INK, 5.5)
        spots = middles(lines, w, h)
        assert len(spots) == 6
        for i, (a, b) in enumerate(spots):
            s.text(x + a, 26 + b, str(i + 1), size=16, bold=True)
        s.text(x + w / 2, 224, word)
        s.text(x + w / 2, 246, f"{len(spots)} {t['count']}", bold=True)
    return s


def side(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


def yard(t, num):
    s, w, h = Sheet(700, 258), 200, 180
    lines = [((0, 44), (w, 128)), ((52, h), (150, 0)), ((0, 172), (w, 88))]

    def meet(a, b):
        (x1, y1), (x2, y2) = a
        d, e = side(*b, (x1, y1)), side(*b, (x2, y2))
        f = d / (d - e)
        return x1 + f * (x2 - x1), y1 + f * (y2 - y1)

    cuts = sorted([lines[2][0], lines[2][1], meet(lines[2], lines[0]), meet(lines[2], lines[1])])
    regions = [middles(lines[:j + 1], w, h) for j in range(3)]
    for j in range(3):
        x, y = 20 + j * 230, 20
        s.rect(x, y, w, h, SAND, INK, 2)
        for i in range(j + 1):
            (a, b), (c, d) = lines[i]
            if j == 2 and i == 2:
                for (a, b), (c, d) in zip(cuts, cuts[1:], strict=False):
                    s.line(x + a, y + b, x + c, y + d, ORANGE, 3.5)
                for a, b in cuts[1:3]:
                    s.dot(x + a, y + b, INK, 5.5)
            else:
                s.line(x + a, y + b, x + c, y + d, INK, 2.5)
        for i, (a, b) in enumerate(regions[j]):
            s.text(x + a, y + b + 6, str(i + 1), size=16, bold=True)
        s.text(x + w / 2, 234, f"{len(regions[j])} {t['count']}", bold=True)
    return s


def middles(lines, w, h):
    """The middle of each piece, by looking at small squares of the yard: the point of the piece that is farthest from its edges."""
    best = {}
    for a in range(4, w, 4):
        for b in range(4, h, 4):
            gaps = [side(p, q, (a, b)) / ((q[0] - p[0])**2 + (q[1] - p[1])**2)**.5 for p, q in lines]
            free = min([abs(g) for g in gaps] + [a, b, w - a, h - b])
            sign = tuple(g > 0 for g in gaps)
            best[sign] = max(best.get(sign, (0, 0, 0)), (free, a, b))
    return [(a, b) for _, a, b in sorted([v for v in best.values() if v[0] > 5], key=lambda v: (v[2] // 40, v[1]))]


def the_road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, picture in enumerate((two_stones, all_small, sorted_five, tower, yard, six, the_road)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
