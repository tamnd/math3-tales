"""The pictures of D1 14.4, drawn from the plans and the counts in sums.py."""
from itertools import combinations
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, PALE, SAND, Sheet, both
from sums import ALL, CLEAN, ONE, clubs, stamps

RED = '#c2362b'
TEXT = {
    'en': dict(
        fixed=['6 lines: all red', '9 lines: free'], ways=['1 way', '2 · 2 · 2 · 2 · 2 · 2 · 2 · 2 · 2 = 512 ways'], blue='all blue: 512 more',
        cards='32 768 cards', stamps='15 360 stamps', left='17 408 cards without a stamp, or more',
        three=['no stamp', 'one stamp', 'fifteen stamps'],
        ball=['groups of 40, at most', 'the share of one group', 'the sum is at most'], ball2=['each group stands in 40! lists', '780 lines, one colour', '7 digits above, 48 digits below'],
        clubs='three clubs, three members each', show='clubs (can be shown)', count='count (exists)', fear='of a kind that we fear',
        road=[('Print all plans', '32 768 cards'), ('Stamp the bad ones', '1024 for each group'), ('Compare', 'fewer stamps than cards'),
              ('Use shares', 'a sum below 1'), ('A million guests', '40 of a kind avoided'), ('Good plans exist', 'and none is at hand')],
        titles=['Six guests: the six lines of the group A, B, C, D are red, the nine other lines are grey', 'Two bars: 32 768 cards and 15 360 stamps',
                'Three cards with no stamp, one stamp and fifteen stamps', 'The three steps of the count for the city ball: 2 to the 800 over 40!, 1 over 2 to the 779, 2 to the 21 over 40!',
                'Three clubs of three guests, red inside and blue dashed between the clubs', 'Bars for the clubs and for the count, for 4, 8, 12, 16 and 20 of a kind', 'Six steps from the cards to the city ball']),
    'vi': dict(
        fixed=['6 nét: đều đỏ', '9 nét: tùy ý'], ways=['1 cách', '2 · 2 · 2 · 2 · 2 · 2 · 2 · 2 · 2 = 512 cách'], blue='đều xanh: thêm 512',
        cards='32 768 tấm thẻ', stamps='15 360 dấu', left='ít nhất 17 408 tấm thẻ không có dấu',
        three=['không có dấu', 'một dấu', 'mười lăm dấu'],
        ball=['số nhóm, nhiều nhất là', 'tỉ lệ của một nhóm', 'tổng không vượt quá'], ball2=['mỗi nhóm đứng trong 40! danh sách', '780 nét cùng một màu', 'tử có 7 chữ số, mẫu có 48'],
        clubs='ba câu lạc bộ, mỗi câu lạc bộ ba người', show='câu lạc bộ (vẽ ra được)', count='phép đếm (chỉ biết là có)', fear='số người cùng kiểu mà ta sợ',
        road=[('In mọi sơ đồ', '32 768 tấm thẻ'), ('Đóng dấu thẻ hỏng', 'mỗi nhóm 1024 dấu'), ('So sánh', 'dấu ít hơn thẻ'),
              ('Tính bằng tỉ lệ', 'tổng nhỏ hơn 1'), ('Một triệu khách', 'tránh được nhóm 40'), ('Có sơ đồ tốt', 'mà chưa ai cầm được')],
        titles=['Sáu vị khách: sáu nét của nhóm A, B, C, D màu đỏ, chín nét còn lại màu xám', 'Hai thanh: 32 768 tấm thẻ và 15 360 dấu',
                'Ba tấm thẻ: không có dấu, một dấu và mười lăm dấu', 'Ba bước của phép đếm cho vũ hội: 2 mũ 800 trên 40!, 1 trên 2 mũ 779, 2 mũ 21 trên 40!',
                'Ba câu lạc bộ, mỗi câu lạc bộ ba người, bên trong nét đỏ, giữa các câu lạc bộ nét xanh đứt', 'Các cột của câu lạc bộ và của phép đếm, với 4, 8, 12, 16 và 20 người cùng kiểu', 'Sáu bước từ các tấm thẻ đến vũ hội thành phố']),
}


def link(s, p, q, red, width=3.0):
    s.line(*p, *q, RED if red else BLUE, width, '' if red else '7 6')


def circle(n, cx, cy, r, turn=0):
    return [(cx + r * sin(2 * pi * (i + turn) / n), cy - r * cos(2 * pi * (i + turn) / n)) for i in range(n)]


def group(t):
    s, at = Sheet(700, 290), circle(6, 170, 140, 108, -1)
    for a, b in combinations(range(6), 2):
        if b > 3:
            s.line(*at[a], *at[b], GREY, 1.8, '2 4')
    for a, b in combinations(range(4), 2):
        link(s, at[a], at[b], 1, 3.5)
    for name, p in zip('ABCDEF', at, strict=True):
        s.dot(*p, INK if name in 'ABCD' else GREY, 15, name)
    s.line(330, 86, 376, 86, RED, 3.5)
    s.text(388, 91, t['fixed'][0], at='start', bold=True)
    s.text(388, 115, t['ways'][0], at='start', size=15)
    s.line(330, 156, 376, 156, GREY, 2, '2 4')
    s.text(388, 161, t['fixed'][1], at='start', bold=True)
    s.text(388, 185, t['ways'][1], at='start', size=15)
    s.text(388, 240, t['blue'], at='start', size=15)
    return s


