"""The seven pictures of N2 6.4: the triangle under the slope, sections through the summit, the way round the corner, the joint and three bent boards."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import POST, SUMMIT, bent, f, h

WOOD, SNOW = '#b9a27e', '#e9eef4'
TEXT = {
    'en': dict(
        way='way', slope='slope', mean='the average: half of bt', wrong='Oliver took this rectangle', climb='climb = ½ · b · t²', summit='summit', pole='pole', flat='flat board', bent='bent board', true='mountain',
        step='step', post='post', start='slope east 6, bend 12', corner='slope north: no longer 5, but 5.3', leg1='climbs 0.66', leg2='climbs 1.10', total='together 1.76', n='north', e='east',
        joint='joint', b0='bend 0', b1='bend 1/2', run='run', sea='sea', hollow='hollow', hat='hat', bowl='bowl', saddle='saddle', places=['summit', 'hollow', 'pass'],
        road=[('Flat board', 'misses by a square'), ('Triangle', 'the one half'), ('Corner', 'the mixed term'), ('Taylor polynomial', 'height, slopes, bends'), ('Small mistake', 'if the bends do not jump'), ('Hat, bowl, saddle', 'where the slope is 0')],
        titles=['A straight line that grows from 0 to bt, the triangle under it, and the rectangle twice as large',
                'The mountain near the summit in section, with the level board at 1600 and the bent board, which almost lies on the snow',
                'A map with a step of 0.1 ropes to the east and a step of 0.2 ropes to the north, and the climbs 0.66 and 1.10',
                'The sledge run near its joint with two boards. Each of them fits on one side only',
                'The section through the mountain from the hollow to beyond the summit. The bent board falls below the sea to -800',
                'Three curved boards: a hat, a bowl and a saddle',
                'Six steps: flat board, triangle, corner, Taylor polynomial, small mistake, hat, bowl and saddle']),
    'vi': dict(
        way='quãng đường', slope='độ dốc', mean='trung bình: một nửa của bt', wrong='Oliver lấy cả hình chữ nhật', climb='mức lên = ½ · b · t²', summit='đỉnh', pole='cọc', flat='ván phẳng', bent='ván cong', true='mặt núi',
        step='bước', post='cột', start='dốc về đông 6, độ cong 12', corner='dốc về bắc: không còn 5, mà 5,3', leg1='lên 0,66', leg2='lên 1,10', total='tổng cộng 1,76', n='bắc', e='đông',
        joint='chỗ nối', b0='độ cong 0', b1='độ cong 1/2', run='đường xe trượt', sea='mặt biển', hollow='chỗ trũng', hat='chiếc mũ', bowl='cái bát', saddle='yên ngựa', places=['đỉnh', 'chỗ trũng', 'đèo'],
        road=[('Ván phẳng', 'sai theo bình phương'), ('Hình tam giác', 'một phần hai'), ('Góc rẽ', 'số hạng hỗn hợp'), ('Đa thức Taylor', 'độ cao, dốc, cong'), ('Sai số nhỏ', 'nếu độ cong không nhảy'), ('Mũ, bát, yên ngựa', 'ở nơi độ dốc bằng 0')],
        titles=['Một đường thẳng đi từ 0 đến bt, hình tam giác bên dưới, và hình chữ nhật lớn gấp đôi',
                'Mặt cắt ngọn núi gần đỉnh, với tấm ván nằm ngang ở 1600 và tấm ván cong gần như nằm sát mặt tuyết',
                'Bản đồ với bước 0,1 dây về đông và bước 0,2 dây về bắc, hai mức lên là 0,66 và 1,10',
                'Đường xe trượt ở gần chỗ nối với hai tấm ván. Mỗi tấm chỉ khít ở một bên',
                'Mặt cắt ngọn núi từ chỗ trũng đến quá đỉnh. Ván cong lặn xuống dưới mặt biển, tới -800',
                'Ba tấm ván cong: chiếc mũ, cái bát và yên ngựa',
                'Sáu bước: ván phẳng, hình tam giác, góc rẽ, đa thức Taylor, sai số nhỏ, mũ, bát và yên ngựa']),
}


def triangle(t, num):
    s = Sheet(700, 330)
    x0, y0, w, v = 120, 270, 300, 200
    s.poly([(x0, y0), (x0 + w, y0), (x0 + w, y0 - v)], BLUE, opacity=.2)
    s.poly([(x0, y0), (x0, y0 - v), (x0 + w, y0 - v)], 'none', GREY, 1.5)
    s.line(x0, y0, x0 + w, y0 - v, BLUE, 4)
    s.arrow(x0, y0, x0 + w + 50, y0, INK, 2)
    s.arrow(x0, y0, x0, y0 - v - 38, INK, 2)
    s.line(x0 + w, y0, x0 + w, y0 - v, INK, 1.5)
    s.line(x0, y0 - v / 2, x0 + w, y0 - v / 2, ORANGE, 2.5, '8 6')
    s.text(x0 + w + 58, y0 + 5, t['way'], at='start')
    s.text(x0 + 10, y0 - v - 32, t['slope'], at='start')
    s.text(x0 + w, y0 + 24, 't', bold=True)
    s.text(x0 - 12, y0 - v + 6, 'bt', at='end', bold=True)
    s.text(x0 - 12, y0 - v / 2 + 6, 'bt/2', at='end', bold=True)
    s.text(x0 - 12, y0 + 18, '0', at='end')
    s.text(x0 + w + 14, y0 - v / 2 + 6, t['mean'], at='start', size=15)
    s.text(x0 + w + 14, y0 - v + 6, t['wrong'], at='start', size=15)
    s.text(x0 + w - 12, y0 - 28, t['climb'], at='end', bold=True)
    return s


def summit(t, num):
    s = Sheet(700, 360)
    # along the diagonal: u kilometres east and u kilometres north, so the way is 1.414 u
    x0, unit, top, v = 150, 1300 * 1.4142, 75, 5.2
    us = [-.06 + k * .0025 for k in range(137 - 24)]

    def at(u, z):
        return x0 + u * unit, top + (1600 - z) * v
    line = [at(u, h(1 + u, 1 + u)) for u in us]
    s.poly([(line[0][0], 345), *line, (line[-1][0], 345)], SNOW)
    s.line(*at(us[0], 1600), *at(us[-1], 1600), BLUE, 4)
    s.curve([at(u, bent(*SUMMIT, u, u)) for u in us], ORANGE, 4)
    s.curve(line, INK, 2.5)
    s.dot(*at(0, 1600), INK, 6)
    s.text(x0, top - 16, t['summit'] + ' 1600', bold=True)
    for u in (.1, .2):
        x, y = at(u, h(1 + u, 1 + u))
        s.line(x, top + 4, x, y, GREY, 1.5, '4 4')
        s.dot(x, y, INK, 5)
        s.text(x - 12, y + 24, num(h(1 + u, 1 + u), 1), at='end', bold=True)
        s.text(x, top - 16, f"{t['step']} {int(u * 1000)} m", size=14)
    x, y = at(us[-1], bent(*SUMMIT, us[-1], us[-1]))
    s.text(x + 14, top + 5, t['flat'], BLUE, at='start', bold=True, size=15)
    s.text(x + 14, y + 2, t['bent'], ORANGE, at='start', bold=True, size=15)
    s.text(300, 325, t['true'], bold=True, size=15)
    return s


def corner(t, num):
    s = Sheet(700, 400)
    x0, y0, u = 130, 330, 1350
    a, b = (x0 + .1 * u, y0), (x0 + .1 * u, y0 - .2 * u)
    for k in range(3):
        s.line(x0 - 25, y0 - .1 * k * u, x0 + .15 * u, y0 - .1 * k * u, PALE, 1.2)
        if k < 2:
            s.line(x0 + .1 * k * u, y0 + 25, x0 + .1 * k * u, y0 - .22 * u, PALE, 1.2)
    s.arrow(x0, y0, a[0] - 7, y0, ORANGE, 4)
    s.arrow(a[0], a[1] - 7, *b, ORANGE, 4)
    s.line(x0, y0, *b, GREY, 1.5, '6 5')
    for p in ((x0, y0), a, b):
        s.dot(*p, INK, 6)
    s.text(x0 - 14, y0 - 10, t['post'], at='end', bold=True)
    s.text((x0 + a[0]) / 2, y0 + 26, 'h = ' + num(.1), size=15)
    s.text(a[0] - 12, y0 - .1 * u + 26, 'k = ' + num(.2), at='end', size=15)
    x = 310
    s.text(x, y0 + 6, t['start'], at='start')
    s.text(x, y0 - 18, t['leg1'], at='start', bold=True)
    s.text(x, y0 - 125, t['corner'], at='start')
    s.text(x, y0 - 149, t['leg2'], at='start', bold=True)
    s.text(x, b[1] + 6, t['total'], at='start', bold=True, size=18)
    s.arrow(640, 60, 640, 20, INK, 2, head=9)
    s.arrow(600, 60, 640, 60, INK, 2, head=9)
    s.text(630, 26, t['n'], at='end', size=14)
    s.text(620, 80, t['e'], size=14)
    return s


def joint(t, num):
    s = Sheet(700, 290)
    x0, y0, u = 350, 210, 145
    xs = [-1.55 + k * .05 for k in range(63)]

    def at(x, z):
        return x0 + x * u, y0 - z * u
    line = [at(x, max(x, 0)**2 / 4) for x in xs]
    s.poly([(line[0][0], 262), *line, (line[-1][0], 262)], SNOW)
    s.curve(line, INK, 9)
    s.curve([at(x, x * x / 4) for x in xs], ORANGE, 3)
    s.line(*at(xs[0], 0), *at(xs[-1], 0), BLUE, 3)
    s.dot(x0, y0, INK, 7)
    s.text(x0, y0 + 36, t['joint'], bold=True)
    s.text(130, 90, t['b1'], at='start', bold=True)
    s.text(575, y0 + 26, t['b0'], at='end', bold=True)
    s.text(516, 130, t['run'], at='end', bold=True)
    return s


def far(t, num):
    s = Sheet(700, 440)
    x0, unit, base, v = 90, 200, 270, .135

    def at(d, z):
        return x0 + (d + 2.2) * unit, base - z * v
    ds = [-2.2 + k * .02 for k in range(133)]
    line = [at(d, h(1 + d, 1 + d)) for d in ds]
    s.poly([(line[0][0], base), *line, (line[-1][0], base)], SNOW)
    s.line(70, base, 692, base, GREY, 1.5)
    s.text(692, base - 9, t['sea'], at='end', size=15)
    s.curve([at(d, bent(*SUMMIT, d, d)) for d in ds if bent(*SUMMIT, d, d) > -1250], ORANGE, 4)
    s.curve(line, INK, 3)
    for z in (1600, 800, -800):
        s.line(70, base - z * v, 76, base - z * v, GREY, 1.5)
        s.text(64, base - z * v + 5, num(z), GREY, at='end', size=14)
    s.dot(*at(0, 1600), INK, 6)
    s.text(at(0, 0)[0], at(0, 1600)[1] - 16, t['summit'], bold=True)
    x, y = at(-2, 800)
    s.line(x, y, x, at(-2, -800)[1], GREY, 1.5, '5 5')
    s.dot(x, y, INK, 6)
    s.dot(x, at(-2, -800)[1], ORANGE, 6)
    s.text(x - 8, y - 18, t['hollow'], at='start', bold=True)
    s.text(x + 60, at(-2, -800)[1] + 6, t['bent'], ORANGE, at='start', bold=True)
    return s


def shapes(t, num):
    s = Sheet(700, 290)
    signs = (((-1, -1), 'hat'), ((1, 1), 'bowl'), ((-1, 1), 'saddle'))
    for i, ((p, q), name) in enumerate(signs):
        cx, cy = 122 + 228 * i, 146 + (p + q) * 26

        def at(x, y):
            z = (p * x * x + q * y * y) * 42
            return cx + 72 * x + 34 * y, cy + 20 * x - 38 * y - z
        grid = [k / 4 for k in range(-4, 5)]
        cells = sorted(((a, b) for a in grid[:-1] for b in grid[:-1]), key=lambda c: (-c[1], c[0]))
        for a, b in cells:
            d = .25
            s.poly([at(a, b), at(a + d, b), at(a + d, b + d), at(a, b + d)], SAND, WOOD, 1)
        fine = [k / 12 for k in range(-12, 13)]
        s.curve([at(x, 0) for x in fine], ORANGE if p < 0 else BLUE, 3.5)
        s.curve([at(0, y) for y in fine], ORANGE if q < 0 else BLUE, 3.5)
        s.dot(cx, cy, INK, 5)
        for (a, b), word, side in (((1, 0), 'e', 'start'), ((0, 1), 'n', 'start')):
            x, y = at(a, b)
            s.text(x + 7, y + (5 if word == 'e' else -5), t[word], at=side, size=14)
        s.text(cx, 262, t[name], bold=True, size=17)
        s.text(cx, 282, t['places'][i], size=14)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    assert abs(bent(*POST, .1, .2) - 1.76) < 1e-9 and f(1, 2) == 6
    for n, (picture, title) in enumerate(zip((triangle, summit, corner, joint, far, shapes, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
