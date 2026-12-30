"""The six pictures of G1 10.2, drawn from the shades, the weights and the good pair in sums.py."""
from math import cos, exp, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import BAKERY, MILL, RUGS, fade, good, order, parts, weight

GREEN = '#2f7d6b'
DASH = 'stroke-dasharray="6 5"'
TEXT = {
    'en': dict(
        mill='M', dark='black', names=['1, river', '2, square', '3, hill', '4, market', '5, bridge', '6, gate'],
        one='1 kilogram', number='number',
        small='small rug B', big='large rug B′', black='black: 1', white='white: 0', axis='shade', houses='house',
        little='small rug', large='large rug',
        tests=['Test 1: one painting', 'Test 2: the first three'], out='white outside U', ball='ball with radius 1/32', shared='shared part',
        road=[('A list of rugs', 'a countable basis'), ('Good pairs', 'edge and all'), ('A painting each', 'black inside, white outside'),
              ('Weights', '1/2, 1/4, 1/8, …'), ('One sum', 'a distance'), ('Two tests', 'the ruler fits')],
        titles=['Six framed pictures in shades of grey with the points B and M. Under them stand 0.4, 0.15, 0.05, 0, 0.03125 and 0.01',
                'A bar of one kilogram is filled by a half, a quarter, an eighth and so on',
                'Two rugs on a number line and above them a curve that rises from 0 at 1 to 1 at 2 and falls from 3 to 4',
                'A table of four rows and four columns with the numbers 1 to 25 along the diagonals. Five cells are orange and have a nail',
                'On the left a small ball around x in an open set U. On the right three open sets around x with a shared part',
                'Six steps: list of rugs, good pairs, paintings, weights, one sum, two tests']),
    'vi': dict(
        mill='C', dark='đen', names=['1, sông', '2, quảng trường', '3, ngọn đồi', '4, chợ', '5, cây cầu', '6, cổng thành'],
        one='1 ki-lô-gam', number='bức số',
        small='thảm nhỏ B', big='thảm lớn B′', black='đen: 1', white='trắng: 0', axis='sắc độ', houses='nhà',
        little='thảm nhỏ', large='thảm lớn',
        tests=['Phép thử 1: một bức tranh', 'Phép thử 2: ba bức đầu'], out='trắng ở ngoài U', ball='quả cầu bán kính 1/32', shared='phần chung',
        road=[('Danh sách thảm', 'cơ sở đếm được'), ('Cặp tốt', 'tính cả mép'), ('Mỗi cặp một tranh', 'trong đen, ngoài trắng'),
              ('Trọng số', '1/2, 1/4, 1/8, …'), ('Một tổng', 'thành khoảng cách'), ('Hai phép thử', 'thước vừa')],
        titles=['Sáu bức tranh đóng khung màu xám đậm nhạt, có điểm B và C. Bên dưới ghi 0,4; 0,15; 0,05; 0; 0,03125 và 0,01',
                'Một thanh dài một ki-lô-gam được lấp bằng một nửa, một phần tư, một phần tám và cứ thế',
                'Hai tấm thảm trên trục số, bên trên là đường cong đi từ 0 tại 1 lên 1 tại 2, rồi xuống từ 3 đến 4',
                'Một bảng bốn hàng bốn cột, các số từ 1 đến 25 chạy theo đường chéo. Năm ô màu cam có đinh',
                'Bên trái: quả cầu nhỏ quanh x trong tập mở U. Bên phải: ba tập mở chứa x và phần chung của chúng',
                'Sáu bước: danh sách thảm, cặp tốt, tranh, trọng số, một tổng, hai phép thử']),
}
B, M = (48, 78), (138, 42)       # the bakery and the mill in a frame of 186 by 120


def grey(v):
    k = round(255 - 215 * float(v))
    return f'#{k:02x}{k:02x}{k:02x}'


