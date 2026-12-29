"""The seven pictures of A1 5.1, drawn from the keys in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import D1, D2, D3, D4, C, P, Q, R, U, V, W, steps

GREEN = '#398d76'
TEXT = {
    'en': dict(
        east='east', north='north', pin='brass pin', u='key u', v='key v', w='key w', turn='one turn', back='one turn back', home='home', the_same='the same place',
        one='One turn of w', two='One turn of u, then one of v', only='only c pushes north', idle='weight 0',
        net='p and q cover the lid', third='r = p + 2q', start='first', clear='first column cleared', end='second column cleared',
        lost='the third key: (4, 5, 5)', kept='the third key: (4, 5, 6)', free='no pivot', key='orange = pivot',
        road=[('Turn the keys', 'a combination'), ('Can the pin come home?', 'not all weights 0'), ('Only with no turns', 'independent: pack all'),
              ('Yes', 'dependent'), ('Look at the weights', 'which are not 0?'), ('Leave one of those', 'the others replace it')],
        titles=['A square lid with a pin in the middle and three arrows: u to the east, v to the north, w to the north-east',
                'Two lids. On the left one arrow w goes to (1, 1). On the right the arrows u and v go to the same place',
                'A triangle of three arrows: east, north, and back to the start',
                'The arrows a and b lie on one line to the east. The arrow c points north',
                'A slanted net made by p and q. The arrow r ends at a crossing of the net',
                'Two rows with three matrices each. In the first the last row becomes zero, in the second there are three pivots',
                'A map of the test: turn the keys, ask whether the pin comes home, and look at the weights']),
    'vi': dict(
        east='đông', north='bắc', pin='chốt đồng', u='chìa u', v='chìa v', w='chìa w', turn='một vòng', back='một vòng ngược', home='nhà', the_same='cùng một chỗ',
        one='Vặn w một vòng', two='Vặn u một vòng, rồi v một vòng', only='chỉ có c đẩy lên bắc', idle='hệ số 0',
        net='p và q phủ kín mặt hộp', third='r = p + 2q', start='lúc đầu', clear='khử xong cột thứ nhất', end='khử xong cột thứ hai',
        lost='chìa thứ ba: (4, 5, 5)', kept='chìa thứ ba: (4, 5, 6)', free='không có trụ', key='màu cam = phần tử trụ',
        road=[('Vặn các chìa', 'một tổ hợp'), ('Chốt về nhà được không?', 'không cùng hệ số 0'), ('Chỉ khi không vặn', 'độc lập: mang đủ'),
              ('Về được', 'phụ thuộc'), ('Nhìn các hệ số', 'số nào khác 0?'), ('Bỏ một chiếc như thế', 'chiếc khác làm thay')],
        titles=['Một mặt hộp vuông có cái chốt ở giữa và ba mũi tên: u sang đông, v lên bắc, w lên đông bắc',
                'Hai mặt hộp. Bên trái một mũi tên w đi đến (1, 1). Bên phải hai mũi tên u và v đi đến cùng chỗ ấy',
                'Tam giác gồm ba mũi tên: sang đông, lên bắc, rồi về chỗ xuất phát',
                'Hai mũi tên a và b nằm trên một đường sang đông. Mũi tên c chỉ lên bắc',
                'Tấm lưới nghiêng do p và q tạo ra. Mũi tên r kết thúc ở một mắt lưới',
                'Hai hàng, mỗi hàng ba ma trận. Ở hàng đầu dòng cuối thành toàn số không, ở hàng sau có ba phần tử trụ',
                'Sơ đồ phép thử: vặn các chìa, hỏi xem chốt có về nhà không, rồi nhìn các hệ số']),
}


def lid(s, x, y, unit, xs, ys):
    """A lid with squares. The square (xs[0], ys[1]) is at the corner (x, y). It returns the plane."""
    w, h = (xs[1] - xs[0]) * unit, (ys[1] - ys[0]) * unit
    s.rect(x - 12, y - 12, w + 24, h + 24, SAND, INK, r=8)
    s.rect(x, y, w, h, '#fff')
    for i in range(xs[1] - xs[0] + 1):
        s.line(x + i * unit, y, x + i * unit, y + h, PALE, 1)
    for j in range(int(ys[1] - ys[0]) + 1):
        s.line(x, y + h - j * unit, x + w, y + h - j * unit, PALE, 1)
    return Plane(x - xs[0] * unit, y + ys[1] * unit, unit)


def pin(s, p, x=0, y=0, faint=False):
    s.dot(*p(x, y), '#d8c48a' if faint else '#a8811f', 8)


def go(s, p, a, b, colour):
    s.arrow(*p(*a), *p(*b), colour, 4, head=14)


def lid_and_keys(t, num):
    s = Sheet(700, 370)
    p = lid(s, 160, 26, 80, (-2, 2), (-2, 2))
    for end, colour in ((U, BLUE), (V, ORANGE), (W, GREEN)):
        go(s, p, (0, 0), end, colour)
    pin(s, p)
    s.text(*p(.35, -.27), t['u'] + ' = (1, 0)', at='start', bold=True)
    s.text(*p(-.12, 1.14), t['v'] + ' = (0, 1)', bold=True)
    s.text(*p(1.05, .8), t['w'], at='start', bold=True)
    s.text(*p(1.05, .56), '= (1, 1)', at='start', bold=True)
    s.text(*p(-.17, -.07), t['pin'], at='end', size=15)
    s.arrow(570, 240, 630, 240, GREY, 1.5, head=8)
    s.arrow(570, 240, 570, 180, GREY, 1.5, head=8)
    s.text(602, 262, t['east'], size=15)
    s.text(570, 168, t['north'], size=15)
    return s


def two_ways(t, num):
    s = Sheet(700, 312)
    for x, words in ((36, t['one']), (424, t['two'])):
        s.text(x + 120, 24, words, bold=True)
        p = lid(s, x, 52, 60, (-2, 2), (-2, 2))
        pin(s, p, faint=True)
        if x == 36:
            go(s, p, (0, 0), W, GREEN)
            s.text(*p(.36, .66), 'w', size=18, bold=True)
        else:
            go(s, p, (0, 0), U, BLUE)
            go(s, p, U, W, ORANGE)
            s.text(*p(.5, -.34), 'u', size=18, bold=True)
            s.text(*p(1.22, .4), 'v', size=18, bold=True)
        pin(s, p, *W)
        s.text(*p(1, 1.24), '(1, 1)', bold=True)
    s.text(350, 172, '=', size=34, bold=True)
    s.text(350, 202, t['the_same'], size=15)
    return s


def round_trip(t, num):
    s = Sheet(700, 324)
    p = lid(s, 150, 24, 92, (-1, 2), (-1, 2))
    go(s, p, (0, 0), U, BLUE)
    go(s, p, U, W, ORANGE)
    go(s, p, W, (.07, .07), GREEN)
    pin(s, p)
    s.text(*p(.5, -.24), 'u', size=18, bold=True)
    s.text(*p(1.14, .45), 'v', size=18, bold=True)
    s.text(*p(.36, .6), '\u2212w', size=18, bold=True)
    s.text(*p(-.14, -.06), t['home'], at='end', bold=True)
    for y, colour, words in ((110, BLUE, f"1. u: {t['turn']}"), (145, ORANGE, f"2. v: {t['turn']}"), (180, GREEN, f"3. w: {t['back']}")):
        s.line(475, y - 5, 505, y - 5, colour, 5)
        s.text(515, y, words, at='start', size=15)
    return s


def idle_key(t, num):
    s = Sheet(700, 268)
    p = lid(s, 110, 24, 80, (-3, 3), (-1, 1.5))
    x, y = p(0, 0)
    s.arrow(x, y + 11, p(2, 0)[0], y + 11, ORANGE, 4, head=14)
    s.arrow(x, y, p(1, 0)[0], y, BLUE, 4, head=14)
    go(s, p, (0, 0), C, GREEN)
    pin(s, p)
    s.text(*p(.55, .12), 'a', size=18, bold=True)
    s.text(*p(1.5, -.42), 'b', size=18, bold=True)
    s.text(*p(-.17, .5), 'c', size=18, bold=True)
    s.text(*p(.16, .82), t['only'], at='start')
    s.text(350, 260, f"2a \u2212 b + 0c = 0     (c: {t['idle']})", size=15)
    return s


def net(t, num):
    s = Sheet(700, 410)
    p = lid(s, 132, 24, 34, (-6, 6), (-5, 5))
    for k in range(-12, 13):  # the lines m P + k Q and k P + m Q, cut at the edge of the lid
        for d, e in ((P, Q), (Q, P)):
            pts = [(k * e[0] + m / 20 * d[0], k * e[1] + m / 20 * d[1]) for m in range(-240, 241)]
            pts = [a for a in pts if -6 <= a[0] <= 6 and abs(a[1]) <= 5]
            if len(pts) > 1:
                s.line(*p(*pts[0]), *p(*pts[-1]), '#9db9dc' if d is P else '#ecc39c', 1.5)
    go(s, p, (0, 0), P, BLUE)
    go(s, p, P, (P[0] + Q[0], P[1] + Q[1]), ORANGE)
    go(s, p, (P[0] + Q[0], P[1] + Q[1]), R, ORANGE)
    go(s, p, (0, 0), Q, ORANGE)
    s.arrow(*p(0, 0), *p(*R), GREEN, 3, dash='8 6', head=14)
    pin(s, p)

    def tag(a, b, word):
        px, py = p(a, b)
        s.rect(px - 9, py - 13, 18, 20, '#fff', r=4, opacity=.9)
        s.text(px, py + 1, word, size=17, bold=True)
    tag(1.5, .1, 'p')
    tag(.0, 1.3, 'q')
    tag(3.1, 1.7, 'q')
    tag(4.1, 3.7, 'q')
    tag(4.6, 4.8, 'r')
    s.text(562, 80, t['third'], at='start', size=15, bold=True)
    s.text(336, 402, t['net'], size=15)
    return s


def elimination(t, num):
    s = Sheet(700, 420)
    for k, (third, head) in enumerate(((D3, t['lost']), (D4, t['kept']))):
        top = 50 + k * 194
        s.text(20, top - 26, head, at='start', bold=True)
        for n, m in enumerate(steps((D1, D2, third))):
            pivots = {(0, 0)} if n == 1 else {(0, 0), (1, 1)} | ({(2, 2)} if m[2][2] else set()) if n == 2 else set()

            def fill(i, j, pivots=pivots, n=n):
                return (ORANGE, .45) if (i, j) in pivots else (SAND, 1)
            x = 30 + n * 235
            s.matrix(x, top, [[num(float(v)) for v in row] for row in m], 50, 32, fill)
            if k == 1:
                s.text(x + 80, top + 138, (t['start'], t['clear'], t['end'])[n], size=14)
            if n:
                s.arrow(x - 60, top + 53, x - 18, top + 53, GREY, 2)
    s.text(670, 24, t['free'], at='end', size=14)
    s.line(636, 30, 636, 42, GREY, 1.5)
    s.text(670, 412, t['key'], at='end', size=14)
    return s


def road(t, num):
    s, r = Sheet(700, 306), t['road']

    def box(x, y, k, w=212):
        s.rect(x, y, w, 68, SAND, INK, r=9)
        s.text(x + w / 2, y + 29, r[k][0], bold=True)
        s.text(x + w / 2, y + 51, r[k][1], size=14)
    box(12, 118, 0, 176)
    box(236, 118, 1, 224)
    box(476, 20, 2)
    box(476, 118, 3)
    box(476, 222, 4)
    box(236, 222, 5, 200)
    s.arrow(190, 152, 232, 152, INK, 2)
    s.arrow(400, 114, 472, 60, INK, 2)
    s.arrow(462, 152, 474, 152, INK, 2)
    s.arrow(582, 188, 582, 219, INK, 2)
    s.arrow(474, 256, 440, 256, INK, 2)
    return s


def draw(lang, t, num):
    pictures = (lid_and_keys, two_ways, round_trip, idle_key, net, elimination, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
