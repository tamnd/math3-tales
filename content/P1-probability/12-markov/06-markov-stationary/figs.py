"""The pictures of tale 12.6, drawn from the numbers in sums.py."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import MEAN, MOVES, PLACES, START, STAYS, book

GREEN = '#398d76'
SPOT = [(350, 190), (350, 44), (590, 190), (350, 336), (110, 190)]
BOOK = {}
for place in PLACES:
    seen = [i for i, q in enumerate(book()) if q == place]
    BOOK[place] = (seen[-1] - seen[0]) / (len(seen) - 1)
TEXT = {
    'en': dict(
        places=['garden', 'tea house', 'kite loft', 'orchard', 'ferry'], come='16 arrive today', older='24 came earlier', leave='16 leave today', beans='beans: 1 divided by the weight', book='book',
        nights='nights', fields=['pond', 'boat', 'cake'], or_='or', mix='or a mixture of both', stay=('16 beans,', '8 stay'), below='below 0', street='on the street', board='on the board', now='tonight',
        road=[('Equal heaps', 'do not stay'), ('In equals out', 'x/2 = 4 · y/3'), ('16, 6, 6, 6, 6', 'weights 2/5 and 3/20'), ('Trips of the beans', '16 begin each evening'), ('Mean return', '1 divided by the weight'), ('One, many, none', 'look at the classes')],
        titles=['Five saucers with 16, 6, 6, 6 and 6 beans, and two beans on the way in each direction', 'A house with 40 guests: 16 of today and 24 of earlier days',
                'Bars for the mean return to each of the five places, in the book and from the beans', 'Pond and boat with the weights 1/3 and 2/3, the cake with the weight 1, and a line of weights on the street that falls below 0',
                'Six steps from equal heaps to one, many or no weights that stay', 'The beans in the garden: 40, 20, 16.67, 16.11, 16.02, coming close to 16']),
    'vi': dict(
        places=['khu vườn', 'quán trà', 'gác diều', 'vườn quả', 'bến phà'], come='16 người đến hôm nay', older='24 người đến từ trước', leave='16 người đi hôm nay', beans='đậu: 1 chia cho trọng số', book='cuốn sổ',
        nights='đêm', fields=['ao', 'thuyền', 'bánh'], or_='hoặc', mix='hoặc pha trộn hai bộ ấy', stay=('16 hạt,', '8 ở lại'), below='dưới 0', street='trên con phố', board='trên bàn cờ', now='tối nay',
        road=[('Các đĩa bằng nhau', 'không đứng yên'), ('Vào bằng ra', 'x/2 = 4 · y/3'), ('16, 6, 6, 6, 6', 'trọng số 2/5 và 3/20'), ('Chuyến đi của đậu', 'mỗi tối 16 chuyến bắt đầu'), ('Thời gian trở lại', 'trung bình: 1 chia trọng số'), ('Một, nhiều, không có', 'phải xem các lớp')],
        titles=['Năm cái đĩa có 16, 6, 6, 6 và 6 hạt đậu, trên đường mỗi chiều có hai hạt đi', 'Một nhà trọ có 40 người khách: 16 người của hôm nay và 24 người của những ngày trước',
                'Các thanh cho thời gian trở lại trung bình của năm nơi, theo cuốn sổ và theo những hạt đậu', 'Ao và thuyền với trọng số 1/3 và 2/3, cái bánh với trọng số 1, và trên con phố một đường trọng số tụt xuống dưới 0',
                'Sáu bước từ những đĩa bằng nhau đến một bộ, nhiều bộ hoặc không có bộ trọng số nào', 'Số hạt đậu ở khu vườn: 40, 20, 16,67, 16,11, 16,02, tiến gần đến 16']),
}


def bean(s, x, y, turn=0, c='#8a4b2f', k=1.0):
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})"><path d="M-7 1C-7 -6 -1 -6 1 -4C3 -6 8 -5 8 0C8 6 -7 7 -7 1z" fill="{c}" stroke="{INK}" stroke-width=".8"/></g>')


def heap(s, x, y, n):
    """n beans on a saucer, laid out in rings."""
    left, ring = n, 0
    while left > 0:
        here = min(left, 1 if ring == 0 and n > 6 else 5 if ring < 2 and n > 6 else 10 if n > 6 else 6)
        r = 0 if (ring == 0 and n > 6) else 15 if n > 6 and ring == 1 else 32 if n > 6 else 17
        for k in range(here):
            a = 2 * pi * k / here + .3
            bean(s, x + r * 1.25 * cos(a), y + r * .8 * sin(a), 40 * k + 20)
        left -= here
        ring += 1


def saucer(s, x, y, w):
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w * .68:.1f}" fill="#fbfaf5" stroke="{GREY}" stroke-width="2"/>')
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="{w * .76:.1f}" ry="{w * .5:.1f}" fill="none" stroke="#d9d3c3" stroke-width="1.2"/>')


def saucers(t, num):
    s = Sheet(700, 382)
    size = [66] + [44] * 4

    def path(a, b):
        (x, y), (p, q) = SPOT[a], SPOT[b]
        d = ((p - x) ** 2 + (q - y) ** 2) ** .5
        ux, uy = (p - x) / d, (q - y) / d
        nx, ny = -uy, ux
        if a and b:
            start, stop = 50, 50
        else:
            side = abs(ux) > .5
            start = (72 if side else 50) if a == 0 else (50 if side else 36)
            stop = (72 if side else 50) if b == 0 else (50 if side else 36)
        o = 7
        s.arrow(x + ux * start + nx * o, y + uy * start + ny * o, p - ux * stop + nx * o, q - uy * stop + ny * o, ORANGE if a == 0 else BLUE, 2.2, head=9)
        if a and b:
            assert MOVES[PLACES[a]][PLACES[b]] == 2
    for a in range(1, 5):
        b = a % 4 + 1
        path(a, b)
        path(b, a)
        path(0, a)
        path(a, 0)
    for i, (x, y) in enumerate(SPOT):
        saucer(s, x, y, size[i])
        heap(s, x, y, int(STAYS[PLACES[i]]))
    s.text(404, 38, f"{t['places'][1]}, 6", at='start', bold=True)
    s.text(404, 354, f"{t['places'][3]}, 6", at='start', bold=True)
    s.text(590, 242, f"{t['places'][2]}, 6", at='start', bold=True)
    s.text(110, 242, f"{t['places'][4]}, 6", at='end', bold=True)
    s.text(326, 138, t['places'][0], at='end', bold=True)
    s.text(374, 250, t['stay'][0], at='start', bold=True)
    s.text(374, 269, t['stay'][1], at='start', size=15)
    return s


def guest(s, x, y, c):
    s.dot(x, y - 14, '#f0cba8', 6)
    s.path(f'M{x - 9} {y + 8}q0 -16 9 -16t9 16z', fill=c)


def house(t, num):
    s = Sheet(700, 312)
    s.poly([(196, 74), (350, 20), (504, 74)], '#b4483a', INK, 2)
    s.rect(210, 74, 280, 214, SAND, INK, 2)
    for k in range(40):
        x, y = 238 + 32 * (k % 8), 88 + 38 * (k // 8)
        s.rect(x - 13, y - 5, 26, 32, '#fff', GREY, 1)
        guest(s, x, y + 19, ORANGE if k >= 24 else BLUE)
    s.arrow(60, 250, 200, 250, ORANGE, 3)
    s.text(196, 274, t['come'], ORANGE, at='end', size=15, bold=True)
    s.arrow(500, 250, 640, 250, GREY, 3)
    s.text(504, 274, t['leave'], at='start', size=15, bold=True)
    s.text(504, 140, t['older'], BLUE, at='start', size=15, bold=True)
    return s


def means(t, num):
    s = Sheet(700, 302)
    for k, p in enumerate(PLACES):
        y = 30 + 48 * k
        s.text(118, y + 22, t['places'][k], at='end', bold=k == 0)
        s.bar(130, y, 62 * float(MEAN[p]), 15, '#c9c3b4')
        s.bar(130, y + 17, 62 * BOOK[p], 15, ORANGE if k == 0 else BLUE)
        s.text(138 + 62 * float(MEAN[p]), y + 13, num(float(MEAN[p]), 2), GREY, at='start', size=14)
        s.text(138 + 62 * BOOK[p], y + 30, num(BOOK[p], 2), at='start', size=14, bold=True)
    s.rect(130, 278, 14, 14, '#c9c3b4')
    s.text(152, 290, t['beans'], at='start', size=15)
    s.rect(430, 278, 14, 14, BLUE)
    s.text(452, 290, f"{t['book']} ({t['nights']})", at='start', size=15)
    return s


def others(t, num):
    s = Sheet(700, 268)
    s.text(150, 30, t['board'], bold=True)
    for x, y, w, words, weight, c in ((22, 60, 104, t['fields'][0], '1/3', '#cfe4ec'), (174, 60, 104, t['fields'][1], '2/3', '#cfe4ec'), (98, 178, 104, t['fields'][2], '1', '#fbe3cd')):
        s.rect(x, y, w, 58, c, INK, r=8)
        s.text(x + w / 2, y + 22, words)
        s.text(x + w / 2, y + 48, weight, bold=True, size=20)
    s.arrow(130, 80, 170, 80, INK, 2.2, head=9)
    s.arrow(170, 100, 130, 100, INK, 2.2, head=9)
    s.path('M278 78c34 -12 34 34 8 24', stroke=INK, width=2.2)
    s.poly([(280, 99), (290, 96), (288, 107)], INK)
    s.text(150, 154, t['or_'], italic=True)
    s.text(150, 259, t['mix'], italic=True)
    s.line(330, 20, 330, 250, PALE, 2)
    s.text(520, 30, t['street'], bold=True)
    s.line(362, 184, 680, 184, GREY, 1.5)
    s.text(354, 189, 0, at='end', size=15)
    for k in range(8):
        x, y = 380 + 40 * k, 184 - 26 * (k - 2.4)
        s.line(x, 184, x, y, BLUE if y < 184 else ORANGE, 3)
        s.dot(x, y, BLUE if y < 184 else ORANGE, 6)
    s.text(442, 226, t['below'], ORANGE, at='start', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'], w=208)
    return s


def closer(t, num):
    s = Sheet(700, 292)
    base = 236

    def y(v):
        return base - 5 * float(v)
    for v in (10, 20, 30, 40):
        s.line(80, y(v), 640, y(v), PALE, 1.5)
        s.text(70, y(v) + 5, v, at='end', size=14)
    s.line(80, base, 640, base, GREY, 1.5)
    s.text(70, base + 5, 0, at='end', size=14)
    for n, h in enumerate(START):
        x = 104 + 112 * n
        s.rect(x, y(h['garden']), 64, base - y(h['garden']), ORANGE if n else '#f0b17a', r=2)
        s.text(x + 32, y(h['garden']) - 8, num(float(h['garden'])) if n < 2 else num(float(h['garden']), 2), bold=True, size=15)
        s.text(x + 32, 258, t['now'] if n == 0 else n, size=15)
    s.line(80, y(16), 640, y(16), INK, 2, '6 5')
    s.text(648, y(16) + 5, 16, at='start', bold=True)
    s.text(360, 282, t['nights'], size=15)
    return s


PICTURES = (saucers, house, means, others, road, closer)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


if __name__ == '__main__':
    both(draw, TEXT)
