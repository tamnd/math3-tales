"""The seven pictures of N2 8.4, calculated from the height of the country and from Kepler's equation."""
from math import cos, pi, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BOX, END, PLACE, angle, height, north, south

GREEN = '#398d76'
TEXT = {
    'en': dict(
        semi=', ', summit='summit 1600 m', hut='hut', oliver="Oliver's place", alice="Alice's place", west='western end', line='1400 m', eastaxis='east', northaxis='north',
        once='once', twice='twice', never='not at all', up='100 m east: 22.5 m up', down=['78.5 m south:', '22.5 m down'], ring='the line', high='at least 1413 m', low='at most 1376 m', climb='only up',
        sun='sun', time='time', angle='angle', orbit='the planet after equal times', back='it turns back', upright='it stands upright', cross='it crosses itself',
        q='Is the slope to the north 0?', no='no', yes='yes', qq='Is the slope to the east 0 too?', good=['Ask: how far north?', 'One answer near here', 'slope −Fx / Fy'],
        turned=['Ask: how far east?', 'One answer near here', 'slope −Fy / Fx'], none=['The theorem is silent', 'Look at the place itself,', 'for example at a pass'],
        titles=['A ring round the summit. An upright line meets it at (1, 0) and at (1, 1.73). Its western end is (0, 1)',
                'Left a frame with a flat piece of the ring and upright lines that meet it once, right a frame with the western end and upright lines that meet it twice or never',
                'A piece of the ring at (0.5, 0.211), an arrow to the east and an arrow to the south back to the line',
                'A box with the line in it. Upright arrows climb from the low lower edge to the high upper edge',
                'Left an ellipse with dots, far apart near the sun, in a dashed circle with the angle y at its middle, right a curve that climbs fast, slowly and fast again',
                'Three curves: a half ring, a cube root, two branches that cross',
                'A chart with two questions about the two slopes and three ends']),
    'vi': dict(
        semi='; ', summit='đỉnh 1600 m', hut='nhà gỗ', oliver='chỗ của Oliver', alice='chỗ của Alice', west='đầu phía tây', line='1400 m', eastaxis='đông', northaxis='bắc',
        once='một lần', twice='hai lần', never='không lần nào', up='100 m về đông: lên 22,5 m', down=['78,5 m về nam:', 'xuống 22,5 m'], ring='đường mức', high='ít nhất 1413 m', low='nhiều nhất 1376 m', climb='chỉ có lên',
        sun='mặt trời', time='thời gian', angle='góc', orbit='chín thời điểm cách đều', back='quay ngược lại', upright='dựng đứng', cross='tự cắt mình',
        q='Độ dốc về bắc có bằng 0 không?', no='khác 0', yes='bằng 0', qq='Độ dốc về đông cũng bằng 0?', good=['Hỏi: lên bắc bao nhiêu?', 'Quanh đây một câu trả lời', 'độ dốc −Fx / Fy'],
        turned=['Hỏi: đi đông bao nhiêu?', 'Quanh đây một câu trả lời', 'độ dốc −Fy / Fx'], none=['Định lý im lặng', 'Phải xem tận nơi,', 'chẳng hạn ở một cái đèo'],
        titles=['Cái vòng quanh đỉnh núi. Một đường thẳng đứng gặp nó tại (1; 0) và (1; 1,73). Đầu phía tây của nó là (0; 1)',
                'Bên trái khung có mẩu vòng nằm gần ngang và các đường thẳng đứng gặp nó một lần, bên phải khung có đầu phía tây, các đường thẳng đứng gặp nó hai lần hoặc không gặp',
                'Một mẩu vòng tại (0,5; 0,211), mũi tên về đông và mũi tên về nam trở lại đường mức',
                'Cái khung có đường mức bên trong. Các mũi tên thẳng đứng đi từ cạnh dưới thấp lên cạnh trên cao',
                'Bên trái một elip với các chấm, thưa ở gần mặt trời, trong một đường tròn nét đứt có góc y ở tâm, bên phải đường cong lên nhanh, rồi chậm, rồi lại nhanh',
                'Ba đường cong: nửa vòng, căn bậc ba, hai nhánh cắt nhau',
                'Sơ đồ với hai câu hỏi về hai độ dốc và ba kết cục']),
}


def eased(a, b, n=80):
    """Numbers from a to b, dense at both ends."""
    return [a + (b - a) * (1 - cos(pi * i / n)) / 2 for i in range(n + 1)]


