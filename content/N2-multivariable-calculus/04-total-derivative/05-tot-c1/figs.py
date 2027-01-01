"""The six pictures of tale 4.5: 41 posts, the walk around the corner, slopes beside a post, the pond, and the chain of the four properties."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mountain import SNOW, Map, arrow, compass, height
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import POSTS, beside, pond, pond_slope

RED = '#b3261e'
TEXT = {
    'en': dict(
        N='N', E='E', post='the post', start='1200 m', corner='1229.9 m', end='1259.8 m', says='the board: 1260 m', one='only x moves', two='only y moves', km='km',
        hut='at the hut', model='at the first model', east='slope to the east', x='x, in km', y='y, in units of 10 cm', board='board', d='distance from the middle, in m',
        chain=['slopes without', 'a jump'], chain2=[('Partial derivatives', 'are continuous'), ('A board', 'fits'), ('A slope along', 'each line'), ('Both partial', 'derivatives')],
        back=['the pond', 'second model', 'first model'], firm='no jump in the ground', tent='the tip of a tent',
        road=[('Around the corner', 'east, then north'), ('One letter a leg', 'mean value theorem'), ('Slopes beside the post', 'near those of the board'), ('The gap', 'small for the distance'), ('The board fits', 'sign the form'), ('The slopes jump?', 'then the long test')],
        titles=['A square map with contour lines and 41 posts: 25 at the crossings of the kilometre lines and 16 in the middles of the squares',
                'A walk on the map: from the post to the east, and then to the north, with the heights 1200, 1229.9 and 1259.8 metres',
                'Two charts of the slope to the east near a post. At the hut the line is flat. At the plaster model it shoots up to both sides and jumps at the middle',
                'The ripples of the pond between two dashed curves, and below them the slope that runs to and fro between minus 1 and 1',
                'A row of four boxes with arrows to the right, and one box with no jump below. Crossed arrows lead back',
                'Six steps: around the corner, one letter a leg, slopes beside the post, the gap, the board fits, the slopes jump']),
    'vi': dict(
        N='B', E='Đ', post='cây cọc', start='1200 m', corner='1229,9 m', end='1259,8 m', says='tấm ván: 1260 m', one='chỉ x thay đổi', two='chỉ y thay đổi', km='km',
        hut='ở căn nhà gỗ', model='ở mô hình thứ nhất', east='độ dốc về đông', x='x, tính bằng km', y='y, mỗi đơn vị 10 cm', board='tấm ván', d='khoảng cách đến giữa ao, tính bằng m',
        chain=['độ dốc', 'không nhảy'], chain2=[('Đạo hàm riêng', 'liên tục'), ('Có tấm ván', 'vừa khít'), ('Có độ dốc theo', 'mọi đường thẳng'), ('Có hai', 'đạo hàm riêng')],
        back=['cái ao', 'mô hình thứ hai', 'mô hình thứ nhất'], firm='mặt đất không nhảy bậc', tent='chóp lều',
        road=[('Đi vòng', 'sang đông, rồi lên bắc'), ('Mỗi chặng một chữ', 'định lý trung bình'), ('Độ dốc quanh cọc', 'gần với của tấm ván'), ('Khe hở', 'nhỏ so với khoảng cách'), ('Ván vừa khít', 'ký vào giấy'), ('Độ dốc có nhảy?', 'vậy phải thử kiểu dài')],
        titles=['Bản đồ vuông với các đường mức và 41 cây cọc: 25 cây ở chỗ các đường kilômét cắt nhau và 16 cây ở giữa các ô',
                'Lối đi trên bản đồ: từ cây cọc về đông, rồi lên bắc, với các độ cao 1200, 1229,9 và 1259,8 mét',
                'Hai biểu đồ độ dốc về đông ở gần một cây cọc. Ở căn nhà gỗ đường gần như nằm ngang. Ở mô hình thạch cao đường vọt lên và nhảy tại điểm giữa',
                'Gợn sóng trên ao chạy giữa hai đường nét đứt, bên dưới là độ dốc chạy đi chạy lại giữa trừ 1 và 1',
                'Bốn ô xếp thành hàng với các mũi tên sang phải, và một ô không có bước nhảy ở dưới. Các mũi tên quay lại bị gạch chéo',
                'Sáu bước: đi vòng, mỗi chặng một chữ, độ dốc quanh cọc, khe hở, ván vừa khít, độ dốc có nhảy']),
}


def one(s, t, num):
    m = Map(s, 330, 206, 92)
    for i in (-1, 0, 1):
        m.line((i, -2), (i, 2), '#cfd6dc', 1)
        m.line((-2, i), (2, i), '#cfd6dc', 1)
    m.contours(height, [900, 1000, 1100, 1300, 1400, 1500])
    m.middle('#5b6b7a', 2)
    for x, y in POSTS:
        m.dot(x, y, RED if (x, y) == (0, 0) else INK, 8 if (x, y) == (0, 0) else 4.5)
    for level, x, y in ((1500, .55, 1.22), (900, -.55, -1.22), (1200, 1.72, 1.56)):
        a, b = m.at(x, y)
        s.rect(a - 19, b - 11, 38, 19, SNOW, r=3)
        s.text(a, b + 4, str(level), size=14)
    m.numbers([-2, -1, 0, 1, 2], [-2, -1, 0, 1, 2], num)
    compass(s, 590, 60, t, 20)
    s.dot(570, 150, RED, 8)
    s.text(586, 155, t['post'], at='start', size=15)
    s.text(530, 410, t['km'], GREY, at='start', size=14)


def two(s, t, num):
    m = Map(s, 250, 270, 2100, (-.02, .125), (-.018, .118))
    m.line((0, 0), (.1, .1), GREY, 1.5, '6 5')
    m.arrow((0, 0), (.1, 0), BLUE, 4)
    m.arrow((.1, 0), (.1, .1), BLUE, 4)
    q = (1 / 300) ** .5
    for x, y, name, dx, dy in ((q, 0, 'Q', 0, 24), (.1, q, 'R', 18, 5)):
        m.dot(x, y, ORANGE, 6)
        m.text(x, y, name, dx, dy, bold=True)
    m.dot(0, 0, RED, 7)
    m.dot(.1, .1, INK, 6)
    m.text(0, 0, t['start'], -50, 24, at='end', size=15, bold=True)
    s.text(530, m.at(0, 0)[1] + 5, t['corner'], at='start', size=15, bold=True)
    s.text(530, m.at(0, .1)[1] - 2, t['end'], at='start', size=15, bold=True)
    s.text(530, m.at(0, .1)[1] + 20, t['says'], at='start', size=15)
    m.text(.028, 0, t['one'], 0, 24, size=15)
    m.text(.1, .028, t['two'], -12, 0, at='end', size=15)
    m.text(0, 0, t['post'], -50, 5, at='end', size=15)
    m.numbers([0, .1], [.1], num)
    s.text(m.at(.125, 0)[0], m.at(0, -.018)[1] + 18, t['km'], GREY, at='end', size=14)
    compass(s, 60, 50, t, 18)


def axes(s, x, y, w, h, xs, ys, at, num):
    """A frame with numbers. at gives the place on the sheet."""
    s.rect(x, y, w, h, '#fbfcfd', GREY, 1)
    for i in xs:
        a = at(i, 0)[0]
        s.line(a, y + h, a, y + h + 5, GREY, 1)
        s.text(a, y + h + 20, num(i), GREY, size=14)
    for j in ys:
        b = at(0, j)[1]
        s.line(x - 5, b, x, b, GREY, 1)
        s.text(x - 9, b + 5, num(j), GREY, at='end', size=14)


def three(s, t, num):
    x, y, w, h = 60, 60, 250, 180

    def at(a, b):
        return x + w / 2 + a * 1150, y + h - b * .5
    axes(s, x, y, w, h, (-.1, 0, .1), (0, 100, 200, 300), at, num)
    s.curve([at(i / 100, arrow(i / 100, 0)[0]) for i in range(-10, 11)], BLUE, 3)
    s.dot(*at(0, 300), RED, 6)
    s.text(x + w / 2, y - 30, t['hut'], bold=True)
    s.text(x + w / 2, y + h + 44, t['x'], size=15)
    u = 410

    def to(a, b):
        return u + w / 2 + a * 1150, y + h / 2 - b * .9
    axes(s, u, y, w, h, (-.1, 0, .1), (-100, -50, 0, 50, 100), to, num)
    s.line(u, y + h / 2, u + w, y + h / 2, GREY, 1)
    for sign in (-1, 1):
        s.curve([to(sign * v, beside(sign * v)) for v in [.01 * 1.06 ** i for i in range(40)]], BLUE, 3)
    s.dot(*to(0, 0), RED, 6)
    s.text(u + w / 2, y - 30, t['model'], bold=True)
    s.text(u + w / 2, y + h + 44, t['y'], size=15)
    s.text(x - 36, y - 10, t['east'], at='start', size=14)
    s.text(u - 36, y - 10, t['east'], at='start', size=14)


def four(s, t, num):
    x0, u, y, end = 350, 1400, 130, .19
    ends = [end * (i / 600 - 1) for i in range(1201)]
    for sign in (-1, 1):
        edge = [(x0 + u * v, y - sign * 2 * u * v * v) for v in ends[::20]]
        for p, q in list(zip(edge, edge[1:], strict=False))[::2]:
            s.line(*p, *q, GREY, 1.5)
    s.line(x0 - end * u, y, x0 + end * u, y, '#c99b62', 4)
    s.curve([(x0 + u * v, y - 2 * u * pond(v)) for v in ends], BLUE, 2.5)
    s.dot(x0, y, RED, 5)
    s.text(x0 - end * u - 10, y + 5, t['board'], at='end', size=14)
    s.text(x0 - end * u - 10, y - 2 * u * end ** 2 + 8, 'r²', at='end', size=14)
    s.text(x0 - end * u - 10, y + 2 * u * end ** 2, '−r²', at='end', size=14)
    z = 340
    s.rect(x0 - end * u, z - 62, 2 * end * u, 124, '#fbfcfd', GREY, 1)
    for j in (-1, 0, 1):
        s.text(x0 - end * u - 8, z - 50 * j + 5, num(j), GREY, at='end', size=14)
        s.line(x0 - end * u, z - 50 * j, x0 + end * u, z - 50 * j, '#e3e7ea', 1)
    way = [v for v in (1 / (1 / end + k * .06) for k in range(1900)) if v > .0085]
    for sign in (-1, 1):
        s.curve([(x0 + sign * u * v, z - 50 * sign * pond_slope(v)) for v in way], ORANGE, 1.4)
    s.dot(x0, z, RED, 5)
    for i in (-.1, 0, .1):
        s.text(x0 + u * i, z + 82, num(i), GREY, size=14)
    s.text(x0, z + 106, t['d'], size=15)
    s.text(x0 - end * u, z - 72, t['east'], at='start', size=15)


def five(s, t, num):
    w, h, y = 138, 62, 40
    for i, (a, b) in enumerate(t['chain2']):
        x = 16 + 177 * i
        s.rect(x, y, w, h, SAND, INK, 1.5, r=8)
        s.text(x + w / 2, y + 26, a, size=14, bold=True)
        s.text(x + w / 2, y + 46, b, size=14, bold=True)
        if i < 3:
            s.arrow(x + w + 4, y + 20, x + 173, y + 20, BLUE, 3)
            s.arrow(x + 173, y + 44, x + w + 4, y + 44, GREY, 2, '4 4')
            s.line(x + w + 12, y + 36, x + w + 28, y + 52, ORANGE, 3)
            s.line(x + w + 28, y + 36, x + w + 12, y + 52, ORANGE, 3)
            s.text(x + w + 20, y + 86, t['back'][i], size=14)
    x = 193
    s.arrow(x + 50, y + h + 30, x + 50, y + 118, BLUE, 3)
    s.arrow(x + 88, y + 118, x + 88, y + h + 30, GREY, 2, '4 4')
    s.line(x + 80, y + h + 36, x + 96, y + h + 52, ORANGE, 3)
    s.line(x + 96, y + h + 36, x + 80, y + h + 52, ORANGE, 3)
    s.text(x + 106, y + h + 50, t['tent'], at='start', size=14)
    s.rect(x - 24, y + 122, w + 48, 40, SAND, INK, 1.5, r=8)
    s.text(x + w / 2, y + 147, t['firm'], size=14, bold=True)


def draw(lang, t, num):
    for name, size, picture in (('01', 426, one), ('02', 340, two), ('03', 300, three), ('04', 460, four), ('05', 222, five)):
        s = Sheet(700, size)
        picture(s, t, num)
        s.save(name, lang, t['titles'][int(name) - 1])
    s = Sheet(700, 220)
    s.road(t['road'])
    s.save('06', lang, t['titles'][5])


both(draw, TEXT)
