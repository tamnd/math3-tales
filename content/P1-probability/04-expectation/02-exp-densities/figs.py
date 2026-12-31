"""The seven pictures of P1 4.2, drawn from the wedge and the lamp in sums.py."""
from math import atan, cos, exp, log, log10, pi, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CROSSINGS, HALF, MEAN, delay, low, running, spot, thick

WOOD, DARK, SKIN = '#d9b382', '#8a5a2b', '#f0c9a4'
TEXT = {
    'en': dict(
        delay='delay in minutes', thick='thickness for each minute', of='{} of 36',
        falls=['finger at 30', 'finger at 17.6', 'finger at 20'], what=['the middle of the length', 'half of the wood on each side', 'the pulls agree'],
        strips=['strips of 10 minutes', 'strips of 5 minutes'], price='price {}',
        boards=['flat, 0 to 60', 'wedge, 0 to 60', 'long tail, the post'], mean='mean {}', half='cut in half at {}', unit=['minutes', 'minutes', 'days'],
        wall='the wall', lamp='lamp', mid='middle', steps='hundreds of paces',
        runs=['delay of the ferry', 'place of the spot'], n='number of draws', avg='average so far', true='mean 20', none='no mean',
        road=[('A log', '36 crossings'), ('A thickness', 'a chance is an area'), ('Thin strips', 'round each value down'),
              ('Add the pulls', 'value times weight'), ('The integral', 'the strips become thin'), ('Test each side', 'is the pull finite?')],
        titles=['Six bars that become lower, and a slanted line over them from one thirtieth down to nothing at sixty',
                'Three wedges on a finger. At 30 it falls to the left, at 17.6 to the right, at 20 it is level',
                'Two rods with strips of the wedge under their hooks, six strips above and twelve strips below',
                'Three boards with a finger under each. Flat board: mean 30 and half 30. Wedge: mean 20 and half 17.6. Long tail: mean 10 and half 6.9',
                'A lamp below a long wall. Rays at equal angles hit the wall at places that are farther and farther apart',
                'Two graphs of averages. The first settles near 20, the second jumps again and again',
                'Six steps from the log to the test of the two sides']),
    'vi': dict(
        delay='độ trễ (phút)', thick='độ dày trên mỗi phút', of='{} trên 36',
        falls=['ngón tay ở 30', 'ngón tay ở 17,6', 'ngón tay ở 20'], what=['chính giữa chiều dài', 'mỗi bên một nửa số gỗ', 'hai sức kéo bằng nhau'],
        strips=['lát 10 phút', 'lát 5 phút'], price='giá {}',
        boards=['phẳng, 0 đến 60', 'cái nêm, 0 đến 60', 'đuôi dài, bưu điện'], mean='trung bình {}', half='chia đôi ở {}', unit=['phút', 'phút', 'ngày'],
        wall='bức tường', lamp='đèn', mid='điểm giữa', steps='đơn vị: trăm bước',
        runs=['độ trễ của phà', 'vị trí đốm sáng'], n='số lần chọn', avg='trung bình đến lúc ấy', true='trung bình 20', none='không có trung bình',
        road=[('Nhật ký', '36 chuyến phà'), ('Độ dày', 'xác suất là diện tích'), ('Những lát mỏng', 'làm tròn xuống'),
              ('Cộng sức kéo', 'giá trị nhân trọng lượng'), ('Tích phân', 'lát mỏng dần, mỏng mãi'), ('Thử từng bên', 'sức kéo có hữu hạn?')],
        titles=['Sáu cột thấp dần, và một đường nghiêng phía trên, từ một phần ba mươi xuống hết ở sáu mươi',
                'Ba cái nêm trên một ngón tay. Ở 30 đổ sang trái, ở 17,6 đổ sang phải, ở 20 nằm ngang',
                'Hai thanh treo các lát của cái nêm, trên là sáu lát, dưới là mười hai lát',
                'Ba tấm ván trên ngón tay. Phẳng: trung bình 30, một nửa 30. Nêm: trung bình 20, một nửa 17,6. Đuôi dài: trung bình 10, một nửa 6,9',
                'Ngọn đèn dưới một bức tường dài. Các tia cách đều về góc chạm tường ở những chỗ ngày càng xa nhau',
                'Hai đồ thị của trung bình. Đồ thị đầu ổn định gần 20, đồ thị sau nhảy nhiều lần',
                'Sáu bước, từ nhật ký đến việc thử từng bên']),
}


