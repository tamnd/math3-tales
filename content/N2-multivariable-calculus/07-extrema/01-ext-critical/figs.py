"""The six pictures of N2 7.1, drawn from the map of the hut."""
from land import Space, lines
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import LEVEL, east, h, p

BOX = (-2, 2, -2, 2)
TEXT = {
    'en': dict(
        hut='hut', x='km east', y='km north', up='Board rises to the east', down='Board sinks to the east', flat='Board lies level', stepe='one step east', stepw='one step west', higher='higher', none='slope 0',
        e0='no slope to the east', n0='no slope to the north', both='both slopes are 0', s1='still 300 uphill', map='The map from above', space='The same ground from the south', summit='1600', low='800', mid='1200',
        tent='The tip of a tent', edge='The edge of the map', pole='3 m', off='no paper', km='km north (on the line x = 1)', m='height (m)', tip='no board fits here', end='1600 m, board not level',
        road=[('Summit', 'no step leads up'), ('Level board', 'both slopes are 0'), ('Two equations', 'east 0, north 0'), ('Four places', 'the list is short'), ('Look around', 'one is a summit')],
        also='Look here too:', more=[('The tip of a tent', 'no board at all'), ('The edge', 'a level board is not needed')],
        titles=['A map with the heights of 25 places. The hut in the middle has 1200 metres',
                'Three slices through the ground: the board rises, sinks, or lies level',
                'The map with two upright lines and two lines across. They cross at four places',
                'Contour lines and a space picture of the ground around the hut, with the four level places',
                'The tip of a tent, where no board fits, and the edge of the map, where the ground is high and the board is not level',
                'Five steps: summit, level board, two equations, four places, look around. Two more boxes: the tip of a tent and the edge']),
    'vi': dict(
        hut='nhà gỗ', x='km về đông', y='km về bắc', up='Dốc lên về phía đông', down='Dốc xuống về phía đông', flat='Ván nằm ngang', stepe='một bước về đông', stepw='một bước về tây', higher='cao hơn', none='độ dốc 0',
        e0='không dốc về đông', n0='không dốc về bắc', both='cả hai độ dốc bằng 0', s1='vẫn còn dốc 300', map='Bản đồ nhìn từ trên xuống', space='Chính vùng đất ấy nhìn từ phía nam', summit='1600', low='800', mid='1200',
        tent='Chóp của một cái lều', edge='Mép của tấm bản đồ', pole='3 m', off='hết giấy', km='km về bắc (trên đường x = 1)', m='độ cao (m)', tip='ở đây không đặt được ván', end='1600 m, ván không nằm ngang',
        road=[('Đỉnh', 'bước nào cũng không lên'), ('Ván nằm ngang', 'hai độ dốc bằng 0'), ('Hai phương trình', 'đông 0, bắc 0'), ('Bốn nơi', 'danh sách thật ngắn'), ('Nhìn quanh', 'một nơi là đỉnh')],
        also='Còn phải xem:', more=[('Chóp lều', 'không đặt được ván'), ('Mép bản đồ', 'ván không cần nằm ngang')],
        titles=['Bản đồ ghi độ cao của 25 nơi. Nhà gỗ ở giữa cao 1200 mét',
                'Ba lát cắt của mặt đất: tấm ván đi lên, đi xuống, hoặc nằm ngang',
                'Bản đồ có hai đường dọc và hai đường ngang. Chúng cắt nhau ở bốn nơi',
                'Đường mức và hình trong không gian của vùng đất quanh nhà gỗ, có bốn nơi ván nằm ngang',
                'Chóp lều, nơi không tấm ván nào vừa, và mép bản đồ, nơi đất cao mà ván không nằm ngang',
                'Năm bước: đỉnh, ván nằm ngang, hai phương trình, bốn nơi, nhìn quanh. Thêm hai ô: chóp lều và mép bản đồ']),
}


