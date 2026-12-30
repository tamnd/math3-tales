"""The six pictures of G1 8.5, drawn from the stones, the decisions of Oliver and the quarters in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ON_C, POINT, kept_after, quarters

RED = '#b3261e'
TEXT = {
    'en': dict(
        kept='kept', vote='a vote', overlap='the overlap: one stone', heap='the heap 2, 8, 32, 128', other='kept, not in the heap', out='fallen out',
        start='all', mult='multiples of', left='built on the stone c', right='built on no stone', label=['Decisive sieve,', 'not built on any stone.', 'Exists.'],
        some='finitely many rugs cover the floor', never='finitely many rugs never cover the floor', outside='outside', rug='rug', nothing='nothing in the overlap',
        bare='bare piece', first='after 1 rug', second='after 2 rugs', third='after 3 rugs',
        cuts=['cut 1: side 1/2', 'cut 2: side 1/4', 'cut 3: side 1/8', 'cut 4: side 1/16'], ring='ring of 1/10 round p',
        road=[('Five stones', 'one heap of two'), ('A long list', 'each list leaves a question'), ('An empty case', 'proved, not shown'),
              ('Cluster point', 'it arrives there'), ('Rugs', 'compact and limits'), ('The square', 'cut in four')],
        titles=['Three rows with five stones in two heaps. The heap with the stone c is blue. Below, two heaps of three stones that share only c',
                'Six rows with the numbers 1 to 128. In each row the kept multiples are coloured, the heap 2, 8, 32, 128 in orange',
                'Left a box with the stone c on it and four other stones around. Right a glass case with an empty cushion and a label',
                'Two floors. The upper one is covered by three rugs. On the lower one a bare piece remains, which gets shorter with each rug',
                'A square with nested quarters round the point p, and a dashed ring. Beside it the ring enlarged, with the last quarter inside',
                'Six steps: five stones, a long list, an empty case, a cluster point, rugs, the square']),
    'vi': dict(
        kept='giữ', vote='bỏ phiếu', overlap='phần chung: một viên', heap='đống 2, 8, 32, 128', other='được giữ, ngoài đống', out='đã rơi ra',
        start='tất cả', mult='bội của', left='xây trên viên c', right='không xây trên viên nào', label=['Chiếc rây dứt khoát,', 'không xây trên viên đá nào.', 'Có tồn tại.'],
        some='hữu hạn tấm thảm phủ kín sàn', never='hữu hạn tấm không bao giờ phủ kín sàn', outside='ngoài', rug='thảm', nothing='phần chung chẳng còn gì',
        bare='mảng trơ', first='sau 1 tấm', second='sau 2 tấm', third='sau 3 tấm',
        cuts=['lần 1: cạnh 1/2', 'lần 2: cạnh 1/4', 'lần 3: cạnh 1/8', 'lần 4: cạnh 1/16'], ring='vòng 1/10 quanh p',
        road=[('Năm viên đá', 'giữ một trong hai đống'), ('Danh sách dài', 'luôn sót một câu hỏi'), ('Tủ kính trống', 'có, mà không xem được'),
              ('Điểm tụ', 'tới hẳn ở đó'), ('Những tấm thảm', 'compact và giới hạn'), ('Hình vuông', 'cắt làm bốn')],
        titles=['Ba hàng, mỗi hàng năm viên đá chia hai đống. Đống có viên c tô lam. Bên dưới, hai đống ba viên chỉ chung viên c',
                'Sáu hàng với các số từ 1 đến 128. Mỗi hàng tô màu các bội được giữ, đống 2, 8, 32, 128 màu cam',
                'Bên trái là cái hộp có viên c ở trên và bốn viên khác ở quanh. Bên phải là tủ kính có tấm đệm trống và tấm nhãn',
                'Hai mặt sàn. Sàn trên được ba tấm thảm phủ kín. Sàn dưới còn một mảng trơ, thêm mỗi tấm thảm thì ngắn lại',
                'Hình vuông có các phần tư lồng nhau quanh điểm p, và vòng nét đứt. Bên cạnh là cái vòng phóng to, bên trong có phần tư cuối cùng',
                'Sáu bước: năm viên đá, danh sách dài, tủ kính trống, điểm tụ, những tấm thảm, hình vuông']),
}


def stone(s, x, y, name, hot=False):
    s.ring(x, y, 19, 17, INK, 1.6, '', 0)
    s.dot(x, y, ORANGE if hot else '#fff', 15)
    s.text(x, y + 6, name, '#fff' if hot else INK, size=17, bold=True)


def heaps(t, num):
    s = Sheet(700, 372)
    for k, a in enumerate(('abc', 'ab', 'c')):
        y, x = 44 + k * 70, 60
        for part in (a, [q for q in 'abcde' if q not in a]):
            w, hot = 36 + 58 * len(part), frozenset(part) in ON_C
            s.rect(x, y - 28, w, 56, BLUE if hot else SAND, opacity=.3 if hot else 1, r=12)
            s.rect(x, y - 28, w, 56, 'none', BLUE if hot else GREY, 3 if hot else 1.3, 12)
            for i, q in enumerate(part):
                stone(s, x + 47 + i * 58, y, q, q == 'c')
            x += w + 120
    for k, a in enumerate(('abc', 'ab', 'c')):
        # the word stands to the right of the kept heap
        w = 36 + 58 * len(a)
        x = 60 + w + 12 if 'c' in a else 60 + w + 120 + 36 + 58 * (5 - len(a)) + 12
        s.text(x, 50 + k * 70, t['kept'], BLUE, 'start', 15, True)
    s.line(20, 232, 680, 232, PALE, 2)
    s.text(60, 310, t['vote'], RED, 'middle', 16, True)
    for i, q in enumerate('abcde'):
        stone(s, 180 + i * 72, 306, q, q == 'c')
    s.ring(252, 302, 112, 42, BLUE, 2.6, '')
    s.ring(396, 302, 112, 42, RED, 2.6, '')
    s.text(324, 366, t['overlap'], size=15)
    return s


def decisions(t, num):
    shown = (1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 64, 128)
    s = Sheet(700, 326)
    for k in range(6):
        y = 34 + k * 42
        s.text(14, y + 6, f'{t["mult"]} {kept_after(k)}' if k else t['start'], at='start', size=15)
        for i, n in enumerate(shown):
            x = 162 + i * 46
            inside = n % kept_after(k) == 0
            heap = n in (2, 8, 32, 128)
            fill = (ORANGE if heap else BLUE) if inside else '#fff'
            s.rect(x - 17, y - 16, 34, 32, fill, INK if inside else PALE, 1.2, 5)
            if i and n - shown[i - 1] > 1:
                s.dot(x - 25.5, y, GREY, 1.6)
                s.dot(x - 20.5, y, GREY, 1.6)
            s.text(x, y + 6, n, '#fff' if inside else '#b9b9b9', size=15, bold=inside)
    for x, fill, words in ((40, ORANGE, t['heap']), (292, BLUE, t['other']), (540, '#fff', t['out'])):
        s.rect(x, 288, 22, 22, fill, GREY if fill == '#fff' else INK, 1.2, 4)
        s.text(x + 32, 305, words, at='start', size=15)
    return s


def case(t, num):
    s = Sheet(700, 330)
    s.text(150, 28, t['left'], size=16, bold=True)
    s.rect(70, 150, 160, 90, SAND, INK, 2.2, 8)
    for i in range(1, 5):
        s.line(70 + i * 32, 160, 70 + i * 32, 230, GREY, 1.4)
    for i in range(1, 3):
        s.line(80, 150 + i * 30, 220, 150 + i * 30, GREY, 1.4)
    stone(s, 150, 124, 'c', True)
    for x, y, q in ((40, 270, 'a'), (104, 278, 'b'), (196, 278, 'd'), (260, 270, 'e')):
        stone(s, x, y, q)
    s.text(505, 28, t['right'], size=16, bold=True)
    s.rect(380, 48, 250, 150, '#eef5fb', INK, 2.6, 4)
    s.line(404, 66, 434, 66, '#fff', 5)
    s.line(396, 72, 396, 110, '#fff', 5)
    s.rect(435, 152, 140, 32, RED, INK, 1.8, 14, .85)
    for y in (80, 123, 166):
        s.rect(620, y - 11, 20, 22, ORANGE, INK, 1.4, 3)
        s.dot(630, y - 3, INK, 3)
        s.line(630, y, 630, y + 5, INK, 2.4)
    s.rect(380, 226, 250, 84, '#fffdf6', '#c79a2b', 4, 4)
    for i, line in enumerate(t['label']):
        s.text(505, 250 + i * 23, line, size=16, bold=i == 2)
    return s


def rugs(t, num):
    s = Sheet(700, 398)
    x0, u = 150, 520
    s.text(x0 + u / 2, 20, t['some'], size=16, bold=True)
    three = ((0, .42), (.3, .75), (.62, 1))
    s.line(x0, 66, x0 + u, 66, INK, 5)
    for k, (a, b) in enumerate(three):
        c = (BLUE, ORANGE, RED)[k]
        s.rect(x0 + a * u, 44 + k * 5, (b - a) * u, 14, c, opacity=.6)
        for q in (a, b):
            if 0 < q < 1:
                s.line(x0 + q * u, 42 + k * 5, x0 + q * u, 60 + k * 5, c, 3, '5 3')
        s.text(x0 + (a + b) / 2 * u, 40, k + 1, c, size=14, bold=True)
        y = 96 + k * 26
        s.text(14, y + 5, f'{t["outside"]} {k + 1}', at='start', size=15)
        for p, q in ((0, a), (b, 1)):
            if q > p:
                s.rect(x0 + p * u, y - 7, (q - p) * u, 14, c, opacity=.45)
    s.text(x0 + u / 2, 184, t['nothing'], size=15)
    s.line(20, 206, 680, 206, PALE, 2)
    s.text(x0 + u / 2, 234, t['never'], size=16, bold=True)
    for k, words in enumerate((t['first'], t['second'], t['third'])):
        y, b = 270 + k * 40, 1 - 1 / 2 ** (k + 1)
        s.text(14, y + 5, words, at='start', size=15)
        s.rect(x0, y - 9, b * u, 18, BLUE, opacity=.3 + .15 * k)
        s.line(x0 + b * u, y - 13, x0 + b * u, y + 13, BLUE, 3, '5 4')
        s.rect(x0 + b * u, y - 9, (1 - b) * u, 18, SAND)
        for dy in (-9, 9):
            s.line(x0 + b * u, y + dy, x0 + u, y + dy, INK, 1.6)
        s.line(x0 + u, y - 13, x0 + u, y + 13, INK, 3, '5 4')
        if k == 0:
            s.text(x0 + (1 + b) / 2 * u, y + 5, t['bare'], size=14)
    s.text(x0 + u / 2, 386, '. . .', bold=True)
    return s


def square(t, num):
    s, x0, y0, u = Sheet(700, 380), 30, 350, 320
    s.rect(x0, y0 - u, u, u, '#fff', INK, 2.4)
    for k, (x, y, side) in enumerate(quarters(4)):
        px, py = x0 + float(x) * u, y0 - float(y + side) * u
        s.rect(px, py, float(side) * u, float(side) * u, BLUE, INK, 1.3, opacity=.28 + .1 * k)
    p = (x0 + float(POINT[0]) * u, y0 - float(POINT[1]) * u)
    s.ring(*p, u / 10, u / 10, ORANGE, 3, '6 5')
    s.dot(*p, RED, 4)
    # beside it the ring, five times larger
    zoom, cx, cy = 900, 540, 122
    x, y, side = quarters(4)[-1]
    s.rect(cx + float(x - POINT[0]) * zoom, cy - float(y + side - POINT[1]) * zoom, float(side) * zoom, float(side) * zoom, BLUE, INK, 1.5, opacity=.9)
    s.ring(cx, cy, zoom / 10, zoom / 10, ORANGE, 3, '7 6')
    s.dot(cx, cy, '#fff', 7)
    s.dot(cx, cy, RED, 5)
    s.text(cx - 11, cy + 18, 'p', '#fff', size=17, bold=True, italic=True)
    s.line(p[0] + 16, p[1] - 28, cx - 50, cy - 76, GREY, 1.4, '3 4')
    s.line(p[0] + 16, p[1] + 28, cx - 50, cy + 76, GREY, 1.4, '3 4')
    s.text(cx, 238, t['ring'], size=15, bold=True)
    for k, words in enumerate(t['cuts']):
        s.rect(450, 254 + k * 28, 20, 20, '#fff')
        s.rect(450, 254 + k * 28, 20, 20, BLUE, INK, 1, 3, (.28, .55, .75, .9)[k])
        s.text(482, 269 + k * 28, words, at='start', size=15)
    return s


def draw(lang, t, num):
    road = Sheet(700, 215)
    road.road(t['road'], w=206)
    pictures = (heaps, decisions, case, rugs, square, lambda t, num: road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
