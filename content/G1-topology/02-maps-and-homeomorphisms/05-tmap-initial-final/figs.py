"""Pictures of tale 2.5: an island with two lighthouses, two lists, two walks, a road that becomes a board, and the two plans."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BLUE_, CALM, HASTY, HOUSES, LIST, RED, spells, subsets

LAMP = '#b83227'   # the red light

TEXT = {
    'en': dict(red='red lighthouse', blue='blue lighthouse', short='the short list: 6 sets', long='the long list: 16 sets', calm='the calm visitor', hasty='the hasty visitor', house='house', rseen='red seen', bseen='blue seen',
               open='open', notopen='not open', noon='12', clock='o\'clock', road_='the coast road', board='the board', bridge='bridge', left='all x < 0', right='all x > 0', roll='roll up', initial='initial topology', final='final topology',
               new='the new space', guest='a visitor g', bell='a bell h', lampr='red lamp', lampb='blue lamp', way1='a road', way2='another road', world='another space', card='the postcard', test='test here', out='maps out are given', into='maps in are given',
               fields='LMR', road=[('Points and maps', 'but no list yet'), ('Maps lead out', 'take inverse images'), ('Maps lead in', 'open if open on each road'), ('Initial topology', 'the coarsest list that will do'), ('Final topology', 'the finest list that will do'), ('Test maps', 'on postcards, on roads')],
               titles=['An island with the houses p, q, r and s. The red light covers p and q, the blue light covers q and r.',
                       'Six rows of four squares for the short list, and sixteen for the long list.',
                       'The time from 12 to 3 for two visitors: the house, the time with the red light and the time with the blue light.',
                       'A line with a bridge at 0 is rolled up to three fields L, M and R.',
                       'Two plans. On the left two maps lead out of the new space and a visitor comes in. On the right two roads lead in and a bell is reached from the new space.',
                       'A chart with two branches. If the maps lead out, take inverse images and get the initial topology. If they lead in, take the sets that are open on each road and get the final topology. Both help to test other maps.']),
    'vi': dict(red='hải đăng đỏ', blue='hải đăng xanh', short='danh sách ngắn: 6 tập', long='danh sách dài: 16 tập', calm='người khách thong thả', hasty='người khách vội', house='nhà', rseen='thấy đèn đỏ', bseen='thấy đèn xanh',
               open='mở', notopen='không mở', noon='12', clock='giờ', road_='đường ven biển', board='bàn cờ', bridge='cầu', left='mọi x < 0', right='mọi x > 0', roll='gom lại', initial='tô pô khởi đầu', final='tô pô cuối',
               new='không gian mới', guest='người khách g', bell='chuông h', lampr='đèn đỏ', lampb='đèn xanh', way1='một con đường', way2='đường khác', world='không gian khác', card='bưu thiếp', test='thử ở đây', out='biết trước các ánh xạ đi ra', into='biết trước các ánh xạ đi vào',
               fields='TCP', road=[('Có điểm và ánh xạ', 'chưa có danh sách'), ('Ánh xạ đi ra', 'lấy các ảnh ngược'), ('Ánh xạ đi vào', 'mở nếu mở trên mọi đường'), ('Tô pô khởi đầu', 'danh sách thô nhất'), ('Tô pô cuối', 'danh sách mịn nhất'), ('Thử ánh xạ', 'trên bưu thiếp, trên đường')],
               titles=['Hòn đảo với các nhà p, q, r và s. Đèn đỏ chiếu đến p và q, đèn xanh chiếu đến q và r.',
                       'Sáu hàng bốn ô cho danh sách ngắn, và mười sáu hàng cho danh sách dài.',
                       'Thời gian từ 12 giờ đến 3 giờ của hai người khách: ở nhà nào, lúc nào thấy đèn đỏ, lúc nào thấy đèn xanh.',
                       'Một đường thẳng có cây cầu tại 0 được gom thành ba ô T, C và P.',
                       'Hai bản vẽ. Bên trái hai ánh xạ đi ra khỏi không gian mới và một người khách đi vào. Bên phải hai con đường đi vào và chiếc chuông nằm ở phía ra.',
                       'Sơ đồ hai nhánh. Nếu các ánh xạ đi ra thì lấy các ảnh ngược và được tô pô khởi đầu. Nếu các ánh xạ đi vào thì lấy các tập mở trên mọi con đường và được tô pô cuối. Cả hai giúp thử những ánh xạ khác.']),
}


def edge(s, x, y1, y2, solid, width=3):
    s.line(x, y1, x, y2, INK, width, '' if solid else '4 5')


def lighthouse(s, x, y, colour):
    s.poly([(x - 13, y), (x + 13, y), (x + 8, y - 44), (x - 8, y - 44)], fill='#fff', stroke=INK)
    s.poly([(x - 11.4, y - 14), (x + 11.4, y - 14), (x + 9.8, y - 28), (x - 9.8, y - 28)], fill=colour)
    s.rect(x - 7, y - 58, 14, 14, colour, INK, 1.5)
    s.poly([(x - 11, y - 58), (x + 11, y - 58), (x, y - 70)], fill=INK)


def home(s, x, y, name):
    s.rect(x - 17, y - 14, 34, 28, '#fff', INK, 1.8)
    s.poly([(x - 23, y - 14), (x + 23, y - 14), (x, y - 33)], fill=INK)
    s.text(x, y + 6, name, bold=True)


def island(t, num):
    s = Sheet(700, 330)
    s.path('M60 190Q50 90 180 70T420 50T620 110T640 250T430 306T190 296T60 190Z', fill=SAND, stroke=BLUE, width=3)
    for cx, colour in ((236, LAMP), (396, BLUE)):
        s.add(f'<ellipse cx="{cx}" cy="186" rx="142" ry="84" fill="{colour}" opacity=".16"/>')
        s.ring(cx, 186, 142, 84, colour, 2.5, '4 5')
    for name, x, y in (('p', 160, 196), ('q', 316, 196), ('r', 472, 196), ('s', 588, 226)):
        home(s, x, y, name)
    lighthouse(s, 210, 92 + 18, LAMP)
    lighthouse(s, 424, 92 + 18, BLUE)
    s.text(190, 36, t['red'], LAMP, size=15)
    s.text(440, 30, t['blue'], BLUE, size=15)
    return s


def strip(s, x, y, u, side=19):
    for k, name in enumerate(HOUSES):
        on = name in u
        s.rect(x + side * k, y, side, side, ORANGE if on else '#fff', INK, 1.2, opacity=1)
        s.text(x + side * (k + .5), y + side - 5, name, '#fff' if on else GREY, size=14)


def lists(t, num):
    s = Sheet(700, 250)
    s.text(110, 28, t['short'], bold=True, size=15)
    key = lambda u: (len(u), ''.join(sorted(u)))
    for k, u in enumerate(sorted(LIST, key=key)):
        strip(s, 72, 48 + 31 * k, u)
    s.line(222, 16, 222, 236, PALE, 2)
    s.text(462, 28, t['long'], bold=True, size=15)
    for k, u in enumerate(sorted(subsets(HOUSES), key=key)):
        strip(s, 246 + 114 * (k % 4), 62 + 44 * (k // 4), u)
    return s


def walks(t, num):
    s = Sheet(700, 372)
    x = lambda h: 172 + 134 * h
    for y0, walk, name in ((0, CALM, 'calm'), (180, HASTY, 'hasty')):
        s.text(20, y0 + 26, t[name], at='start', bold=True)
        rows = [(y0 + 58, None, INK, 'house'), (y0 + 96, RED, LAMP, 'rseen'), (y0 + 134, BLUE_, BLUE, 'bseen')]
        for y, light, colour, words in rows:
            s.text(20, y + 5, t[words], colour, 'start', 15)
            s.line(x(0), y, x(3), y, PALE, 2)
            parts = [(p[1:], p[0]) for p in walk] if light is None else [(p, None) for p in spells(walk, light)]
            for (a, ain, b, bin_), who in parts:
                s.line(x(a) + 2, y, x(b) - 2, y, colour if light else GREY, 6)
                if who:
                    s.text(x((a + b) / 2), y - 9, who, bold=True)
                    if a:
                        s.line(x(a), y - 13, x(a), y + 13, INK, 1.5)
                else:
                    edge(s, x(a), y - 13, y + 13, ain)
                    edge(s, x(b), y - 13, y + 13, bin_)
                    good = (not ain or a == 0) and (not bin_ or b == 3)
                    s.text(x(3) + 22, y + 5, t['open' if good else 'notopen'], at='start', size=15)
        for h in range(4):
            s.text(x(h), y0 + 168, h or t['noon'], size=14)
        s.text(x(3) + 22, y0 + 168, t['clock'], at='start', size=14)
    return s


def board(t, num):
    s = Sheet(700, 262)
    y, c = 76, 350
    s.text(20, 26, t['road_'], at='start', bold=True)
    s.line(60, y, c - 9, y, BLUE, 6)
    s.line(c + 9, y, 640, y, ORANGE, 6)
    s.path(f'M{c - 9} {y + 14}V{y}Q{c} {y - 16} {c + 9} {y}V{y + 14}', stroke=INK, width=3)
    s.text(c, y - 22, f"{t['bridge']}, 0", size=15)
    s.text(200, y - 18, t['left'], size=15)
    s.text(500, y - 18, t['right'], size=15)
    for x1, x2 in ((110, 236), (220, 256), (330, 284)):
        s.arrow(x1, y + 10, x2, 176, BLUE, 1.8, head=8)
        s.arrow(700 - x1, y + 10, 700 - x2, 176, ORANGE, 1.8, head=8)
    s.arrow(c, y + 20, c, 176, INK, 2, head=8)
    s.text(20, 218, t['board'], at='start', bold=True)
    for k, (name, colour) in enumerate(zip(t['fields'], (BLUE, INK, ORANGE), strict=True)):
        s.rect(214 + 92 * k, 184, 88, 56, SAND, colour, 3, r=5)
        s.text(258 + 92 * k, 219, name, bold=True, size=20)
    return s


def plans(t, num):
    s = Sheet(700, 316)

    def node(x, y, words, colour=INK, w=120):
        s.rect(x - w / 2, y - 20, w, 40, SAND if colour == INK else '#fff', colour, 2.5, r=8)
        s.text(x, y + 5, words, size=14, bold=colour != INK)

    s.line(350, 14, 350, 304, PALE, 2)
    s.text(175, 26, t['initial'], bold=True)
    s.text(525, 26, t['final'], bold=True)
    s.text(175, 50, t['out'], size=14)
    s.text(525, 50, t['into'], size=14)
    node(175, 96, t['guest'])
    node(175, 186, t['new'], ORANGE)
    node(90, 276, t['lampr'])
    node(260, 276, t['lampb'])
    s.arrow(175, 118, 175, 162, INK, 2.5)
    s.arrow(150, 208, 104, 252, ORANGE, 2.5)
    s.arrow(200, 208, 246, 252, ORANGE, 2.5)
    s.path('M112 100Q36 150 56 246', stroke=GREY, width=2, extra=' stroke-dasharray="6 5"')
    s.poly([(50, 243), (63, 243), (58, 254)], fill=GREY)
    s.text(68, 154, t['card'], at='start', size=14)
    node(440, 96, t['way1'])
    node(610, 96, t['way2'])
    node(525, 186, t['new'], ORANGE)
    node(525, 276, t['bell'])
    s.arrow(454, 118, 500, 162, ORANGE, 2.5)
    s.arrow(596, 118, 550, 162, ORANGE, 2.5)
    s.arrow(525, 208, 525, 252, INK, 2.5)
    s.path('M400 120Q360 226 456 266', stroke=GREY, width=2, extra=' stroke-dasharray="6 5"')
    s.poly([(452, 259), (463, 270), (448, 271)], fill=GREY)
    s.text(414, 226, t['test'], at='start', size=14)
    return s


def chart(s, boxes, links, w=196, h=62):
    """Boxes with a title and a short line at (x, y), and arrows between them. An arrow leaves on the side that looks at the other box."""
    for x, y, fill, (title, line) in boxes:
        s.rect(x, y, w, h, fill, INK, r=9)
        s.text(x + w / 2, y + 26, title, bold=True)
        s.text(x + w / 2, y + 47, line, size=14)
    for i, j, words in links:
        (x1, y1), (x2, y2) = boxes[i][:2], boxes[j][:2]
        if y1 == y2:
            right = x2 > x1
            a, b = (x1 + w + 4, x2 - 4) if right else (x1 - 4, x2 + w + 4)
            s.arrow(a, y1 + h / 2, b, y2 + h / 2, INK, 2)
            s.text((a + b) / 2, y1 + h / 2 - 9, words, size=14, bold=True)
        else:
            a, b = (y1 + h + 4, y2 - 4) if y2 > y1 else (y1 - 4, y2 + h + 4)
            s.arrow(x1 + w / 2, a, x2 + w / 2, b, INK, 2)
            s.text((x1 + x2 + w) / 2 + 12, (a + b) / 2 + 5, words, at='start', size=14, bold=True)


def road(t, num):
    s = Sheet(700, 312)
    at = [(252, 14), (12, 126), (492, 126), (12, 238), (492, 238), (252, 238)]
    chart(s, [(x, y, PALE if i in (3, 4) else SAND, words) for i, ((x, y), words) in enumerate(zip(at, t['road'], strict=True))],
          [(0, 1, ''), (0, 2, ''), (1, 3, ''), (2, 4, ''), (3, 5, ''), (4, 5, '')])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((island, lists, walks, board, plans, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
