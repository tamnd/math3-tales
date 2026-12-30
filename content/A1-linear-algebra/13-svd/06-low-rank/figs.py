"""The nine pictures of A1 13.6: a tidy valley, three bags, five pieces, one ear, and a professor in a pond."""
from math import cos, pi, sin

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import ALICE, EQUAL, FAST, OLIVER, SIGMA, SLOW, STRIPS, VALLEY, WATER, first, misses, share, typical

EARTH, DOUGH, CRUST = '#a9743a', '#f0d9ae', '#8a5a24'
TEXT = {
    'en': dict(
        key='heights in metres', pond='under water (below 8)', names=['Oliver', 'Alice', 'Professor Abel'], miss='typical miss', left='left strip', top='upper strip', weight='weight 10', pieces=['1 piece', '2 pieces', '3 pieces', '4 pieces', '5 pieces'],
        worst='largest miss', bag='in the bag', home='stayed at home', next='longest pull of the error', silent='the map answers 0', goes='goes in', out='comes out of the valley', least='at least 80', fall=['falls fast', 'falls slowly', 'all equal'],
        came='came along', empty='empty', low='height', water='water, 8 m', packed='the packed map, 10 m', road=[('Take it apart', 'pieces in order of weight'), ('Read the bill', 'k(m + n + 1) numbers'), ('Read the error', 'the next σ'), ('Ask what for', 'hills or ponds?'), ('Choose k', 'and pack Aₖ')],
        titles=['Eight times eight fields with their heights from 7 to 37 metres. Eight fields are blue and lie under water',
                'Three packed maps: five full rows, the forty largest heights, and four large blocks',
                'A strip of four ones and four minus ones at the left and on top, and the table with four blocks of 10 and −10',
                'Five maps from one grey surface to the full valley, with the largest miss 17, 7, 3, 1 and 0',
                'Five bars: 160 and 80 in orange, 32, 16 and 8 in grey',
                'A circle with a dashed line on which the map answers 0, and the ellipse of the valley with the arms 160 and 80. No arrow in it is shorter than 80',
                'Three rows of five bars. Two orange bars keep 96, 55 and 40 percent',
                'Four fields with the heights 9, 7, 11 and 13. The dashed line is at 10 and the water at 8. The professor stands in the second field in the water',
                'Five boxes: take it apart, read the bill, read the error, ask what for, choose k']),
    'vi': dict(
        key='độ cao tính bằng mét', pond='dưới nước (thấp hơn 8)', names=['Oliver', 'Alice', 'Giáo sư Abel'], miss='độ lệch điển hình', left='dải bên trái', top='dải phía trên', weight='trọng số 10', pieces=['1 mảnh', '2 mảnh', '3 mảnh', '4 mảnh', '5 mảnh'],
        worst='lệch nhiều nhất', bag='trong túi', home='để ở nhà', next='lực kéo lớn nhất của sai số', silent='bản đồ trả lời 0', goes='đi vào', out='thung lũng trả ra', least='ít nhất 80', fall=['giảm nhanh', 'giảm chậm', 'bằng nhau cả'],
        came='mang theo được', empty='bỏ trống', low='độ cao', water='mặt nước, 8 m', packed='bản đồ mang theo, 10 m', road=[('Tách ra', 'các mảnh xếp theo trọng số'), ('Tính chi phí', 'k(m + n + 1) con số'), ('Đọc sai số', 'giá trị σ kế tiếp'), ('Hỏi để làm gì', 'xem đồi hay tránh ao?'), ('Chọn k', 'rồi xếp Aₖ vào túi')],
        titles=['Tám hàng tám cột thửa ruộng với độ cao từ 7 đến 37 mét. Tám thửa màu xanh nằm dưới nước',
                'Ba tấm bản đồ đã xếp: năm hàng đầy đủ, bốn mươi độ cao lớn nhất, và bốn khối lớn',
                'Dải bốn số 1 và bốn số −1 ở bên trái và phía trên, cùng bảng gồm bốn khối 10 và −10',
                'Năm tấm bản đồ, từ một mặt phẳng đều đến thung lũng đầy đủ, thửa lệch nhiều nhất là 17, 7, 3, 1 và 0',
                'Năm thanh: 160 và 80 màu cam, 32, 16 và 8 màu xám',
                'Hình tròn có đường nét đứt nơi bản đồ trả lời 0, và elip của thung lũng với hai cánh 160 và 80. Không mũi tên nào trong elip ngắn hơn 80',
                'Ba bộ, mỗi bộ năm thanh. Hai thanh màu cam giữ được 96, 55 và 40 phần trăm',
                'Bốn thửa cao 9, 7, 11 và 13. Đường nét đứt ở mức 10, mặt nước ở mức 8. Giáo sư đứng dưới nước ở thửa thứ hai',
                'Năm ô: tách ra, tính chi phí, đọc sai số, hỏi để làm gì, chọn k']),
}


