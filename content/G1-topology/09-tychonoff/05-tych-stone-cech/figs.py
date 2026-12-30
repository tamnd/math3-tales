"""The eight pictures of G1 9.5: one inn, two summers, addresses as columns of shades, the thread at two doors, even and odd ends, three compactifications."""
from math import cos, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import EVEN_END, NOWHERE, ODD_END, PLACES, fade, waves

WOOD = '#c9a57a'
TEXT = {
    'en': dict(
        inn='Inn at Infinity', gate='gate', west='west', east='east', inns='one inn, two ways to it: which shade?', again='and so on', white='white', black='black', even='even', odd='odd',
        rows=['first summer', 'waves', 'all grey'], place='place on the road', evens='even end', odds='odd end', ends='new ends', stones='milestones',
        across='first summer', up='waves', gone='nothing near', evenset='even: one set, open and closed', oddset='odd: the rest',
        one='one inn', two='two inns', all='all the ends', added=['1 new point', '2 new points', 'one end for|each admitted list'], edge=['west edge', 'east edge'],
        road=[('One inn', 'the road is a circle'), ('Two summers', 'one inn, two inns, too few'), ('A list of shades', 'a door for each painting'),
              ('The closure', 'what the road comes near'), ('Every painting', 'read one line of the list'), ('Even or odd', 'each end says yes or no')],
        titles=['A circle with milestones. At the bottom is the gate, at the top the inn, and Oliver and Alice come to it from two sides',
                'A wall whose shade goes from black in the west to white in the east, and below it the graph of the shade',
                'A wall in waves, white at the even milestones and black at the odd ones, going on to the east',
                'A table of shades. Columns for the places 0, 1, 2, 100 and 101, and two framed columns for an even end and an odd end',
                'A square with a curve that swings between bottom and top and gets close to the right and the left edge',
                'Milestones that crowd to the right and a box of new ends. An upper box holds the even ones and a lower box the odd ones',
                'A circle, a string with two marked ends, and a string with a cloud of points at each end',
                'Six steps from one inn to the even and odd ends']),
    'vi': dict(
        inn='Quán Vô Tận', gate='cổng', west='tây', east='đông', inns='một quán, hai lối vào: sáng bao nhiêu?', again='cứ thế mãi', white='trắng', black='đen', even='chẵn', odd='lẻ',
        rows=['mùa hè thứ nhất', 'tranh sóng', 'toàn xám'], place='chỗ trên đường', evens='điểm cuối chẵn', odds='điểm cuối lẻ', ends='điểm cuối mới', stones='các cột mốc',
        across='mùa hè thứ nhất', up='tranh sóng', gone='gần đây không có gì', evenset='chẵn: một tập vừa mở vừa đóng', oddset='lẻ: phần còn lại',
        one='một quán', two='hai quán', all='mọi điểm cuối', added=['1 điểm mới', '2 điểm mới', 'mỗi bản kê được nhận|là một điểm cuối'], edge=['mép tây', 'mép đông'],
        road=[('Một quán trọ', 'con đường thành đường tròn'), ('Hai mùa hè', 'một quán, hai quán, vẫn ít'), ('Bản kê độ sáng', 'mỗi bức tranh một cửa'),
              ('Bao đóng', 'mọi địa chỉ đến gần được'), ('Mọi bức tranh', 'đọc một dòng trong bản kê'), ('Chẵn hay lẻ', 'điểm cuối đáp có hoặc không')],
        titles=['Một đường tròn có cột mốc. Dưới cùng là cổng, trên cùng là quán trọ, Oliver và Alice đến quán từ hai phía',
                'Một bức tường có độ sáng đi từ đen ở phía tây đến trắng ở phía đông, bên dưới là đồ thị của độ sáng',
                'Một bức tường sơn thành sóng, trắng ở mốc chẵn, đen ở mốc lẻ, kéo dài về phía đông',
                'Một bảng độ sáng. Các cột cho các chỗ 0, 1, 2, 100 và 101, và hai cột có khung cho một điểm cuối chẵn và một điểm cuối lẻ',
                'Một hình vuông có đường cong lên xuống giữa đáy và đỉnh, càng lúc càng sát mép phải và mép trái',
                'Các cột mốc dồn dần sang phải và một hộp các điểm cuối mới. Hộp trên chứa các mốc và điểm cuối chẵn, hộp dưới chứa các mốc và điểm cuối lẻ',
                'Một đường tròn, một sợi dây có hai đầu được đánh dấu, và một sợi dây có một đám điểm ở mỗi đầu',
                'Sáu bước từ một quán trọ đến các điểm cuối chẵn và lẻ']),
}


def shade(v):
    k = round(255 * v)
    return f'#{k:02x}{k:02x}{k:02x}'


def house(s, x, y, words=None, size=1.0, wall='#fff', q=False):
    """An inn that stands on (x, y)."""
    a = size
    s.rect(x - 26 * a, y - 34 * a, 52 * a, 34 * a, wall, INK, 2)
    s.poly([(x - 34 * a, y - 34 * a), (x, y - 58 * a), (x + 34 * a, y - 34 * a)], '#a5542f', INK, 2)
    if q:
        s.text(x, y - 10 * a, '?', size=22, bold=True)
    else:
        s.rect(x - 7 * a, y - 20 * a, 14 * a, 20 * a, WOOD, INK, 1.5)
    if words:
        s.text(x, y - 68 * a, words, bold=True)


