"""The eight pictures of P1 8.2: the wet cluster, the cloud, the strips, the roof with its slice, the slice made larger, a light and a heavy cluster, two lines, and the road."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import STRIPS, book, inside

GREEN, WATER, PINK = '#5b8a3c', '#9cc3d8', '#f2c9d2'
TEXT = {
    'en': dict(wet='wet: 3.2 g', dry='blossom: ? g', dew='dew: ? g', cart='The cart leaves in five minutes.', x='wet weight (g)', y='dry weight (g)', here='3.2', nodew='no dew at all',
               strip=['strip of 1 g', 'strip of 0.2 g', 'strip of 0.02 g'], found='{} clusters', mean='mean {}', edge='height 0.3', area='area 0.48', slice='the slice at 3.2',
               raw='as it was cut: area 0.48', big='divided by 0.48: area 1', middle='middle 1.6', best='best guess 2.13', light='wet 0.5 g', heavy='wet 3.2 g', both='each area is 1',
               up='wet is known', across='dry is known', road=[('No such row', 'the chance is 0'), ('A thin strip', 'narrow, but not empty'), ('A slice', 'the height of the roof'), ('Make the area 1', 'divide by the area'), ('Balance', '2.13 grams'), ('All slices', 'a line of best guesses')],
               titles=['A small scale with a wet cluster of blossom. The pointer is at 3.2 grams. A bar shows the weight as blossom and dew, and the border between them is unknown',
                       'Four hundred dots, one for each cluster, wet weight to the right and dry weight upwards. All lie below the line without dew. A line at 3.2 grams meets no dot',
                       'Three strips round 3.2 grams, with 207, 40 and 3 dots. The means are 2.22, 2.27 and 2.37',
                       'The roof over the triangle of all pairs rises evenly with the dry weight. A cut at 3.2 grams shows a triangle with the height 0.3',
                       'The cut triangle with the area 0.48, and beside it the same triangle made larger to the area 1. It balances at 2.13, to the right of the middle 1.6',
                       'The slice at 0.5 grams is narrow and 4 high, the slice at 3.2 grams is wide and 0.625 high. Both have the area 1',
                       'Two lines in the triangle of the pairs. From wet to dry the best guess goes up with the slope two thirds. From dry to wet it is the middle between the dry weight and 4',
                       'The road of the tale in six steps, from an empty row to a line of best guesses']),
    'vi': dict(wet='lúc ướt: 3,2 g', dry='hoa: ? g', dew='sương: ? g', cart='Năm phút nữa xe chạy.', x='nặng lúc ướt (g)', y='nặng lúc khô (g)', here='3,2', nodew='không có giọt sương nào',
               strip=['dải rộng 1 g', 'dải rộng 0,2 g', 'dải rộng 0,02 g'], found='{} chùm', mean='trung bình {}', edge='cao 0,3', area='diện tích 0,48', slice='lát cắt ở 3,2',
               raw='lúc mới cắt: diện tích 0,48', big='chia cho 0,48: diện tích 1', middle='chính giữa 1,6', best='phỏng đoán tốt nhất 2,13', light='ướt nặng 0,5 g', heavy='ướt nặng 3,2 g', both='diện tích đều bằng 1',
               up='biết lúc ướt', across='biết lúc khô', road=[('Dòng trống', 'xác suất bằng 0'), ('Một dải mỏng', 'hẹp nhưng chưa rỗng'), ('Một lát cắt', 'xem mái cao bao nhiêu'), ('Diện tích thành 1', 'chia cho diện tích cũ'), ('Cân lát cắt', '2,13 gam'), ('Mọi lát cắt', 'một đường phỏng đoán')],
               titles=['Chiếc cân nhỏ với chùm hoa ướt. Kim chỉ 3,2 gam. Một thanh ngang chia thành hoa và sương, chưa biết ranh giới nằm ở đâu',
                       'Bốn trăm chấm, mỗi chùm hoa một chấm, sang phải là nặng lúc ướt, lên cao là nặng lúc khô. Các chấm đều nằm dưới đường không có sương. Đường ở 3,2 gam không gặp chấm nào',
                       'Ba dải quanh 3,2 gam, có 207, 40 và 3 chấm. Các trung bình là 2,22, 2,27 và 2,37',
                       'Mái nhà trên tam giác của mọi cặp cao dần đều theo cân nặng lúc khô. Nhát cắt ở 3,2 gam lộ ra một tam giác cao 0,3',
                       'Tam giác vừa cắt có diện tích 0,48, bên cạnh là tam giác ấy phóng to cho diện tích bằng 1. Nó thăng bằng ở 2,13, bên phải điểm chính giữa 1,6',
                       'Lát cắt ở 0,5 gam hẹp và cao 4, lát cắt ở 3,2 gam rộng và cao 0,625. Cả hai có diện tích 1',
                       'Hai đường thẳng trong tam giác của các cặp. Biết lúc ướt, phỏng đoán cho lúc khô đi lên với hệ số góc hai phần ba. Biết lúc khô, phỏng đoán cho lúc ướt là điểm giữa của số ấy và 4',
                       'Sáu bước của câu chuyện, từ một dòng trống đến một đường phỏng đoán']),
}


def scale(t, num):
    s = Sheet(700, 290)
    s.poly([(120, 262), (260, 262), (236, 178), (144, 178)], '#d9cfb8', INK, 2)
    s.add(f'<circle cx="190" cy="222" r="30" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    s.arrow(190, 222, 209, 203, ORANGE, 2.5, head=8)
    s.line(98, 170, 282, 170, INK, 5)
    s.line(190, 172, 190, 180, INK, 5)
    for x, y, r in ((150, 146, 17), (178, 126, 18), (208, 122, 18), (232, 144, 17), (192, 150, 18)):
        s.add(*(f'<ellipse cx="{x}" cy="{y - r * .62:.1f}" rx="{r * .42:.1f}" ry="{r * .56:.1f}" fill="{PINK}" stroke="#c98595" transform="rotate({a} {x} {y})"/>' for a in range(0, 360, 72)))
        s.dot(x, y, '#e0b030', 4)
    for x, y in ((138, 118), (160, 103), (194, 96), (226, 104), (250, 124), (171, 158), (214, 158)):
        s.path(f'M{x} {y - 8}c7 9 6 14 0 14s-7 -5 0 -14z', fill=WATER, stroke='#4c89a8', width=1.2)
    s.rect(370, 108, 190, 40, PINK, INK, 1.5)
    s.rect(560, 108, 95, 40, WATER, INK, 1.5)
    s.line(560, 98, 560, 158, INK, 2.5, '5 4')
    s.text(455, 180, t['dry'], bold=True)
    s.text(620, 180, t['dew'], bold=True)
    s.size(370, 92, 655, 92, '')
    s.text(512, 76, t['wet'], bold=True)
    s.text(512, 240, t['cart'], size=15)
    return s


def axes(s, t, x0=78, y0=372, u=130, uy=82):
    p = s.plane(x0, y0, u, (0, 4), (0, 4), step=1, unit_y=uy, names=('', ''))
    s.text(x0 + 2 * u, y0 + 44, t['x'], size=15)
    s.text(20, 22, t['y'], at='start', size=15)
    return p


def cloud(t, num):
    s = Sheet(700, 420)
    p = axes(s, t)
    s.line(*p(0, 0), *p(4, 4), GREY, 2, '6 5')
    s.text(p(2.55, 0)[0], p(0, 3.05)[1], t['nodew'], at='end', size=15)
    for x, y in book():
        s.dot(*p(x, y), ORANGE, 2.8)
    s.line(*p(3.2, 0), *p(3.2, 4), BLUE, 2.4)
    s.text(p(3.2, 0)[0], p(0, 4)[1] - 8, t['here'], BLUE, bold=True)
    return s


def strips(t, num):
    s = Sheet(700, 360)
    for k, i in enumerate((0, 2, 3)):
        a, b = map(float, STRIPS[i])
        x0, u = 34 + k * 230, 110
        ys = inside(*STRIPS[i])
        s.rect(x0, 50, 196, 208, PALE, r=6)
        for v in range(4):
            s.line(x0 - 5, 258 - v * 52, x0, 258 - v * 52, INK, 1.4)
            s.text(x0 - 13, 263 - v * 52, v, size=14)
        for v in (2.7, 3.2, 3.7):
            s.line(x0 + 98 + (v - 3.2) * u, 258, x0 + 98 + (v - 3.2) * u, 264, INK, 1.4)
            s.text(x0 + 98 + (v - 3.2) * u, 281, num(v, 1), size=14)
        s.text(x0 + 98, 34, t['strip'][k], bold=True)
        w = (b - a) * u
        s.rect(x0 + 98 - w / 2, 50, w, 208, BLUE, opacity=.22)
        for x, y in book():
            if a <= x < b:
                s.dot(x0 + 98 + (x - 3.2) * u, 258 - y * 52, ORANGE, 3)
        m = sum(ys) / len(ys)
        s.line(x0 + 14, 258 - m * 52, x0 + 182, 258 - m * 52, INK, 2, '6 4')
        s.text(x0 + 98, 311, t['found'].format(len(ys)), size=15)
        s.text(x0 + 98, 336, t['mean'].format(num(m)), bold=True)
    return s


def roof(t, num):
    s = Sheet(700, 360)

    def p(x, y, z=0):                                               # to the right the wet weight, to the back the dry weight, up the height
        return 60 + 100 * x + 42 * y, 306 - 34 * y - 330 * z
    h = 3 / 32
    s.poly([p(0, 0), p(4, 0), p(4, 4)], PALE, INK, 1.6)
    s.poly([p(0, 0), p(4, 4, 4 * h), p(4, 4)], ORANGE, INK, 1.4, opacity=.16)
    s.poly([p(0, 0), p(4, 0), p(4, 4, 4 * h)], ORANGE, INK, 1.4, opacity=.3)
    s.poly([p(3.2, 0), p(3.2, 3.2), p(3.2, 3.2, 3.2 * h)], BLUE, BLUE, 2.4, opacity=.55)
    for v in (1, 2, 4):
        s.text(p(v, 0)[0], 326, v, size=14)
    for v in (1, 2, 3, 4):
        a = p(4, v)
        s.line(a[0], a[1], a[0] + 7, a[1], INK, 1.4)
        s.text(a[0] + 16, a[1] + 5, v, size=14)
    s.text(p(3.2, 0)[0] - 4, 326, t['here'], BLUE, size=15, bold=True)
    s.text(p(1.9, 0)[0], 348, t['x'], size=15)
    s.text(690, p(4, 0)[1] + 20, t['y'], at='end', size=15)
    s.text(150, 60, t['slice'], BLUE, at='start', bold=True)
    s.text(150, 82, t['edge'], at='start', size=15)
    s.text(150, 103, t['area'], at='start', size=15)
    a = p(3.2, 2.3, 2.3 * h * .55)
    s.arrow(300, 76, a[0] - 4, a[1] - 6, BLUE, 1.8, head=8)
    return s


def larger(t, num):
    s = Sheet(700, 330)
    for x0, top, words, colour in ((50, .3, t['raw'], ORANGE), (390, .625, t['big'], BLUE)):
        u, y = 82, 262
        s.poly([(x0, y), (x0 + 3.2 * u, y), (x0 + 3.2 * u, y - top * 300)], colour, colour, 2, opacity=.3)
        s.line(x0 - 8, y, x0 + 3.45 * u, y, INK, 2)
        s.text(x0 + 1.55 * u, 30, words, bold=True)
        s.text(x0 + 3.2 * u - 6, y - top * 300 - 8, num(top, 3).rstrip('0'), at='end', size=15)
        for v in range(4):
            s.line(x0 + v * u, y, x0 + v * u, y + 6, INK, 1.5)
            if colour == ORANGE or v != 2:
                s.text(x0 + v * u - (6 if v == 3 else 0), y + 24, v, size=14)
        s.line(x0 + 3.2 * u, y, x0 + 3.2 * u, y + 6, INK, 1.5)
        s.text(x0 + 3.2 * u + 10, y + 24, t['here'], size=14, bold=True)
    m = 390 + 82 * 32 / 15
    s.line(390 + 1.6 * 82, 262, 390 + 1.6 * 82, 170, GREY, 2, '5 4')
    s.text(390 + 1.6 * 82 - 4, 162, t['middle'], GREY, size=15, at='end')
    s.poly([(m, 265), (m - 13, 287), (m + 13, 287)], BLUE)
    s.text(m, 312, t['best'], BLUE, bold=True)
    return s


def two_slices(t, num):
    s = Sheet(700, 330)
    for x0, w, words, best in ((90, .5, t['light'], 1 / 3), (330, 3.2, t['heavy'], 32 / 15)):
        y, u, v = 262, 90, 55
        top = 2 / w
        s.poly([(x0, y), (x0 + w * u, y), (x0 + w * u, y - top * v)], BLUE, BLUE, 2, opacity=.3)
        s.line(x0 - 10, y, x0 + max(w, 1) * u + 14, y, INK, 2)
        s.text(x0 + w * u + 8, y - top * v + (16 if w < 1 else 5), num(top, 3).rstrip('0').rstrip('.,'), at='start', bold=True)
        s.text(x0 + w * u / 2 if w > 1 else x0 + 30, 314, words, bold=True)
        s.poly([(x0 + best * u, y + 3), (x0 + best * u - 10, y + 20), (x0 + best * u + 10, y + 20)], BLUE)
        s.text(x0 + best * u + 14, y + 20, num(best), at='start', size=15)
    s.text(420, 120, t['both'])
    return s


def lines(t, num):
    s = Sheet(700, 420)
    p = axes(s, t)
    s.poly([p(0, 0), p(4, 0), p(4, 4)], ORANGE, opacity=.13)
    s.line(*p(0, 0), *p(4, 4), GREY, 1.6, '6 5')
    s.line(*p(0, 0), *p(4, 8 / 3), BLUE, 3.4)
    s.line(*p(2, 0), *p(4, 4), GREEN, 3.4, '12 5')
    s.text(p(1.25, 0)[0], p(0, .32)[1], t['up'], BLUE, bold=True)
    s.text(p(3.2, 0)[0] + 8, p(0, .32)[1], t['across'], GREEN, bold=True, at='start')
    m = 32 / 15
    s.line(*p(3.2, 0), *p(3.2, m), BLUE, 1.8, '3 5')
    s.dot(*p(3.2, m), BLUE, 7)
    s.text(p(3.2, 0)[0] + 13, p(0, m)[1] + 18, num(m), BLUE, at='start', size=15, bold=True)
    s.line(*p(m, m), *p((m + 4) / 2, m), GREEN, 1.8, '3 5')
    s.dot(*p((m + 4) / 2, m), GREEN, 7)
    s.text(p((m + 4) / 2, 0)[0] - 10, p(0, m)[1] - 10, num((m + 4) / 2), GREEN, at='end', size=15, bold=True)
    s.add(kit.cat(662, 372, .5))
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((scale, cloud, strips, roof, larger, two_slices, lines, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