def field(s, m, x, y, d, num=None, wet=False):
    """The map as coloured fields: the higher, the darker. An empty field is white."""
    for i, row in enumerate(m):
        for j, v in enumerate(row):
            pond = wet and v < WATER
            s.rect(x + j * d, y + i * d, d, d, BLUE if pond else EARTH, None, opacity=.55 if pond else (0 if v == 0 else .08 + v / 50))
            if v == 0:
                s.line(x + j * d + 5, y + i * d + d - 5, x + j * d + d - 5, y + i * d + 5, GREY, 1)
            if num:
                s.text(x + j * d + d / 2, y + i * d + d / 2 + 5, num(v), size=14)
    n = len(m)
    for i in range(n + 1):
        s.line(x, y + i * d, x + n * d, y + i * d, '#fff' if 0 < i < n else INK, 1)
        s.line(x + i * d, y, x + i * d, y + n * d, '#fff' if 0 < i < n else INK, 1)


def valley(t, num):
    s = Sheet(700, 316)
    field(s, VALLEY, 60, 12, 36, num, True)
    s.text(400, 28, t['key'], at='start', bold=True)
    for k, v in enumerate((37, 35, 25, 23, 13, 11, 9, 7)):
        pond = v < WATER
        s.rect(400, 42 + 33 * k, 40, 26, BLUE if pond else EARTH, GREY, 1, opacity=.55 if pond else .08 + v / 50)
        s.text(452, 61 + 33 * k, f"7, {t['pond']}" if pond else num(v), at='start', size=15)
    return s


def bags(t, num):
    s = Sheet(700, 270)
    for k, m in enumerate((OLIVER, ALICE, first(2))):
        x = 26 + 232 * k
        s.text(x + 92, 24, t['names'][k], bold=True)
        field(s, m, x, 38, 23)
        s.text(x + 92, 254, f"{t['miss']}: {num(typical(m), 2)} m", size=15)
    return s


def piece(t, num):
    s, d, x, y = Sheet(700, 330), 32, 230, 62
    sign = STRIPS[1]
    for i, a in enumerate(sign):
        for bx, by in ((x + i * d, y - 40), (x - 44, y + i * d)):
            s.rect(bx + 1, by + 1, d - 2, d - 2, ORANGE if a > 0 else BLUE, None, r=3, opacity=.3)
            s.text(bx + d / 2, by + d / 2 + 5, num(a), size=15)
        for j, b in enumerate(sign):
            s.rect(x + j * d + 1, y + i * d + 1, d - 2, d - 2, ORANGE if a * b > 0 else BLUE, None, r=3, opacity=.3)
            s.text(x + j * d + d / 2, y + i * d + d / 2 + 5, num(10 * a * b), size=14)
    s.text(x + 8 * d + 16, y - 18, t['top'], at='start')
    s.text(x - 60, y + 4 * d + 5, t['left'], at='end')
    s.text(x + 8 * d + 16, y + 4 * d + 5, t['weight'], at='start', bold=True)
    return s


def sums(t, num):
    s = Sheet(700, 252)
    for i, v in enumerate((10, 20, 30, 0)):
        x = 130 + 100 * i
        s.rect(x, 222, 30, 20, EARTH if v else BLUE, GREY, 1, opacity=.08 + v / 50 if v else .55)
        s.text(x + 38, 238, f'{num(v)} m' if v else t['pond'], at='start', size=14)
    for k in range(1, 6):
        x = 16 + 137 * (k - 1)
        m = first(k)
        field(s, m, x, 40, 15, wet=k == 5)
        s.text(x + 60, 26, t['pieces'][k - 1], bold=True)
        s.text(x + 60, 182, t['worst'], size=14)
        s.text(x + 60, 202, f'{num(max(map(abs, misses(m))))} m', size=15, bold=True)
    return s