def ring():
    xs = eased(1e-9, END - 1e-9)
    return [(x, south(x)) for x in xs] + [(x, north(x)) for x in reversed(xs)]


RING = ring()


def whole(t, num):
    s = Sheet(700, 452)
    p = s.plane(170, 402, 180, (0, 2), (0, 2), num=num, names=(t['eastaxis'], ''), step=1)
    s.text(170, 16, t['northaxis'], size=15)
    s.poly([p(*a) for a in RING], SAND, BLUE, 3.5, .8)
    s.line(*p(1, -.03), *p(1, 1.95), ORANGE, 2.5, '7 5')
    x, y = p(1, 1)
    s.path(f'M{x - 11} {y + 8}L{x} {y - 11}L{x + 11} {y + 8}z', INK, INK, 1)
    s.text(x + 18, y + 5, t['summit'], at='start', size=15)
    x, y = p(0, 0)
    s.path(f'M{x - 10} {y + 1}v-11l10 -9l10 9v11z', '#fff', INK, 2)
    s.text(x - 16, y - 8, t['hut'], at='end', size=15)
    semi = t['semi']
    for (a, b), word, dx, dy, at in (((1, 0), f'{t["oliver"]} (1{semi}0)', 14, 24, 'start'), ((1, sqrt(3)), f'{t["alice"]} (1{semi}{num(1.73)})', 14, -14, 'start'), ((0, 1), '', 0, 0, 'end')):
        s.dot(*p(a, b), ORANGE, 6.5)
        s.text(p(a, b)[0] + dx, p(a, b)[1] + dy, word, at=at, size=15, bold=True)
    s.text(p(0, 1)[0] - 24, p(0, 1)[1] - 14, t['west'], at='end', size=15, bold=True)
    s.text(p(0, 1)[0] - 24, p(0, 1)[1] + 22, f'(0{semi}1)', at='end', size=15)
    s.text(p(1.68, 1.5)[0], p(1.68, 1.5)[1], t['line'], BLUE, at='start', bold=True)
    return s


def frame(s, x0, y0, side, cx, cy, half):
    u = side / (2 * half)

    def q(x, y):
        return x0 + side / 2 + (x - cx) * u, y0 + side / 2 - (y - cy) * u
    s.rect(x0, y0, side, side, '#fff', INK, 3)
    return q


def frames(t, num):
    s = Sheet(700, 340)
    semi = t['semi']
    for x0, c, half in ((60, (1, 0), .3), (400, (0, 1), .3)):
        q = frame(s, x0, 44, 240, *c, half)
        n = 120
        if c[0]:
            pts = [(x, south(x)) for x in (c[0] - half + 2 * half * i / n for i in range(n + 1))]
        else:
            xs = [half * (i / n) ** 2 for i in range(n + 1)]
            pts = [(x, north(x)) for x in reversed(xs) if x > 0 and north(x) < 1 + half] + [(0, 1)] + [(x, south(x)) for x in xs if x > 0 and south(x) > 1 - half]
        for k in (-.2, -.1, .05, .2) if not c[0] else (-.2, -.1, .1, .2):
            x = c[0] + k
            s.line(*q(x, c[1] - half), *q(x, c[1] + half), GREY, 1.5, '4 4')
        s.curve([q(*a) for a in pts], BLUE, 4)
        for k in (-.2, -.1, .1, .2) if c[0] else (.05,):
            x = c[0] + k
            for y in ((south(x),) if c[0] else (south(x), north(x))):
                s.dot(*q(x, y), ORANGE, 5.5)
        s.dot(*q(*c), INK, 6)
        s.text(x0 + 120, 308, f'({c[0]}{semi}{c[1]})', bold=True)
        s.line(x0, 326, x0 + 240, 326, 'none', 0)
    s.text(180, 30, t['once'], ORANGE, bold=True)
    s.text(606, 30, t['twice'], ORANGE, bold=True, at='start' if t['semi'] == ', ' else 'middle')
    s.text(460, 30, t['never'], ORANGE, bold=True)
    return s


