"""The six pictures of P1 7.5, drawn from the five days, the clouds and the drift in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import DAYS, DRIFT, cloud

TEXT = {
    'en': dict(
        days=['Mon', 'Tue', 'Wed', 'Thu', 'Fri'], wind='wind X (metres per second)', height='height Y (tens of metres)', sums=['4 + 8 blue', '1 orange', '11 left'],
        ways=['the same wind', 'separate winds', 'opposite winds'], usual='Var(X) + Var(Y)', nothing='nothing is left',
        places=['left', 'middle', 'right'], drift='drift X', far='distance Y', mean='mean of Y: 2/3', chance='each with the chance 1/3',
        road=[('A cross', 'the point of the means'), ('Rectangles', 'covariance'), ('Same units', 'ρ from −1 to 1'),
              ('A sum', 'variances and 2 Cov'), ('Covariance 0', 'and Y is X squared'), ('Lemonade', 'together, but why?')],
        titles=['Professor Abel with a pair of scissors at a round table with a blue and an orange sheet of paper. Alice and Oliver stand on the other side, and kites hang from the beam',
                'Five points and a cross at (3, 5). Blue rectangles belong to Monday with 4 and to Friday with 8, an orange one belongs to Tuesday with 1',
                'Three clouds of points. The first rises in a narrow band with 0.9, the second is round with 0, the third falls in a wide band with minus 0.6',
                'Three bars for the variance of the sum: 4 twelfths, 2 twelfths and none. A dashed line stands at 2 twelfths',
                'Three points: left with the distance 1, middle with 0, right with 1. A level dashed line at 2/3, an orange rectangle on the left and a blue one of the same size on the right',
                'Six steps: a cross, rectangles, same units, a sum, covariance 0, lemonade']),
    'vi': dict(
        days=['T2', 'T3', 'T4', 'T5', 'T6'], wind='gió X (mét trên giây)', height='độ cao Y (chục mét)', sums=['xanh 4 + 8', 'cam 1', 'còn lại 11'],
        ways=['cùng một ngọn gió', 'hai ngọn gió riêng', 'hai ngọn gió ngược'], usual='Var(X) + Var(Y)', nothing='không còn gì',
        places=['trái', 'giữa', 'phải'], drift='độ dạt X', far='khoảng cách Y', mean='kỳ vọng của Y: 2/3', chance='mỗi chỗ có xác suất 1/3',
        road=[('Dấu thập', 'điểm của hai trung bình'), ('Hình chữ nhật', 'hiệp phương sai'), ('Cùng thước đo', 'ρ từ −1 đến 1'),
              ('Một tổng', 'phương sai và 2 Cov'), ('Hiệp phương sai 0', 'mà Y là X bình phương'), ('Nước chanh', 'cùng nhau, vì sao?')],
        titles=['Giáo sư Abel cầm kéo bên bàn tròn có một tờ giấy xanh và một tờ cam. Alice và Oliver đứng phía bên kia, trên xà treo mấy con diều',
                'Năm điểm và một dấu thập ở (3; 5). Hình chữ nhật xanh là của thứ hai với 4 và thứ sáu với 8, hình cam là của thứ ba với 1',
                'Ba đám mây điểm. Đám đầu đi lên thành dải hẹp với 0,9, đám thứ hai tròn với 0, đám thứ ba đi xuống thành dải rộng với âm 0,6',
                'Ba thanh phương sai của tổng: 4 phần mười hai, 2 phần mười hai và không có gì. Một đường nét đứt ở 2 phần mười hai',
                'Ba điểm: trái có khoảng cách 1, giữa có 0, phải có 1. Đường nét đứt nằm ngang ở 2/3, một hình chữ nhật cam bên trái và một hình xanh cùng cỡ bên phải',
                'Sáu bước: dấu thập, hình chữ nhật, cùng thước đo, một tổng, hiệp phương sai 0, nước chanh']),
}


def kite(s, x, y, c, size=26):
    s.poly([(x, y - size), (x + size * .7, y - size * .2), (x, y + size), (x - size * .7, y - size * .2)], c, INK, 1.5, .9)
    s.line(x, y - size, x, y + size, INK, 1)
    s.line(x - size * .7, y - size * .2, x + size * .7, y - size * .2, INK, 1)


def paper(t, num):
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 285, '#f3ead8')
    s.rect(0, 285, 700, 45, '#c9a77c')
    s.line(0, 34, 700, 34, '#8a6a45', 7)
    for x, y, c in ((70, 90, ORANGE), (330, 84, '#e3c982'), (640, 90, BLUE)):
        s.line(x, 34, x, y - 26, GREY, 1.5)
        kite(s, x, y, c)
    s.add(kit.person('abel', 170, 290, 1.15, 1, 20))
    s.poly([(330, 222), (370, 222), (384, 300), (316, 300)], '#8a6a45', INK, 1.5)
    s.add(f'<ellipse cx="350" cy="214" rx="134" ry="24" fill="#b98d5c" stroke="{INK}" stroke-width="2"/>')
    s.poly([(258, 212), (322, 200), (344, 214), (280, 227)], BLUE, INK, 1.2)
    s.poly([(364, 214), (386, 200), (446, 211), (424, 226)], ORANGE, INK, 1.2)
    # scissors on the blue sheet
    for a, b in (((296, 220), (322, 206)), ((296, 208), (324, 214))):
        s.line(*a, *b, '#fff', 3)
    s.ring(291, 222, 6, 4, '#fff', 2.5, dash='')
    s.ring(291, 206, 6, 4, '#fff', 2.5, dash='')
    s.add(kit.person('alice', 520, 294, 1.1, -1), kit.person('oliver', 600, 294, 1.1, -1), kit.cat(60, 296, .9, INK, 1))
    return s


def rectangles(t, num):
    s = Sheet(700, 440)
    p = s.plane(110, 380, 62, (0, 6), (0, 10), unit_y=34, grid=False, names=('', ''))
    s.text(p(3, 0)[0], 426, t['wind'], size=15)
    s.add(f'<text x="66" y="{p(0, 5)[1]}" text-anchor="middle" font-size="15" fill="{INK}" transform="rotate(-90 66 {p(0, 5)[1]})">{t["height"]}</text>')
    a, b = 3, 5
    for x, y in DAYS:
        area = (x - a) * (y - b)
        if area:
            (x1, y1), (x2, y2) = p(min(x, a), max(y, b)), p(max(x, a), min(y, b))
            s.rect(x1, y1, x2 - x1, y2 - y1, BLUE if area > 0 else ORANGE, INK, 1.2, 0, .45 if area > 0 else .7)
            s.text((x1 + x2) / 2, (y1 + y2) / 2 + 6, abs(area) if area > 0 else '−1', size=18, bold=True)
    s.line(*p(3, 0), *p(3, 9.8), INK, 1.8, '7 5')
    s.line(*p(0, 5), *p(5.8, 5), INK, 1.8, '7 5')
    for k, (x, y) in enumerate(DAYS):
        s.dot(*p(x, y), INK, 6)
        dx, dy, at = ((-10, 18, 'end'), (-10, -8, 'end'), (12, 16, 'start'), (8, -12, 'start'), (12, 5, 'start'))[k]
        s.text(p(x, y)[0] + dx, p(x, y)[1] + dy, t['days'][k], at=at, size=15)
    s.rect(548, 150, 20, 20, BLUE, INK, 1, 0, .45)
    s.rect(548, 184, 20, 20, ORANGE, INK, 1, 0, .7)
    s.text(578, 166, t['sums'][0], at='start', size=15)
    s.text(578, 200, t['sums'][1], at='start', size=15)
    s.text(578, 236, t['sums'][2], at='start', size=16, bold=True)
    return s


def clouds(t, num):
    s = Sheet(700, 270)
    for k, r in enumerate((.9, 0, -.6)):
        x, y, a = 125 + 225 * k, 134, 94
        s.rect(x - a, y - a, 2 * a, 2 * a, '#fffdf7', GREY, 1)
        s.line(x - a, y, x + a, y, GREY, 1)
        s.line(x, y - a, x, y + a, GREY, 1)
        for u, v in cloud(r, 120, 5):
            if max(abs(u), abs(v)) < 2.9:
                s.dot(x + u * 31, y - v * 31, BLUE, 2.8)
        s.text(x, 28, f'ρ = {num(r)}', size=17, bold=True)
        s.text(x + a - 4, y + a + 20, 'X', at='end', size=14, italic=True)
        s.text(x - a - 6, y - a + 14, 'Y', at='end', size=14, italic=True)
    return s


def bars(t, num):
    s = Sheet(700, 220)
    x0, u = 220, 100
    for k, n in enumerate((4, 2, 0)):
        y = 44 + 48 * k
        s.text(x0 - 14, y + 22, t['ways'][k], at='end', size=15, bold=True)
        if n:
            s.bar(x0, y, n * u, 32, (BLUE, GREY, ORANGE)[k], .7)
            s.text(x0 + n * u + 10, y + 22, f'{n}/12', at='start', size=16, bold=True)
        else:
            s.text(x0 + 10, y + 22, f"0, {t['nothing']}", at='start', size=16, bold=True)
    s.line(x0 + 2 * u, 34, x0 + 2 * u, 186, INK, 1.6, '7 5')
    s.text(x0 + 2 * u, 24, t['usual'], size=15)
    s.line(x0, 34, x0, 186, GREY, 1.5)
    s.line(x0, 186, x0 + 4.3 * u, 186, GREY, 1.5)
    for v in range(5):
        s.text(x0 + v * u, 205, f'{v}/12' if v else 0, GREY, size=14)
    return s


def aside(t, num):
    s = Sheet(700, 330)
    x0, y0, u, h = 300, 250, 150, 160
    m = y0 - h * 2 / 3
    for x, y in DRIFT:
        if x:
            s.rect(min(x0, x0 + x * u), y0 - y * h, u, h / 3, BLUE if x > 0 else ORANGE, INK, 1.2, 0, .55)
            s.text(x0 + x * u / 2, y0 - h + h / 6 + 6, '+1/3' if x > 0 else '−1/3', size=18, bold=True)
    s.line(x0 - 1.4 * u, m, x0 + 1.4 * u, m, INK, 2, '7 5')
    s.text(x0 + 1.4 * u + 10, m + 5, t['mean'], at='start', size=15)
    s.line(x0, y0, x0, y0 - 1.25 * h, GREY, 1.5)
    s.line(x0 - 1.4 * u, y0, x0 + 1.4 * u, y0, GREY, 1.5)
    for k, (x, y) in enumerate(DRIFT):
        s.dot(x0 + x * u, y0 - y * h, INK, 8)
        s.text(x0 + x * u, y0 + 24, f"{'−' if x < 0 else ''}{abs(x)}", size=15)
        s.text(x0 + x * u, y0 + 44, t['places'][k], size=15)
    s.text(x0 - 10, y0 - h - 8, 1, at='end', size=15)
    s.text(x0 + 1.4 * u + 10, y0 + 5, t['drift'], at='start', size=15)
    s.text(x0, y0 - 1.25 * h - 10, t['far'], size=15)
    s.text(x0, 318, t['chance'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'], w=204)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((paper, rectangles, clouds, bars, aside, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
