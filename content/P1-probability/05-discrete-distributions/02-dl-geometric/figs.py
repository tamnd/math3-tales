"""The pictures of P1 5.2."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BENCH, CUP, LEFT, TOWN, geometric, tail

TEXT = {
    'en': dict(
        king='king this morning', stay='still waiting', morning='morning', person='27 of the 243 people, one in each row', still='8 people are still here on morning 4',
        median='347 mornings: 499', mean='500 mornings: 368', man='900 mornings: 165', people='people still waiting', sums='people on the bench, morning 1 to 4', mornings='mornings',
        cut=['1. The law from the start', '2. Cut off two bars', '3. Divide by 108/243'],
        back='lots go back', out='lots stay outside', ours='our lot', chance_back='chance of our lot: 1 of 3', chance_out='chance of our lot: 1 of 1',
        sure='always a crown', three='one crown in three boxes',
        road=[('One strip', 'failures, then a crown'), ('The tail', 'nobody home after n draws'), ('The mean', 'one biscuit each morning'),
              ('No memory', 'cut, stretch, the same'), ('A cup that remembers', 'lots stay outside'), ('The second crown', 'a new wait begins')],
        titles=['Five columns of people on a bench, each a third smaller than the last', 'Four strips with the first crown in the last box', 'Rows of biscuits, one row for each person',
                'A falling curve of people who still wait, with marks at 347, 500 and 900 mornings', 'The bars of the geometric law, cut and stretched back to the old bars',
                'Two cups after two draws, one with three lots and one with a single lot', 'Three strips of four boxes with the second crown in the last box', 'The steps of the tale']),
    'vi': dict(
        king='được làm vua sáng nay', stay='còn phải đợi', morning='buổi sáng', person='27 trong 243 người, mỗi hàng một người', still='8 người vẫn còn trên ghế vào sáng thứ 4',
        median='347 buổi sáng: 499', mean='500 buổi sáng: 368', man='900 buổi sáng: 165', people='số người còn đợi', sums='số người trên ghế, sáng 1 đến sáng 4', mornings='buổi sáng',
        cut=['1. Phân phối từ đầu', '2. Cắt bỏ hai cột', '3. Chia cho 108/243'],
        back='thăm được thả lại', out='thăm nằm lại trên bàn', ours='lá của ta', chance_back='xác suất trúng lá của ta: 1 trên 3', chance_out='xác suất trúng lá của ta: 1 trên 1',
        sure='luôn có vương miện', three='một vương miện trong ba ô',
        road=[('Một dải giấy', 'hụt mấy lần rồi mới trúng'), ('Phần đuôi', 'sau n lần vẫn chưa trúng'), ('Trung bình', 'mỗi sáng một chiếc bánh'),
              ('Không nhớ', 'cắt, kéo cao, lại như cũ'), ('Chiếc chén biết nhớ', 'thăm nằm lại trên bàn'), ('Vương miện thứ hai', 'lại đợi từ đầu')],
        titles=['Năm cột người trên ghế dài, cột sau bằng hai phần ba cột trước', 'Bốn dải có vương miện đầu tiên ở ô cuối', 'Những hàng bánh quy, mỗi người một hàng',
                'Đường cong đi xuống của số người còn đợi, đánh dấu ở 347, 500 và 900 buổi sáng', 'Các cột của phân phối hình học, cắt đi rồi kéo cao thành những cột cũ',
                'Hai chiếc chén sau hai lần rút, một chén còn ba lá và một chén còn một lá', 'Ba dải bốn ô có vương miện thứ hai ở ô cuối', 'Các bước của truyện']),
}


def crown(s, x, y, w=26, colour=ORANGE):
    """A small crown; (x, y) is the middle of its base."""
    h = w * .72
    s.poly([(x - w / 2, y), (x - w / 2, y - h), (x - w / 4, y - h * .5), (x, y - h * 1.1), (x + w / 4, y - h * .5), (x + w / 2, y - h), (x + w / 2, y)], fill=colour)


def strip(s, x, y, boxes, w=44):
    for j, full in enumerate(boxes):
        s.rect(x + j * w, y, w, w, ORANGE if full else SAND, INK, opacity=.18 if full else 1)
        if full:
            crown(s, x + j * w + w / 2, y + w * .68, w * .54)


def bench(t, num):
    s = Sheet(700, 330)
    for n, before, king, left in BENCH:
        x, base = 60 + (n - 1) * 124, 282
        s.rect(x, base - left, 80, left, BLUE, opacity=.35)
        s.rect(x, base - before, 80, king, ORANGE, opacity=.85)
        s.line(x - 8, base, x + 88, base, GREY, 1.5)
        s.text(x + 40, base - left / 2 + 6, num(int(left)))
        s.text(x + 40, base - before - 8, num(int(king)), bold=True)
        s.text(x + 40, base + 20, num(n))
    s.text(350, 320, t['morning'], size=15)
    for i, (key, colour, o) in enumerate((('king', ORANGE, .85), ('stay', BLUE, .35))):
        s.rect(420, 40 + i * 28, 16, 16, colour, r=3, opacity=o)
        s.text(446, 54 + i * 28, t[key], at='start')
    return s


def strips(t, num):
    s = Sheet(700, 250)
    s.text(560, 28, t['king'], bold=True, size=15)
    for n in range(1, 5):
        y = 42 + (n - 1) * 51
        s.text(40, y + 28, f'{t["morning"]} {n}', at='start')
        strip(s, 160, y, [False] * (n - 1) + [True])
        s.text(560, y + 28, ['81', '54', '36', '24'][n - 1] + ' / 243')
    return s


def biscuits(t, num):
    s = Sheet(700, 384)
    s.text(40, 30, t['person'], at='start', bold=True)
    waits = [1] * 9 + [2] * 6 + [3] * 4
    for i in range(27):
        y = 44 + i * 11.4
        many = waits[i] if i < 19 else 4
        for n in range(many):
            last = n == many - 1 and i < 19
            if n == 3:
                s.rect(56 + n * 62, y, 54, 8.6, 'none', GREY, 1, r=2)
            else:
                s.rect(56 + n * 62, y, 54, 8.6, ORANGE if last else BLUE, r=2, opacity=.85 if last else .35)
    s.line(312, 306, 344, 306, GREY, 1.5)
    s.arrow(312, 306, 352, 306, GREY, 1.5, head=8)
    s.text(364, 311, t['still'], at='start')
    for n, c in enumerate((27, 18, 12, 8)):
        s.text(83 + n * 62, 372, num(c), bold=True)
    s.text(320, 372, t['sums'], at='start')
    for i, (key, colour, o) in enumerate((('king', ORANGE, .85), ('stay', BLUE, .35))):
        s.rect(400, 62 + i * 28, 16, 16, colour, r=3, opacity=o)
        s.text(426, 76 + i * 28, t[key], at='start')
    return s


def curve(t, num):
    s = Sheet(700, 360)
    x0, y0, u, v = 70, 310, .36, .25
    for j in range(0, 1001, 250):
        s.line(x0, y0 - j * v, x0 + 1600 * u, y0 - j * v, PALE if j else GREY, 1 if j else 1.5)
        s.text(x0 - 10, y0 - j * v + 5, num(j), GREY, at='end', size=14)
    for i in range(0, 1501, 250):
        s.text(x0 + i * u, y0 + 20, num(i), GREY, size=14)
    s.curve([(x0 + n * u, y0 - 1000 * float(tail(TOWN, n)) * v) for n in range(0, 1601, 10)])
    for n, key in ((347, 'median'), (500, 'mean'), (900, 'man')):
        x, y = x0 + n * u, y0 - LEFT[n] * v
        s.line(x, y0, x, y, ORANGE, 1.5, dash='5 4')
        s.dot(x, y, ORANGE, 6)
        s.text(x + 12, y - 8, t[key], at='start')
    s.text(x0 - 40, 30, t['people'], at='start', size=15)
    s.text(x0 + 1600 * u, y0 + 42, t['mornings'], at='end', size=15)
    return s


def cut(t, num):
    s = Sheet(700, 290)
    bars = [float(geometric(CUP, n)) for n in range(1, 8)]
    scale = 480
    for k in range(3):
        x, base = 24 + k * 230, 232
        s.text(x, 34, t['cut'][k], at='start', bold=True, size=15)
        s.line(x, base, x + 196, base, GREY, 1.5)
        for i, h in enumerate(bars):
            h *= scale
            at = x + 6 + i * 27
            if k == 0:
                s.rect(at, base - h, 20, h, ORANGE, r=1, opacity=.4 if i < 2 else .9)
                s.text(at + 10, base + 20, num(i + 1), size=14)
            elif k == 1:
                if i < 2:
                    s.rect(at, base - h, 20, h, 'none', GREY, 1)
                else:
                    s.rect(at, base - h, 20, h, ORANGE, r=1, opacity=.9)
                s.text(at + 10, base + 20, num(i + 1), size=14)
            else:
                s.rect(at, base - h, 20, h, ORANGE, r=1, opacity=.9)
                if i < 5:
                    old = bars[i + 2] * scale
                    s.line(at, base - old, at + 20, base - old, INK, 1.5)
                s.text(at + 10, base + 20, num(i + 3), size=14)
    s.text(350, 278, t['morning'], size=15)
    return s


def cups(t, num):
    s = Sheet(700, 290)
    for k, (head, words) in enumerate((('back', 'chance_back'), ('out', 'chance_out'))):
        x = 175 + k * 350
        s.text(x, 34, t[head], bold=True)
        s.path(f'M{x - 80} 80 C{x - 78} 190 {x - 50} 212 {x} 212 C{x + 50} 212 {x + 78} 190 {x + 80} 80 Z', fill=SAND, stroke=INK)
        s.path(f'M{x + 78} 104 C{x + 122} 100 {x + 116} 160 {x + 64} 164', stroke=INK)
        s.line(x - 150, 214, x + 150, 214, GREY, 2)
        lots = [(x, 178, True)] + ([(x - 40, 140, False), (x + 34, 138, False)] if k == 0 else [(x - 126, 200, False), (x + 128, 200, False)])
        for a, b, ours in lots:
            s.rect(a - 15, b - 12, 30, 24, ORANGE if ours else BLUE, r=4, opacity=1 if ours else .45)
        crown(s, x, 185, 18, '#fff')
        s.text(x, 254, t[words], size=15)
    return s


def second(t, num):
    s = Sheet(700, 172)
    for i in range(3):
        strip(s, 30 + i * 226, 30, [j == i or j == 3 for j in range(4)])
        s.rect(30 + i * 226 + 132, 30, 44, 44, 'none', INK, 3.5)
        s.text(30 + i * 226 + 88, 100, '4 / 81')
    s.line(30, 128, 162, 128, GREY, 1.5)
    s.text(30, 154, t['three'], at='start')
    s.line(162, 128, 206, 128, ORANGE, 4)
    s.text(300, 154, t['sure'], at='start')
    s.arrow(296, 148, 214, 132, ORANGE, 1.5, head=8)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'], w=204)
    return s


def draw(lang, t, num):
    pictures = [bench, strips, biscuits, curve, cut, cups, second, road]
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
