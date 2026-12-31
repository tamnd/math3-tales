"""The seven pictures of P1 8.6: two mornings at the barrel, the list as a graph, the eight questions, two rules, two strips round a string, two stations, and the road."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import QUESTIONS, baskets

WATER, WOOD, DARK = '#9cc3d8', '#c79a62', '#7d5f3e'
GROUND = ('#ecd9a0', '#d9a587', '#b79b7c')
TEXT = {
    'en': dict(third='third morning', fourth='fourth morning', read='80 cm', empty='? cm', level='water in the barrel (cm)', written='number in the list (cm)', oliver="Oliver's 50", more='too much', less='too little',
               soils=['sand', 'clay', 'loam'], sum='{} baskets', seen='water level in the window (cm)', town='the town', g='rule g', h='rule h', where='here g is above h', even='equally wide', wedge='from the corner', half='1/2', two='2/3', left='distance from the left side (m)',
               hill='on the mountain', sea='by the sea', tomorrow='for the town', sees=['clouds in the west', 'wind on the water'],
               road=[('An empty pane', 'news as well'), ('25 for the list', 'the mean of the lower half'), ('Totals', 'question by question'), ('Eight questions', 'the old card passes'), ('Only one rule', 'up to chance 0'), ('The string', 'two ways to shrink')],
               titles=['Two rain barrels with a window in the upper half. In the first the water stands at 80 centimetres. In the second the window shows only dark wood, and the level is a question mark',
                       'The number in the list over the level of the water. Up to 50 the list says 25, above it the list and the level agree. The part that is too much and the part that is too little are two equal triangles',
                       'Eight cards, one for each question about the soil. The coloured soils have the answer yes. The totals are 0, 20, 25, 35, 45, 55, 60 and 80 baskets',
                       'Two rules over the level in the window, from 50 to 100 centimetres. Between them, where the first is above the second, a surface is coloured',
                       'The square bed twice, with a string along the diagonal. On the left a strip of the same width everywhere, its mean at one half. On the right a wedge that opens from the corner, its mean at two thirds',
                       'Two weather stations and a small town between them. The one on the mountain sees clouds and says 14 degrees for the town, the one by the sea sees the wind on the water and says 17 degrees for the town',
                       'The road of the tale in six steps, from an empty pane to two ways to shrink to a string']),
    'vi': dict(third='sáng thứ ba', fourth='sáng thứ tư', read='80 cm', empty='? cm', level='nước trong thùng (cm)', written='số ghi trong sổ (cm)', oliver='số 50 của Oliver', more='dư', less='thiếu',
               soils=['đất cát', 'đất sét', 'đất thịt'], sum='{} giỏ', seen='mực nước trong ô kính (cm)', town='thị trấn', g='quy tắc g', h='quy tắc h', where='ở đây g cao hơn h', even='rộng đều nhau', wedge='mở ra từ góc', half='1/2', two='2/3', left='khoảng cách tới cạnh trái (m)',
               hill='trên núi', sea='bên biển', tomorrow='cho thị trấn', sees=['mây ở phía tây', 'gió trên mặt nước'],
               road=[('Ô kính trống', 'cũng là một tin'), ('Ghi số 25', 'trung bình nửa dưới'), ('So các tổng', 'từng câu hỏi một'), ('Tám câu hỏi', 'tấm thẻ cũ vẫn đúng'), ('Chỉ một quy tắc', 'trừ chỗ xác suất 0'), ('Sợi dây', 'hai cách thu hẹp')],
               titles=['Hai thùng nước mưa có ô kính ở nửa trên. Ở thùng thứ nhất nước cao 80 xăng-ti-mét. Ở thùng thứ hai ô kính chỉ thấy gỗ sẫm, mực nước là một dấu hỏi',
                       'Số ghi trong sổ theo mực nước. Cho đến 50 sổ ghi 25, trên đó sổ trùng với mực nước. Phần dư và phần thiếu là hai tam giác bằng nhau',
                       'Tám tấm, mỗi câu hỏi về loại đất một tấm. Loại đất được tô màu có câu trả lời là có. Các tổng là 0, 20, 25, 35, 45, 55, 60 và 80 giỏ',
                       'Hai quy tắc theo mực nước trong ô kính, từ 50 đến 100 xăng-ti-mét. Ở chỗ quy tắc thứ nhất cao hơn quy tắc thứ hai, phần nằm giữa được tô màu',
                       'Luống đất vuông vẽ hai lần, có sợi dây căng theo đường chéo. Bên trái là dải rộng đều, trung bình ở một phần hai. Bên phải là dải mở ra từ góc, trung bình ở hai phần ba',
                       'Hai trạm thời tiết và một thị trấn nhỏ ở giữa. Trạm trên núi thấy mây và báo 14 độ cho thị trấn, trạm bên biển thấy gió trên mặt nước và báo 17 độ cho thị trấn',
                       'Sáu bước của câu chuyện, từ ô kính trống đến hai cách thu hẹp về một sợi dây']),
}


def barrels(t, num):
    s = Sheet(700, 340)
    top, h, w, floor = 98, 170, 150, 312
    for x, name, level in ((70, t['third'], 80), (390, t['fourth'], None)):
        s.rect(x, top, w, h, WOOD, INK, 2, r=8)
        s.rect(x - 8, top - 12, w + 16, 14, '#8f6a3d', INK, 1.6, r=3)
        for q in (12, 48):
            for left in (True, False):
                s.dot(x + (q if left else w - q), top - 5, '#d9d5c8', 2.4)
        for y in (top + 92, top + 148):
            s.rect(x, y, w, 8, '#6b6258', INK, 1)
        s.rect(x - 6, top + h, w + 12, floor - top - h, '#a8a59c', INK, 1.6)
        s.rect(x + 40, top + 4, 70, h / 2 - 4, DARK, INK, 2)             # the wood of the far side, seen through the pane
        for plank in (63, 87):
            s.line(x + plank, top + 5, x + plank, top + h / 2 - 1, '#5d4529', 1.5)
        if level:
            y = top + h * (1 - level / 100)
            s.rect(x + 41, y, 68, top + h / 2 - y - 1, WATER)
            s.line(x + 41, y, x + 109, y, BLUE, 3)
        for mark in range(50, 101, 10):
            y = top + h * (1 - mark / 100)
            s.line(x + w, y, x + w + 9, y, INK, 1.5)
            if mark in (50, 80, 100):
                s.text(x + w + 14, y + (12 if mark == 100 else 5), mark, at='start', size=14)
        s.text(x + w / 2, 60, name, bold=True)
        s.text(x + w / 2, top + 132, t['read'] if level else t['empty'], '#fff', bold=True, size=22)
    s.line(20, floor, 680, floor, GREY, 1.5)
    s.add(kit.person('oliver', 330, floor, 1.85, 1, 10))
    s.add(kit.cat(648, floor, 1.1, look=-1))
    return s


def graph(t, num):
    s = Sheet(700, 370)
    x0, y0, u, v = 90, 306, 5, 2.7

    def p(x, y):
        return x0 + x * u, y0 - y * v
    s.poly([p(0, 0), p(0, 25), p(25, 25)], ORANGE, opacity=.35)
    s.poly([p(25, 25), p(50, 25), p(50, 50)], BLUE, opacity=.3)
    s.line(*p(0, 0), *p(104, 0), INK, 2)
    s.line(*p(0, 0), *p(0, 104), INK, 2)
    for a in (0, 25, 50, 80, 100):
        s.text(p(a, 0)[0], y0 + 22, a, size=15)
        if a:
            s.text(x0 - 10, p(0, a)[1] + 5, a, at='end', size=15)
            s.line(x0 - 5, p(0, a)[1], x0, p(0, a)[1], INK, 1.4)
    s.line(*p(0, 0), *p(50, 50), INK, 1.8, '6 5')
    s.line(*p(0, 50), *p(50, 50), GREY, 2.5, '3 5')
    s.line(*p(0, 25), *p(50, 25), BLUE, 4)
    s.line(*p(50, 50), *p(100, 100), BLUE, 4)
    s.dot(*p(80, 80), BLUE, 6)
    s.text(p(10, 0)[0], p(0, 30)[1] + 3, t['more'], '#9a4d05', size=15)
    s.text(p(43, 0)[0], p(0, 30)[1] + 3, t['less'], size=15)
    s.text(p(22, 0)[0], p(0, 55)[1], t['oliver'], GREY, size=15)
    s.text(p(50, 0)[0], 354, t['level'])
    s.text(x0 - 60, 18, t['written'], at='start')
    return s


def questions(t, num):
    s = Sheet(700, 330)
    for k, q in enumerate(QUESTIONS):
        x, y = 16 + 171 * (k % 4), 12 + 160 * (k // 4)
        s.rect(x, y, 156, 146, '#fffdf5', INK, 1.4, r=8)
        for i, (yes, name) in enumerate(zip(q, t['soils'], strict=True)):
            s.rect(x + 14, y + 12 + 33 * i, 128, 27, GROUND[i] if yes else PALE, INK if yes else None, 1.4, r=4)
            s.text(x + 78, y + 31 + 33 * i, name, INK if yes else GREY, size=15, bold=bool(yes))
        s.text(x + 78, y + 133, t['sum'].format(baskets(q)), bold=True)
    return s


def rules(t, num):
    s = Sheet(700, 290)

    def g(x):
        return 150 - .16 * (x - 60) - 34 * ((x - 330) / 270) ** 2 + 34

    def h(x):
        return g(x) + 70 - ((x - 330) / 21) ** 2 * .6
    xs = range(70, 581, 5)
    root = [x for x in xs if h(x) > g(x)]                            # the lower number is higher on the paper
    s.poly([(x, g(x)) for x in root] + [(x, h(x)) for x in reversed(root)], ORANGE, opacity=.3)
    s.rect(root[0], 236, root[-1] - root[0], 12, ORANGE, opacity=.6)
    s.line(50, 242, 660, 242, INK, 2)
    s.curve([(x, g(x)) for x in xs], BLUE, 3.5)
    s.curve([(x, h(x)) for x in xs], INK, 3)
    s.text(588, g(580) + 13, t['g'], BLUE, at='start', size=15)
    s.text(588, h(580) - 2, t['h'], at='start', size=15)
    s.text((root[0] + root[-1]) / 2 - 20, 186, t['where'], '#9a4d05', bold=True, size=15)
    for x, mark in ((70, 50), (580, 100)):
        s.line(x, 236, x, 248, INK, 1.5)
        s.text(x, 268, mark, size=15)
    s.text(325, 276, t['seen'])
    return s


def strings(t, num):
    s = Sheet(700, 400)
    a = 260
    for x0, name, m, words in ((60, t['even'], 1 / 2, t['half']), (390, t['wedge'], 2 / 3, t['two'])):
        y0 = 316
        s.rect(x0, y0 - a, a, a, '#cfe0bd', INK, 2)
        if m == 1 / 2:
            w = .11 * a
            s.poly([(x0, y0), (x0 + w, y0), (x0 + a, y0 - a + w), (x0 + a, y0 - a), (x0 + a - w, y0 - a), (x0, y0 - w)], ORANGE, opacity=.5)
        else:
            w = .18 * a
            s.poly([(x0, y0), (x0 + a, y0 - a + w), (x0 + a, y0 - a), (x0 + a - w, y0 - a)], ORANGE, opacity=.5)
        s.line(x0, y0, x0 + a, y0 - a, INK, 2.2)
        s.line(x0 + m * a, y0 - m * a, x0 + m * a, y0 + 8, BLUE, 2, '5 4')
        s.dot(x0 + m * a, y0 - m * a, '#c43b2f', 9)
        s.dot(x0 + m * a, y0 - m * a, INK, 2.5)
        s.text(x0 + a / 2, 40, name, bold=True)
        for v, label in ((0, 0), (m, words), (1, 1)):
            s.text(x0 + v * a, y0 + 26, label, BLUE if v == m else INK, bold=v == m)
    s.text(355, 382, t['left'])
    return s


def stations(t, num):
    s = Sheet(700, 282)
    s.poly([(20, 230), (150, 90), (200, 128), (250, 80), (350, 230)], '#b9b5a8', INK, 1.6)
    s.rect(356, 214, 330, 34, WATER)
    s.path('M360 214q14 -10 28 0t28 0t28 0t28 0t28 0t28 0t28 0t28 0t28 0t28 0t28 0', stroke=BLUE, width=2)
    s.poly([(350, 230), (430, 196), (520, 196), (590, 230)], '#ecd9a0', INK, 1.6)
    for x, y, deg, sees in ((150, 90, 14, t['sees'][0]), (475, 196, 17, t['sees'][1])):
        s.rect(x - 24, y - 40, 48, 40, '#fffdf5', INK, 1.8)
        s.poly([(x - 30, y - 40), (x, y - 62), (x + 30, y - 40)], '#b8501e', INK, 1.6)
        s.text(x + 44, y - 34, f'{t["tomorrow"]}: {deg} °C', at='start', bold=True)
        s.text(x + 44, y - 12, sees, GREY, at='start', size=15)
    for x, wall in ((270, '#f3e3c2'), (300, '#e6cfa6'), (330, '#f3e3c2')):
        s.rect(x - 13, 220, 26, 24, wall, INK, 1.4)
        s.poly([(x - 17, 220), (x, 204), (x + 17, 220)], '#b8501e', INK, 1.4)
        s.rect(x - 4, 231, 8, 13, '#8f6a3d', INK, 1)
    s.text(300, 266, t['town'], bold=True)
    s.text(120, 254, t['hill'])
    s.text(520, 268, t['sea'])
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((barrels, graph, questions, rules, strings, stations, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
