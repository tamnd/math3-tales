"""Pictures of the tale "Compare the Hangers"."""
from math import exp

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import WHEEL, crowd, parcel, poisson, rare, sold, wheel

TEXT = {
    'en': dict(crates=('LAWS', 'HANGERS'), notice='1 cheese', field='field with the number', left='left side, 15 times as high', weight='weight at t = 1/2', mean='mean 2.41', nail='at 0 all have the height 1',
               laws=['tubas', 'wheel', 'always 1'], visitors='{} visitors', limit='limit', tubas='tubas sold in a day', chance='chance', day='day {}', parcel='parcel', shows='hanger at t = 1: {}',
               road=[('Two crates', 'tables or curves'), ('The hanger', 'the mean of weights'), ('One nail', 'at 0 each is 1'), ('Near hangers', 'give near laws'), ('1 + c/n', 'to the power n'), ('One way only', 'the parcel')],
               titles=['A cart with a heavy crate and a light crate, and the market master with a cheese', 'The five weights 1, 1, 1, 1.65 and 7.39', 'Three curves that meet at the height 1 above 0',
                       'The hangers for 4, 10 and 100 visitors and their limit', 'Bars for 0 to 6 tubas, for 10 and 100 visitors and in the limit', 'The parcel on three days, and the hanger at t = 1', 'The road of this tale']),
    'vi': dict(crates=('PHÂN PHỐI', 'MÓC ÁO'), notice='1 bánh phô mai', field='phần ghi số', left='bên trái, cao gấp 15 lần', weight='trọng lượng tại t = 1/2', mean='trung bình 2,41', nail='ở số 0, tất cả cao bằng 1',
               laws=['kèn tuba', 'vòng quay', 'luôn bằng 1'], visitors='{} khách', limit='giới hạn', tubas='số kèn tuba bán được trong một ngày', chance='xác suất', day='ngày thứ {}', parcel='bưu kiện', shows='móc áo tại t = 1: {}',
               road=[('Hai chiếc thùng', 'bảng số hay đường cong'), ('Móc áo', 'trung bình trọng lượng'), ('Chung một chiếc đinh', 'ở số 0 đều bằng 1'), ('Móc áo gần nhau', 'thì phân phối gần nhau'), ('1 + c/n', 'lũy thừa n'), ('Chỉ một chiều', 'chiếc bưu kiện')],
               titles=['Chiếc xe chở một thùng nặng, một thùng nhẹ, và ông quản chợ với bánh phô mai', 'Năm trọng lượng 1, 1, 1, 1,65 và 7,39', 'Ba đường cong gặp nhau ở độ cao 1 phía trên số 0',
                       'Móc áo khi có 4, 10 và 100 khách, cùng giới hạn', 'Các cột cho 0 đến 6 cây kèn, với 10 khách, 100 khách và ở giới hạn', 'Bưu kiện trong ba ngày và móc áo tại t = 1', 'Con đường của câu chuyện này']),
}


def master(x, y, s=1.0, look=1):
    """The market master, with the chalk behind his ear."""
    man = kit.person(('edmund', dict(coat='#6d5a43', hair='#4a4038', h=134)), x, y, s, look)
    chalk = f'<g transform="translate({x} {y}) scale({s * look} {s})"><line x1="-15" y1="-120" x2="0" y2="-128" stroke="#8a8a8a" stroke-width="5" stroke-linecap="round"/><line x1="-15" y1="-120" x2="0" y2="-128" stroke="#fff" stroke-width="3" stroke-linecap="round"/></g>'
    return man + chalk


def tuba(x, y, s=1.0):
    """A tuba that stands at (x, y)."""
    return (f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="#c79a3a" stroke-linecap="round"><path d="M0 -14C-26 -14 -30 -30 -30 -56C-30 -84 14 -84 14 -58L14 -40C14 -22 -14 -22 -14 -40L-14 -60" stroke-width="8"/>'
            '<path d="M0 -14C24 -14 30 -30 30 -60L30 -86" stroke-width="13"/><path d="M8 -112C16 -100 22 -92 24 -84L36 -84C38 -92 44 -100 52 -112Z" fill="#c79a3a" stroke-width="3"/></g>')


def coat_hanger(x, y, s=1.0, colour=INK):
    return f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{colour}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><path d="M-7 -10C-8 -22 10 -22 8 -10C7 -4 0 -4 0 4L-34 24L34 24L0 4"/></g>'


