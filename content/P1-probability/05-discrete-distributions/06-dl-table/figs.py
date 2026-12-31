"""The pictures of P1 5.6."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CARD, SIXES, STREETS, THIRD, binom, hyper, negbin, poisson

ROLLS = [2, 6, 4, 1, 6, 3, 5, 6, 2, 4]
CROWNS = [7, 12, 19, 26]
TEXT = {
    'en': dict(
        names=['Bernoulli', 'binomial', 'geometric', 'negative binomial', 'hypergeometric', 'Poisson'], mornings='mornings',
        strip=['4 crowns in 30 mornings', 'first crown: morning 7', 'third crown: morning 19'],
        ask=['What is fixed?', 'Do the trials leave', 'each other alone?', 'Do we know', 'the trials?'],
        way=['the trials', 'the successes', 'yes', 'no', 'one handful', 'only the mean'], none='no card', one='n = 1: Bernoulli',
        upper='3 sixes in ten rolls', lower='the third six comes on roll 8',
        doors=['n = 1', 'r = 1', 'large urn', 'small chance', 'count and wait'], thirty='30 mornings', streets='different streets', chance='chance',
        road=[('Three piles', 'sorted by their words'), ('Six cards', 'and six questions'), ('Three questions', 'fixed, free, known'),
              ('Count and wait', 'one event, two readers'), ('Doors', 'to a simpler card'), ('No card', '31 kings in a month')],
        titles=['Six cards with a name and a small picture', 'A strip of 30 mornings with four crowns and three readers', 'A tree with three questions',
                'Ten rolls with three sixes', 'Six cards with arrows', 'Bars for the number of streets, and marks that go too far', 'The steps of the tale']),
    'vi': dict(
        names=['Bernoulli', 'nhị thức', 'hình học', 'nhị thức âm', 'siêu bội', 'Poisson'], mornings='buổi sáng',
        strip=['4 vương miện trong 30 buổi sáng', 'vương miện đầu tiên: sáng thứ 7', 'vương miện thứ ba: sáng thứ 19'],
        ask=['Cái gì đã định trước?', 'Các phép thử có', 'để yên cho nhau?', 'Ta có biết các', 'phép thử không?'],
        way=['số phép thử', 'số lần thành công', 'có', 'không', 'một nắm', 'chỉ biết trung bình'], none='không có thẻ', one='n = 1: Bernoulli',
        upper='3 mặt sáu trong mười lần gieo', lower='mặt sáu thứ ba đến ở lần gieo thứ 8',
        doors=['n = 1', 'r = 1', 'bình lớn', 'xác suất nhỏ', 'đếm và đợi'], thirty='30 buổi sáng', streets='số phố khác nhau', chance='xác suất',
        road=[('Ba chồng thư', 'xếp theo chữ trong thư'), ('Sáu tấm thẻ', 'và sáu câu hỏi'), ('Ba câu hỏi', 'định trước, độc lập, biết'),
              ('Đếm và đợi', 'một biến cố, hai người đọc'), ('Những cánh cửa', 'đến tấm thẻ đơn giản hơn'), ('Không có thẻ', '31 ông vua một tháng')],
        titles=['Sáu tấm thẻ có tên và một hình nhỏ', 'Một dải 30 buổi sáng với bốn vương miện và ba cách đọc', 'Một cái cây có ba câu hỏi',
                'Mười lần gieo với ba mặt sáu', 'Sáu tấm thẻ và các mũi tên', 'Các cột cho số phố, và những vạch đi quá xa', 'Các bước của truyện']),
}


def crown(s, x, y, w):
    h = w * .72
    s.poly([(x - w / 2, y), (x - w / 2, y - h), (x - w / 4, y - h * .5), (x, y - h * 1.1), (x + w / 4, y - h * .5), (x + w / 2, y - h), (x + w / 2, y)], fill=ORANGE)


def cards(t, num):
    s = Sheet(700, 370)
    small = [('Ber(1/3)', 0, [2 / 3, 1 / 3]), ('Bin(4, 1/3)', 0, [binom(4, 1 / 3, k) for k in range(5)]), ('Geom(1/3)', 1, [(2 / 3) ** k / 3 for k in range(7)]),
             ('NegBin(2, 1/3)', 2, [negbin(2, 1 / 3, n) for n in range(2, 9)]), ('Hyp(8, 3, 2)', 0, [float(hyper(8, 3, 2, k)) for k in range(3)]),
             (f'Poisson({num(2.5, 1)})', 0, [poisson(2.5, k) for k in range(8)])]
    for i, (sign, first, law) in enumerate(small):
        x, y = 22 + i % 3 * 224, 14 + i // 3 * 178
        s.rect(x, y, 208, 164, '#fff', INK, 1.5, r=4)
        s.dot(x + 104, y + 9, ORANGE, 4.5)
        s.text(x + 104, y + 34, t['names'][i], bold=True)
        s.text(x + 104, y + 54, sign, GREY, size=14)
        w, base = 22, y + 138
        x0 = x + 104 - len(law) * w / 2
        s.line(x0 - 6, base, x0 + len(law) * w + 6, base, GREY, 1.2)
        for k, p in enumerate(law):
            s.rect(x0 + k * w + 3, base - p * 105, w - 6, p * 105, BLUE if i in (2, 3) else ORANGE, r=1, opacity=.7)
            s.text(x0 + (k + .5) * w, base + 17, num(first + k), size=14)
    return s


def strip(t, num):
    s = Sheet(700, 250)
    x0, w = 35, 21
    for i in range(30):
        s.rect(x0 + i * w, 84, w, 34, SAND, GREY, 1)
        if i + 1 in CROWNS:
            crown(s, x0 + (i + .5) * w, 108, 15)
    s.line(x0, 66, x0 + 30 * w, 66, ORANGE, 2.5)
    for x in (x0, x0 + 30 * w):
        s.line(x, 58, x, 74, ORANGE, 2.5)
    s.text(350, 48, t['strip'][0], bold=True)
    for row, last in enumerate((7, 19)):
        y = 142 + row * 52
        s.arrow(x0, y, x0 + last * w - 3, y, BLUE, 2.5, head=10)
        s.text(x0, y + 24, t['strip'][row + 1], at='start', bold=True)
    s.text(x0 + 30 * w, 140, t['mornings'], GREY, at='end', size=15)
    return s


def tree(t, num):
    s = Sheet(700, 420)

    def box(x, y, words, w=170, h=48, fill=SAND):
        s.rect(x - w / 2, y, w, h, fill, INK, 1.5, r=8)
        for i, word in enumerate(words):
            s.text(x, y + h / 2 + 5 + (i - (len(words) - 1) / 2) * 20, word, size=15, bold=fill != SAND and i == 0)

    ask, way = t['ask'], t['way']
    box(400, 12, ask[:1], 190, 40)
    box(270, 112, ask[1:3], 176, 52)
    box(598, 112, ask[1:3], 176, 52)
    box(140, 220, ask[3:], 150, 52)
    s.arrow(360, 52, 292, 108, GREY, 1.8, head=9)
    s.arrow(440, 52, 570, 108, GREY, 1.8, head=9)
    s.text(306, 82, way[0], at='end', size=15)
    s.text(526, 78, way[1], at='start', size=15)
    s.arrow(220, 164, 160, 216, GREY, 1.8, head=9)
    s.text(178, 190, way[2], at='end', size=15)
    s.arrow(286, 164, 340, 336, GREY, 1.8, head=9)
    s.text(338, 304, way[4], at='start', size=15)
    s.arrow(340, 164, 468, 336, GREY, 1.8, head=9)
    s.text(414, 246, way[3], at='start', size=15)
    s.arrow(584, 164, 504, 336, GREY, 1.8, head=9)
    s.text(530, 246, way[3], at='end', size=15)
    s.arrow(612, 164, 626, 336, GREY, 1.8, head=9)
    s.text(632, 246, way[2], at='start', size=15)
    s.arrow(112, 272, 76, 336, GREY, 1.8, head=9)
    s.text(84, 300, way[2], at='end', size=15)
    s.arrow(172, 272, 204, 336, GREY, 1.8, head=9)
    s.text(200, 296, way[5], at='start', size=14)
    name = t['names']
    for x, words, fill in ((72, [name[1], t['one']], '#fbe3cd'), (210, [name[5]], '#fbe3cd'), (348, [name[4]], '#fbe3cd'),
                           (486, [t['none']], '#fff'), (627, [name[2], name[3]], '#dbe7f5')):
        box(x, 340, words, 130, 60, fill)
    return s


def rolls(t, num):
    s = Sheet(700, 230)
    x0, w = 60, 58
    for i, r in enumerate(ROLLS):
        x = x0 + i * w
        s.rect(x + 4, 82, 50, 50, ORANGE if r == 6 else '#fff', INK, 1.5, r=8, opacity=.8 if r == 6 else 1)
        for u, v in {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, 1), (-1, 1), (1, -1)],
                     5: [(-1, -1), (1, 1), (-1, 1), (1, -1), (0, 0)], 6: [(-1, -1), (1, 1), (-1, 1), (1, -1), (-1, 0), (1, 0)]}[r]:
            s.dot(x + 29 + u * 13, 107 + v * 14, INK, 4)
        s.text(x + 29, 152, num(i + 1), GREY, size=14)
    s.line(x0 + 4, 62, x0 + 10 * w - 4, 62, ORANGE, 2.5)
    for x in (x0 + 4, x0 + 10 * w - 4):
        s.line(x, 54, x, 70, ORANGE, 2.5)
    s.text(350, 42, t['upper'], bold=True)
    s.arrow(x0 + 4, 176, x0 + 8 * w - 6, 176, BLUE, 2.5, head=10)
    s.text(x0 + 4, 204, t['lower'], at='start', bold=True)
    assert abs(sum(SIXES[3:]) - sum(THIRD)) < 1e-12 and ROLLS.count(6) == 3 and ROLLS[7] == 6
    return s


def doors(t, num):
    s = Sheet(700, 270)
    name, door = t['names'], t['doors']
    place = {0: (110, 40), 1: (350, 40), 5: (590, 40), 2: (110, 180), 3: (350, 180), 4: (590, 180)}
    for i, (x, y) in place.items():
        s.rect(x - 80, y, 160, 52, '#dbe7f5' if i in (2, 3) else '#fbe3cd', INK, 1.5, r=8)
        s.text(x, y + 32, name[i], bold=True)
    s.arrow(192, 66, 266, 66, INK, 2.2, head=10)
    s.text(229, 54, door[0], size=15)
    s.arrow(192, 206, 266, 206, INK, 2.2, head=10)
    s.text(229, 194, door[1], size=15)
    s.arrow(432, 66, 506, 66, INK, 2.2, dash='6 5', head=10)
    s.text(470, 28, door[3], size=15)
    s.arrow(540, 178, 414, 96, INK, 2.2, dash='6 5', head=10)
    s.text(500, 134, door[2], at='start', size=15)
    s.arrow(350, 136, 350, 96, INK, 2.2, head=10)
    s.arrow(350, 136, 350, 176, INK, 2.2, head=10)
    s.text(338, 142, door[4], at='end', size=15)
    return s


def different(t, num):
    s = Sheet(700, 320)
    x0, w, base, scale = 60, 23, 262, 950
    for q in (.05, .1, .15, .2):
        s.line(x0, base - q * scale, 670, base - q * scale, PALE, 1)
        s.text(x0 - 8, base - q * scale + 5, num(q, 2), GREY, at='end', size=14)
    for k in range(11, 37):
        x, exact = x0 + (k - 11) * w + 4, STREETS[k] if k < 31 else 0
        s.rect(x + 2, base - exact * scale, w - 4, exact * scale, BLUE, r=1, opacity=.6)
        s.line(x, base - CARD[k] * scale, x + w, base - CARD[k] * scale, ORANGE, 3)
        if k % 5 == 0:
            s.text(x + w / 2, base + 20, num(k), size=14)
    s.line(x0, base, 670, base, GREY, 1.5)
    x = x0 + 20 * w + 4
    s.line(x, 60, x, base, INK, 1.5, dash='5 4')
    s.text(x + 8, 74, t['thirty'], at='start', size=15)
    s.text(670, 306, t['streets'], at='end', size=15)
    s.text(20, 28, t['chance'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    pictures = [cards, strip, tree, rolls, doors, different, road]
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