def surface(k):
    """A smooth picture with the shade of the table at B and at M: an even fade between the two, and a small wave that is 0 at both."""
    b, m = float(BAKERY[k]), float(MILL[k])

    def f(x, y):
        u, v = (x - B[0]) / (M[0] - B[0]), (y - B[1]) / (M[1] - B[1])
        s = (u + v) / 2
        base = b + (m - b) * (1 - cos(pi * min(max(s, 0), 1))) / 2
        off = 1 - exp(-((x - B[0]) ** 2 + (y - B[1]) ** 2) / 900) - exp(-((x - M[0]) ** 2 + (y - M[1]) ** 2) / 900)
        return min(max(base + .22 * max(off, 0) * sin(x / 19 + k) * cos(y / 17 + 2 * k), 0), 1)
    return f


def gallery(t, num):
    s = Sheet(700, 410)
    for k, p in enumerate(parts(BAKERY, MILL)):
        x, y, f = 34 + 222 * (k % 3), 40 + 194 * (k // 3), surface(k)
        s.text(x + 93, y - 12, t['names'][k], size=16, bold=True)
        for i in range(31):
            for j in range(20):
                s.rect(x + 6 * i, y + 6 * j, 7, 7, grey(f(6 * i + 3, 6 * j + 3)))
        s.rect(x - 4, y - 4, 194, 128, 'none', '#8a6a3c', 6, 3)
        for q, name in ((B, 'B'), (M, t['mill'])):
            s.add(f'<circle cx="{x + q[0]}" cy="{y + q[1]}" r="12" fill="{ORANGE if name == "B" else BLUE}" stroke="#fff" stroke-width="2"/>')
            s.text(x + q[0], y + q[1] + 5.5, name, '#fff', bold=True)
        s.text(x + 93, y + 148, f'1/{2 ** (k + 1)} · {num(float(abs(BAKERY[k] - MILL[k])))} = {num(float(p), 5) if k == 4 else num(float(p))}', size=16)
    return s


def scales(t, num):
    s, x, w = Sheet(700, 190), 30, 640
    s.size(x, 40, x + w, 40, t['one'], gap=-28)
    at = x
    colours = (BLUE, ORANGE, GREEN)
    for n in range(1, 12):
        q = w * float(weight(n))
        s.rect(at, 62, q, 60, colours[(n - 1) % 3], '#fff', 1.5 if n < 7 else .4, opacity=.35)
        if n < 5:
            s.text(at + q / 2, 98, f'1/{2 ** n}', size=18 if n < 4 else 14, bold=True)
            s.text(at + q / 2, 148, n if n > 1 else f'{t["number"]} 1', size=15)
        at += q
    s.rect(x, 62, w, 60, 'none', INK, 2)
    s.text(x + w * 31 / 32 + 2, 148, '…', size=16)
    return s


def pair(t, num):
    s = Sheet(700, 330)
    p = s.plane(84, 210, 108, (0, 5), (0, 1), grid=False, unit_y=130, names=(t['houses'], t['axis']), num=num)
    s.line(*p(0, 1), *p(5, 1), PALE, 1)
    q = [p(k / 40, fade(k / 40)) for k in range(0, 201)]
    s.poly([p(1, 0), *[p(k / 40, fade(k / 40)) for k in range(40, 161)], p(4, 0)], GREY, opacity=.2)
    s.curve(q, INK, 3.5)
    s.line(*p(1.5, 0), *p(1.5, .5), ORANGE, 2, '3 5')
    s.dot(*p(1.5, .5), ORANGE, 7)
    s.text(p(1.5, .5)[0] - 14, p(1.5, .5)[1] - 4, num(.5), ORANGE, 'end', 16, True)
    s.text(p(2.5, 1)[0], p(2.5, 1)[1] + 30, t['black'], size=16, bold=True)
    s.text(p(4.55, 0)[0], p(4.55, 0)[1] - 12, t['white'], size=16, bold=True)
    for (a, b), y, colour, name in (((2, 3), 256, BLUE, 'small'), ((1, 4), 292, ORANGE, 'big')):
        s.line(p(a, 0)[0] + 8, y, p(b, 0)[0] - 8, y, colour, 7)
        for e in (a, b):
            s.add(f'<circle cx="{p(e, 0)[0]}" cy="{y}" r="8" fill="#fff" stroke="{colour}" stroke-width="3" stroke-dasharray="4 3"/>')
        s.text(p(b, 0)[0] + 20, y + 5, t[name], at='start', size=16, bold=True)
    return s


def pairs(t, num):
    s, x0, y0, w, h = Sheet(700, 330), 200, 78, 112, 56
    sep = '; ' if num(.5) == '0,5' else ', '
    turn = {p: k for k, p in enumerate(order(40), 1)}
    names = [f'B{"₁₂₃₄"[k]} = ({num(a)}{sep}{num(b)})' for k, (a, b) in enumerate(RUGS)]
    s.text(x0 + 2 * w, 30, t['large'], size=16, bold=True)
    s.text(20, y0 - 14, t['little'], at='start', size=16, bold=True)
    for i in range(4):
        s.text(x0 + w * (i + .5), y0 - 14, names[i], size=15)
        s.text(20, y0 + h * (i + .5) + 5, names[i], at='start', size=15)
        for j in range(4):
            ok = good(RUGS[i], RUGS[j])
            s.rect(x0 + w * j, y0 + h * i, w, h, ORANGE if ok else '#fff', GREY, 1.5, opacity=.3 if ok else 1)
            s.text(x0 + w * (j + .5), y0 + h * (i + .5) + 7, turn[i + 1, j + 1], size=20, bold=ok)
            if ok:
                s.dot(x0 + w * j + 16, y0 + 14 + h * i, INK, 5)
                s.line(x0 + w * j + 16, y0 + 14 + h * i, x0 + w * j + 16, y0 + 32 + h * i, INK, 2)
    return s


def tests(t, num):
    s = Sheet(700, 310)
    s.text(170, 28, t['tests'][0], size=17, bold=True)
    s.text(526, 28, t['tests'][1], size=17, bold=True)
    s.rect(20, 46, 300, 218, '#fff', GREY, 1.5, 6)
    s.add(f'<ellipse cx="166" cy="146" rx="118" ry="78" fill="{GREY}" fill-opacity=".22" stroke="{INK}" stroke-width="2.5" {DASH}/>')
    s.add('<ellipse cx="166" cy="146" rx="72" ry="50" fill="#333" fill-opacity=".55"/>')
    s.add(f'<circle cx="166" cy="146" r="24" fill="{ORANGE}" fill-opacity=".25" stroke="{ORANGE}" stroke-width="3" {DASH}/>')
    s.dot(166, 146, '#fff', 5)
    s.text(178, 143, 'x', '#fff', size=16, italic=True)
    s.text(118, 144, t['dark'], '#fff', size=14, bold=True)
    s.text(254, 116, 'U', size=18, bold=True)
    s.text(170, 252, t['out'], size=15)
    s.poly([(142, 152), (40, 200), (40, 292), (62, 292)], 'none', ORANGE, 1.5, closed=False)
    s.text(68, 298, t['ball'], at='start', size=15)
    s.rect(376, 46, 300, 218, '#fff', GREY, 1.5, 6)
    for k, (x, y, rx, ry, turn, colour) in enumerate(((506, 142, 100, 48, 0, BLUE), (534, 158, 98, 46, 58, ORANGE), (546, 142, 100, 48, -40, GREEN))):
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{colour}" fill-opacity=".2" stroke="{colour}" stroke-width="2.5" {DASH} transform="rotate({turn} {x} {y})"/>')
        lx, ly = ((398, 108), (610, 252), (636, 78))[k]
        s.text(lx + 8, ly, f'O{"₁₂₃"[k]}', size=17, bold=True)
    s.dot(528, 146, INK, 5)
    s.text(540, 141, 'x', size=16, italic=True)
    s.line(526, 154, 526, 282, INK, 1.2)
    s.text(526, 298, t['shared'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 220)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for k, picture in enumerate((gallery, scales, pair, pairs, tests, road)):
        picture(t, num).save(f'0{k + 1}', lang, t['titles'][k])


both(draw, TEXT)