def bars(t, num):
    s = Sheet(700, 250)
    for k, v in enumerate(SIGMA):
        y = 16 + 45 * k
        s.text(58, y + 20, f'σ{"₁₂₃₄₅"[k]}', at='end', bold=True)
        s.bar(70, y, v * 2.2, 28, ORANGE if k < 2 else GREY)
        s.text(82 + v * 2.2, y + 20, num(v), at='start', bold=True)
    s.line(470, 18, 470, 88, INK, 1.5)
    s.text(484, 58, t['bag'], at='start', bold=True)
    s.line(470, 108, 470, 222, INK, 1.5)
    s.text(484, 170, t['home'], at='start', bold=True)
    s.text(190, 126, t['next'], at='start', size=15)
    return s


def ear(t, num):
    s = Sheet(700, 300)
    x, y, r = 140, 160, 84
    c, w = cos(pi * .32), sin(pi * .32)
    s.text(x, 28, t['goes'], bold=True)
    s.ring(x, y, r, r, INK, 2, '')
    s.line(x - 1.28 * r * c, y + 1.28 * r * w, x + 1.28 * r * c, y - 1.28 * r * w, INK, 1.5, '6 5')
    s.arrow(x, y, x + r, y, ORANGE, 2)
    s.arrow(x, y, x, y - r, BLUE, 2)
    s.arrow(x, y, x + r * c, y - r * w, INK, 5)
    s.text(x + 1.28 * r * c + 6, y - 1.28 * r * w + 8, t['silent'], at='start', size=15)
    s.arrow(262, y, 312, y, INK, 2.5)
    x, u = 510, 1.02
    s.text(x, 28, t['out'], bold=True)
    s.poly([(x + 160 * u * cos(i * pi / 90), y - 80 * u * sin(i * pi / 90)) for i in range(180)], DOUGH, CRUST, 2)
    s.ring(x, y, 80 * u, 80 * u, GREY, 1.5)
    s.arrow(x, y, x + 160 * u, y, ORANGE, 2)
    s.arrow(x, y, x, y - 80 * u, BLUE, 2)
    s.arrow(x, y, x + 160 * u * c, y - 80 * u * w, INK, 5)
    s.text(x + 110, y + 20, num(160), size=15)
    s.text(x - 10, y - 38, num(80), size=15, at='end')
    s.text(x, y + 82 * u + 28, t['least'], bold=True)
    return s


def rows(t, num):
    s = Sheet(700, 210)
    for k, v in enumerate((FAST, SLOW, EQUAL)):
        x = 30 + 232 * k
        s.text(x + 90, 24, t['fall'][k], bold=True)
        for i, a in enumerate(v):
            h = a * .62
            s.rect(x + 37 * i, 160 - h, 28, h, ORANGE if i < 2 else GREY)
            s.text(x + 37 * i + 14, 154 - h, num(a), size=14)
        s.line(x - 6, 160, x + 184, 160, INK, 1.5)
        s.text(x + 90, 188, f"{t['came']}: {num(round(100 * share(v, 2)))}%", size=15)
    return s


def pond(t, num):
    s, u, w = Sheet(700, 330), 32, 118
    base, x0 = 306, 24

    def h(v):
        return base - (v - 5) * u

    for k, v in enumerate(VALLEY[0][4:]):
        x = x0 + k * w
        if v < WATER:
            s.rect(x, h(WATER), w, u * (WATER - v), BLUE, None, opacity=.45)
        s.rect(x, h(v), w, base - h(v), EARTH, None, opacity=.45)
        s.line(x, h(v), x + w, h(v), CRUST, 3)
        s.text(x + w / 2, base - 16, f'{num(v)} m', bold=True)
    s.line(x0 - 14, h(10), x0 + 4 * w + 14, h(10), ORANGE, 3, '8 6')
    s.text(x0 + 4 * w + 22, h(10) + 5, t['packed'], at='start', size=15)
    s.line(x0 + w, h(WATER), x0 + 2 * w, h(WATER), BLUE, 2)
    s.line(x0 + 2 * w, h(WATER), x0 + 4 * w + 14, h(WATER), BLUE, 1, '3 5')
    s.text(x0 + 4 * w + 22, h(WATER) + 5, t['water'], at='start', size=15)
    s.add(person('abel', x0 + 1.5 * w, h(7), 1.75 * u / 128, 1, 35))
    s.rect(x0 + w, h(WATER), w, u, BLUE, None, opacity=.35)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=204)
    return s


def draw(lang, t, num):
    pictures = (valley, bags, piece, sums, bars, ear, rows, pond, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