def meeting(t):
    s, x0, y0, r = Sheet(700, 382), 350, 226, 122
    s.ring(x0, y0, r, colour=WOOD, width=9, dash='')
    # the milestone x sits where the line from the inn through x meets the circle
    for n in (-20, -5, -3, -2, -1, 0, 1, 2, 3, 5, 20):
        a = 2 * n / (n * n + 1.0), (n * n - 1.0) / (n * n + 1.0)
        x, y = x0 + r * a[0], y0 - r * a[1]
        s.dot(x, y, INK, 5)
        if abs(n) <= 3:
            k = 1.17 if n else 1.2
            s.text(x0 + k * r * a[0], y0 - k * r * a[1] + 5, str(n).replace('-', '\u2212'), size=15, bold=True)
    s.text(x0, y0 + r - 14, t['gate'], size=15)
    house(s, x0, y0 - r + 6, t['inn'], 1.05, SAND)
    s.add(kit.person('oliver', 196, 196, .78, 1), kit.person('alice', 504, 196, .78, -1))
    for side in (-1, 1):
        pts = [(x0 + side * (r + 46) * cos(radians(d)), y0 - (r + 46) * sin(radians(d))) for d in range(-58, 2, 4)]
        s.curve(pts, BLUE, 2.5)
        s.arrow(*pts[-2], *pts[-1], BLUE, 2.5)
    s.text(110, 330, t['west'])
    s.text(590, 330, t['east'])
    return s


def wall(s, u, x0, y0, wide, h, a, b):
    """The wall from the place a to the place b in the shades of the painting u."""
    n = 220
    for k in range(n):
        s.add(f'<rect x="{x0 + wide * k / n:.1f}" y="{y0}" width="{wide / n + .6:.1f}" height="{h}" fill="{shade(u(a + (b - a) * (k + .5) / n))}"/>')
    s.rect(x0, y0, wide, h, 'none', INK, 2)


def summer(t, num):
    s, x0, wide, a = Sheet(700, 330), 92, 516, 12
    at = lambda x: x0 + wide * (x + a) / (2 * a)
    wall(s, fade, x0, 30, wide, 66, -a, a)
    up = lambda v: 262 - 130 * v
    for v, words in ((0, '0'), (.5, num(.5)), (1, '1')):
        s.line(x0, up(v), x0 + wide, up(v), GREY, 1, '4 5')
        s.text(x0 - 12, up(v) + 5, words, at='end', size=15)
    s.curve([(at(k / 10), up(fade(k / 10))) for k in range(-10 * a, 10 * a + 1)], ORANGE, 3.5)
    for x in (-9, 0, 9):
        s.dot(at(x), up(fade(x)), INK, 6)
        s.line(at(x), 96, at(x), up(fade(x)) - 6, INK, 1.2)
        s.text(at(x), 286, num(x), size=15)
    s.text(at(9), up(fade(9)) + 26, num(fade(9)), size=15, bold=True)
    s.text(at(-9) + 12, up(fade(-9)) - 12, num(fade(-9)), size=15, bold=True, at='start')
    for x in (46, 654):
        house(s, x, 96, size=.95, q=True)
    s.text(46, 118, t['west'], size=15)
    s.text(654, 118, t['east'], size=15)
    s.text(350, 316, t['inns'], bold=True)
    return s


def second(t):
    s, x0, wide = Sheet(700, 214), 24, 560
    wall(s, waves, x0, 30, wide, 76, -.5, 10.5)
    for n in range(11):
        x = x0 + wide * (n + .5) / 11
        s.line(x, 106, x, 120, INK, 2)
        s.text(x, 140, n, bold=True, size=15)
        s.text(x, 162, t['odd' if n % 2 else 'even'], size=14)
    for k in range(3):
        s.dot(596 + 12 * k, 70, INK, 3)
    house(s, 662, 106, size=1, q=True)
    s.text(662, 130, t['east'], size=15)
    s.text(304, 200, t['again'], bold=True)
    s.arrow(370, 195, 430, 195, INK, 2)
    return s


def columns(t, num):
    s = Sheet(700, 238)
    xs = [174, 246, 318, 402, 474]
    for x, p in zip(xs, PLACES, strict=True):
        s.text(x + 30, 42, p, bold=True)
        for j, v in enumerate((fade(p), waves(p), .5)):
            s.rect(x, 56 + 58 * j, 60, 50, shade(v), INK, 1.8, r=3)
            s.text(x + 30, 56 + 58 * j + 31, num(v, 3) if j == 0 and p > 1 else num(v), '#fff' if v < .4 else INK, size=15, bold=True)
    for k in range(3):
        s.dot(383 + 6 * k, 140, INK, 2)
        s.dot(541 + 6 * k, 140, INK, 2)
    for x, end, words in ((566, EVEN_END, t['even']), (632, ODD_END, t['odd'])):
        s.text(x + 30, 42, words, size=15, bold=True)
        for j, v in enumerate(end):
            s.rect(x + 3, 56 + 58 * j, 54, 50, shade(v), ORANGE, 4, r=3)
            s.text(x + 30, 56 + 58 * j + 31, num(v), '#fff' if v < .4 else INK, size=15, bold=True)
    for j, words in enumerate(t['rows']):
        s.text(160, 56 + 58 * j + 31, words, at='end', size=15, bold=True)
    s.text(350, 20, t['place'], size=15)
    s.text(628, 20, t['ends'], size=15)
    return s


