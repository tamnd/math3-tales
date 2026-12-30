"""The eight pictures of A1 11.5: the observatory, three shapes, two roofs, a circle of pulls, the walls of waves, the horns and the four looks."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import AMOUNT, FIVE, HEIGHTS, LIMIT, PLACES, TIMES, WALL, WHOLE, battlement

STONE = '#d9cfb8'
TEXT = {
    'en': dict(
        form='TELEGRAM', rate='one penny for each number', dome='round roof', wall='battlements', shapes=('board 1', 'slope x', 'bowl x²'), mix='mixture',
        true='the roof', five='best at the five dots: 1.08 − 1.07x²', whole='best over the whole width: 1.03 − 0.74x²', gap='gap 0.29',
        rest='Together they pull nowhere.', up='height: sin t', right='to the right: cos t', waves=['1 wave', '2 waves', '3 waves'], left='squares left', many=['3 waves', '25 waves'], horn='horns', place='place t', height='height',
        quick='quick wave sin 3t', slow='slow wave −sin t', turn=['0', '¼', '½', '¾', '1 turn'],
        road=[('A curve', 'measured at some places'), ('A column', 'one number per place'), ('Shapes', 'columns too'),
              ('Least squares', 'the amounts'), ('Right angles', 'each amount alone'), ('A few numbers', 'a penny each')],
        titles=['The observatory with a dome, a telescope and a wall with battlements, beside a telegram form with three empty boxes',
                'A flat line times 1.08, a slanted line times 0 and a parabola times -1.07 give a round roof',
                'A half circle with five dots. One parabola passes near the dots and is low at the shoulders, the other follows the circle but ends 0.29 above the ground',
                'Twelve equal arrows pull outwards from the rim of a circle, with a child at each. For one child the height above the middle and the distance to the right are drawn',
                'Three pictures of the wall with twelve dots and the sum of one, two and three waves. The squares left are 2.05, 0.71 and 0',
                'The wall with the sum of 3 waves and of 25 waves. Beside the jumps the sum rises above the wall in both',
                'The waves sin 3t and -sin t cross each other at the four places of looking, with the values 0, -1, 0, 1',
                'Six steps from a curve to a few numbers']),
    'vi': dict(
        form='ĐIỆN TÍN', rate='mỗi con số một xu', dome='mái vòm', wall='tường răng lược', shapes=('tấm ván 1', 'con dốc x', 'cái bát x²'), mix='hỗn hợp',
        true='mái vòm', five='tốt nhất ở năm chấm: 1,08 − 1,07x²', whole='tốt nhất trên cả bề rộng: 1,03 − 0,74x²', gap='hở 0,29',
        rest='Cộng lại, không kéo về đâu cả.', up='độ cao: sin t', right='sang phải: cos t', waves=['1 sóng', '2 sóng', '3 sóng'], left='tổng bình phương còn lại', many=['3 sóng', '25 sóng'], horn='cặp sừng', place='điểm đo t', height='chiều cao',
        quick='sóng nhanh sin 3t', slow='sóng chậm −sin t', turn=['0', '¼', '½', '¾', '1 vòng'],
        road=[('Đường cong', 'đo ở vài điểm'), ('Một cột', 'mỗi điểm một số'), ('Các hình', 'cũng là các cột'),
              ('Bình phương tối thiểu', 'cho các lượng'), ('Vuông góc', 'tìm riêng từng lượng'), ('Vài con số', 'mỗi số một xu')],
        titles=['Đài thiên văn có mái vòm, kính thiên văn và tường răng lược, bên cạnh tờ điện tín có ba ô trống',
                'Một đường ngang nhân 1,08, một đường xiên nhân 0 và một parabol nhân -1,07 cho một mái vòm',
                'Nửa đường tròn với năm chấm. Một parabol đi sát các chấm nhưng thấp ở hai vai, parabol kia theo sát đường tròn nhưng kết thúc cao hơn mặt đất 0,29',
                'Mười hai mũi tên bằng nhau kéo ra ngoài từ vành một đường tròn, mỗi mũi tên có một đứa trẻ. Với một đứa trẻ, độ cao so với tâm và khoảng cách sang phải được vẽ rõ',
                'Ba hình bức tường với mười hai chấm và tổng của một, hai và ba sóng. Bình phương còn lại là 2,05; 0,71 và 0',
                'Bức tường với tổng của 3 sóng và của 25 sóng. Cạnh bậc nhảy, tổng nào cũng vọt cao hơn tường',
                'Hai sóng sin 3t và -sin t gặp nhau ở bốn lần nhìn, với các giá trị 0, -1, 0, 1',
                'Sáu bước từ một đường cong đến vài con số']),
}


def house(t, num):
    s = Sheet(700, 340)
    s.rect(0, 300, 430, 14, '#9db97f')
    # the dome with its slit and the telescope
    s.path('M110 170A105 105 0 0 1 320 170Z', fill='#8fb0c9', stroke=INK, width=2)
    s.path('M232 67L262 77L240 170L214 170Z', fill='#25344a')
    s.line(226, 160, 262, 40, '#d8b24c', 13)
    s.line(256, 60, 262, 40, INK, 15)
    s.rect(110, 170, 210, 130, STONE, INK, 2)
    s.path('M195 300V252A20 20 0 0 1 235 252V300Z', fill='#8a5a2b', stroke=INK, width=1.5)
    # the wall in front, low on both sides
    for x0, n in ((14, 2), (320, 2)):
        pts, x = [(x0, 300)], x0
        for _ in range(n):
            pts += [(x, 226), (x + 24, 226), (x + 24, 250), (x + 48, 250)]
            x += 48
        s.poly(pts + [(x, 300)], '#c9bd9f', INK, 2)
    s.text(85, 92, t['dome'], at='end', bold=True)
    s.line(88, 90, 128, 106, GREY, 1.3)
    s.text(330, 200, t['wall'], at='start', bold=True, size=15)
    s.add(kit.cat(290, 300, .8, 1))
    # the form
    s.rect(482, 70, 206, 190, '#fff8dc', INK, 1.6, r=3)
    s.text(585, 104, t['form'], bold=True, size=19)
    s.line(498, 118, 672, 118, INK, 1.2)
    for i in range(3):
        s.rect(498 + i * 60, 140, 54, 46, '#fff', INK, 1.4, r=3)
        s.text(525 + i * 60, 171, '?', size=22, colour='#777')
    s.text(585, 222, t['rate'], size=14)
    return s


def shapes(t, num):
    s, w, h = Sheet(700, 270), 60, 82
    functions = (lambda x: 1, lambda x: x, lambda x: x * x, lambda x: FIVE[0] + FIVE[2] * x * x)
    amounts = (num(1.08), '0', f'(−{num(1.07)})')
    for i, (f, c) in enumerate(zip(functions, (BLUE, GREY, ORANGE, INK), strict=True)):
        x0, y0 = 84 + i * 177, 140
        s.line(x0 - w - 6, y0, x0 + w + 6, y0, GREY, 1.2)
        s.line(x0, y0 - 104, x0, y0 + (88 if i == 1 else 8), GREY, 1.2)
        s.curve([(x0 + k / 20 * w, y0 - f(k / 20) * h) for k in range(-20, 21)], c, 4)
        for x in PLACES:
            s.dot(x0 + x * w, y0 - f(x) * h, c, 4)
        s.text(x0, 24, t['shapes'][i] if i < 3 else t['mix'], size=16)
        if i < 3:
            s.text(x0, 256, '× ' + amounts[i], size=18, bold=True)
            s.text(x0 + 88, y0 + 6, '=' if i == 2 else '+', size=22, bold=True)
    return s


def roofs(t, num):
    s, x0, y0, u = Sheet(700, 400), 350, 350, 225
    s.line(60, y0, 640, y0, GREY, 1.5)
    for x in PLACES:
        s.line(x0 + x * u, y0, x0 + x * u, y0 + 6, GREY, 1.5)
        s.text(x0 + x * u, y0 + 24, num(x), '#555', size=14)
    s.text(630, y0 + 24, 'x', size=15, italic=True)
    dense = [k / 100 for k in range(-100, 101)]
    s.curve([(x0 + u * cos(a * pi / 100), y0 - u * sin(a * pi / 100)) for a in range(101)], INK, 5)
    s.curve([(x0 + u * x, y0 - u * (WHOLE[0] + WHOLE[2] * x * x)) for x in dense], BLUE, 3)
    s.curve([(x0 + u * x, y0 - u * (FIVE[0] + FIVE[2] * x * x)) for x in dense], ORANGE, 3)
    for x, h in zip(PLACES, HEIGHTS, strict=True):
        s.dot(x0 + x * u, y0 - h * u, INK, 6)
    end = WHOLE[0] + WHOLE[2]
    s.size(x0 + u + 16, y0 - end * u, x0 + u + 16, y0)
    s.text(x0 + u + 28, y0 - end * u / 2 + 5, t['gap'], at='start', size=15)
    for i, (c, word, w) in enumerate(((INK, t['true'], 5), (ORANGE, t['five'], 3), (BLUE, t['whole'], 3))):
        x, y = ((30, 24), (30, 48), (30, 72))[i]
        s.line(x, y - 5, x + 30, y - 5, c, w)
        s.text(x + 40, y, word, at='start', size=15)
    return s


def pulls(t, num):
    s, x0, y0, r = Sheet(700, 350), 230, 175, 88
    s.ring(x0, y0, r, r, INK, 5, '')
    s.ring(x0, y0, r - 9, r - 9, SAND, 3, '')
    for a in TIMES:
        c, d = cos(a), sin(a)
        s.arrow(x0 + (r + 14) * c, y0 - (r + 14) * d, x0 + (r + 62) * c, y0 - (r + 62) * d, ORANGE, 4)
        s.dot(x0 + (r + 10) * c, y0 - (r + 10) * d, BLUE, 8)
    # one child: the height above the middle and the distance to the right
    c, d = r * cos(TIMES[1]), r * sin(TIMES[1])
    s.line(x0 - r, y0, x0 + r, y0, GREY, 1.2)
    s.line(x0, y0, x0 + c, y0 - d, GREY, 1.2, '4 4')
    s.line(x0, y0, x0 + c, y0, INK, 5)
    s.line(x0 + c, y0, x0 + c, y0 - d, BLUE, 5)
    s.dot(x0, y0, INK, 6)
    for y, colour, word in ((120, BLUE, t['up']), (152, INK, t['right'])):
        s.line(420, y - 5, 450, y - 5, colour, 5)
        s.text(462, y, word, at='start', size=16)
    s.text(420, 212, t['rest'], at='start', bold=True, size=16)
    return s


def wall(s, x0, y0, w, h, amounts, colour=ORANGE, steps=240, dots=True):
    s.line(x0, y0, x0 + w, y0, GREY, 1.2)
    s.poly([(x0, y0), (x0, y0 - h), (x0 + w / 2, y0 - h), (x0 + w / 2, y0 + h), (x0 + w, y0 + h), (x0 + w, y0)], stroke=INK, width=1.6, closed=False)
    s.curve([(x0 + k / steps * w, y0 - h * battlement(amounts, 2 * pi * k / steps)) for k in range(steps + 1)], colour, 2.6)
    if dots:
        for a, v in zip(TIMES, WALL, strict=True):
            s.dot(x0 + a / (2 * pi) * w, y0 - h * v, BLUE, 4)


def walls(t, num):
    s = Sheet(700, 260)
    for i, (word, left) in enumerate(zip(t['waves'], (2.05, .71, 0), strict=True)):
        x0 = 24 + i * 228
        wall(s, x0, 125, 196, 60, {j: AMOUNT[j] for j in (1, 3, 5)[:i + 1]})
        s.text(x0 + 98, 28, word, bold=True)
        s.text(x0 + 98, 236, f"{t['left']}: {num(left)}", size=15)
    return s


def horns(t, num):
    s = Sheet(700, 310)
    for i, (word, n) in enumerate(zip(t['many'], (3, 25), strict=True)):
        x0 = 46 + i * 344
        wall(s, x0, 160, 290, 85, {j: LIMIT[j] for j in range(1, 2 * n, 2)}, steps=1200, dots=False)
        s.text(x0 + 145, 26, word, bold=True)
        s.line(x0, 160 - 85 * 1.18, x0 + 145, 160 - 85 * 1.18, GREY, 1.2, '4 4')
        s.text(x0 - (12 if i else 6), 160 - 85 * 1.18 + 2, num(1.18), at='end', size=14)
        s.text(x0 - 6, 160 - 85 + 8, 1, at='end', size=14)
        for x in ((24, 121) if i == 0 else (6, 139)):
            s.ring(x0 + x, 160 - 85 * 1.14, 13, 13, BLUE, 2, '')
        s.text(x0 + 72, 160 - 85 * 1.14 - 14, t['horn'], BLUE, size=15, bold=True)
    return s


def looks(t, num):
    s, x0, y0, w, h = Sheet(700, 300), 60, 140, 580, 85
    s.line(x0, y0, x0 + w, y0, GREY, 1.2)
    for k, word in enumerate(t['turn']):
        x = x0 + k * w / 4
        s.line(x, y0 - h - 10, x, y0 + h + 10, GREY, 1, '4 5')
        s.text(x, y0 + h + 30, word, '#555', size=15)
    for f, c in ((lambda a: -sin(a), BLUE), (lambda a: sin(3 * a), ORANGE)):
        s.curve([(x0 + k / 300 * w, y0 - h * f(2 * pi * k / 300)) for k in range(301)], c, 3)
    for k in range(4):
        s.dot(x0 + k * w / 4, y0 - h * sin(3 * k * pi / 2), INK, 8)
        dx, dy = ((-12, -10), (12, 20), (30, 20), (14, -8))[k]
        s.text(x0 + k * w / 4 + dx, y0 - h * sin(3 * k * pi / 2) + dy, ('0', '−1', '0', '1')[k], at='end' if k == 0 else 'start', bold=True)
    s.line(150, 286, 180, 286, ORANGE, 3)
    s.text(190, 291, t['quick'], at='start', size=15)
    s.line(400, 286, 430, 286, BLUE, 3)
    s.text(440, 291, t['slow'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (house, shapes, roofs, pulls, walls, horns, looks, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