def frame(s, q, t, num, names=True, off=0):
    """The square of the map with its numbers outside."""
    for i in range(-2, 3):
        s.line(*q(i, -2), *q(i, 2), PALE, 1)
        s.line(*q(-2, i), *q(2, i), PALE, 1)
        s.text(q(i, -2)[0], q(0, -2)[1] + 20 + off, num(i), GREY, size=14)
        s.text(q(-2, 0)[0] - 10 - 1.5 * off, q(0, i)[1] + 5, num(i), GREY, at='end', size=14)
    s.rect(*q(-2, 2), 4 * q.u, 4 * q.v, stroke=GREY)
    if names:
        s.text(q(0, 0)[0], q(0, -2)[1] + 42 + off, t['x'], size=15)
        s.text(q(-2, 0)[0] - 22, q(0, 2)[1] - 12 - off, t['y'], at='start', size=15)


def plane(x0, y0, unit):
    return Sheet().plane(x0, y0, unit, xs=(0, 0), ys=(0, 0), grid=False, numbers=False)


def numbers(t, num, lang):
    s, q = Sheet(700, 450), plane(350, 205, 76)
    frame(s, q, t, num, off=14)
    for x in range(-2, 3):
        for y in range(-2, 3):
            a, b = q(x, y)
            s.rect(a - 25, b - 13, 50, 26, '#fff', INK if x == y == 0 else None, 1.5, r=4)
            s.text(a, b + 6, h(x, y), size=16, bold=x == y == 0)
    s.text(q(0, 0)[0], q(0, 0)[1] + 32, t['hut'], size=15)
    s.save('01', lang, t['titles'][0])


def slices(t, num, lang):
    s = Sheet(700, 270)
    for k, (slope, title) in enumerate(((.35, 'up'), (-.35, 'down'), (0, 'flat'))):
        cx, cy = 120 + 230 * k, 145
        pts = [(cx + u * 9, cy - 9 * (slope * u - (.018 * u * u if k < 2 else 0))) for u in range(-10, 11)]
        if k == 2:
            pts = [(cx + u * 9, cy) for u in range(-3, 4)]
            for side in (-1, 1):
                for turn in (-1, 1):
                    s.curve([(cx + side * 9 * u, cy - turn * 9 * .05 * (u - 3) ** 2) for u in range(3, 11)], GREY, 2)
        s.curve(pts, INK, 3)
        s.line(cx - 48, cy + 48 * slope, cx + 48, cy - 48 * slope, ORANGE, 5)
        s.dot(cx, cy, BLUE, 7)
        s.text(cx, 34, t[title], bold=True)
        if k < 2:
            side = 1 if k == 0 else -1
            s.arrow(cx + side * 12, cy - 30, cx + side * 62, cy - 52, BLUE)
            s.text(cx, 205, t['stepe' if k == 0 else 'stepw'] + ':', size=15)
            s.text(cx, 227, t['higher'], size=15)
        else:
            for side in (-1, 1):
                s.text(cx + side * 62, cy - 34, '?', size=20)
                s.text(cx + side * 62, cy + 46, '?', size=20)
            s.text(cx, 216, t['none'], size=15)
    s.save('02', lang, t['titles'][1])


def cross(t, num, lang):
    s, q = Sheet(700, 420), plane(250, 195, 76)
    frame(s, q, t, num)
    for a in (-1, 1):
        s.line(*q(a, -2), *q(a, 2), ORANGE, 4)
        s.line(*q(-2, a), *q(2, a), BLUE, 4, '10 7')
    for x, y in LEVEL:
        s.dot(*q(x, y), INK, 8)
    s.rect(q(0, 0)[0] - 6, q(0, 0)[1] - 6, 12, 12, INK)
    s.text(q(0, 0)[0], q(0, 0)[1] + 26, t['hut'], size=15)
    s.line(440, 90, 480, 90, ORANGE, 4)
    s.text(490, 95, t['e0'], at='start')
    s.line(440, 130, 480, 130, BLUE, 4, '10 7')
    s.text(490, 135, t['n0'], at='start')
    s.dot(460, 170, INK, 8)
    s.text(490, 175, t['both'], at='start')
    assert (east(1, 0), h(1, 0)) == (0, 1400)
    s.arrow(*q(1, .06), *q(1, .62), INK, 3)
    s.dot(*q(1, 0), ORANGE, 6)
    s.line(*q(1.1, .05), 432, 222, GREY, 1.2)
    s.text(440, 227, f"{t['s1']}", at='start', size=15)
    s.save('03', lang, t['titles'][2])