def thread(t):
    s, x0, y0, a = Sheet(700, 372), 190, 26, 280
    at = lambda v, w: (x0 + a * v, y0 + a * (1 - w))
    s.rect(x0, y0, a, a, SAND)
    places = [k / 40 for k in range(-40 * 26, 40 * 26 + 1)]
    s.curve([at(fade(x), waves(x)) for x in places], BLUE, 1.8)
    s.rect(x0, y0, a, a, 'none', GREY, 1.5)
    for v in (0, 1):
        s.line(*at(v, 0), *at(v, 1), ORANGE, 5)
    s.dot(*at(*EVEN_END[:2]), INK, 8)
    s.dot(*at(*ODD_END[:2]), INK, 8)
    s.text(at(1, 1)[0] + 18, at(1, 1)[1] + 6, t['evens'], at='start', bold=True)
    s.text(at(1, 0)[0] + 18, at(1, 0)[1] + 6, t['odds'], at='start', bold=True)
    x, y = at(*NOWHERE[:2])
    for d in (-1, 1):
        s.line(x - 8, y - 8 * d, x + 8, y + 8 * d, INK, 3)
    s.dot(*at(.5, 1), BLUE, 6)
    s.text(x, 328, t['gone'], size=15)
    for v in (0, 1):
        s.text(at(v, 0)[0], 334, t['edge'][v], ORANGE, size=15, bold=True)
        s.text(at(v, 0)[0], 353, t['ends'], size=15)
    s.text(x, 18, '0', size=15, bold=True)
    s.text(x, 358, t['across'] + ' \u2192', bold=True)
    s.text(x0 - 16, y0 + a / 2, t['up'] + ' \u2191', at='end', bold=True)
    s.text(x0 - 16, y0 + 8, '1', at='end', size=15)
    s.text(x0 - 16, y0 + a + 5, '0', at='end', size=15)
    return s


def betan(t):
    s = Sheet(700, 306)
    for row, (words, colour) in enumerate(((t['evenset'], ORANGE), (t['oddset'], BLUE))):
        y = 52 + 128 * row
        s.rect(14, y, 672, 88, colour, colour, 2.5, r=12, opacity=.13)
        s.text(28, y - 8, words, at='start', bold=True)
        for k in range(1, 40):
            n = 2 * k - row
            x = 460 - 420 * 2 / (n + 1.0)
            s.dot(x, y + 44, INK, 6 if n < 12 else 4 if n < 30 else 2.5)
            if n <= 8:
                s.text(x, y + 74, n, size=15, bold=True)
        s.rect(496, y + 10, 174, 68, '#fff', colour, 2, r=30, opacity=.8)
        for k in range(70):
            d, a = (k + .5) ** .5 / 70 ** .5, radians(k * 137.5)
            s.dot(583 + 76 * d * cos(a), y + 44 + 27 * d * sin(a), colour, 2.4)
    s.text(230, 298, t['stones'], bold=True)
    s.text(583, 298, t['ends'], bold=True)
    return s


def three(t):
    s = Sheet(700, 258)
    s.ring(122, 120, 72, colour=WOOD, width=7, dash='')
    s.dot(122, 48, ORANGE, 9)
    s.line(250, 120, 430, 120, WOOD, 7)
    s.dot(250, 120, ORANGE, 9)
    s.dot(430, 120, ORANGE, 9)
    s.line(530, 120, 636, 120, WOOD, 7)
    for x in (504, 662):
        for k in range(60):
            d, a = 4 + (k * 13 % 27), radians(k * 137.5)
            s.dot(x + d * .8 * cos(a), 120 + d * 2.1 * sin(a), ORANGE, 2.4)
        s.ring(x, 120, 29, 72, colour=ORANGE, width=1.5, dash='')
    for x, words, low in ((122, t['one'], t['added'][0]), (340, t['two'], t['added'][1]), (583, t['all'], t['added'][2])):
        s.text(x, 24, words, bold=True)
        for k, part in enumerate(low.split('|')):
            s.text(x, 226 + 20 * k, part, size=15)
    return s


def draw(lang, t, num):
    road = Sheet(700, 214)
    road.road(t['road'], w=204)
    for i, s in enumerate([meeting(t), summer(t, num), second(t), columns(t, num), thread(t), betan(t), three(t), road], 1):
        s.save(f'{i:02}', lang, t['titles'][i - 1])


both(draw, TEXT)
