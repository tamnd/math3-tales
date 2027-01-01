"""The six pictures of N2 5.1, drawn from the cabin, the cold and the spring in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import GRAD, HERE, MOVE, RATE, TIMES, place, spring, warmth

GREEN, SNOW, ROCK = '#398d76', '#eaf1f6', '#dfe4d6'
KEEPER = ('clara', dict(coat='#3f6f63', hair='#b9b2a4'))
TEXT = {
    'en': dict(
        window='at the window', masts='on the masts', east='east', north='north', unit='unit: 100 metres', station='lower station', degrees='degrees', minute='min',
        clock='clock', place='place', warm='cold', box=['one minute', 'more'], out=['thermometer', 'per minute'], times='multiply', add='add',
        grad=['gradient', '10 times as long'], one='cabin 1', two='cabin 2', line='degrees here',
        walks=['to the east', 'to the north-east', 'to the north'], spring='spring', thermo='thermometer', way='t', both=['(t, 0), (0, t)', '(t, t)'],
        road=[('Two machines', 'clock, place, cold'), ('One way', 'multiply'), ('All ways', 'add'),
              ('Two arrows', 'gradient · velocity'), ('Take care 1', 'slopes from this place'), ('Take care 2', 'a flat board must fit')],
        titles=['A cable over a slope with four masts. The thermometers on them show 12, 11.9, 11.4 and 10.0 degrees. In the cabin Oliver sits in front of Alice and Abel. Below stands the keeper with her book',
                'A map with grey lines of equal cold and the path of the cabin with four dots at (0, 0), (1, 0.75), (2, 3) and (3, 6.75)',
                'One minute more goes two ways to the thermometer: two hundred metres east with minus 0.3 and six hundred metres north with minus 0.2. The sum is minus 1.8',
                'A map near (2, 3). The gradient points down to the left. The velocity of cabin 1 goes up, the velocity of cabin 2 touches the line of 11.4 degrees',
                'On the left three walks from the spring. On the right the thermometer: 12 on two walks, and a line that falls from 12 to 11.5 on the third',
                'Six steps: two machines, one way, all ways, two arrows, and two places to take care']),
    'vi': dict(
        window='ở cửa sổ', masts='trên các cột', east='đông', north='bắc', unit='đơn vị: 100 mét', station='ga dưới', degrees='độ', minute='phút',
        clock='đồng hồ', place='vị trí', warm='nhiệt độ', box=['thêm', 'một phút'], out=['nhiệt kế', 'mỗi phút'], times='nhân', add='cộng',
        grad=['gradient', 'vẽ dài gấp 10 lần'], one='cabin 1', two='cabin 2', line='độ ở đây',
        walks=['về phía đông', 'về đông bắc', 'về phía bắc'], spring='mạch nước', thermo='nhiệt kế', way='t', both=['(t; 0), (0; t)', '(t; t)'],
        road=[('Hai cỗ máy', 'thời gian, chỗ, độ'), ('Một đường', 'nhân'), ('Mọi đường', 'cộng'),
              ('Hai mũi tên', 'gradient · vận tốc'), ('Cẩn thận 1', 'độ dốc tại chỗ này'), ('Cẩn thận 2', 'tấm ván phải áp sát')],
        titles=['Đường cáp trên sườn núi có bốn cột. Nhiệt kế trên cột chỉ 12; 11,9; 11,4 và 10,0 độ. Trong cabin, Oliver ngồi trước Alice và giáo sư Abel. Phía dưới là bác giữ cáp cầm cuốn sổ',
                'Bản đồ với các đường xám, trên mỗi đường nhiệt độ như nhau, và đường đi của cabin với bốn chấm (0; 0), (1; 0,75), (2; 3) và (3; 6,75)',
                'Thêm một phút, có hai đường đến nhiệt kế: hai trăm mét về phía đông với âm 0,3 và sáu trăm mét về phía bắc với âm 0,2. Tổng là âm 1,8',
                'Bản đồ gần điểm (2; 3). Gradient chỉ xuống bên trái. Vận tốc của cabin 1 đi lên, vận tốc của cabin 2 tiếp xúc với đường 11,4 độ',
                'Bên trái là ba đường đi từ mạch nước. Bên phải là nhiệt kế: hai đường giữ 12 độ, đường thứ ba giảm từ 12 xuống 11,5',
                'Sáu bước: hai cỗ máy, một đường, mọi đường, hai mũi tên, và hai chỗ phải cẩn thận']),
}


def scene(t, num):
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, SNOW)
    s.poly([(0, 330), (0, 296), (150, 282), (330, 236), (520, 168), (700, 78), (700, 330)], ROCK)
    s.poly([(590, 133), (640, 108), (700, 78), (700, 120), (655, 122), (625, 142)], '#fff')
    masts = [(135, 283), (295, 246), (390, 215), (660, 99)]
    tops = [(x, y - 118) for x, y in masts]
    s.curve([(20, 184), *tops, (700, -42)], INK, 2.5)
    for (x, y), when in zip(masts, TIMES, strict=True):
        s.line(x, y, x, y - 118, '#7a6a55', 6)
        s.line(x - 12, y - 118, x + 12, y - 118, '#7a6a55', 6)
        s.rect(x - 25, y - 72, 50, 26, '#fff', INK, 1.5, 5)
        s.text(x, y - 53, num(warmth(*place(when)), 1) if when else num(12), bold=True)
    # the cabin hangs between the third and the fourth mast
    x = 502
    y = tops[2][1] + (tops[3][1] - tops[2][1]) * (x - tops[2][0]) / (tops[3][0] - tops[2][0])
    s.line(x, y, x, y + 16, INK, 4)
    s.rect(x - 70, y + 16, 140, 88, '#fff', INK, 2.5, 12)
    s.add(f'<svg x="{x - 68}" y="{y + 18}" width="136" height="60" viewBox="0 0 136 60">',
          kit.person('abel', 26, 104, .68), kit.person('alice', 62, 78, .68), kit.person('oliver', 98, 86, .68), '</svg>')
    s.rect(x - 70, y + 76, 140, 28, BLUE, INK, 2.5, 6)
    s.text(x, y + 96, '1', '#fff', size=17, bold=True)
    s.rect(x + 76, y + 30, 46, 28, '#fff', ORANGE, 2.5, 5)
    s.text(x + 99, y + 50, num(11), bold=True)
    s.arrow(x + 99, y + 62, x + 99, y + 88, ORANGE, 3)
    s.add(kit.person(KEEPER, 62, 312, .9, 1, -20))
    s.rect(88, 246, 24, 18, '#fff', INK, 1.5, 2)
    s.rect(215, 290, 26, 20, '#fff', INK, 1.5, 4)
    s.text(250, 306, t['masts'], at='start')
    s.rect(420, 290, 26, 20, '#fff', ORANGE, 2.5, 4)
    s.text(455, 306, t['window'], at='start')
    return s


def isotherm(p, product, xs, ys):
    pts = []
    n = 120
    for i in range(n + 1):
        x = xs[0] + (xs[1] - xs[0]) * i / n
        if x > 0 and ys[0] <= product / x <= ys[1]:
            pts.append(p(x, product / x))
    return pts


def chart(t, num):
    s = Sheet(700, 470)
    p = s.plane(150, 420, 50, (0, 7), (0, 7), num=num, names=(t['east'], t['north']))
    for deg in (11.4, 11, 10, 9, 8):
        pts = isotherm(p, (12 - deg) * 10, (.1, 7), (0, 7))
        s.curve(pts, GREY, 1.8)
        x, y = pts[-1]
        s.text(x + 8, y + 5, num(deg) + '°', at='start', size=15)
    s.curve([p(*map(float, place(k / 50))) for k in range(77)], BLUE, 3)
    for when, (dx, dy, at) in zip(TIMES, ((-12, -16, 'end'), (14, 6, 'start'), (14, 6, 'start'), (14, 2, 'start')), strict=True):
        x, y = p(*map(float, place(when)))
        s.dot(x, y, ORANGE, 7)
        if when:
            s.rect(x + dx - 3, y + dy - 15, 66 if when != 1 else 50, 20, '#fff', opacity=.85)
        s.text(x + dx, y + dy, num(when) + ' ' + t['minute'], at=at, size=15, bold=True)
    s.text(150, 462, t['station'], size=14)
    s.text(590, 462, t['unit'], size=14)
    s.text(590, 330, '12 − xy/10', size=17, italic=True)
    return s


def flow(t, num):
    s = Sheet(700, 300)
    s.rect(14, 112, 130, 76, SAND, INK, 2, 9)
    for i, words in enumerate(t['box']):
        s.text(79, 144 + 24 * i, words, bold=True)
    for k, (name, colour) in enumerate((('east', BLUE), ('north', ORANGE))):
        y = 62 + 176 * k
        s.rect(262, y - 32, 140, 64, '#fff', colour, 2.5, 9)
        s.text(332, y - 6, t[name], bold=True)
        s.text(332, y + 18, f'{num(MOVE[k] * 100)} m', size=15)
        s.arrow(148, 138 + 24 * k, 258, y + (12 if k == 0 else -12), colour, 3)
        s.arrow(406, y + (12 if k == 0 else -12), 540, 121 + 27 * k, colour, 3)
        s.text(184, y + (22 if k == 0 else -12), num(MOVE[k]), size=19, bold=True)
        s.text(492, y + (20 if k == 0 else -10), '· ' + num(GRAD[k], 1), size=19, bold=True)
    s.rect(544, 72, 142, 156, SAND, INK, 2, 9)
    s.text(615, 96, t['out'][0], bold=True)
    for k, colour in enumerate((BLUE, ORANGE)):
        s.text(640, 127 + 27 * k, num(MOVE[k] * GRAD[k], 1), colour, at='end', size=19, bold=True)
    s.line(580, 163, 650, 163, INK, 2)
    s.text(640, 188, num(RATE, 1) + '°', at='end', size=21, bold=True)
    s.text(615, 215, t['out'][1], size=15)
    s.text(332, 146, t['times'] + ' →', size=15)
    s.text(332, 168, t['add'] + ' ↓', size=15)
    return s


def arrows(t, num):
    s = Sheet(700, 500)
    p = s.plane(240, 460, 46, (0, 7), (0, 9), num=num, names=(t['east'], t['north']))
    pts = isotherm(p, 6, (.3, 7), (0, 9))
    s.curve(pts, GREY, 2.2)
    s.text(pts[-1][0] + 8, pts[-1][1] - 8, f'{num(11.4)}°', size=16)
    x, y = HERE
    at = p(x, y)
    g = p(x + 10 * float(GRAD[0]), y + 10 * float(GRAD[1]))
    s.arrow(*at, *p(x + MOVE[0], y + MOVE[1]), BLUE, 4, head=15)
    s.arrow(*at, *p(x + 2, y - 3), GREEN, 4, head=15)
    s.arrow(*at, *g, ORANGE, 4, head=15)
    s.dot(*at, INK, 7)
    s.text(at[0] + 14, at[1] + 2, f"(2{';' if t['east'] == 'đông' else ','} 3)", at='start', size=16, bold=True)
    s.text(p(4, 9)[0] + 12, p(4, 9)[1] + 10, f"{t['one']}: {num(RATE, 1)}", at='start', size=17, bold=True)
    s.text(p(4, 0)[0] + 12, p(4, 0)[1] - 22, f"{t['two']}: {num(0)}", at='start', size=17, bold=True)
    s.text(g[0] - 14, g[1] - 2, t['grad'][0], at='end', size=17, bold=True)
    s.text(g[0] - 14, g[1] + 20, t['grad'][1], at='end', size=15)
    return s


def meadow(t, num):
    s = Sheet(700, 330)
    x0, y0, u = 60, 262, 190
    for dx, dy, colour in ((1, 0, BLUE), (1, 1, ORANGE), (0, 1, GREEN)):
        s.arrow(x0, y0, x0 + u * dx, y0 - u * dy, colour, 4, head=15)
    s.dot(x0, y0, INK, 8)
    s.text(x0 - 30, y0 + 32, t['spring'], at='start')
    s.text(x0 + u, y0 + 32, t['walks'][0], size=15)
    s.text(x0 + u + 6, y0 - u - 12, t['walks'][1], size=15)
    s.text(x0 - 40, y0 - u - 12, t['walks'][2], at='start', size=15)
    top = 262 - 190

    def q(a, deg):
        return 420 + 210 * a, 262 - 190 * (float(deg) - 11.5) / .5
    for deg in (12, 11.75, 11.5):
        a, b = q(0, deg)
        if deg != 11.5:
            s.line(a, b, a + 210, b, PALE, 1)
        s.text(a - 8, b + 5, num(deg), at='end', size=14)
    s.arrow(420, 262, 420, top - 22, GREY, 1.5, head=8)
    s.arrow(420, 262, 655, 262, GREY, 1.5, head=8)
    s.line(*q(0, 12), *q(1, 12), BLUE, 7)
    s.line(*q(0, 12), *q(1, 12), GREEN, 3)
    s.curve([q(k / 10, spring(k, k) if k == 0 else 12 - k / 20) for k in range(11)], ORANGE, 4)
    s.text(420, top - 30, t['thermo'], size=15, bold=True)
    s.text(420, 282, '0', size=14)
    s.text(630, 282, '1', size=14)
    s.text(668, 267, t['way'], size=17, italic=True)
    s.text(q(.62, 0)[0], top - 12, t['both'][0], size=16, italic=True)
    s.text(q(.4, 0)[0], 205, t['both'][1], size=16, italic=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((scene, chart, flow, arrows, meadow, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
