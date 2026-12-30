"""The nine pictures of A1 14.2, drawn from the numbers of the tale."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import AGAINST, FIVE, INVENTED, LEAVES, NONE, WATER, centred, corr, cov

LEAF = '#4f8a4c'
TEXT = {
    'en': dict(
        leaf='Leaf', width='width', length='length', scale='1 cm', x='leaf width (cm)', y='leaf length (cm)', av='averages: 4 and 5', plus='same side of both averages: +', minus='different sides: −', invented='an invented leaf', named=['Leaf 4: longer', 'Leaf 5: broader'],
        four=['Rise together', 'One rises, one falls', 'No trend', 'A bend'], cov='covariance', f=['Sepal length', 'Sepal width', 'Petal length', 'Petal width'],
        short=['width', 'length'], turned='centred table on its side', table='centred table', products='sums of products', s='divided by 4: S',
        neg='negative', pos='positive', big='width + length', small='width − length', var='variance', smallest='Leaf 1', largest='Leaf 5',
        cm='width in cm', mm='width in mm', r='correlation', water='cups of water in a week', one='one feature', two='another feature', pp='product positive', pm='product negative', pz='product 0', grow='growth (cm)', weeks=['1 week', '2 weeks', '3 weeks', '4 weeks', '5 weeks'],
        road=[('Centre', 'minus the average'), ('Multiply', 'same side: plus'), ('Covariance', 'sum over n − 1'), ('Matrix S', 'all the pairs'), ('Correlation', 'if the units differ')],
        titles=['Five pumpkin leaves drawn at the same scale, with their widths and lengths', 'Five points and the lines of the averages. Each point makes a rectangle with the averages. The rectangles of the leaves are positive, and an invented leaf has a negative one',
                'Four clouds: one rises, one falls, one has no trend, and one is bent. Their covariances are 4, minus 5, 0 and 0',
                'The centred table on its side times the centred table gives 20, 16, 16, 20, and division by 4 gives 5, 4, 4, 5',
                'The covariance matrix of the five irises with orange cells for positive numbers and blue cells for negative numbers',
                'Bars: the variance of width plus length is 18, and the variance of width minus length is 2',
                'The same five leaves with the width in centimetres and in millimetres. The covariance is 4 and 40, the correlation is 0.8 both times',
                'The correlation matrix of the five irises, with ones on the diagonal', 'Five steps: centre, multiply, covariance, matrix S, correlation']),
    'vi': dict(
        leaf='Lá', width='rộng', length='dài', scale='1 cm', x='chiều rộng lá (cm)', y='chiều dài lá (cm)', av='trung bình: 4 và 5', plus='cùng phía so với hai trung bình: +', minus='khác phía: −', invented='lá tưởng tượng', named=['Lá 4: thon dài', 'Lá 5: bè ngang'],
        four=['Cùng tăng', 'Một tăng, một giảm', 'Không có xu hướng', 'Đường cong'], cov='hiệp phương sai', f=['Chiều dài lá đài', 'Chiều rộng lá đài', 'Chiều dài cánh', 'Chiều rộng cánh'],
        short=['rộng', 'dài'], turned='bảng đã định tâm, đặt nằm', table='bảng đã định tâm', products='tổng các tích', s='chia cho 4: S',
        neg='số âm', pos='số dương', big='rộng + dài', small='rộng − dài', var='phương sai', smallest='Lá 1', largest='Lá 5',
        cm='chiều rộng tính bằng cm', mm='chiều rộng tính bằng mm', r='hệ số tương quan', water='số cốc nước mỗi tuần', one='đặc điểm này', two='đặc điểm kia', pp='tích dương', pm='tích âm', pz='tích bằng 0', grow='cao thêm (cm)', weeks=['1 tuần', '2 tuần', '3 tuần', '4 tuần', '5 tuần'],
        road=[('Định tâm', 'trừ trung bình'), ('Nhân từng cặp', 'cùng phía: dương'), ('Hiệp phương sai', 'tổng chia cho n − 1'), ('Ma trận S', 'đủ mọi cặp'), ('Hệ số tương quan', 'khi khác đơn vị')],
        titles=['Năm chiếc lá bí vẽ theo cùng một tỉ lệ, kèm chiều rộng và chiều dài', 'Năm điểm và hai đường trung bình. Mỗi điểm tạo với hai đường ấy một hình chữ nhật. Hình của các lá thật mang dấu dương, hình của chiếc lá tưởng tượng mang dấu âm',
                'Bốn đám mây: một đám đi lên, một đám đi xuống, một đám không có xu hướng, một đám uốn cong. Hiệp phương sai lần lượt là 4, âm 5, 0 và 0',
                'Bảng định tâm đặt nằm nhân với bảng định tâm được 20, 16, 16, 20, chia cho 4 được 5, 4, 4, 5',
                'Ma trận hiệp phương sai của năm bông diên vĩ, ô màu cam là số dương, ô màu xanh là số âm',
                'Hai thanh: phương sai của rộng cộng dài là 18, phương sai của rộng trừ dài là 2',
                'Năm chiếc lá ấy khi chiều rộng tính bằng xen-ti-mét và bằng mi-li-mét. Hiệp phương sai là 4 và 40, hệ số tương quan đều là 0,8',
                'Ma trận tương quan của năm bông diên vĩ, trên đường chéo chính toàn số 1', 'Năm bước: định tâm, nhân, hiệp phương sai, ma trận S, hệ số tương quan']),
}
BESIDE = [(14, 18), (14, 18), (14, 20), (12, -10), (14, -8)]


def leaf(s, x, y, w, h):
    """A pumpkin leaf that is w wide and h long. (x, y) is the end of its stalk, and the leaf hangs from it."""
    a, b = w / 2, h
    s.path(f'M0 {b*.16:.1f}C{-a*.15:.1f} {-b*.06:.1f} {-a*.75:.1f} {-b*.04:.1f} {-a*.86:.1f} {b*.22:.1f}C{-a*1.04:.1f} {b*.42:.1f} {-a*1.04:.1f} {b*.56:.1f} {-a*.72:.1f} {b*.72:.1f}'
           f'C{-a*.45:.1f} {b*.82:.1f} {-a*.2:.1f} {b*.92:.1f} 0 {b:.1f}C{a*.2:.1f} {b*.92:.1f} {a*.45:.1f} {b*.82:.1f} {a*.72:.1f} {b*.72:.1f}'
           f'C{a*1.04:.1f} {b*.56:.1f} {a*1.04:.1f} {b*.42:.1f} {a*.86:.1f} {b*.22:.1f}C{a*.75:.1f} {-b*.04:.1f} {a*.15:.1f} {-b*.06:.1f} 0 {b*.16:.1f}z',
           LEAF, LEAF, width=1.5, opacity=.35, extra=f'transform="translate({x:.1f} {y:.1f})"')
    s.line(x, y + b * .14, x, y + b * .88, LEAF, 1.5)
    for t in (-1, 1):
        s.line(x, y + b * .2, x + t * a * .7, y + b * .34, LEAF, 1.2)
        s.line(x, y + b * .42, x + t * a * .6, y + b * .62, LEAF, 1.2)


def five_leaves(t, num):
    s, k, y = Sheet(700, 310), 23, 74
    for i, (w, h) in enumerate(LEAVES):
        x = [62, 180, 306, 436, 592][i]
        leaf(s, x, y, w * k, h * k)
        s.text(x, 22, f"{t['leaf']} {i + 1}", bold=True)
        s.text(x, 48, f"{num(w)} × {num(h)} cm", size=15)
    s.size(60, 290, 60 + k, 290)
    s.text(94, 296, t['scale'], at='start', size=15)
    s.text(660, 296, f"{t['width']} × {t['length']}", at='end', size=15)
    return s


def rectangles(t, num):
    s = Sheet(700, 450)
    p = s.plane(110, 380, 50, (0, 8), (0, 9), num=num, unit_y=36, names=('', t['y']))
    s.text(p(4, 0)[0], 420, t['x'], size=15)
    cx, cy = p(4, 5)
    for (a, b) in reversed(LEAVES):
        x, y = p(a, b)
        s.rect(min(x, cx), min(y, cy), abs(x - cx), abs(y - cy), ORANGE, ORANGE, 1.2, opacity=.16)
    bx, by = p(*INVENTED)
    s.rect(bx, by, cx - bx, cy - by, BLUE, BLUE, 1.2, opacity=.2)
    s.line(cx, p(0, 0)[1], cx, p(0, 9)[1], INK, 1.5, '6 5')
    s.line(p(0, 0)[0], cy, p(8, 0)[0], cy, INK, 1.5, '6 5')
    s.ring(bx, by, 6, 6, BLUE, 2.5, '')
    s.text(p(3, 6)[0], p(3, 6)[1] + 6, num(-4), BLUE, size=17)
    for i, (a, b) in enumerate(LEAVES):
        x, y = p(a, b)
        s.dot(x, y, r=6)
        s.text(x + (BESIDE[i][0] if i != 0 else -14), y + BESIDE[i][1], i + 1, bold=True)
    for words, (a, b) in (('9', (2.0, 3.0)), ('3', (4.5, 6.3)), ('3', (6.2, 5.3))):
        s.text(*p(a, b), words, size=17)
    s.text(p(3.5, 4.38)[0] + 0, p(0, 4.38)[1], '1', size=17)
    s.text(545, 110, t['av'], at='start', size=14)
    s.rect(545, 140, 16, 16, ORANGE, r=3, opacity=.4)
    for i, line in enumerate(split(t['plus'], 17)):
        s.text(568, 153 + 19 * i, line, at='start', size=14)
    s.rect(545, 210, 16, 16, BLUE, r=3, opacity=.4)
    s.text(568, 223, t['minus'], at='start', size=14)
    s.ring(553, 256, 6, 6, BLUE, 2.5, '')
    s.text(568, 261, t['invented'], at='start', size=14)
    s.text(p(8, 5)[0] + 6, cy + 5, '5', at='start', size=14)
    s.text(cx, p(0, 9)[1] - 8, '4', size=14)
    return s


def split(words, most):
    lines = ['']
    for w in words.split():
        if len(lines[-1]) + len(w) + 1 > most:
            lines.append('')
        lines[-1] = (lines[-1] + ' ' + w).strip()
    return lines


def four_clouds(t, num):
    s = Sheet(700, 552)
    for k, rows in enumerate((LEAVES, AGAINST, NONE, WATER)):
        x0, y0 = 60 + 350 * (k % 2), 210 + 256 * (k // 2)
        ux, uy = (30, 17) if k < 3 else (40, 21)
        mx, my = (sum(c) / 5 for c in zip(*rows, strict=True))
        right = 8 * 30
        s.arrow(x0, y0, x0 + right + 14, y0, GREY, 1.5, head=8)
        s.arrow(x0, y0, x0, y0 - 158, GREY, 1.5, head=8)
        s.line(x0 + mx * ux, y0, x0 + mx * ux, y0 - 150, GREY, 1.2, '5 5')
        s.line(x0, y0 - my * uy, x0 + right, y0 - my * uy, GREY, 1.2, '5 5')
        if k == 3:
            s.curve([(x0 + (.7 + .1 * i) * ux, y0 - uy * (6 - (.7 + .1 * i - 3) ** 2 * 1.0)) for i in range(47)], PALE, 5)
        for a, b in rows:
            x, y = x0 + a * ux, y0 - b * uy
            s.dot(x, y, ORANGE if (a - mx) * (b - my) > 0 else BLUE if (a - mx) * (b - my) < 0 else GREY, 6)
        s.text(x0 + right / 2, y0 - 188, t['four'][k], bold=True)
        s.text(x0 + right / 2, y0 - 168, f"{t['cov']} {num(cov(rows)[0][1])}", size=15)
        if k == 3:
            s.text(x0 + right / 2, y0 + 20, t['water'], size=14)
            s.text(x0 + 6, y0 - 146, t['grow'], at='start', size=14)
        else:
            s.text(x0 + right / 2, y0 + 20, t['x'] if k == 0 else t['one'], size=14)
            s.text(x0 + 6, y0 - 146, t['y'] if k == 0 else t['two'], at='start', size=14)
    for x, colour, word in ((70, ORANGE, t['pp']), (290, BLUE, t['pm']), (510, GREY, t['pz'])):
        s.dot(x, 530, colour, 6)
        s.text(x + 14, 535, word, at='start', size=14)
    return s


def product(t, num):
    s, y, h = Sheet(700, 330), 112, 34
    z = centred(LEAVES)
    fill = lambda i, j: (SAND, 1)
    sg = lambda v: num(v, 0, sign=False)
    s.matrix(16, y + 40, [[sg(z[i][j]) for i in range(5)] for j in range(2)], 34, h, fill)
    s.text(110, y + 156, t['turned'], size=14)
    s.text(224, y + 84, '×', size=20)
    s.matrix(248, y - 20, [[sg(a), sg(b)] for a, b in z], 34, h, fill)
    s.text(285, y + 199, t['table'], size=14)
    s.text(343, y + 84, '=', size=20)
    s.matrix(368, y + 40, [['20', '16'], ['16', '20']], 50, h, lambda i, j: (ORANGE, .3))
    s.text(420, y + 156, t['products'], size=14)
    s.arrow(484, y + 77, 548, y + 77, INK, 2)
    s.text(516, y + 63, '÷ 4' if num(.5) == '0.5' else ': 4', size=16, bold=True)
    s.matrix(560, y + 40, [['5', '4'], ['4', '5']], 50, h, lambda i, j: (ORANGE, .3))
    s.text(613, y + 156, t['s'], size=14)
    for j in range(2):
        s.text(585 + 55 * j, y + 24, t['short'][j], size=14)
        s.text(265 + 39 * j, y - 34, t['short'][j], size=14)
    return s


def heat(t, num, m, most, digits):
    s, x0, y0, w, h = Sheet(700, 290), 150, 46, 126, 42
    for j in range(4):
        s.text(x0 + j * (w + 6) + w / 2, y0 - 14, t['f'][j], size=15)
        s.text(x0 - 12, y0 + j * (h + 6) + 27, t['f'][j], at='end', size=15)
        for k in range(4):
            v = m[j][k]
            s.cell(x0 + k * (w + 6), y0 + j * (h + 6), w, h, '1' if digits == 3 and j == k else num(v, digits), ORANGE if v > 0 else BLUE, .08 + .62 * abs(v) / most, bold=j == k)
    for x, colour, word in ((240, BLUE, t['neg']), (430, ORANGE, t['pos'])):
        s.rect(x, 256, 16, 16, colour, r=3, opacity=.6)
        s.text(x + 24, 270, word, at='start', size=15)
    return s


def mixtures(t, num):
    s = Sheet(700, 300)
    for k, (name, v, a, b, wa, wb) in enumerate(((t['big'], 18, (1, 2), (7, 6), t['smallest'], t['largest']), (t['small'], 2, (5, 8), (7, 6), *t['named']))):
        y = 26 + 140 * k
        s.text(20, y + 26, name, at='start', bold=True, size=17)
        s.bar(20, y + 40, v * 17, 22, ORANGE, .75)
        s.text(30 + v * 17, y + 57, f"{t['var']} {num(v)}", at='start')
        for (w, h), word, x in ((a, wa, 520), (b, wb, 630)):
            leaf(s, x, y + 2, w * 12, h * 12)
            s.text(x, y + 118, word, size=14)
    return s


def rulers(t, num):
    s = Sheet(700, 330)
    for k, (name, wide, c) in enumerate(((t['cm'], 7, 4), (t['mm'], 38, 40))):
        x0, y0 = 60 + 260 * k, 210
        u = wide if k else 13
        s.arrow(x0, y0, x0 + (120 if k == 0 else 300) + 12, y0, GREY, 1.5, head=8)
        s.arrow(x0, y0, x0, y0 - 150, GREY, 1.5, head=8)
        for a, b in LEAVES:
            s.dot(x0 + a * u, y0 - b * 15, r=6)
        s.text(x0 + 7 * u, y0 + 20, num(70 if k else 7), GREY, size=14)
        s.line(x0 + 7 * u, y0 - 4, x0 + 7 * u, y0 + 4, GREY, 1.5)
        middle = x0 + (60 if k == 0 else 150)
        s.text(middle, 30, name, bold=True)
        s.text(middle, y0 + 40, t['x'].split(' (')[0], size=14)
        s.text(middle, y0 + 72, f"{t['cov']}: {num(c)}")
        s.text(middle, y0 + 98, f"{t['r']}: {num(.8)}", bold=True)
    s.text(48, 52, t['y'].split(' (')[0], size=14, at='start')
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (five_leaves, rectangles, four_clouds, product, lambda t, num: heat(t, num, cov(FIVE), 4.49, 2), mixtures, rulers, lambda t, num: heat(t, num, corr(FIVE), 1, 3), road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