def label(s, x, y, words):
    w = 9.5 * len(words) + 10
    s.rect(x - w / 2, y - 14, w, 20, '#fff', r=4, opacity=.85)
    s.text(x, y + 1, words, bold=True, size=15)


def rise(x, y):
    return h(x, y) - 1200


def land(t, num, lang):
    s, q = Sheet(700, 372), plane(160, 196, 64)
    s.text(160, 26, t['map'], bold=True)
    s.text(520, 26, t['space'], bold=True)
    frame(s, q, t, num)
    lines(s, h, [850, 900, 1000, 1100, 1199.99, 1300, 1400, 1500, 1550], q, BOX, 800, 1600)
    sp = Space(520, 218, 64, .15, -20, 42)
    sp.surface(s, rise, BOX, 20, -400, 400)
    for x, y in LEVEL:
        s.dot(*q(x, y), INK, 5)
        label(s, q(x, y)[0], q(x, y)[1] - 12, str(h(x, y)))
        a, b = sp(x, y, rise(x, y))
        s.dot(a, b, INK, 5)
        label(s, a, b - 14, str(h(x, y)))
    s.rect(q(0, 0)[0] - 5, q(0, 0)[1] - 5, 10, 10, INK)
    s.text(q(0, 0)[0] + 2, q(0, 0)[1] + 22, t['hut'], size=14)
    s.save('04', lang, t['titles'][3])


def gaps(t, num, lang):
    s = Sheet(700, 320)
    s.text(150, 30, t['tent'], bold=True)
    s.text(510, 30, t['edge'], bold=True)
    s.poly([(30, 260), (150, 140), (270, 260)], '#f5f1e8', INK, 2.5)
    s.line(150, 140, 150, 260, GREY, 1.5, '5 5')
    s.text(158, 230, t['pole'], at='start', size=15)
    for slope in (-.5, 0, .5):
        s.line(95, 140 - 55 * slope, 205, 140 + 55 * slope, ORANGE, 3, '8 6')
    s.dot(150, 140, BLUE, 7)
    s.text(150, 290, t['tip'], size=15)
    # the line x = 1 from y = -2 to y = 0, with the calculated heights
    def at(y, z):
        return 410 + (y + 2) * 110, 250 - (z - 1100) * .3
    s.rect(320, 60, 88, 195, '#eee')
    s.text(364, 160, t['off'], size=14)
    s.line(410, 60, 410, 255, INK, 2)
    s.line(410, 255, 640, 255, GREY, 1.5)
    s.curve([at(-2 + i / 20, h(1, -2 + i / 20)) for i in range(41)], BLUE, 3)
    a, b = at(-2, h(1, -2))
    s.line(a, b, a + 60, b + 60 * 900 * .3 / 110, ORANGE, 3)
    s.dot(a, b, BLUE, 7)
    s.text(a + 14, b - 6, t['end'], at='start', size=15)
    for y in (-2, -1, 0):
        s.text(at(y, 0)[0], 275, num(y), GREY, size=14)
    s.text(520, 300, t['km'], size=15)
    s.dot(*at(-1, h(1, -1)), INK, 5)
    s.text(at(-1, 0)[0], at(-1, h(1, -1))[1] - 14, '1200 m', size=15)
    s.save('05', lang, t['titles'][4])


def draw(lang, t, num):
    assert p(1) == 2
    numbers(t, num, lang)
    slices(t, num, lang)
    cross(t, num, lang)
    land(t, num, lang)
    gaps(t, num, lang)
    s = Sheet(700, 310)
    s.road(t['road'])
    s.line(12, 216, 688, 216, GREY, 1.5, '6 5')
    s.text(24, 268, t['also'], at='start', bold=True, size=15)
    for k, (title, line) in enumerate(t['more']):
        x = 180 + 260 * k
        s.rect(x, 230, 240, 68, '#fff', ORANGE, r=9)
        s.text(x + 120, 259, title, bold=True)
        s.text(x + 120, 281, line, size=14)
    s.save('06', lang, t['titles'][5])


both(draw, TEXT)