def crate(s, x, y, w, h, words, notice, low=0):
    s.rect(x, y, w, h, '#c9a26b', INK, 2, r=3)
    for k in (1, 2):
        s.line(x, y + k * h / 3, x + w, y + k * h / 3, '#8f6d3f', 1.5)
    s.rect(x + w / 2 - 58, y + h / 2 - 17 + low, 116, 32, '#fffdf4', INK, r=3)
    s.text(x + w / 2, y + h / 2 + 5 + low, words, bold=True, size=17)
    s.rect(x + w - 128, y + 8, 120, 24, '#f6edc9', GREY, r=2)
    s.text(x + w - 68, y + 25, notice, size=14)


def crates(t, num):
    s = Sheet(700, 290)
    s.rect(20, 258, 660, 6, '#cbbf9f')
    crate(s, 60, 60, 260, 150, t['crates'][0], t['notice'])
    s.rect(44, 210, 296, 12, '#8f6d3f', INK, r=3)
    s.line(340, 214, 392, 190, '#8f6d3f', 7)
    for x in (110, 270):
        s.ring(x, 242, 28, 28, '#5d4a30', 7)
        s.dot(x, 242, INK, 5)
    s.path('M66 258q44 -13 88 0zM226 258q44 -13 88 0z', fill='#cbbf9f')
    crate(s, 400, 166, 140, 92, t['crates'][1], t['notice'], 17)
    s.add(coat_hanger(462, 142, 1), master(600, 258, 1.05, -1))
    s.add(f'<path d="M540 178a28 14 0 0 1 56 0v12h-56z" fill="{SAND}" stroke="{INK}" stroke-width="1.5"/><circle cx="556" cy="182" r="3" fill="#cbb27a"/><circle cx="578" cy="177" r="3.5" fill="#cbb27a"/>', tuba(652, 258, .62))
    return s


def scale(t, num):
    s = Sheet(700, 310)
    x0, y0, step, v = 150, 236, 92, 26
    s.line(110, y0, 620, y0, INK, 2)
    for i, x in enumerate(WHEEL):
        w = exp(x / 2)
        s.rect(x0 + i * step - 28, y0 - w * v, 56, w * v, ORANGE if x else BLUE, r=3, opacity=.65)
        s.text(x0 + i * step, y0 - w * v + (24 if x == 1 else -9), num(round(w, 2)), bold=True)
        s.text(x0 + i * step, y0 + 24, x, bold=True)
    s.line(110, y0 - 2.4076 * v, 620, y0 - 2.4076 * v, INK, 2, '7 5')
    s.text(112, y0 - 2.4076 * v - 10, t['mean'], at='start', bold=True)
    s.text(112, 30, t['weight'], at='start', size=15)
    s.text(334, y0 + 52, t['field'], size=15)
    return s


def axes(s, t, num, X, Y, tops, unit=.5):
    s.line(X(-1.08), Y(0), X(1.12), Y(0), INK, 2)
    s.line(X(0), Y(0), X(0), Y(tops[-1]) - 16, PALE, 2)
    for k in range(-2, 3):
        s.line(X(k * unit), Y(0), X(k * unit), Y(0) + 6, INK, 1.5)
        s.text(X(k * unit), Y(0) + 23, num(k * unit), size=15)
    s.text(X(1.12) + 12, Y(0) + 5, 't', italic=True)
    for h in tops:
        s.text(X(-1.08) - 8, Y(h) + 5, h, at='end', size=15)
        s.line(X(-1.08), Y(h), X(1.1), Y(h), PALE, 1)


def nail(t, num):
    s = Sheet(700, 370)
    X, Y = (lambda x: 310 + 220 * x), (lambda y: 318 - 60 * y)
    axes(s, t, num, X, Y, (1, 2, 3, 4))
    for f, colour, words, stop in ((rare, INK, t['laws'][0], .54), (wheel, ORANGE, t['laws'][1], .698), (exp, BLUE, t['laws'][2], 1.05)):
        pts = [(X(-1 + (stop + 1) * i / 80), Y(f(-1 + (stop + 1) * i / 80))) for i in range(81)]
        s.curve(pts, colour, 3)
        x, y = pts[-1]
        dx = {INK: -12, ORANGE: 10, BLUE: 10}[colour]
        s.text(x + dx, y + (0 if colour == INK else 4), words, colour, at='end' if colour == INK else 'start', bold=True)
    s.dot(X(0), Y(1), INK, 7)
    s.text(X(-.96), Y(2) + 24, t['nail'], at='start', size=15)
    s.arrow(X(-.3), Y(2) + 32, X(0) - 10, Y(1) - 8, GREY, 2, head=8)
    return s


