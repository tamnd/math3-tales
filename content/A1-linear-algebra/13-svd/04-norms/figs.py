"""The eight pictures of A1 13.4: three norms in one triangle, an error that grows, and the way to the nearest machine that flattens."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import FARMER, GUESS, LUNCH, OTHER, TURNED, go

DOUGH, CRUST, VIOLET = '#f0d9ae', '#8a5a24', '#8a63b0'
TEXT = {
    'en': dict(
        comma=', ', farmer="The farmer's machine", other="The neighbour's machine", inn='goes in', out='comes out', oliver='Oliver, longest pull', abel='Professor Abel, all squares', alice='Alice, sum of the pulls',
        before='Before the turn', after='After the turn', long='length 5', sq='sum of the squares', join=' and ', stall=['Goes in', 'Comes out', 'Oliver reads', 'Oliver answers'],
        slip='slip', part=['1 part in 1,000', '1 part in 10'], back='divided by 10 and 0.1', det='determinant', short='comes out', small='harmless', bad='dangerous', lost='filed off',
        road=[('Operator norm', 'how long at most?'), ('Frobenius norm', 'how large is the table?'), ('Nuclear norm', 'how much altogether?'), ('κ = σ₁/σₙ', 'how much can errors grow?'), ('Smallest σ', 'how far is the ruin?')],
        titles=['A disc becomes a stick of half-length 5 in one machine, and an ellipse with the arms 4 and 3 in the other',
                'For 5 and 0 all three measures are 5. For 4 and 3 there is a right triangle with the longer side 4, the slanted side 5 and the way round 7',
                'The columns (3, 4) and (0, 5) turn to (5, 0) and (4, 3), and both keep the length 5',
                'The arrow (1, 0) becomes (10, 0), is read as (10, 0.01), and is answered as (1, 0.1)',
                'Four ellipses with κ = 1, 2, 3 and 100, from a circle to a line',
                'A square that becomes a small square with the area 0.01, and a square that becomes a long thin strip of area 1',
                'Four ellipses with the arms 4 and 3, 4 and 2, 4 and 1, 4 and 0',
                'Five boxes: operator norm, Frobenius norm, nuclear norm, condition number, smallest singular value']),
    'vi': dict(
        comma='; ', farmer='Máy của bác nông dân', other='Máy của ông hàng xóm', inn='đi vào', out='đi ra', oliver='Oliver, cú kéo dài nhất', abel='Giáo sư Abel, mọi bình phương', alice='Alice, tổng các lực kéo',
        before='Trước khi xoay', after='Sau khi xoay', long='dài 5', sq='tổng các bình phương', join=' và ', stall=['Đi vào', 'Đi ra', 'Oliver đọc', 'Oliver trả lời'],
        slip='độ lệch', part=['1 phần 1.000', '1 phần 10'], back='chia cho 10 và 0,1', det='định thức', short='đi ra', small='vô hại', bad='đáng ngại', lost='mòn đi',
        road=[('Chuẩn toán tử', 'dài nhất bao nhiêu?'), ('Chuẩn Frobenius', 'bảng số lớn cỡ nào?'), ('Chuẩn hạt nhân', 'tổng cộng bao nhiêu?'), ('κ = σ₁/σₙ', 'sai số lớn lên mấy lần?'), ('σ nhỏ nhất', 'còn cách chỗ hỏng bao xa?')],
        titles=['Hình tròn thành cái que với nửa độ dài 5 ở một máy, thành elip có hai cánh 4 và 3 ở máy kia',
                'Với 5 và 0, cả ba cách đo đều cho 5. Với 4 và 3, ta có tam giác vuông với cạnh góc vuông dài 4, cạnh huyền 5 và đường vòng 7',
                'Hai cột (3; 4) và (0; 5) xoay thành (5; 0) và (4; 3), cả hai vẫn dài 5',
                'Mũi tên (1; 0) thành (10; 0), được đọc là (10; 0,01), và câu trả lời là (1; 0,1)',
                'Bốn elip với κ = 1, 2, 3 và 100, từ hình tròn đến một nét mảnh',
                'Hình vuông thành hình vuông nhỏ có diện tích 0,01, và hình vuông thành dải dài mảnh có diện tích 1',
                'Bốn elip có hai cánh 4 và 3, 4 và 2, 4 và 1, 4 và 0',
                'Năm ô: chuẩn toán tử, chuẩn Frobenius, chuẩn hạt nhân, số điều kiện, giá trị kỳ dị nhỏ nhất']),
}


def blob(s, m, cx, cy, u):
    s.poly([(cx + p[0] * u, cy - p[1] * u) for p in (go(m, (cos(i * pi / 90), sin(i * pi / 90))) for i in range(180))], DOUGH, CRUST, 2)


def plate(s, x, y, m, num, w=30):
    s.rect(x - w - 6, y - 30, 2 * w + 12, 60, '#e8c766', INK, 1.5, 5)
    for i, row in enumerate(m):
        for j, v in enumerate(row):
            s.text(x - w / 2 + w * j, y - 6 + 25 * i, num(v), bold=True, size=17)


def ray(s, p, x, y, u, colour, width=4, dash=''):
    s.arrow(x, y, x + p[0] * u, y - p[1] * u, colour, width, dash)


def point(t, num, p):
    return f"({num(p[0])}{t['comma']}{num(p[1])})"


def same(t, num):
    s, u, y = Sheet(700, 290), 23, 165
    for x0, m, name, vals in ((0, FARMER, 'farmer', (5, 0)), (355, OTHER, 'other', (4, 3))):
        s.text(x0 + 172, 28, t[name], bold=True)
        blob(s, ((1, 0), (0, 1)), x0 + 40, y, u)
        ray(s, (1, 0), x0 + 40, y, u, ORANGE)
        ray(s, (0, 1), x0 + 40, y, u, BLUE)
        plate(s, x0 + 132, y, m, num)
        s.arrow(x0 + 70, y, x0 + 90, y, INK, 2.5)
        s.arrow(x0 + 174, y, x0 + 196, y, INK, 2.5)
        x = x0 + 268
        blob(s, m, x, y, u)
        ray(s, go(m, (1, 0)), x, y, u, ORANGE)
        ray(s, go(m, (0, 1)), x, y, u, BLUE)
        s.text(x0 + 172, 282, f"σ₁ = {vals[0]},  σ₂ = {vals[1]}", bold=True)
    s.line(350, 45, 350, 265, PALE, 2)
    return s


def triangle(t, num):
    s, u = Sheet(700, 330), 46
    y = 190
    s.text(125, 28, t['farmer'], bold=True)
    s.line(20, y - 6, 20 + 5 * u, y - 6, ORANGE, 4)
    s.line(20, y, 20 + 5 * u, y, VIOLET, 4)
    s.line(20, y + 6, 20 + 5 * u, y + 6, BLUE, 4)
    s.text(135, y - 20, 'σ₁ = 5,  σ₂ = 0')
    x = 370
    s.text(x + 92, 28, t['other'], bold=True)
    y = 200
    s.line(x, y + 7, x + 4 * u + 7, y + 7, BLUE, 4)
    s.line(x + 4 * u + 7, y + 7, x + 4 * u + 7, y - 3 * u, BLUE, 4)
    s.line(x, y, x + 4 * u, y, ORANGE, 4)
    s.line(x + 4 * u, y, x + 4 * u, y - 3 * u, GREY, 1.5)
    s.line(x, y - 2, x + 4 * u, y - 3 * u, VIOLET, 4)
    s.poly([(x + 4 * u - 12, y - 3), (x + 4 * u - 12, y - 14), (x + 4 * u - 2, y - 14)], stroke=INK, width=1.5, closed=False)
    s.text(x + 2 * u, y + 30, 'σ₁ = 4')
    s.text(x + 4 * u + 18, y - 1.5 * u + 5, 'σ₂ = 3', at='start')
    for k, (c, name, a, b) in enumerate(((ORANGE, 'oliver', 5, 4), (VIOLET, 'abel', 5, 5), (BLUE, 'alice', 5, 7))):
        yy = 262 + 26 * k
        s.line(150, yy - 5, 184, yy - 5, c, 5)
        s.text(196, yy, t[name], at='start', size=15)
        s.text(90, yy, a, bold=True)
        s.text(x + 122, yy, b, bold=True)
    return s


def turned(t, num):
    s, u, y = Sheet(700, 292), 27, 195
    for x, m, name, words in ((100, LUNCH, 'before', '9 + 16 + 25 = 50'), (440, TURNED, 'after', '25 + 16 + 9 = 50')):
        s.text(x + 60, 28, t[name], bold=True)
        for i in range(-1, 6):
            s.line(x + i * u, y + u, x + i * u, y - 5 * u, PALE if i else GREY, 1 if i else 1.5)
            s.line(x - u, y - i * u, x + 5 * u, y - i * u, PALE if i else GREY, 1 if i else 1.5)
        p, q = zip(*m, strict=True)
        ray(s, p, x, y, u, ORANGE)
        ray(s, q, x, y, u, BLUE)
        plate(s, x + 205, y - 40, m, num)
        s.text(x + 60, y + 60, words, bold=True)
        s.text(x + 60, y + 84, t['sq'], size=15)
    s.text(100 + 3 * u + 8, y - 4 * u - 6, t['long'], at='start', size=14)
    s.text(100 - 8, y - 5 * u + 24, t['long'], at='end', size=14)
    s.text(440 + 4 * u - 14, y - 3 * u - 12, t['long'], at='middle', size=14)
    s.text(440 + 3.4 * u, y + 20, t['long'], size=14)
    s.arrow(355, 155, 400, 155, INK, 2.5)
    return s


def stall(t, num):
    s = Sheet(700, 230)
    y = 130
    for x, k, p, length, up in ((30, 0, (1, 0), 60, 0), (170, 1, (10, 0), 120, 0), (370, 2, (10, .01), 120, 7), (570, 3, GUESS, 60, 40)):
        s.text(x + length / 2 + 4, 28, t['stall'][k], bold=True)
        s.arrow(x, y, x + length, y, ORANGE, 5)
        if up:
            s.arrow(x + length, y, x + length, y - up, BLUE, 5, head=9)
            s.text(x + length, y - up - 12, t['slip'], size=15)
            s.text(x + length / 2 + 4, 200, t['part'][k - 2], size=15, bold=True)
        s.text(x + length / 2 + 4, y + 32, point(t, num, p), bold=True)
    for x in (108, 308, 510):
        s.arrow(x, y, x + 42, y, INK, 2)
    s.text(532, 222, t['back'], size=14)
    return s


def thin(t, num):
    s = Sheet(700, 210)
    for k, (a, b) in enumerate(((1, 1), (4, 2), (3, 1), (10, .1))):
        x = 92 + 172 * k
        s.ring(x, 100, 72, 72, PALE, 1.5)
        r = 72 * b / a
        s.poly([(x + 72 * cos(i * pi / 90), 100 - r * sin(i * pi / 90)) for i in range(180)], DOUGH, CRUST, 2 if r > 2 else 1)
        s.arrow(x, 100, x + 72, 100, ORANGE, 3)
        if r > 2:
            s.arrow(x, 100, x, 100 - r, BLUE, 3)
        s.text(x, 200, f'κ = {num(a / b)}', bold=True, size=17)
    return s


def dets(t, num):
    s = Sheet(700, 290)
    for y, m, w, h, d, k, name in ((82, ((.1, 0), (0, .1)), 4, 4, .01, 1, 'small'), (212, ((10, 0), (0, .1)), 400, 4, 1, 100, 'bad')):
        s.rect(28, y - 20, 40, 40, SAND, INK, 1.5)
        plate(s, 150, y, m, num, 36)
        s.arrow(80, y, 100, y, INK, 2.5)
        s.arrow(200, y, 226, y, INK, 2.5)
        s.rect(250, y - h / 2, w, h, ORANGE, INK, 1)
        s.text(250, y + 40, f"{t['det']} {num(d)},  κ = {k},  {t[name]}", at='start', bold=True)
    s.text(45, 28, t['inn'], size=15)
    s.text(250, 28, t['short'], size=15, at='start')
    s.line(20, 147, 680, 147, PALE, 1.5)
    return s


def file(t, num):
    s, u, y = Sheet(700, 230), 19, 100
    for k, b in enumerate((3, 2, 1, 0)):
        x = 92 + 172 * k
        s.ring(x, y, 4 * u, 3 * u, GREY, 1.5)
        if b:
            s.ring(x, y, 4 * u, b * u, CRUST, 2, '')
            s.path(f'M{x - 4 * u} {y}a{4 * u} {b * u} 0 1 0 {8 * u} 0a{4 * u} {b * u} 0 1 0 {-8 * u} 0z', DOUGH, CRUST)
            s.arrow(x, y, x, y - b * u, BLUE, 3.5)
        else:
            s.line(x - 4 * u, y, x + 4 * u, y, CRUST, 4)
        s.arrow(x, y, x + 4 * u, y, ORANGE, 3.5)
        s.text(x, 194, f"4{t['join']}{b}", bold=True, size=17)
        s.text(x, 218, f"{t['lost']} {3 - b}", size=15)
        if k < 3:
            s.arrow(x + 80, 189, x + 98, 189, INK, 2)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=204)
    return s


def draw(lang, t, num):
    pictures = (same, triangle, turned, stall, thin, dets, file, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