def back(t, num):
    s = Sheet(700, 372)
    u, x0, y0 = 2500, 170, 60

    def q(x, y):
        return x0 + (x - .47) * u, y0 - (y - .235) * u
    xs = [.452 + .17 * i / 60 for i in range(61)]
    s.curve([q(x, south(x)) for x in xs], BLUE, 4)
    a = PLACE
    b = (a[0] + .1, a[1])
    c = (b[0], a[1] - .0785)
    s.arrow(*q(*a), *q(*b), ORANGE, 4, head=14)
    s.arrow(*q(*b), *q(*c), GREEN, 4, head=14)
    s.dot(*q(*a), INK, 7)
    s.text(q(*a)[0] + 30, q(*a)[1] - 16, t['up'], ORANGE, bold=True, at='start')
    for i, word in enumerate(t['down']):
        s.text(q(*b)[0] + 16, q(*b)[1] + 86 + 22 * i, word, GREEN, bold=True, at='start')
    s.text(q(*a)[0] - 14, q(*a)[1] + 26, f'({num(.5)}{t["semi"]}{num(PLACE[1], 3)})', at='end', size=15)
    x = .462
    s.text(q(x, south(x))[0] + 20, q(x, south(x))[1] - 2, t['ring'], BLUE, bold=True, at='start')
    return s


def box(t, num):
    s = Sheet(700, 372)
    u, x0, y0 = 620, 170, 322
    a, b, c, d = BOX

    def q(x, y):
        return x0 + (x - a) * u, y0 - (y - c) * u
    s.rect(*q(a, d), (b - a) * u, (d - c) * u, '#fff', INK, 2)
    xs = [a + (b - a) * i / 60 for i in range(61)]
    s.poly([q(a, c)] + [q(x, south(x)) for x in xs] + [q(b, c)], BLUE, 'none', 0, .13)
    s.poly([q(a, d)] + [q(x, south(x)) for x in xs] + [q(b, d)], ORANGE, 'none', 0, .13)
    for k in (.34, .42, .5, .58, .66):
        s.arrow(*q(k, c + .008), *q(k, d - .008), GREY, 2)
    s.curve([q(x, south(x)) for x in xs], BLUE, 4)
    for k in (.34, .42, .5, .58, .66):
        s.dot(*q(k, south(k)), INK, 5.5)
    s.line(*q(a, d), *q(b, d), ORANGE, 5)
    s.line(*q(a, c), *q(b, c), BLUE, 5)
    s.text(q(.5, d)[0], q(.5, d)[1] - 14, t['high'], ORANGE, bold=True)
    s.text(q(.5, c)[0], q(.5, c)[1] + 42, t['low'], BLUE, bold=True)
    s.text(q(b, south(b))[0] + 14, q(b, south(b))[1] + 6, t['line'], BLUE, at='start', bold=True)
    s.text(q(b, .3)[0] + 14, q(b, .3)[1], t['climb'], GREY, at='start', size=15)
    for k in (.3, .5, .7):
        s.text(q(k, c)[0], q(k, c)[1] + 21, num(k), GREY, size=14)
    for k in (0, .2, .4):
        s.text(q(a, k)[0] - 10, q(a, k)[1] + 5, num(k), GREY, at='end', size=14)
    return s


def planet(t, num):
    s = Sheet(700, 340)
    cx, cy, r = 168, 190, 126
    s.ring(cx, cy, r, None, GREY, 1.5, '5 5')
    s.curve([(cx + r * cos(k * pi / 60), cy - r * sqrt(.75) * sin(k * pi / 60)) for k in range(121)], GREY, 2)
    for k in range(8):
        y = angle(k * pi / 4)
        s.dot(cx + r * cos(y), cy - r * sqrt(.75) * sin(y), BLUE, 7)
        s.text(cx + (r + 16) * cos(y), cy + 5 - (r + 16) * sin(y), k if k else ('0 = 8'), size=14, at='middle' if k else 'start')
    y = angle(pi / 4)
    x, top = cx + r * cos(y), cy - r * sin(y)
    s.line(x, cy - r * sqrt(.75) * sin(y), x, top, ORANGE, 2.5)
    s.line(cx, cy, cx + r, cy, GREY, 1.5)
    s.line(cx, cy, x, top, ORANGE, 2.5)
    s.arc(cx, cy, 30, 0, y * 180 / pi, ORANGE, 2.5)
    s.text(cx + 40 * cos(y / 2), cy - 40 * sin(y / 2), 'y', ORANGE, at='start', size=17, italic=True, bold=True)
    s.dot(cx, cy, INK, 4)
    s.dot(x, top, ORANGE, 4.5)
    s.dot(cx + r * .5, cy, '#e8b23a', 13)
    s.text(cx + r * .5, cy + 32, t['sun'], size=15)
    s.text(cx, 24, t['orbit'], bold=True)
    x0, y0, u = 418, 300, 38
    s.arrow(x0, y0, x0 + 6.28 * u + 26, y0, GREY, 1.5)
    s.arrow(x0, y0, x0, 32, GREY, 1.5)
    s.curve([(x0 + k * pi / 60 * u, y0 - angle(k * pi / 60) * u) for k in range(121)], BLUE, 3.5)
    s.line(x0, y0, x0 + 2 * pi * u, y0 - 2 * pi * u, PALE, 2, '6 4')
    for k in range(9):
        s.dot(x0 + k * pi / 4 * u, y0 - angle(k * pi / 4) * u, BLUE, 4.5)
    for k, word in ((1, 'π'), (2, '2π')):
        s.line(x0 + k * pi * u, y0, x0 + k * pi * u, y0 + 6, GREY, 1.5)
        s.line(x0 - 6, y0 - k * pi * u, x0, y0 - k * pi * u, GREY, 1.5)
        s.text(x0 + k * pi * u, y0 + 24, word, GREY, size=15)
        s.text(x0 - 12, y0 - k * pi * u + 5, word, GREY, at='end', size=15)
    s.text(x0 + 3.1 * u + 60, y0 + 24, t['time'], size=15)
    s.text(x0 + 12, 42, t['angle'], at='start', size=15)
    return s


