"""The eight pictures of A1 11.4: the tongue, the hidden figure, two nearly parallel columns, the shadow, A = QR, the stairs and the ribbon."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import PARTS, Q1, Q2, SW, SWW, WEEKS, four

BRASS, DARK = '#d8b24c', '#8a6a1f'
TEXT = {
    'en': dict(
        ask='100 : 0 = ?', products=('5 · 12,199,230', '7,810 · 7,810'), windows='four windows', dial='how many places', tongue='the tongue', paper='On paper', rounded='rounded', same='twice the same number', seventh='the first difference: figure 7',
        ones='ones', weeks='weeks 1560 to 1564', middle='weeks −2 to 2', angle='in truth 0.05°', right='right angle', before='First night', after='Middle Sunday',
        shadow='the shadow: 1562 times the ones', rest='what is left:', of='columns', q='right angles, length 1', r='lengths and shadows',
        first='1. Begin here: one unknown', second='2. One step up: b is known', length='squared length of the heights: 127', parts=['mean height', 'growth', 'residual'], never='no answer reaches this',
        road=[('Columns', 'nearly parallel'), ('Take the shadow away', 'a right angle is left'), ('Length 1', 'these arrows are Q'),
              ('R', 'remembers what was taken'), ('Rx = Qᵀb', 'two dot products'), ('From the bottom up', 'one unknown at a time')],
        titles=['Oliver at a brass machine with four windows. A card asks for 100 divided by 0, and a strip of paper hangs out of the slot',
                'The numbers 60,996,150 and 60,996,100 figure by figure, with the first difference in the seventh. After rounding, the four windows show 6100 both times',
                'Two arrows in nearly the same direction, ones and weeks, beside two arrows at a right angle, ones and weeks counted from the middle',
                'The column of weeks as a slanted arrow, its shadow on the column of ones, and the upright rest from -2 to 2',
                'The matrix with ones and weeks equals Q with entries 0.4472 and -0.6325 to 0.6325, times R with 2.236, 3493, 0 and 3.162',
                'Two stairs. The lower one gives b = 1.4, the upper one gives a = -2182',
                'A bar of the length 127 in three pieces: 105.8 for the mean height, 19.6 for the growth and 1.6 for the residual',
                'Six steps from nearly parallel columns to an answer']),
    'vi': dict(
        ask='100 : 0 = ?', products=('5 · 12 199 230', '7810 · 7810'), windows='bốn ô cửa', dial='số chữ số', tongue='cái lưỡi', paper='Trên giấy', rounded='làm tròn', same='hai lần như nhau', seventh='khác nhau từ chữ số thứ 7',
        ones='toàn số 1', weeks='tuần 1560 đến 1564', middle='tuần −2 đến 2', angle='thật ra là 0,05°', right='góc vuông', before='Đếm từ đêm đầu tiên', after='Đếm từ chủ nhật ở giữa',
        shadow='cái bóng: 1562 lần cột toàn số 1', rest='phần còn lại:', of='các cột', q='góc vuông, độ dài 1', r='độ dài và cái bóng',
        first='1. Bắt đầu ở đây: một ẩn', second='2. Lên một bậc: đã biết b', length='bình phương độ dài của các chiều cao: 127', parts=['chiều cao trung bình', 'lớn lên', 'phần dư'], never='chọn a, b nào cũng không với tới',
        road=[('Các cột', 'gần như song song'), ('Bớt cái bóng', 'còn lại góc vuông'), ('Độ dài 1', 'các mũi tên ấy là Q'),
              ('R', 'ghi những gì đã bớt'), ('Rx = Qᵀb', 'hai tích vô hướng'), ('Từ dưới lên', 'mỗi lần một ẩn')],
        titles=['Oliver bên chiếc máy đồng có bốn ô cửa. Tấm thẻ hỏi 100 chia cho 0, một dải giấy thò ra từ khe máy',
                'Hai số 60 996 150 và 60 996 100, từng chữ số một, khác nhau từ chữ số thứ bảy. Làm tròn xong, cả hai lần bốn ô cửa đều hiện 6100',
                'Hai mũi tên gần cùng hướng, cột toàn số 1 và cột tuần, bên cạnh hai mũi tên vuông góc khi đếm tuần từ giữa',
                'Cột tuần là mũi tên xiên, cái bóng của nó trên cột toàn số 1, và phần còn lại đứng thẳng, từ -2 đến 2',
                'Ma trận có cột toàn số 1 và cột tuần bằng Q với các số 0,4472 và từ -0,6325 đến 0,6325, nhân với R có 2,236; 3493; 0 và 3,162',
                'Hai bậc thang. Bậc dưới cho b = 1,4, bậc trên cho a = -2182',
                'Một thanh dài 127 cắt làm ba khúc: 105,8 cho chiều cao trung bình, 19,6 cho sự lớn lên và 1,6 cho phần dư',
                'Sáu bước từ hai cột gần song song tới một đáp số']),
}


def machine(t, num):
    s = Sheet(700, 380)
    s.line(60, 350, 640, 350, GREY, 2)
    s.rect(250, 100, 270, 215, BRASS, DARK, 3, r=16)
    s.rect(270, 315, 40, 35, DARK, r=3)
    s.rect(460, 315, 40, 35, DARK, r=3)
    s.rect(312, 22, 146, 92, '#fffdf4', INK, 1.5, r=3)
    s.text(385, 62, t['ask'], bold=True, size=20)
    s.rect(302, 96, 166, 10, DARK, r=4)
    for i, c in enumerate('1000'):
        s.rect(276 + i * 42, 140, 36, 46, '#fffdf4', INK, 2, r=4)
        s.text(294 + i * 42, 171, c, size=24, bold=True)
    s.ring(482, 163, 23, 23, INK, 2, '')
    s.line(482, 163, 494, 147, ORANGE, 3)
    s.line(276, 205, 436, 205, INK, 1.2)
    s.text(356, 224, t['windows'], size=15)
    s.line(504, 156, 542, 138, GREY, 1.2)
    s.text(546, 138, t['dial'], at='start', size=15)
    # the mouth and the tongue of paper
    s.rect(330, 240, 110, 12, INK, r=5)
    s.path('M346 246C346 290 338 300 350 330C358 352 392 352 396 334C400 318 380 318 382 330L382 330C384 322 392 322 392 332C388 344 366 340 364 326C366 300 424 300 424 246Z', fill='#fffdf4', stroke=INK, width=1.6)
    s.line(430, 285, 542, 265, GREY, 1.2)
    s.text(546, 270, t['tongue'], at='start', size=15, bold=True)
    # the crank and Oliver
    s.line(250, 200, 214, 200, DARK, 7)
    s.line(214, 200, 214, 238, DARK, 7)
    s.line(214, 238, 190, 238, INK, 7)
    s.add(kit.person('oliver', 130, 350, 1.55, 1, 8))
    s.add(kit.cat(596, 350, 1.0, -1))
    return s


def windows(t, num):
    s = Sheet(700, 270)
    a, b = str(5 * SWW), str(SW * SW)
    s.text(280, 34, t['paper'], bold=True)
    s.text(590, 34, t['windows'], bold=True)
    s.rect(484, 50, 212, 148, BRASS, DARK, 2, r=12, opacity=.55)
    for row, n in enumerate((a, b)):
        y = 62 + row * 68
        s.text(150, y + 35, t['products'][row], at='end', size=16)
        for i, c in enumerate(n):
            x, hit = 164 + i * 29 + (i > 1) * 8 + (i > 4) * 8, i == 6
            s.rect(x, y + 5, 26, 46, ORANGE if hit else '#e9e9e9', INK if hit else None, 1.8, r=4, opacity=.35 if hit else 1)
            s.text(x + 13, y + 36, c, size=22, bold=hit)
        s.arrow(420, y + 28, 476, y + 28, INK, 2)
        for i, c in enumerate(str(int(four(float(n))))[:4]):
            s.rect(494 + i * 49, y, 44, 56, '#fffdf4', INK, 1.8, r=4)
            s.text(516 + i * 49, y + 38, c, size=26, bold=True)
    s.text(446, 74, t['rounded'], size=15)
    s.line(367, 188, 367, 212, ORANGE, 2)
    s.text(367, 236, t['seventh'], size=15, bold=True)
    s.text(590, 226, t['same'], size=15, bold=True)
    return s


def columns(t, num):
    s = Sheet(700, 300)
    x, y = 50, 235
    s.arrow(x, y, x + 280, y, BLUE, 4, head=13)
    s.arrow(x, y, x + 276, y - 40, ORANGE, 4, head=13)
    s.arc(x, y, 190, 0, 8.2, INK, 2)
    s.text(x + 270, y + 26, t['ones'], at='end', size=16)
    s.text(x + 200, y - 66, t['weeks'], size=16)
    s.line(x + 189, y - 14, x + 120, y + 30, GREY, 1.2)
    s.text(x + 118, y + 46, t['angle'], size=15, bold=True)
    s.text(190, 40, t['before'], bold=True)
    x = 430
    s.arrow(x, y, x + 200, y, BLUE, 4, head=13)
    s.arrow(x, y, x, y - 150, ORANGE, 4, head=13)
    s.poly([(x, y - 18), (x + 18, y - 18), (x + 18, y)], stroke=INK, width=1.8, closed=False)
    s.text(x + 26, y - 26, t['right'], at='start', size=15, bold=True)
    s.text(x + 190, y + 26, t['ones'], at='end', size=16)
    s.text(x + 14, y - 134, t['middle'], at='start', size=16)
    s.text(520, 40, t['after'], bold=True)
    s.line(366, 60, 366, 270, GREY, 1, '4 5')
    return s


def shadow(t, num):
    s = Sheet(700, 310)
    x, y, w, h = 70, 240, 430, 150
    for k in range(1, 9):
        s.line(x + w - k * w / 9 + 0, y - h + k * h / 9 + 8, x + w - k * w / 9, y - 8, GREY, 1, '2 5')
    s.arrow(x, y, x + w, y, BLUE, 7, head=15)
    s.arrow(x, y, x + w, y - h, INK, 3.5, head=13)
    s.arrow(x + w, y, x + w, y - h, ORANGE, 4.5, head=13)
    s.poly([(x + w - 18, y), (x + w - 18, y - 18), (x + w, y - 18)], stroke=INK, width=1.8, closed=False)
    s.text(x + 160, y - 94, t['weeks'], at='end', size=16)
    s.text(x + w / 2, y + 30, t['shadow'], size=16)
    s.text(x + w + 18, y - h / 2 - 8, t['rest'], at='start', size=16)
    s.text(x + w + 18, y - h / 2 + 14, t['middle'], at='start', size=16, bold=True)
    return s


def factors(t, num):
    s, y = Sheet(700, 300), 50
    s.matrix(24, y, [[1, k] for k in WEEKS], 56, 38, lambda i, j: (GREY, .12))
    s.text(166, y + 103, '=', size=24)
    s.matrix(192, y, [[num(p, 4), num(round(q, 4), 4) if q else 0] for p, q in zip(Q1, Q2, strict=True)], 82, 38, lambda i, j: (ORANGE if j else BLUE, .18))
    s.text(383, y + 103, '·', size=28)
    s.matrix(410, y + 57, [[num(2.236, 3), 3493], [0, num(3.162, 3)]], 76, 38, lambda i, j: (PALE if i > j else SAND, .9 if i > j else .5))
    s.text(80, 30, 'A', bold=True, size=20)
    s.text(276, 30, 'Q', bold=True, size=20)
    s.text(490, y + 36, 'R', bold=True, size=20)
    s.text(80, 284, t['of'], size=15)
    s.text(276, 284, t['q'], size=15)
    s.text(490, y + 166, t['r'], size=15)
    return s


def stairs(t, num):
    s = Sheet(700, 330)
    s.poly([(150, 300), (150, 200), (330, 200), (330, 100), (690, 100), (690, 300)], SAND, None, opacity=.55)
    s.line(20, 300, 150, 300, INK, 2.5)
    s.poly([(150, 300), (150, 200), (330, 200), (330, 100), (690, 100)], stroke=INK, width=2.5, closed=False)
    s.text(166, 232, t['first'], at='start', size=15, bold=True)
    s.text(166, 260, f"{num(3.162, 3)} b = {num(4.427, 3)}", at='start', size=17)
    s.text(166, 286, f"b = {num(1.4)}", at='start', size=17, bold=True, colour=BLUE)
    s.text(400, 132, t['second'], at='start', size=15, bold=True)
    s.text(400, 160, f"{num(2.236, 3)} a + 3493 · {num(1.4)} = {num(10.29)}", at='start', size=17)
    s.text(400, 186, 'a = −2182', at='start', size=17, bold=True, colour=BLUE)
    s.add(kit.person('alice', 80, 300, 1.15, 1, 30))
    s.arrow(112, 210, 150, 178, ORANGE, 3)
    s.arrow(290, 110, 328, 78, ORANGE, 3)
    return s


def ribbon(t, num):
    s, x, y, u = Sheet(700, 250), 32, 100, 5
    s.size(x, y - 34, x + 127 * u, y - 34, t['length'])
    for v, c, word in zip(PARTS, (BLUE, ORANGE, INK), t['parts'], strict=True):
        s.rect(x, y, v * u, 52, c, opacity=.3 if c != INK else 1)
        s.rect(x, y, v * u, 52, 'none', INK, 1.5)
        if c != INK:
            s.text(x + v * u / 2, y + 32, num(v), bold=True, size=18)
            s.text(x + v * u / 2, y + 74, word, size=15)
        x += v * u
    s.line(x - 4, y + 54, x - 4, y + 104, INK, 1.4)
    s.text(690, y + 122, f"{t['parts'][2]} {num(PARTS[2])}: {t['never']}", at='end', size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (machine, windows, columns, shadow, factors, stairs, ribbon, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