def bars(t):
    s, long = Sheet(700, 210), 640
    part = long * 15360 / 32768
    s.text(30, 32, t['cards'], at='start', bold=True)
    s.rect(30, 44, long, 40, SAND, INK, 1.5)
    s.text(30, 122, t['stamps'], at='start', bold=True)
    s.rect(30, 134, part, 40, RED, INK, 1.5, opacity=.55)
    s.line(30 + part, 44, 30 + part, 174, INK, 1.5, '5 4')
    s.text(30 + part + long * (1 - 15360 / 32768) / 2, 69, t['left'], size=15)
    return s


def stamp(s, x, y, r=11):
    s.path(f'M{x - r} {y} a{r} {r} 0 1 0 {2 * r} 0 a{r} {r} 0 1 0 {-2 * r} 0', stroke=INK, width=1.6)
    s.line(x, y + r * .7, x + 1, y + 1, INK, 1.6)
    s.line(x + 3, y - 1, x + 4, y - r * .3, INK, 1.6)
    for k in (-1, 0, 1):
        s.line(x + 4 + 2.4 * k, y - r * .3, x + 4 + 2.4 * k, y - r * .7, INK, 1.2)


def three(t):
    s = Sheet(700, 330)
    for x, red, word in ((20, CLEAN, t['three'][0]), (245, ONE, t['three'][1]), (470, ALL, t['three'][2])):
        s.rect(x, 14, 210, 272, SAND, INK, 1.5, 8, .5)
        at = circle(6, x + 105, 108, 74, -1)
        for a, b in combinations(range(6), 2):
            link(s, at[a], at[b], (a, b) in red, 2.4)
        for name, p in zip('ABCDEF', at, strict=True):
            s.dot(*p, INK, 12, name)
        n = len(stamps(red))
        for i in range(n):
            stamp(s, x + 105 + (i % 5 - (min(n, 5) - 1) / 2) * 30, 212 + 27 * (i // 5))
        s.text(x + 105, 314, word, bold=True)
    return s


def power(s, x, y, base, exponent):
    s.text(x, y, base, at='end', size=24, bold=True)
    s.text(x + 1, y - 11, exponent, at='start', size=16, bold=True)


def ball(t):
    s = Sheet(700, 250)
    for x, top, low in ((125, ('2', '800'), ('40!', '')), (350, ('1', ''), ('2', '779')), (575, ('2', '21'), ('40!', ''))):
        s.rect(x - 60, 58, 120, 110, SAND, None, 1.5, 8)
        for y, (base, exponent) in ((100, top), (148, low)):
            if exponent:
                power(s, x - 4, y, base, exponent)
            else:
                s.text(x, y, base, size=24, bold=True)
        s.line(x - 38, 114, x + 38, 114, INK, 2)
    s.text(237, 122, '·', size=30, bold=True)
    s.text(462, 122, '=', size=26, bold=True)
    for x, word, small in zip((125, 350, 575), t['ball'], t['ball2'], strict=True):
        s.text(x, 38, word, bold=True)
        s.text(x, 200, small, size=14)
    return s


def three_clubs(t):
    s = Sheet(700, 350)
    _, red = clubs(4)
    at = []
    for i, (cx, cy) in enumerate(((350, 82), (210, 240), (490, 240))):
        s.ring(cx, cy, 62, colour=GREY, dash='')
        at += circle(3, cx, cy, 38, (1.5, .5, 2.5)[i])
    for e in combinations(range(9), 2):
        if e not in red:
            link(s, at[e[0]], at[e[1]], 0, 1.4)
    for a, b in red:
        link(s, at[a], at[b], 1, 3.2)
    for p in at:
        s.dot(*p, INK, 10)
    s.text(350, 334, t['clubs'], bold=True)
    return s


def race(t):
    s, low, unit = Sheet(700, 330), 262, .2
    for i, k in enumerate((4, 8, 12, 16, 20)):
        x = 80 + 128 * i
        for dx, n, fill, line in ((0, (k - 1) ** 2, PALE, INK), (42, 2 ** (k // 2), BLUE, BLUE)):
            s.rect(x + dx, low - n * unit, 38, n * unit, fill, line, 1.5)
            s.text(x + dx + 19, low - n * unit - 7, n, size=14)
        s.text(x + 40, low + 22, k, bold=True)
    s.line(50, low, 680, low, INK, 2)
    s.text(365, 312, t['fear'], size=15)
    for y, fill, line, word in ((24, PALE, INK, t['show']), (52, BLUE, BLUE, t['count'])):
        s.rect(60, y, 22, 16, fill, line, 1.5)
        s.text(92, y + 13, word, at='start', size=15)
    return s


def draw(lang, t, num):
    road = Sheet(700, 206)
    road.road(t['road'])
    for i, s in enumerate((group(t), bars(t), three(t), ball(t), three_clubs(t), race(t), road)):
        s.save(f'{i + 1:02}', lang, t['titles'][i])


both(draw, TEXT)