def silent(t, num):
    s = Sheet(700, 270)
    for x0, word in ((122, t['back']), (350, t['upright']), (578, t['cross'])):
        s.rect(x0 - 96, 20, 192, 192, '#fff', GREY, 1.5)
        s.text(x0, 244, word, bold=True)
    u = 300
    xs = [.28 * (i / 60) ** 2 for i in range(1, 61)]
    pts = [(x, north(x)) for x in reversed(xs) if north(x) < 1.31] + [(0, 1)] + [(x, south(x)) for x in xs if south(x) > .69]
    s.curve([(122 + x * u, 116 - (y - 1) * u) for x, y in pts], BLUE, 4)
    s.curve([(350 + k ** 3 * 90 / 1, 116 - k * 90) for k in [i / 40 - 1 for i in range(81)]], BLUE, 4)
    # near the pass (-1, 1) the 1200 line is the line x + y = 0 and the ellipse x^2 - xy + y^2 = 3
    u = 150
    s.line(578 - 90, 116 - 90, 578 + 90, 116 + 90, BLUE, 4)
    ellipse = []
    for i in range(-60, 61):
        # the ellipse in the directions (1, 1) and (1, -1): a^2 + 3 b^2 = 6
        a = i / 60 * .85
        b = -sqrt((6 - a * a) / 3)
        ellipse.append(((a + b) / sqrt(2), (a - b) / sqrt(2)))
    assert all(abs(height(*c) - 1200) < 1e-9 for c in ellipse)
    s.curve([(578 + (x + 1) * u, 116 - (y - 1) * u) for x, y in ellipse if abs(x + 1) < .62 and abs(y - 1) < .62], BLUE, 4)
    for x0 in (122, 350, 578):
        s.dot(x0, 116, ORANGE, 7)
    return s


def chart(t, num):
    s = Sheet(700, 388)

    def card(x, y, w, h, words, fill='#fff', colour=INK):
        s.rect(x, y, w, h, fill, colour, 2, 10)
        for i, word in enumerate(words):
            s.text(x + w / 2, y + h / 2 + 6 + 23 * (i - (len(words) - 1) / 2), word, bold=i == 0, size=16 if i == 0 else 15)
    card(20, 24, 290, 64, [t['q']], SAND)
    card(20, 172, 290, 64, [t['qq']], SAND)
    card(420, 10, 264, 92, t['good'], '#fff', BLUE)
    card(420, 158, 264, 92, t['turned'], '#fff', BLUE)
    card(20, 288, 290, 92, t['none'], '#fff', ORANGE)
    s.arrow(312, 56, 416, 56, BLUE, 3)
    s.text(362, 44, t['no'], BLUE, bold=True)
    s.arrow(165, 90, 165, 168, ORANGE, 3)
    s.text(178, 134, t['yes'], ORANGE, at='start', bold=True)
    s.arrow(312, 204, 416, 204, BLUE, 3)
    s.text(362, 192, t['no'], BLUE, bold=True)
    s.arrow(165, 238, 165, 284, ORANGE, 3)
    s.text(178, 267, t['yes'], ORANGE, at='start', bold=True)
    return s


def draw(lang, t, num):
    for i, picture in enumerate((whole, frames, back, box, planet, silent, chart)):
        picture(t, num).save(f'{i + 1:02}', lang, t['titles'][i])


both(draw, TEXT)