def nearer(t, num):
    s = Sheet(700, 400)
    X, Y = (lambda x: 290 + 200 * x), (lambda y: 348 - 9.6 * y)
    axes(s, t, num, X, Y, (10, 20, 30))
    for n, colour in ((4, GREY), (10, BLUE), (100, ORANGE)):
        s.path('M' + 'L'.join(f'{X(-1 + i / 60):.1f} {Y(crowd(n, -1 + i / 60)):.1f}' for i in range(121)), stroke=colour, width=2.5)
        s.text(X(1) + 10, Y(crowd(n, 1)) + (12 if n == 100 else 5), t['visitors'].format(n), colour, at='start', bold=True)
    s.path('M' + 'L'.join(f'{X(-1 + i / 60):.1f} {Y(rare(-1 + i / 60)):.1f}' for i in range(121)), stroke=INK, width=3)
    s.text(X(1) + 10, Y(rare(1)) - 4, t['limit'], at='start', bold=True)
    s.dot(X(0), Y(1), INK, 6)
    U, V = (lambda x: 262 + 150 * x), (lambda y: 232 - 144 * y)
    s.rect(70, 64, 204, 180, '#fff', GREY, 1.5, r=5)
    for h in (.28, 1):
        s.line(U(-1), V(h), U(0), V(h), PALE, 1)
        s.text(U(-1) - 5, V(h) + 5, num(h), at='end', size=13)
    for n, colour in ((4, GREY), (10, BLUE), (100, ORANGE), (0, INK)):
        s.path('M' + 'L'.join(f'{U(-i / 60):.1f} {V(crowd(n, -i / 60) if n else rare(-i / 60)):.1f}' for i in range(61)), stroke=colour, width=2)
    s.text(172, 54, t['left'], size=14, bold=True)
    return s


def tubas(t, num):
    s = Sheet(700, 330)
    x0, y0, step, v = 100, 268, 86, 660
    for h in (.1, .2, .3):
        s.line(66, y0 - h * v, 690, y0 - h * v, PALE, 1)
        s.text(58, y0 - h * v + 5, num(h), at='end', size=15)
    s.line(66, y0, 690, y0, INK, 2)
    laws = ((lambda k: float(sold(10, k)), BLUE, .75), (lambda k: float(sold(100, k)), ORANGE, .75), (poisson, INK, .8))
    for k in range(7):
        for j, (f, colour, depth) in enumerate(laws):
            s.rect(x0 + k * step + (j - 1) * 23 - 10.5, y0 - f(k) * v, 21, f(k) * v, colour, r=2, opacity=depth)
        s.text(x0 + k * step, y0 + 22, k)
    s.text(380, y0 + 48, t['tubas'], size=15)
    s.text(20, 36, t['chance'], at='start', size=15)
    for j, (words, colour) in enumerate(((t['visitors'].format(10), BLUE), (t['visitors'].format(100), ORANGE), (t['limit'], INK))):
        s.rect(500, 72 + 28 * j, 20, 16, colour, r=2, opacity=.8)
        s.text(530, 86 + 28 * j, words, at='start', bold=True)
    return s


def post(t, num):
    s = Sheet(700, 330)
    for i, n in enumerate((2, 5, 10)):
        x0, y0, u, v = 40 + i * 226, 238, 16, 170
        s.line(x0 - 14, y0, x0 + 182, y0, INK, 2)
        s.rect(x0 - 8, y0 - (1 - 1 / n) * v, 16, (1 - 1 / n) * v, BLUE, r=2, opacity=.7)
        s.rect(x0 + n * u - 8, y0 - v / n, 16, v / n, ORANGE, r=2, opacity=.85)
        s.text(x0, y0 + 22, 0)
        s.text(x0 + n * u, y0 + 22, n)
        s.text(x0 + 6, y0 - (1 - 1 / n) * v - 9, num(1 - 1 / n), size=15)
        s.text(x0 + n * u, y0 - v / n - 9, num(1 / n), size=15)
        s.text(x0 + 84, 34, t['day'].format(n), bold=True)
        s.rect(x0 - 14, 276, 200, 34, SAND, INK, r=6)
        s.text(x0 + 86, 298, t['shows'].format(num(round(parcel(n, 1), 1))), size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (crates, scale, nail, nearer, tubas, post, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