def finger(s, x, y):
    s.path(f'M{x - 7} {y + 40}v-32q0 -8 7 -8q7 0 7 8v32z', fill=SKIN, stroke=INK, width=1.5)
    s.path(f'M{x - 3.5} {y + 12}q0 -7 3.5 -7q3.5 0 3.5 7z', fill='#fbe6d3', stroke=INK, width=1)


def log_and_wedge(t, num):
    s = Sheet(700, 330)
    p = s.plane(80, 280, 9.3, (0, 60), (0, 1), grid=False, step=10, unit_y=1, numbers=False)
    v = 7000
    for k, c in enumerate(CROSSINGS):
        h = c / 360 * v
        s.rect(80 + 93 * k, 280 - h, 93, h, BLUE, '#fff', 1.5, opacity=.28)
        s.text(80 + 93 * k + 46, 268 if c > 1 else 236, t['of'].format(c), size=15, bold=True)
    s.poly([(80, 280), (80, 280 - float(thick(0)) * v), (80 + 558, 280)], WOOD, DARK, 2.5, opacity=.35)
    for k in range(7):
        s.text(80 + 93 * k, 300, num(10 * k), GREY, size=14)
    s.line(74, 280 - v / 30, 80, 280 - v / 30, GREY, 1.5)
    s.text(70, 280 - v / 30 + 5, '1/30', GREY, 'end', 14)
    s.arrow(80, 280, 80, 20, GREY, 1.5, head=8)
    s.text(92, 30, t['thick'], at='start', size=15)
    s.text(638, 322, t['delay'], at='end', size=15)
    return s


def wedge(s, x, y, long, at, tilt, tall=62):
    """The wedge on a finger at the mark `at`; the finger is at (x, y)."""
    u, a = long / 60, radians(tilt)

    def p(v, up=0):
        d = (v - at) * u
        return x + d * cos(a) + up * sin(a), y + d * sin(a) - up * cos(a)
    s.poly([p(0), p(0, tall), p(60)], WOOD, DARK, 2)
    for v in range(0, 61, 10):
        s.line(*p(v), *p(v, 5), DARK, 1.5)
    finger(s, x, y)


def falls(t, num):
    s = Sheet(700, 210)
    for k, (at, tilt) in enumerate(((30, -13), (HALF, 9), (MEAN, 0))):
        left = 18 + 230 * k
        wedge(s, left + at * 200 / 60, 132 if k != 1 else 122, 200, at, tilt)
        s.text(left + 100, 26, t['falls'][k], bold=True, colour=ORANGE if k == 2 else INK)
        s.text(left + 100, 200, t['what'][k], size=15)
    return s


