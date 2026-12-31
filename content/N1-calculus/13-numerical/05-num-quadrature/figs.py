"""The seven pictures of N1 13.5. The flow, the planks and the laths come from sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import flow, start

WATER, WOOD, LATH = '#9cc4e4', '#c98a4b', '#2f7a4d'
TEXT = {
    'en': dict(
        flow='flow (barrels an hour)', time='hours after noon', area='the water of one hour', planks=['1 plank: 750', '2 planks: 708.3', '4 planks: 697.0'], more=['56.9 too much', '15.2 too much', '3.9 too much'], gaps=['1 plank', '2 planks', '4 planks'], area2=['area 56.9', 'area 15.2', 'area 3.9'],
        plank='plank', lath='lath', sag='33.3 lower', nails=['1,000', '800', '666.7', '571.4', '500'], mean='on average two thirds of it, 22.2', left='−1', right='1', minus='below 0', plus='above 0', cubic='x³', steep='the flow', rises='starts straight up', away='wrong here',
        road=[('Five readings', 'nails on a curve'), ('Planks', 'straight, 697.0'), ('Laths', 'bent, 693.25'), ('Twice the pieces', 'error divided by 4'), ('Twice the pieces', 'error divided by 16'), ('A steep place', 'or a corner'), ('Both gains are lost', 'closer nails there')],
        titles=['A falling curve through five points at the hours 1 to 2. The area below it is shaded',
                'Three small pictures of the same falling curve, below one straight plank, two planks and four planks',
                'Three rows of low hills. The first row has one hill, the second two lower ones, the third four much lower ones',
                'Three nails, a straight plank from the first to the last and a lath that sags through the middle one',
                'The curve of x cubed from minus 1 to 1. The area on the left below zero is as big as the one on the right above zero',
                'A root curve that rises steeply from 0, and a parabola through three of its points that lies below it at the start',
                'From five readings two ways, planks and laths, with the gains 4 and 16. A lower way leads to a steep place where both gains are lost']),
    'vi': dict(
        flow='lưu lượng (thùng mỗi giờ)', time='số giờ sau buổi trưa', area='lượng nước của một giờ', planks=['1 tấm ván: 750', '2 tấm ván: 708,3', '4 tấm ván: 697,0'], more=['dôi ra 56,9', 'dôi ra 15,2', 'dôi ra 3,9'], gaps=['1 tấm ván', '2 tấm ván', '4 tấm ván'], area2=['diện tích 56,9', 'diện tích 15,2', 'diện tích 3,9'],
        plank='ván', lath='nan', sag='thấp hơn 33,3', nails=['1000', '800', '666,7', '571,4', '500'], mean='trung bình hai phần ba số ấy, 22,2', left='−1', right='1', minus='dưới 0', plus='trên 0', cubic='x³', steep='lưu lượng', rises='lúc đầu dựng đứng', away='sai ở đây',
        road=[('Năm lần đo', 'đinh trên đường cong'), ('Ván', 'thẳng, 697,0'), ('Nan', 'cong, 693,25'), ('Gấp đôi số đoạn', 'sai số giảm 4 lần'), ('Gấp đôi số đoạn', 'sai số giảm 16 lần'), ('Chỗ dốc đứng', 'hoặc chỗ gãy'), ('Cả hai ngả hết lợi', 'đóng đinh dày hơn ở đó')],
        titles=['Một đường cong đi xuống qua năm điểm từ giờ thứ 1 đến giờ thứ 2. Phần diện tích ở dưới được tô màu',
                'Ba hình nhỏ của cùng một đường cong đi xuống, nằm dưới một tấm ván, hai tấm ván và bốn tấm ván',
                'Ba hàng đồi thấp. Hàng đầu có một quả đồi, hàng thứ hai có hai quả thấp hơn, hàng thứ ba có bốn quả thấp hơn nhiều',
                'Ba cái đinh, một tấm ván thẳng từ đinh đầu đến đinh cuối và một thanh nan võng xuống qua đinh giữa',
                'Đường cong x mũ ba từ trừ 1 đến 1. Diện tích dưới 0 ở bên trái lớn bằng diện tích trên 0 ở bên phải',
                'Một đường căn vọt lên từ 0, và một parabol qua ba điểm trên đường ấy, lúc đầu nằm thấp hơn',
                'Từ năm lần đo có hai ngả, ván và nan, sai số giảm 4 lần và 16 lần. Một ngả dưới dẫn đến chỗ dốc đứng, nơi cả hai ngả đều hết lợi']),
}


def q(t):
    return float(1000 / t)


def under(s, at, a, b, fill, opacity=.6):
    pts = [at(a + (b - a) * k / 60, q(a + (b - a) * k / 60)) for k in range(61)]
    s.poly([at(a, 0), *pts, at(b, 0)], fill=fill, opacity=opacity)


def readings(t, num):
    s = Sheet(700, 370)

    def at(x, y):
        return 90 + (x - .9) * 460, 310 - y * .25
    s.text(20, 24, t['flow'], at='start', size=15)
    under(s, at, 1, 2, WATER)
    for y in (200, 400, 600, 800, 1000):
        s.line(*at(.9, y), *at(2.1, y), PALE, 1)
        s.text(80, at(0, y)[1] + 5, y if y < 1000 else t['nails'][0], '#555', at='end', size=14)
    s.line(*at(.9, 0), *at(2.12, 0), INK, 1.8)
    s.line(*at(.9, 0), *at(.9, 1080), GREY, 1.4)
    s.curve([at(1 + k / 60, q(1 + k / 60)) for k in range(61)], BLUE, 3.5)
    for k in range(4, 9):
        x = k / 4
        s.line(*at(x, 0), *at(x, float(flow(x))), INK, 1.2, '4 4')
        s.dot(*at(x, float(flow(x))), ORANGE, 7)
        s.text(at(x, 0)[0], 331, num(x), '#555', size=14)
        s.text(at(x, 0)[0] + 9, at(0, q(x))[1] - 12, t['nails'][k - 4], at='start', size=15, bold=True)
    s.text(at(1.5, 0)[0], 357, t['time'], size=15)
    s.rect(at(1.5, 0)[0] - 100, 232, 200, 28, '#fff', opacity=.85)
    s.text(at(1.5, 0)[0], 252, t['area'], size=15)
    return s


def planks(t, num):
    s = Sheet(700, 326)
    for i, n in enumerate((1, 2, 4)):
        x0 = 26 + 228 * i

        def at(x, y, x0=x0):
            return x0 + (x - 1) * 194, 262 - y * .2
        nodes = [1 + k / n for k in range(n + 1)]
        s.poly([at(1, 0), *[at(x, q(x)) for x in nodes], at(2, 0)], fill=ORANGE, opacity=.55)
        s.poly([at(1, 0), *[at(1 + k / 60, q(1 + k / 60)) for k in range(61)], at(2, 0)], fill='#fff')
        under(s, at, 1, 2, WATER)
        s.curve([at(1 + k / 60, q(1 + k / 60)) for k in range(61)], BLUE, 2.5)
        s.line(*at(1, 0), *at(2, 0), INK, 1.8)
        for x in nodes:
            s.line(*at(x, 0), *at(x, q(x)), INK, 1.2)
        s.curve([at(x, q(x)) for x in nodes], WOOD, 4.5)
        for x in nodes:
            s.dot(*at(x, q(x)), INK, 4)
        s.text(x0 + 97, 30, t['planks'][i], bold=True)
        s.text(x0 + 97, 300, t['more'][i], size=15)
        for x in (1, 2):
            s.text(at(x, 0)[0], 281, x, '#555', size=14)
    return s


def gaps(t, num):
    s = Sheet(700, 330)
    x0, w, tall = 160, 390, 1.3
    base = 140
    for i, n in enumerate((1, 2, 4)):
        s.line(x0, base, x0 + w, base, INK, 1.6)
        for k in range(n):
            a, b = 1 + k / n, 1 + (k + 1) / n
            pts = []
            for j in range(41):
                x = a + (b - a) * j / 40
                chord = q(a) + (q(b) - q(a)) * j / 40
                pts.append((x0 + (x - 1) * w, base - tall * (chord - q(x))))
            s.poly(pts, fill=ORANGE, opacity=.6, stroke=ORANGE, width=1.5)
        s.text(20, base - 6, t['gaps'][i], at='start', bold=True)
        s.text(x0 + w + 18, base - 6, t['area2'][i], at='start', size=15)
        for k in range(n + 1):
            s.line(x0 + w * k / n, base - 5, x0 + w * k / n, base + 6, INK, 1.6)
        base += 80
    s.text(x0, base - 80 + 26, 1, '#555', size=14)
    s.text(x0 + w, base - 80 + 26, 2, '#555', size=14)
    s.text(x0 + w / 2, base - 80 + 26, t['time'], size=15)
    return s


def lath(t, num):
    s = Sheet(700, 370)

    def at(x, y):
        return 90 + (x - 1) * 1000, 300 - (y - 600) * .55
    left, mid, right = q(1), q(1.25), q(1.5)

    def bent(x):
        u = (x - 1.25) / .25
        return mid + (right - left) / 2 * u + ((left + right) / 2 - mid) * u * u

    pts = [at(1 + k / 80, bent(1 + k / 80)) for k in range(41)]
    s.poly([*pts, at(1.5, right), at(1, left)], fill=ORANGE, opacity=.35)
    s.line(*at(1, left), *at(1.5, right), WOOD, 7)
    s.curve(pts, LATH, 5)
    for x, y in ((1, left), (1.25, mid), (1.5, right)):
        s.line(at(x, 0)[0], at(0, y)[1] + 8, at(x, 0)[0], 318, GREY, 1.3, '4 4')
        s.dot(*at(x, y), INK, 7)
        s.text(at(x, 0)[0], 340, num(x), '#555', size=14)
    s.text(at(1, 0)[0] + 16, at(0, left)[1] - 6, t['nails'][0], at='start', bold=True)
    s.text(at(1.25, 0)[0] - 12, at(0, mid)[1] + 22, t['nails'][1], at='end', bold=True)
    s.text(at(1.5, 0)[0] + 14, at(0, right)[1] + 6, t['nails'][2], at='start', bold=True)
    s.line(*at(1.25, mid), *at(1.25, 833.33), INK, 3)
    s.line(at(1.25, 0)[0] + 4, at(0, 818)[1], 406, 122, GREY, 1.3)
    s.text(410, 114, t['sag'], at='start', bold=True, size=15)
    s.text(410, 136, t['mean'], at='start', size=15)
    s.text(at(1.11, 0)[0] + 12, at(0, 945)[1] - 4, t['plank'], at='start', size=15, bold=True)
    s.text(at(1.40, 0)[0] - 14, at(0, bent(1.4))[1] + 26, t['lath'], LATH, at='end', size=15, bold=True)
    s.text(350, 362, t['time'], size=15)
    return s


def seesaw(t, num):
    s = Sheet(700, 340)

    def at(x, y):
        return 350 + x * 210, 170 - y * 125
    for a, b, colour in ((-1, 0, ORANGE), (0, 1, BLUE)):
        s.poly([at(a, 0), *[at(a + (b - a) * k / 40, (a + (b - a) * k / 40)**3) for k in range(41)], at(b, 0)], fill=colour, opacity=.35)
    s.line(*at(-1.25, 0), *at(1.25, 0), INK, 1.8)
    s.curve([at(-1.06 + 2.12 * k / 80, (-1.06 + 2.12 * k / 80)**3) for k in range(81)], BLUE, 3.5)
    for x in (-1, 0, 1):
        s.dot(*at(x, x**3), INK, 7)
    s.text(at(-1, -1)[0] - 14, at(-1, -1)[1] + 5, t['left'], at='end', bold=True)
    s.text(at(1, 1)[0] + 14, at(1, 1)[1] + 5, t['right'], at='start', bold=True)
    s.text(350, 152, '0', bold=True)
    s.text(at(-.55, 0)[0], 158, t['minus'], size=15)
    s.text(at(.55, 0)[0], 192, t['plus'], size=15)
    s.text(at(.78, .78**3)[0] - 12, at(.8, .8**3)[1] - 14, t['cubic'], BLUE, at='end', bold=True, size=18)
    return s


def steep(t, num):
    s = Sheet(700, 360)

    def at(x, y):
        return 100 + x * 500, 300 - y * .25
    s.text(20, 24, t['flow'], at='start', size=15)
    for y in (250, 500, 750, 1000):
        s.line(*at(0, y), *at(1.05, y), PALE, 1)
        s.text(90, at(0, y)[1] + 5, y if y < 1000 else t['nails'][0], '#555', at='end', size=14)
    m = start(.5)

    def bent(x):
        u = (x - .5) / .5
        return m + 500 * u + (500 - m) * u * u
    xs = [(k / 80)**2 for k in range(81)]
    s.poly([*[at(x, start(x)) for x in xs], *[at(x, bent(x)) for x in reversed(xs)]], fill=ORANGE, opacity=.45)
    s.line(*at(0, 0), *at(1.08, 0), INK, 1.8)
    s.line(*at(0, 0), *at(0, 1060), GREY, 1.4)
    s.curve([at(x, start(x)) for x in xs], BLUE, 3.5)
    s.curve([at(k / 60, bent(k / 60)) for k in range(61)], LATH, 4)
    for x in (0, .5, 1):
        s.dot(*at(x, start(x)), INK, 7)
        s.text(at(x, 0)[0], 322, num(x), '#555', size=14)
    s.text(350, 348, t['time'], size=15)
    s.text(at(.33, 0)[0], at(0, start(.33))[1] - 22, t['steep'], BLUE, at='end', size=15, bold=True)
    s.text(at(.31, 0)[0], at(0, bent(.31))[1] + 32, t['lath'], LATH, at='start', size=15, bold=True)
    s.text(at(.4, 0)[0], 262, t['away'], at='start', size=15)
    s.line(at(.4, 0)[0] - 6, 257, at(.1, 0)[0], at(0, 260)[1], GREY, 1.3)
    s.line(at(.52, 0)[0], 246, at(.72, 0)[0], at(0, (bent(.72) + start(.72)) / 2)[1], GREY, 1.3)
    s.text(116, 58, t['rises'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 344)
    spots = ((6, 74, 172), (240, 14, 178), (240, 134, 178), (504, 14, 188), (504, 134, 188), (240, 254, 178), (480, 254, 212))
    for i, ((title, line), (x, y, w)) in enumerate(zip(t['road'], spots, strict=True)):
        s.rect(x, y, w, 68, SAND if i == 0 else '#fff', ORANGE if i > 4 else INK, 2.2 if i > 4 else 1.5, r=9)
        s.text(x + w / 2, y + 29, title, bold=True, size=15)
        s.text(x + w / 2, y + 51, line, size=14)
    s.arrow(182, 96, 236, 58, INK, 2)
    s.arrow(182, 122, 236, 160, INK, 2)
    s.arrow(92, 146, 236, 284, INK, 2)
    s.arrow(422, 48, 500, 48, INK, 2)
    s.arrow(422, 168, 500, 168, INK, 2)
    s.arrow(422, 288, 476, 288, INK, 2)
    return s


PICTURES = [readings, planks, gaps, lath, seesaw, steep, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
