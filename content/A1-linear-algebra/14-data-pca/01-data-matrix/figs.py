"""The ten pictures of A1 14.1, drawn from the measurements of five flowers."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import FIVE, centred, distances, mean, variances

SEPAL, PETAL = '#9670b5', ORANGE
COLUMNS = ['#487da6', '#398d76', '#b58b45', '#9670b5']  # each column also has its name above it
M, Z, V, D = mean(FIVE), centred(FIVE), variances(FIVE), distances(FIVE)
KINDS = ['setosa', 'setosa', 'versicolor', 'virginica', 'virginica']
TEXT = {
    'en': dict(
        f=['Sepal length', 'Sepal width', 'Petal length', 'Petal width'], sepal='sepal', petal='petal', flower='Flower', length='length', width='width',
        scale='1 cm', x='petal length (cm)', y='sepal length (cm)', mean='average', alike='alike', unlike='different', petal_axis='petal length', sepal_axis='sepal length', row='one row = one flower', col='one column = one feature',
        label='species', label2='(label, kept apart)', near='short petals', far='long petals', sum='sum', comma=',',
        left='total below: 2.28 + 2.28 = 4.56', right='total above: 1.02 + 1.42 + 2.12 = 4.56', before='Before centring', after='After centring',
        less='smaller than average', more='larger than average', panels=['All in cm', 'Sepal width in mm', 'Standardized'],
        road=[('Notebook', 'only numbers'), ('Matrix X', 'a row is a flower'), ('Subtract average', 'cloud to origin'),
              ('Divide by std dev', 'only if units differ'), ('Compare', 'near means alike')],
        titles=['An iris with three sepals and three petals, and the four measurements of flower 3',
                'A sepal and a petal of each of the five flowers at the same scale: the petals of flowers 1 and 2 are short and narrow',
                'The data matrix with five rows and four columns. One row and one column have a frame',
                'Five points in a plane: flowers 1 and 2 on the left, flowers 3, 4 and 5 on the right',
                'A table of the distances between the five flowers, with two light blocks',
                'A plank with five balls that stays level on a support at 3.68',
                'The centred matrix: each column adds up to 0', 'The cloud of points before and after it moves to the origin',
                'Three groups of bars: the variances in centimetres, with one column in millimetres, and standardized',
                'Five steps: notebook, matrix, subtract the average, divide by the standard deviation, compare']),
    'vi': dict(
        f=['Chiều dài lá đài', 'Chiều rộng lá đài', 'Chiều dài cánh', 'Chiều rộng cánh'], sepal='lá đài', petal='cánh hoa', flower='Bông', length='dài', width='rộng',
        scale='1 cm', x='chiều dài cánh (cm)', y='chiều dài lá đài (cm)', mean='trung bình', alike='giống nhau', unlike='khác nhau', petal_axis='chiều dài cánh', sepal_axis='chiều dài lá đài', row='một hàng = một bông hoa', col='một cột = một đặc điểm',
        label='tên loài', label2='(nhãn, để riêng)', near='nhóm cánh ngắn', far='nhóm cánh dài', sum='tổng', comma=';',
        left='tổng phần thiếu: 2,28 + 2,28 = 4,56', right='tổng phần thừa: 1,02 + 1,42 + 2,12 = 4,56', before='Trước khi định tâm', after='Sau khi định tâm',
        less='nhỏ hơn trung bình', more='lớn hơn trung bình', panels=['Tất cả bằng cm', 'Chiều rộng lá đài bằng mm', 'Đã chuẩn hóa'],
        road=[('Cuốn sổ', 'những con số'), ('Ma trận X', 'mỗi hàng một bông'), ('Trừ trung bình', 'đám mây về gốc'),
              ('Chuẩn hóa', 'chỉ khi khác đơn vị'), ('So sánh', 'ở gần là giống')],
        titles=['Một bông diên vĩ có ba lá đài và ba cánh hoa, bên cạnh là một cánh và một đài của bông số 3 với bốn số đo',
                'Một lá đài và một cánh hoa của mỗi bông theo cùng một tỉ lệ: cánh của bông 1 và 2 ngắn và hẹp',
                'Ma trận dữ liệu có năm hàng và bốn cột. Một hàng và một cột được đóng khung',
                'Năm điểm trên mặt phẳng: bông 1 và 2 ở bên trái, bông 3, 4 và 5 ở bên phải',
                'Bảng khoảng cách giữa năm bông hoa, có hai khối nhạt',
                'Một tấm ván có năm quả bóng, thăng bằng trên điểm tựa ở 3,68',
                'Ma trận đã định tâm: mỗi cột có tổng bằng 0', 'Đám mây điểm trước và sau khi được đẩy về gốc tọa độ',
                'Ba nhóm cột: phương sai khi đo bằng xen-ti-mét, khi một cột đo bằng mi-li-mét, và sau khi chuẩn hóa',
                'Năm bước: cuốn sổ, ma trận, trừ trung bình, chuẩn hóa, so sánh']),
}


def leaf(s, x, y, length, width, turn, colour, opacity=.35):
    h = width * .667
    s.path(f'M0 0C{length*.3:.1f} {-h:.1f} {length*.85:.1f} {-h:.1f} {length:.1f} 0C{length*.85:.1f} {h:.1f} {length*.3:.1f} {h:.1f} 0 0z',
           colour, colour, opacity=opacity, extra=f'transform="translate({x} {y}) rotate({turn})"')


def measured(s, num, t, x, y, k, length, width, colour):
    """One leaf that lies flat, with its length below it and its width on its right side. No line crosses the leaf."""
    long, half, widest = length * k, width * k / 2, x + .556 * length * k
    leaf(s, x, y, long, 2 * half, 0, colour)
    s.size(x, y + half + 18, x + long, y + half + 18)
    s.text(x + long / 2, y + half + 40, f"{t['length']} {num(length)} cm")
    for side in (-half, half):
        s.line(widest, y + side, x + long + 26, y + side, GREY, 1.2, '3 4')
    s.size(x + long + 26, y - half, x + long + 26, y + half)
    s.text(x + long + 38, y + 5, f"{t['width']} {num(width)} cm", at='start')


def anatomy(t, num):
    s, k, cx, cy = Sheet(700, 390), 20, 150, 190
    sl, sw, pl, pw = (v * k for v in FIVE[2])
    for turn in (-30, 210, 90):
        leaf(s, cx, cy, sl, sw, turn, SEPAL)
    for turn in (30, 150, -90):
        leaf(s, cx, cy, pl, pw, turn, PETAL)
    s.dot(cx, cy, '#e8c24a', 8)
    sl, sw, pl, pw = FIVE[2]
    s.text(320, 32, t['petal'], at='start', size=17, bold=True)
    measured(s, num, t, 320, 84, 38, pl, pw, PETAL)
    s.text(320, 188, t['sepal'], at='start', size=17, bold=True)
    measured(s, num, t, 320, 268, 38, sl, sw, SEPAL)
    return s


def five_flowers(t, num):
    s, k = Sheet(700, 250), 22
    for i, (sl, sw, pl, pw) in enumerate(FIVE):
        x = 70 + i * 140
        leaf(s, x - 22, 50, sl * k, sw * k, 90, SEPAL)
        leaf(s, x + 42, 50, pl * k, pw * k, 90, PETAL)
        s.text(x, 24, f"{t['flower']} {i + 1}", bold=True)
    for x, colour, word in ((160, SEPAL, t['sepal']), (290, PETAL, t['petal'])):
        s.rect(x, 218, 16, 16, colour, r=3, opacity=.5)
        s.text(x + 24, 232, word, at='start', size=15)
    s.size(450, 226, 450 + k, 226)
    s.text(484, 232, t['scale'], at='start', size=15)
    return s


def data_matrix(t, num):
    s, x0, y0, w, h = Sheet(700, 370), 100, 92, 104, 38
    for j in range(4):
        s.text(x0 + j * (w + 6) + w / 2, y0 - 12, t['f'][j], size=14)
    for i, row in enumerate(FIVE):
        s.text(x0 - 14, y0 + i * (h + 6) + 25, f"{t['flower']} {i + 1}", at='end', size=14)
        for j, v in enumerate(row):
            s.cell(x0 + j * (w + 6), y0 + i * (h + 6), w, h, num(v, 1), COLUMNS[j], .24)
        s.text(612, y0 + i * (h + 6) + 25, KINDS[i], '#666', size=15)
    s.text(612, y0 - 30, t['label'], '#666', size=14)
    s.text(612, y0 - 12, t['label2'], '#666', size=14)
    s.line(546, y0 - 40, 546, y0 + 5 * (h + 6), GREY, 1.5, '5 5')
    s.rect(x0 - 4, y0 + 2 * (h + 6) - 4, 4 * (w + 6) + 2, h + 8, stroke=INK, width=2.5, r=7)
    s.rect(x0 + 2 * (w + 6) - 4, y0 - 4, w + 8, 5 * (h + 6) + 2, stroke=INK, width=2.5, r=7)
    s.text(405, y0 + 5 * (h + 6) + 28, t['col'], size=15, bold=True)
    s.text(165, y0 + 5 * (h + 6) + 28, t['row'], size=15, bold=True)
    s.text(x0 + 2 * (w + 6) - 9, 30, 'X: 5 × 4', size=17, bold=True)
    return s


BESIDE = {0: (4, -14), 1: (4, 25), 2: (-14, -8), 3: (17, 6), 4: (18, 20)}  # where the number of each flower stands, away from the lines


def cloud(t, num):
    s, u, ox, oy = Sheet(700, 440), 95, 80, 375

    def at(x, y):
        return ox + x * u, oy - (y - 4) * u * 1.1

    for i in range(7):
        s.line(at(i, 4)[0], oy, at(i, 4)[0], 45, PALE, 1)
        s.text(at(i, 4)[0], oy + 22, i, '#666', size=14)
    for j in range(4, 8):
        s.line(*at(0, j), *at(6.4, j), PALE, 1)
        s.text(ox - 16, at(0, j)[1] + 5, j, '#666', size=14)
    s.text(ox + 3.2 * u, oy + 50, t['x'], size=15)
    s.text(ox - 40, 24, t['y'], at='start', size=15)
    for a, b, rx, ry, word in ((1.4, 5.0, 42, 58, t['near']), (5.2, 6.23, 100, 68, t['far'])):
        x, y = at(a, b)
        s.ring(x, y, rx, ry)
        s.text(x, y + ry + 20, word, size=15)
    for k, row in enumerate(FIVE):
        x, y = at(row[2], row[0])
        s.dot(x, y, r=7)
        s.text(x + BESIDE[k][0], y + BESIDE[k][1], k + 1, size=17, bold=True)
    return s


def journeys(t, num):
    s, w, h, x0, y0 = Sheet(700, 340), 100, 42, 150, 50
    for i in range(5):
        s.text(x0 + i * (w + 4) + w / 2, y0 - 14, f"{t['flower']} {i + 1}", size=15)
        s.text(x0 - 14, y0 + i * (h + 4) + 27, f"{t['flower']} {i + 1}", at='end', size=15)
        for j in range(5):
            v = D[i][j]
            s.cell(x0 + j * (w + 4), y0 + i * (h + 4), w, h, '0' if i == j else num(v, 2), BLUE, .07 + .88 * v / 5.1, '#fff' if v > 2.5 else INK)
    s.text(x0 + 130, 318, t['alike'], at='end', size=15)
    for i in range(5):
        s.rect(x0 + 142 + i * 34, 304, 34, 18, BLUE, opacity=.07 + .88 * i / 4)
    s.text(x0 + 324, 318, t['unlike'], at='start', size=15)
    return s


def plank(t, num):
    s, u, ox, y = Sheet(700, 290), 92, 70, 170
    middle = ox + M[2] * u
    s.rect(ox, y, 6.3 * u, 7, '#b9a27e')
    s.poly([(middle, y + 7), (middle - 24, y + 50), (middle + 24, y + 50)], BLUE)
    for i in range(7):
        s.line(ox + i * u, y, ox + i * u, y + 7, INK, 1)
        s.text(ox + i * u, y + 26, i, '#666', size=14)
    for k, row in enumerate(FIVE):
        s.dot(ox + row[2] * u, y - (41 if k == 1 else 13), r=13, label=k + 1)
    s.text(middle, y + 72, f"{t['mean']} {num(M[2], 2)}", bold=True)
    s.text(ox + 3.15 * u, y + 100, t['x'], size=15)
    s.text(20, 30, t['left'], at='start', size=15)
    s.text(680, 30, t['right'], at='end', size=15)
    for n, (k, colour) in enumerate(((0, BLUE), (1, BLUE), (3, ORANGE), (4, ORANGE), (2, ORANGE))):
        height, end, away = 60 + 17 * (n if n < 2 else n - 2), ox + FIVE[k][2] * u, Z[k][2]
        s.arrow(middle, height, end, height, colour, 2, head=9)
        s.text(end + (8 if away > 0 else -8), height + 5, num(abs(away), 2), at='start' if away > 0 else 'end', size=14)
    s.line(middle, 50, middle, y, GREY, 1.5, '5 5')
    return s


def centred_matrix(t, num):
    s, x0, y0, w, h = Sheet(700, 360), 130, 50, 128, 38
    for j in range(4):
        s.text(x0 + j * (w + 6) + w / 2, y0 - 14, t['f'][j], size=15)
    for i, row in enumerate(Z):
        s.text(x0 - 14, y0 + i * (h + 6) + 25, f"{t['flower']} {i + 1}", at='end', size=15)
        for j, v in enumerate(row):
            s.cell(x0 + j * (w + 6), y0 + i * (h + 6), w, h, num(v, 2, sign=True), ORANGE if v > 0 else BLUE, .08 + .62 * abs(v) / 2.3)
    y = y0 + 5 * (h + 6)
    s.line(x0, y + 2, x0 + 4 * (w + 6) - 6, y + 2, INK, 1.5)
    s.text(x0 - 14, y + 26, t['sum'], at='end', size=15, bold=True)
    for j in range(4):
        s.text(x0 + j * (w + 6) + w / 2, y + 26, '0', bold=True)
    for x, colour, word in ((180, BLUE, t['less']), (430, ORANGE, t['more'])):
        s.rect(x, y + 54, 16, 16, colour, r=3, opacity=.6)
        s.text(x + 24, y + 68, word, at='start', size=15)
    return s


def moved(t, num):
    s, u, middle = Sheet(700, 390), 45, (M[2], M[0])

    def cloud_at(at):
        points = [at(r[2], r[0]) for r in FIVE]
        for a, b in ((0, 2), (1, 4), (2, 3), (3, 4), (0, 1), (2, 4)):
            s.line(*points[a], *points[b], '#e7b98c', 1.5)
        for k, (x, y) in enumerate(points):
            s.dot(x, y)
            dx = 11 if k == 3 else BESIDE[k][0] * .9
            s.text(x + dx, y + (-10 if k == 3 else BESIDE[k][1]), k + 1, size=15, bold=True)
        x, y = at(*middle)
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="#fff" stroke="{BLUE}" stroke-width="3"/>')
        return x, y

    s.arrow(35, 358, 336, 358, INK, 1.5, head=9)
    s.arrow(35, 358, 35, 60, INK, 1.5, head=9)
    s.text(185, 22, t['before'], bold=True)
    s.text(336, 380, t['petal_axis'], at='end', size=14)
    s.text(26, 48, t['sepal_axis'], at='start', size=14)
    s.text(665, 262, t['petal_axis'], at='end', size=14)
    s.text(522, 54, t['sepal_axis'], at='start', size=14)
    s.text(21, 378, 0, '#666', size=14)
    x, y = cloud_at(lambda a, b: (35 + a * u, 358 - b * u))
    s.text(x + 4, y + 52, f"{t['mean']} ({num(M[2], 2)}{t['comma']} {num(M[0], 2)})", size=15)
    s.arrow(400, 215, 665, 215, INK, 1.5, head=9)
    s.arrow(530, 345, 530, 65, INK, 1.5, head=9)
    s.text(530, 22, t['after'], bold=True)
    s.text(541, 235, 0, '#666', size=14)
    cloud_at(lambda a, b: (530 + (a - middle[0]) * u, 215 - (b - middle[1]) * u))
    s.arrow(348, 215, 392, 215, BLUE, 4, head=15)
    return s


def three_rulers(t, num):
    s = Sheet(700, 400)
    for p, values in enumerate((V, [V[0], V[1] * 100, V[2], V[3]], [1, 1, 1, 1])):
        y0 = 34 + p * 122
        s.text(150, y0, t['panels'][p], at='start', bold=True)
        for j, v in enumerate(values):
            y, most = y0 + 12 + j * 22, v == max(values) and p < 2
            s.text(140, y + 14, t['f'][j], at='end', size=14)
            s.bar(150, y, v * 78, 17, opacity=1 if most else .45)
            s.text(158 + max(v * 78, 3), y + 14, '1' if p == 2 else num(v, 3 if v < .1 else 2), at='start', size=14, bold=most)
        s.line(150, y0 + 8, 150, y0 + 102, GREY, 1)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (anatomy, five_flowers, data_matrix, cloud, journeys, plank, centred_matrix, moved, three_rulers, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
