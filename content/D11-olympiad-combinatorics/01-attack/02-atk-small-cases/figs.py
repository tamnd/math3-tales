"""The seven pictures of D11 1.2, drawn from the hoops in sums.py."""
from itertools import combinations

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import EVEN, SHIFTED, SIX, SMALL, TEN, crossings, cut, parts, place

WOOD = '#b98a55'
TINTS = ('#e8f0f9', '#fbeedd', '#eef4e6', '#f3ecf7', '#fdf6d8')
TEXT = {
    'en': dict(
        pegs=['1 peg', '2 pegs', '3 pegs', '4 pegs', '5 pegs'], even='equal distances: 30 parts', moved='one peg has moved: 31 parts', new='the new string', old='old strings',
        side=['side by side', 'crossing', 'side by side'],
        road=[('Ten pegs', 'too many parts to count'), ('Small cases', '1, 2, 4, 8, 16'), ('A guess', '32 for six pegs'), ('A test', 'only 31'), ('More columns', 'strings and crossings'),
              ('A reason', 'each of them adds one')],
        titles=['A wooden hoop on a stand. Ten pegs are on the rim, and a string runs from each peg to each other one',
                'Five small hoops with one, two, three, four and five pegs and all their strings',
                'A hoop with six pegs. The fifteen strings cut the board into parts that have the numbers 1 to 31',
                'Two hoops with six pegs. On the left three strings meet in the middle. On the right a small orange triangle lies between them',
                'A hoop with old grey strings. A new orange string crosses three of them and goes through four coloured parts with the numbers 1 to 4',
                'Three hoops with the same four pegs. On the left and on the right two strings lie side by side, in the middle they cross',
                'Six boxes: ten pegs, small cases, a guess, a test, more columns, a reason']),
    'vi': dict(
        pegs=['1 cọc', '2 cọc', '3 cọc', '4 cọc', '5 cọc'], even='cách đều nhau: 30 mảnh', moved='dời một cọc: 31 mảnh', new='sợi dây mới', old='các dây cũ',
        side=['nằm cạnh nhau', 'cắt nhau', 'nằm cạnh nhau'],
        road=[('Mười cái cọc', 'quá nhiều mảnh để đếm'), ('Trường hợp nhỏ', '1, 2, 4, 8, 16'), ('Dự đoán', 'sáu cọc được 32'), ('Thử lại', 'chỉ có 31'), ('Thêm cột', 'số dây, số giao điểm'),
              ('Lý do', 'mỗi thứ góp một mảnh')],
        titles=['Chiếc vòng gỗ trên giá. Mười cọc cắm trên vành, từ mỗi cọc có dây đến từng cọc khác',
                'Năm chiếc vòng nhỏ với một, hai, ba, bốn và năm cọc cùng tất cả các dây',
                'Chiếc vòng có sáu cọc. Mười lăm sợi dây chia tấm bảng thành các mảnh đánh số từ 1 đến 31',
                'Hai chiếc vòng, mỗi vòng sáu cọc. Bên trái ba dây gặp nhau ở chính giữa. Bên phải có một tam giác nhỏ màu cam nằm giữa chúng',
                'Chiếc vòng có các dây cũ màu xám. Sợi dây mới màu cam cắt ba dây trong số đó và đi qua bốn mảnh tô màu, đánh số từ 1 đến 4',
                'Ba chiếc vòng với cùng bốn cái cọc. Bên trái và bên phải hai dây nằm cạnh nhau, ở giữa hai dây cắt nhau',
                'Sáu ô: mười cái cọc, trường hợp nhỏ, dự đoán, thử lại, thêm cột, lý do']),
}


def hoop(s, x, y, r, pegs, strings=None, width=1.5, colour=BLUE, peg=6):
    s.ring(x, y, r + 3, colour=WOOD, width=6, dash='')
    for a, b in combinations(pegs, 2) if strings is None else strings:
        (u, v), (p, q) = place(a), place(b)
        s.line(x + r * u, y - r * v, x + r * p, y - r * q, colour, width)
    for a in pegs:
        u, v = place(a)
        s.dot(x + (r + 2) * u, y - (r + 2) * v, INK, peg)


def shape(part, x, y, r):
    return [(x + r * u, y - r * v) for u, v in part]


def middle(part):
    """A good place for a number: the point of the part that is farthest from its edges, found on a grid that gets finer."""
    def free(x, y):
        out = []
        for (a, b), (c, d) in zip(part, part[1:] + part[:1], strict=True):
            n = ((c - a) ** 2 + (d - b) ** 2) ** .5
            if n > 1e-9:
                out.append(((c - a) * (y - b) - (d - b) * (x - a)) / n)
        return max(min(out), min(-v for v in out))
    x, y = sum(p[0] for p in part) / len(part), sum(p[1] for p in part) / len(part)
    step = .04
    while step > .001:
        better = max((free(x + i * step, y + j * step), x + i * step, y + j * step) for i in (-1, 0, 1) for j in (-1, 0, 1))
        if better[0] > free(x, y) + 1e-9:
            x, y = better[1:]
        else:
            step /= 2
    return x, y