def strips(t, num):
    s = Sheet(700, 372)
    for row, h in enumerate((10, 5)):
        y, u, tall = 62 + 186 * row, 8.6, 82
        s.text(70, y - 34, t['strips'][row], at='start', bold=True)
        s.text(640, y - 34, t['price'].format(num(float(low(h)), 2)), ORANGE, 'end', bold=True)
        s.rect(60, y - 5, 580, 8, '#c9a24a', INK, 1.2)
        for k in range(60 // h):
            x, a, b = 70 + k * h * u, float(thick(k * h)) * 30 * tall, float(thick(k * h + h)) * 30 * tall
            s.line(x, y, x, y + 18, GREY, 1.5)
            s.poly([(x, y + 18), (x, y + 18 + a), (x + h * u - 6, y + 18 + b), (x + h * u - 6, y + 18)], WOOD, DARK, 1.5)
        for v in range(0, 61, 10):
            s.line(70 + v * u, y - 5, 70 + v * u, y + 3, INK, 1.5)
            s.text(70 + v * u, y - 11, num(v), size=14)
    return s


def boards(t, num):
    s = Sheet(700, 262)
    for k in range(3):
        x, long, y = 22 + 232 * k, 192, 150
        if k == 0:
            s.rect(x, y - 45, long, 45, WOOD, DARK, 2)
            mean, half, u = 30, 30, long / 60
        elif k == 1:
            s.poly([(x, y), (x, y - 90), (x + long, y)], WOOD, DARK, 2)
            mean, half, u = 20, HALF, long / 60
        else:
            u = long / 40
            mean, half = 10, 10 * log(2)
            s.poly([(x, y)] + [(x + v / 4 * u, y - 90 * exp(-v / 40)) for v in range(161)] + [(x + long, y)], WOOD, DARK, 2)
            s.line(x + long + 3, y - 1, x + long + 14, y - 1, DARK, 2, '2 5')
        s.line(x + half * u, y, x + half * u, 44, INK, 2, '6 5')
        finger(s, x + mean * u, y + 1)
        s.text(x + 96, 24, t['boards'][k], bold=True)
        s.text(x + 96, 218, t['mean'].format(num(mean)) + ' ' + t['unit'][k], ORANGE, size=15, bold=True)
        s.text(x + 96, 244, t['half'].format(num(half, 1 if k else 0)) + ' ' + t['unit'][k], size=15)
    return s


def lamp(t, num):
    s = Sheet(700, 280)
    x0, y0, u = 350, 240, 76
    s.rect(14, 44, 672, 15, '#cfc6b4', INK, 1.5)
    for a in range(-75, 76, 15):
        r = radians(a)
        x = x0 + 170 * sin(r) / cos(r)
        if 14 <= x <= 686:
            s.line(x0, y0, x, 59, '#e0b84a', 2.5)
            s.dot(x, 59, ORANGE, 5)
        else:
            q = 325 / abs(170 * sin(r) / cos(r))
            s.arrow(x0, y0, x0 + (325 if a > 0 else -325), y0 - 181 * q, '#e0b84a', 2.5)
    s.dot(x0, y0, '#f6d860', 15)
    s.ring(x0, y0, 15, colour=INK, dash='')
    s.text(x0 + 26, y0 + 22, t['lamp'], at='start', bold=True)
    for k in (-1, 0, 1):
        s.text(x0 + 170 * k, 34, num(k), size=15)
        s.line(x0 + 170 * k, 44, x0 + 170 * k, 59, INK, 1.5)
    s.text(20, 34, t['wall'], at='start', bold=True)
    s.text(680, 34, t['steps'], at='end', size=14)
    return s


def runs(t, num):
    s = Sheet(700, 300)
    n = 10_000
    for k, (draw, a, b, step) in enumerate(((delay, 0, 40, 10), (spot, -12, 12, 6))):
        x, y, w, h = 46 + 345 * k, 240, 270, 180
        r = running(draw, n, 7)

        def p(i, v):
            return x + log10(i) / 4 * w, y - (v - a) / (b - a) * h
        for v in range(a, b + 1, step):
            s.line(x, p(1, v)[1], x + w, p(1, v)[1], PALE, 1)
            s.text(x - 8, p(1, v)[1] + 5, num(v), GREY, 'end', 14)
        for e in range(5):
            s.line(p(10 ** e, a)[0], y, p(10 ** e, a)[0], y - h, PALE, 1)
            s.text(p(10 ** e, a)[0], y + 20, ['1', '10', '100', '1000', '10 000' if ',' in num(.5) else '10,000'][e], GREY, size=14)
        keep = sorted({round(10 ** (j / 150)) for j in range(601)} | {i for i in range(2, n + 1) if abs(r[i - 1] - r[i - 2]) > .3 and k})
        s.curve([p(i, max(a, min(b, r[i - 1]))) for i in keep], ORANGE if k else BLUE, 2.2)
        s.text(x + w / 2, 26, t['runs'][k], bold=True)
        s.text(x + w / 2, 48, t['none'] if k else t['true'], ORANGE if k else BLUE, size=15)
        s.text(x + w, y + 46, t['n'], at='end', size=14)
        s.text(x, y + 46, t['avg'], at='start', size=14)
    return s


def way(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    for i, make in enumerate((log_and_wedge, falls, strips, boards, lamp, runs, way)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
