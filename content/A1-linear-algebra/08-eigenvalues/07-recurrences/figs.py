"""Pictures of A1 8.7: six months of rabbits, doubling against adding, one turn of the machine, quotients, two farms and the road."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import PHI, F, farm, run

TEXT = {
    'en': dict(months=['March', 'April', 'May', 'June', 'July', 'August'], pairs=['1 pair', '1 pair', '2 pairs', '3 pairs', '5 pairs', '8 pairs'],
               young='a young pair', grown='a grown pair', month='month', number='pairs', double='doubling', add='this month + last month',
               this='this month', last='last month', before='before', after='after one turn', top='the sum: 3 + 2', copy='the old top',
               quotient='each month divided by the month before', edmund="Edmund's farm", other="the neighbour's farm", line='line of (φ, 1)',
               road=[('Recurrence', 'this month + last month'), ('Two in one arrow', 'the rule is a matrix'), ('Eigenvalues φ and ψ', 'even growth, small hops'),
                     ('A formula', 'month 100 in one step'), ('In the long run', 'only φ is left')],
               titles=['Six months of rabbits, one row for each month', 'Doubling and adding from month 1 to month 8',
                       'The arrow of month 4 becomes the arrow of month 5', 'The quotients jump to and fro across the golden ratio',
                       'The points of two farms come close to one line', 'The road from the recurrence to the formula']),
    'vi': dict(months=['tháng Ba', 'tháng Tư', 'tháng Năm', 'tháng Sáu', 'tháng Bảy', 'tháng Tám'], pairs=['1 đôi', '1 đôi', '2 đôi', '3 đôi', '5 đôi', '8 đôi'],
               young='một đôi non', grown='một đôi trưởng thành', month='tháng thứ', number='số đôi', double='gấp đôi', add='tháng này + tháng trước',
               this='tháng này', last='tháng trước', before='lúc đầu', after='sau một vòng', top='tổng: 3 + 2', copy='số trên lúc trước',
               quotient='mỗi tháng chia cho tháng liền trước', edmund='trại của bác Edmund', other='trại của ông hàng xóm', line='đường thẳng của (φ; 1)',
               road=[('Hệ thức truy hồi', 'tháng này + tháng trước'), ('Hai số, một mũi tên', 'hệ thức thành ma trận'), ('Trị riêng φ và ψ', 'tăng đều, nhảy nhỏ'),
                     ('Công thức', 'đi thẳng đến tháng 100'), ('Về lâu dài', 'chỉ còn lại φ')],
               titles=['Sáu tháng của đàn thỏ, mỗi tháng một hàng', 'Gấp đôi và cộng, từ tháng thứ 1 đến tháng thứ 8',
                       'Mũi tên của tháng thứ 4 thành mũi tên của tháng thứ 5', 'Các thương số nhảy qua nhảy lại hai bên tỷ lệ vàng',
                       'Các điểm của hai trại thỏ kéo về gần một đường thẳng', 'Con đường từ hệ thức truy hồi đến công thức']),
}


def rabbit(s, x, y, grown):
    """One rabbit that stands on the line y and stands for a pair."""
    k, fill = (1, '#a9825c') if grown else (.62, '#e3cfae')
    s.add(f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="{1.4 / k:.2f}" fill="{fill}">'
          '<ellipse cx="12" cy="-33" rx="4" ry="13" transform="rotate(-12 12 -33)"/><ellipse cx="19" cy="-33" rx="4" ry="13" transform="rotate(10 19 -33)"/>'
          '<ellipse cx="-3" cy="-13" rx="18" ry="13"/><circle cx="15" cy="-19" r="9"/><circle cx="-22" cy="-14" r="5" fill="#fff"/>'
          f'<circle cx="18" cy="-21" r="1.4" fill="{INK}"/></g>')


def months(t, num):
    s = Sheet(700, 420)
    for i, (young, grown) in enumerate(farm(6)):
        y = 58 + 56 * i
        s.line(150, y, 598, y, '#d8d8d8', 1.2)
        s.text(132, y - 8, f'{i + 1}. {t["months"][i]}', at='end', bold=True)
        for j in range(grown + young):
            rabbit(s, 182 + 55 * j, y, j < grown)
        s.text(612, y - 8, t['pairs'][i], at='start')
    rabbit(s, 170, 410, False)
    s.text(196, 404, t['young'], at='start')
    rabbit(s, 380, 410, True)
    s.text(414, 404, t['grown'], at='start')
    return s


def two_rules(t, num):
    s = Sheet(700, 360)
    x0, y0, u, v = 80, 310, 62, 2
    for j in range(0, 129, 32):
        s.line(x0, y0 - v * j, x0 + 8.4 * u, y0 - v * j, '#e6e6e6', 1)
        s.text(x0 - 10, y0 - v * j + 5, num(j), GREY, at='end', size=14)
    s.line(x0, y0, x0 + 8.4 * u, y0, GREY, 1.5)
    s.line(x0, y0, x0, y0 - 270, GREY, 1.5)
    s.text(x0, 28, t['number'])
    for k in range(1, 9):
        s.text(x0 + u * k, y0 + 21, num(k), GREY, size=14)
    s.text(x0 + 8.4 * u + 8, y0 + 21, t['month'], at='start', size=15)
    for values, colour in (([2 ** (k - 1) for k in range(1, 9)], GREY), (F[1:9], ORANGE)):
        pts = [(x0 + u * k, y0 - v * a) for k, a in enumerate(values, 1)]
        s.curve(pts, colour, 2)
        for x, y in pts:
            s.dot(x, y, colour, 5)
        s.text(pts[-1][0] + 12, pts[-1][1] + 5, num(values[-1]), at='start', bold=True)
    s.text(x0 + 6.6 * u, y0 - v * 82, t['double'], at='end', bold=True)
    s.text(694, y0 - v * 43, t['add'], at='end', bold=True)
    return s


def handle(t, num):
    s = Sheet(700, 250)
    for x, top, low, word in ((190, 3, 2, 'before'), (430, 5, 3, 'after')):
        for y, value, blue in ((62, top, True), (142, low, False)):
            s.rect(x, y, 80, 60, BLUE if blue else SAND, INK, r=8, opacity=.2 if blue else 1)
            s.text(x + 40, y + 39, num(value), bold=True, size=24)
        s.text(x + 40, 40, t[word], bold=True)
    s.text(176, 98, t['this'], at='end')
    s.text(176, 178, t['last'], at='end')
    s.text(524, 98, t['top'], at='start')
    s.text(524, 178, t['copy'], at='start')
    s.arrow(276, 86, 424, 86, ORANGE, 3)
    s.arrow(276, 166, 424, 104, ORANGE, 3)
    s.arrow(276, 98, 424, 170, BLUE, 3)
    s.text(350, 226, '(3, 2)  →  (5, 3)' if num(.5) == '0.5' else '(3; 2)  →  (5; 3)', bold=True, size=18)
    return s


def quotients(t, num):
    s = Sheet(700, 356)
    x0, u = 80, 62

    def at(k, q):
        return x0 + u * k, 300 - 210 * (q - .9)

    s.line(x0, 300, x0 + 9.3 * u, 300, GREY, 1.5)
    s.line(x0, 300, x0, 52, GREY, 1.5)
    for q in (1, 1.5, 2):
        s.line(x0 - 5, at(0, q)[1], x0 + 5, at(0, q)[1], GREY, 1.5)
        s.text(x0 - 12, at(0, q)[1] + 5, num(q), GREY, at='end', size=14)
    s.text(24, 34, t['quotient'], at='start')
    s.line(*at(0, PHI), *at(9.3, PHI), BLUE, 2, '7 5')
    s.text(at(9.3, PHI)[0] + 8, at(9, PHI)[1] + 5, 'φ', bold=True, size=19, at='start')
    pts = [at(k, F[k] / F[k - 1]) for k in range(2, 10)]
    s.curve(pts, ORANGE, 1.5)
    for k, (x, y) in enumerate(pts, 2):
        s.dot(x, y, ORANGE, 6)
        s.text(x, 321, num(k), GREY, size=14)
        s.text(x - (30 if k == 2 else 0), y + (5 if k == 2 else -14 if k % 2 else 25), f'{num(F[k])}:{num(F[k - 1])}', size=14)
    s.text(x0 + 9.3 * u, 344, t['month'], at='end', size=15)
    return s


def farms(t, num):
    s = Sheet(700, 430)
    p = s.plane(66, 372, 45, xs=(0, 12), ys=(0, 7), names=('', t['last']), num=num)
    s.text(690, 420, t['this'], at='end', size=15)
    s.line(*p(0, 0), *p(12, 12 / PHI), GREY, 2, '7 5')
    s.text(p(10.4, 0)[0], p(0, 7.25)[1], t['line'], at='end')
    other = run(1, 1, 1, 3, 5)
    for values, colour in ((F[1:7], BLUE), (other, ORANGE)):
        pairs = list(zip(values[1:], values, strict=False))
        for a, b in pairs:
            s.dot(*p(a, b), colour, 7)
    for i, (word, colour) in enumerate((('edmund', BLUE), ('other', ORANGE))):
        s.rect(384, 262 + 30 * i, 262, 26, '#fff')
        s.dot(400, 275 + 30 * i, colour, 7)
        s.text(424, 280 + 30 * i, t[word], at='start', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = months, two_rules, handle, quotients, farms, road
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