def ten(t, num):
    s = Sheet(700, 470)
    for d in (-1, 1):
        s.line(350 + 130 * d, 400, 350 + 170 * d, 456, WOOD, 9)
    s.line(150, 456, 550, 456, WOOD, 9)
    hoop(s, 350, 224, 204, TEN, width=1.3, peg=8)
    return s


def small(t, num):
    s = Sheet(700, 190)
    for k, pegs in enumerate(SMALL):
        x = 72 + 139 * k
        hoop(s, x, 78, 56, pegs, width=2)
        s.text(x, 176, t['pegs'][k], bold=True)
    return s


def six(t, num):
    s = Sheet(700, 500)
    x, y, r = 350, 250, 232
    found = sorted(((middle(p), p) for p in parts(SIX)), key=lambda m: (-round(m[0][1] / .17), m[0][0]))
    for n, (_, part) in enumerate(found):
        s.poly(shape(part, x, y, r), TINTS[n % 5])
    hoop(s, x, y, r, SIX, width=1.3, peg=8)
    for n, ((u, v), _) in enumerate(found, 1):
        s.text(x + r * u, y - r * v + 5, n, size=14)
    return s


def even(t, num):
    s = Sheet(700, 360)
    for x, pegs, words in ((180, EVEN, 'even'), (520, SHIFTED, 'moved')):
        if pegs is SHIFTED:
            near = min(parts(pegs), key=lambda p: middle(p)[0] ** 2 + middle(p)[1] ** 2)
            s.poly(shape(near, x, 166, 146), ORANGE)
            s.arc(x, 166, 168, -14, 30, GREY)
            s.dot(x + 148 * place(30)[0], 166 - 148 * place(30)[1], PALE, 6)
        hoop(s, x, 166, 146, pegs, width=1.5)
        if pegs is EVEN:
            s.ring(x, 166, 15, colour=ORANGE, width=3, dash='')
        s.text(x, 348, t[words], bold=True)
    return s


def new(t, num):
    s = Sheet(700, 380)
    pegs, fresh, x, y, r = [100, 62, 20, -35, -80, -130, 180, 140], (180, 20), 260, 190, 164
    old = [(100, -130), (62, -80), (62, -35), (140, 100), (-80, -130)]
    whole = [[place(k) for k in range(360)]]
    for a, b in old:
        whole = cut(whole, place(a), place(b))
    after = cut(whole, place(fresh[0]), place(fresh[1]))
    hit = [p for p in whole if p not in after]
    for n, part in enumerate(hit):
        s.poly(shape(part, x, y, r), TINTS[n])
    hoop(s, x, y, r, pegs, old, 2, GREY)
    hoop(s, x, y, r, [], [fresh], 4, ORANGE)
    for a in pegs:
        s.dot(x + (r + 2) * place(a)[0], y - (r + 2) * place(a)[1], INK, 6)
    ends = [place(fresh[0])]
    (x1, y1), (x2, y2) = place(fresh[0]), place(fresh[1])
    for a, b in old:
        (x3, y3), (x4, y4) = place(a), place(b)
        low = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        k = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / low
        if 1e-6 < k < 1 - 1e-6 and len(hit) == 4:
            ends.append((x1 + k * (x2 - x1), y1 + k * (y2 - y1)))
    ends = sorted(ends + [place(fresh[1])])
    for n, ((a, b), (c, d)) in enumerate(zip(ends, ends[1:], strict=False), 1):
        s.text(x + r * (a + c) / 2, y - r * (b + d) / 2 + 28, n, bold=True, size=18)
        if n > 1:
            s.ring(x + r * a, y - r * b, 7, colour=INK, width=2, dash='')
    assert len(ends) == 5 and len(hit) == 4
    s.line(480, 150, 520, 150, ORANGE, 4)
    s.text(532, 155, t['new'], at='start')
    s.line(480, 190, 520, 190, GREY, 2)
    s.text(532, 195, t['old'], at='start')
    return s


def four(t, num):
    s = Sheet(700, 250)
    a, b, c, d = pegs = [115, 25, -50, 200]
    for k, ways in enumerate(([(a, b), (c, d)], [(a, c), (b, d)], [(a, d), (b, c)])):
        x = 130 + 220 * k
        hoop(s, x, 104, 82, pegs, ways, 3, ORANGE if k == 1 else BLUE, 7)
        s.text(x, 228, t['side'][k], bold=k == 1)
    u, v = crossings(pegs)[0]
    s.ring(350 + 82 * u, 104 - 82 * v, 9, colour=INK, width=2, dash='')
    return s


def road(t, num):
    s = Sheet(700, 222)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((ten, small, six, even, new, four, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
