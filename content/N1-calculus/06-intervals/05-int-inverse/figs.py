"""The six pictures of N1 6.5, drawn from the path, the gorge and the mirror in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import cross, height, places

TEXT = {
    'en': dict(
        m='metres from the bridge', y='height (m)', hollow='hollow', hump='no jump', jump='with a jump', twice='twice', once='nothing twice', place='place', height='height', fold='fold: y = x', x='x', up='x²', root='√x',
        shout='shouts', ground='50 m to each side', path='the path', way='the way back', km='place (km)', kmy='place (km)', gap='gap', leap='jump', hm='height (m)', comma=',',
        road=[('Table', 'place, then height'), ('Backwards', 'height, then place'), ('No value twice', 'else no clear answer'),
              ('One piece, no jump', 'only up or only down'), ('The way back', 'then has no jump'), ('If a piece is missing', 'the way back can jump')]),
    'vi': dict(
        m='khoảng cách từ cây cầu (m)', y='độ cao (m)', hollow='chỗ trũng', hump='không nhảy bậc', jump='có nhảy bậc', twice='hai lần', once='không lặp lại', place='chỗ', height='độ cao', fold='nếp gấp: y = x', x='x', up='x²', root='√x',
        shout='độ cao gọi lên', ground='50 m về mỗi phía', path='con đường', way='chiều ngược lại', km='chỗ (km)', kmy='chỗ (km)', gap='khoảng trống', leap='nhảy bậc', hm='độ cao (m)', comma='',
        road=[('Cái bảng', 'chỗ trước, độ cao sau'), ('Đọc ngược', 'độ cao trước, chỗ sau'), ('Không lặp lại', 'mới có câu trả lời'),
              ('Liền, không nhảy', 'chỉ lên hoặc chỉ xuống'), ('Đường về', 'cũng không nhảy bậc'), ('Nếu thiếu một khúc', 'đường về có thể nhảy')]),
}
TEXT['en']['titles'] = ['The path with a level line at 1,000 metres. From it three arrows go down to 1,056, 1,550 and 2,120. A grey line stands at the hollow at 1,800 metres',
                        'Left: a hump that is cut twice by a level line. Right: a rising piece, a jump, and a falling piece that lies above',
                        'The curve of x squared and the curve of the square root, mirror images in the dashed line y = x. The points (1.2, 1.44) and (1.44, 1.2) are joined',
                        'The path between 2,020 and 2,220 metres. A stretch from 2,070 to 2,170 on the ground leads to the heights 993 and 1,009.2',
                        'Left: the second path, with a gap between 1 and 2 kilometres. Right: its inverse, with a jump at 1,000 metres',
                        'Six boxes from the table to the missing piece']
TEXT['vi']['titles'] = ['Con đường và đường nằm ngang ở 1000 mét. Từ đó ba mũi tên đi xuống 1056, 1550 và 2120. Vạch xám đứng ở chỗ trũng, 1800 mét',
                        'Bên trái: một cái gò bị đường nằm ngang cắt hai lần. Bên phải: một khúc đi lên, một bước nhảy, và một khúc đi xuống nằm cao hơn',
                        'Đường cong x bình phương và đường cong căn bậc hai, đối xứng qua đường nét đứt y = x. Hai điểm (1,2; 1,44) và (1,44; 1,2) được nối với nhau',
                        'Con đường từ 2020 đến 2220 mét. Quãng từ 2070 đến 2170 trên mặt đất dẫn đến hai độ cao 993 và 1009,2',
                        'Bên trái: con đường thứ hai, có khoảng trống giữa kilômét 1 và 2. Bên phải: hàm ngược, nhảy bậc ở 1000 mét',
                        'Sáu ô từ cái bảng đến khúc đường bị thiếu']


def big(t, n):
    """1,249.75 in English and 1249,75 in Vietnamese."""
    words = f'{n:,}'
    return words if t['comma'] else words.replace(',', '').replace('.', ',')


def frame(s, t, box, xs, ys, xname):
    """A small graph in the box (left, top, width, height). It returns the function from values to places."""
    (x0, y0, w, h), (a, b), (c, d) = box, (xs[0], xs[-1]), (ys[0], ys[-1])

    def at(x, y):
        return x0 + float(x - a) / float(b - a) * w, y0 + h - float(y - c) / float(d - c) * h
    for v in ys:
        s.line(*at(a, v), *at(b, v), PALE, 1)
        s.text(x0 - 8, at(a, v)[1] + 5, big(t, v), '#666', at='end', size=14)
    for v in xs:
        s.line(at(v, c)[0], y0 + h, at(v, c)[0], y0 + h + 5, GREY, 1.2)
        s.text(at(v, c)[0], y0 + h + 21, big(t, v), '#666', size=14)
    s.line(x0, y0 + h, x0 + w, y0 + h, GREY, 1.5)
    s.line(x0, y0 + h, x0, y0 - 8, GREY, 1.5)
    s.text(x0 + w / 2, y0 + h + 44, xname, size=15)
    return at


def missing(s, x, y):
    s.dot(x, y, '#fff', 6)
    s.ring(x, y, 6, colour=BLUE, width=2.5, dash='')


def three(t, num):
    s = Sheet(700, 372)
    at = frame(s, t, (80, 50, 590, 250), (0, 800, 1600, 2400, 3200), (800, 900, 1000, 1100, 1200, 1300), t['m'])
    s.line(at(1800, 0)[0], 50, at(1800, 0)[0], 300, GREY, 2)
    s.text(at(1800, 0)[0] + 8, 66, t['hollow'], '#666', at='start', size=15)
    s.curve([at(x, height(x)) for x in range(0, 3201, 25)], BLUE, 3)
    s.line(*at(0, 1000), *at(2120, 1000), ORANGE, 2.5)
    for x, dx in zip(places(1000), (0, -12, 0), strict=True):
        s.arrow(at(x, 0)[0], at(0, 1000)[1], at(x, 0)[0], 298, ORANGE, 2.5)
        s.dot(*at(x, 1000), INK, 6)
        s.text(at(x, 0)[0] + dx - 8, 288, big(t, round(float(x))), at='end', size=15, bold=True)
    s.text(20, 26, t['y'], at='start', size=15)
    return s


def humps(t, num):
    s = Sheet(700, 300)
    for x0, name in ((60, t['hump']), (400, t['jump'])):
        s.text(x0 + 120, 26, name, bold=True)
        s.line(x0, 250, x0 + 250, 250, GREY, 1.5)
        s.line(x0, 250, x0, 46, GREY, 1.5)
        s.text(x0 + 125, 278, t['place'], size=15)
        s.text(x0 + 8, 58, t['height'], at='start', size=15)
    s.curve([(80 + 210 * k / 40, 232 - 140 * (1 - (k / 20 - 1)**2) - 30 * k / 40) for k in range(41)], BLUE, 3.5)
    hits = []
    for a, b in ((0, 20), (22, 40)):
        for _ in range(40):
            m = (a + b) / 2
            y = 232 - 140 * (1 - (m / 20 - 1)**2) - 30 * m / 40
            a, b = (m, b) if (y > 118) == (b == 20 or b < 21) else (a, m)
        hits.append(80 + 210 * a / 40)
    s.line(60, 118, 310, 118, ORANGE, 2.5, '7 6')
    for x in hits:
        s.dot(x, 118, INK, 6)
    s.text(sum(hits) / 2, 140, t['twice'], ORANGE, bold=True)

    def at(x, y):
        return 410 + x * 110, 240 - y * 42
    s.line(*at(0, 0), *at(1, 1), BLUE, 3.5)
    s.line(*at(1, 4), *at(2, 3), BLUE, 3.5)
    s.dot(*at(1, 1), BLUE, 6)
    missing(s, *at(1, 4))
    s.line(at(1, 0)[0], at(0, 3.75)[1], at(1, 0)[0], at(0, 1.25)[1], GREY, 1.5, '4 4')
    s.text(at(1.12, 0)[0], at(0, 1.9)[1], t['once'], ORANGE, at='start', bold=True)
    return s


def mirror(t, num):
    s = Sheet(700, 440)

    def at(x, y):
        return 190 + x * 150, 390 - y * 150
    for v in (0, .5, 1, 1.5, 2):
        s.line(*at(v, 0), *at(v, 2.35), PALE, 1)
        s.line(*at(0, v), *at(2.35, v), PALE, 1)
        s.text(at(v, 0)[0], 411, num(v), '#666', size=14)
        if v:
            s.text(180, at(0, v)[1] + 5, num(v), '#666', at='end', size=14)
    s.line(*at(0, 0), *at(2.4, 0), GREY, 1.5)
    s.line(*at(0, 0), *at(0, 2.4), GREY, 1.5)
    s.line(*at(0, 0), *at(2.35, 2.35), INK, 1.8, '8 6')
    s.curve([at(k / 40, (k / 40)**2) for k in range(61)], BLUE, 3.5)
    s.curve([at((k / 40)**2, k / 40) for k in range(61)], ORANGE, 3.5)
    s.line(*at(1.2, 1.44), *at(1.44, 1.2), INK, 1.5, '3 4')
    s.dot(*at(1.2, 1.44), BLUE, 7)
    s.dot(*at(1.44, 1.2), ORANGE, 7)
    pair = '({}; {})' if not t['comma'] else '({}, {})'
    s.text(at(1.2, 0)[0] - 14, at(0, 1.44)[1] - 4, pair.format(num(1.2), num(1.44)), BLUE, at='end', size=15, bold=True)
    s.text(at(1.44, 0)[0] + 8, at(0, 1.2)[1] + 24, pair.format(num(1.44), num(1.2)), ORANGE, at='start', size=15, bold=True)
    s.text(at(1.5, 0)[0] - 10, at(0, 2.25)[1] + 6, t['up'], BLUE, at='end', size=20, bold=True)
    s.text(at(2.25, 0)[0] + 10, at(0, 1.5)[1] + 6, t['root'], ORANGE, at='start', size=20, bold=True)
    s.text(at(2.35, 0)[0] + 10, at(0, 2.35)[1] + 10, t['fold'], at='start', size=15)
    s.text(at(2.4, 0)[0] + 12, 395, 'x', italic=True)
    s.text(190, 22, 'y', italic=True)
    return s


def bet(t, num):
    s = Sheet(700, 392)
    at = frame(s, t, (110, 50, 500, 270), (2020, 2070, 2120, 2170, 2220), (980, 990, 1000, 1010, 1020), t['m'])
    low, high = height(2070), height(2170)
    (a, top), (b, bottom) = at(2070, high), at(2170, low)
    s.rect(a, 320 - 14, b - a, 14, ORANGE)
    s.rect(110, top, 14, bottom - top, ORANGE)
    s.curve([at(x, height(x)) for x in range(2020, 2221, 10)], BLUE, 3.5)
    for x, h in ((2070, low), (2170, high)):
        s.line(at(x, 0)[0], 306, *at(x, h), INK, 1.4, '5 4')
        s.arrow(*at(x, h), 126, at(0, h)[1], INK, 1.6)
        s.dot(*at(x, h), INK, 6)
        s.text(at(x, 0)[0] - 10, at(0, h)[1] - 10, f'{big(t, int(h) if h == int(h) else float(h))} m', at='end', size=15, bold=True)
    s.dot(*at(2120, 1000), ORANGE, 7)
    s.text((a + b) / 2, 298, t['ground'], ORANGE, size=15, bold=True)
    s.text(132, at(0, 1001.5)[1], t['shout'], ORANGE, at='start', size=15, bold=True)
    s.text(20, 26, t['y'], at='start', size=15)
    return s


def bridge(t, num):
    s = Sheet(700, 340)
    s.text(195, 24, t['path'], bold=True)
    at = frame(s, t, (75, 70, 235, 196), (0, 1, 2, 3), (900, 950, 1000, 1050, 1100), t['km'])
    s.text(20, 48, t['hm'], at='start', size=15)
    s.line(*at(0, 900), *at(1, 1000), BLUE, 3.5)
    s.line(*at(2, 1000), *at(3, 1100), BLUE, 3.5)
    s.line(*at(1, 1000), *at(2, 1000), GREY, 1.5, '4 5')
    missing(s, *at(1, 1000))
    s.dot(*at(2, 1000), BLUE, 6)
    s.text(at(1.65, 0)[0], at(0, 1000)[1] + 24, t['gap'], ORANGE, size=15, bold=True)
    s.text(545, 24, t['way'], bold=True)
    at = frame(s, t, (430, 70, 235, 196), (900, 950, 1000, 1050, 1100), (0, 1, 2, 3), t['hm'])
    s.text(395, 48, t['kmy'], at='start', size=15)
    s.line(*at(900, cross(900)), *at(1000, 1), BLUE, 3.5)
    s.line(*at(1000, cross(1000)), *at(1100, cross(1100)), BLUE, 3.5)
    s.line(*at(1000, 1), *at(1000, 2), GREY, 1.5, '4 5')
    missing(s, *at(1000, 1))
    s.dot(*at(1000, 2), BLUE, 6)
    s.text(at(1000, 0)[0] + 12, at(0, 1.5)[1] + 5, t['leap'], ORANGE, at='start', size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


PICTURES = [three, humps, mirror, bet, bridge, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
