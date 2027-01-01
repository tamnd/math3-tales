"""The six pictures of N2 15.6. The stones, the streams and the pull come from sums.py."""
from math import exp, hypot

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import OUT, STONES, STREAMS, pull

GRASS = '#e4ecd6'
TEXT = {
    'en': dict(
        unit='litres per second', north='north', unknown='nobody goes in', springs='springs 540', lake='lake −540 a second', holes='springs 900, hole 360', out='out 540',
        value='value of the bracket', place='place', box='small box', stove='stove', open='outside', keeps='keeps 30', gets='50 come', gives='20 go', degrees='{} degrees',
        pull='pull', far='distance from the middle', inside='in the ball', outside='outside the ball',
        road=[('Eight stones', '540 litres a second go out'), ('The balance', 'springs − change = out'), ('Every small box', 'the bracket is 0 everywhere'),
              ('Heat in a wall', '10 − 2·30 + 80 = 30'), ('A heavy ball', 'only the mass inside counts'), ('The still pinwheel', 'where is a field from?')],
        titles=['A piece of land with eight numbered stones on its rim. At seven stones an arrow points out, at stone 3 it points in, each with its number of litres',
                'Three pieces of land with the same rim: one with springs, one with a lake that falls, and one with springs and a hole. Each time 540 go out',
                'A curve that is 0.2 high at one place. Over a small box round this place it lies above the line for 0.1',
                'Three layers of a wall with 10, 30 and 80 degrees. From the hot side 50 units come into the middle, and 20 units go to the cold side',
                'The curve of the pull rises in a straight line up to 1 at the distance a and then falls to a quarter at 2a and to a ninth at 3a',
                'Six boxes: eight stones, the balance, every small box, heat in a wall, a heavy ball, the still pinwheel']),
    'vi': dict(
        unit='lít mỗi giây', north='bắc', unknown='không ai vào', springs='mạch nước 540', lake='hồ −540 mỗi giây', holes='mạch 900, hố 360', out='ra 540',
        value='giá trị của biểu thức', place='vị trí', box='hộp nhỏ', stove='bếp lò', open='ngoài trời', keeps='giữ lại 30', gets='50 đến', gives='20 đi', degrees='{} độ',
        pull='lực kéo', far='khoảng cách tới tâm', inside='trong quả cầu', outside='ngoài quả cầu',
        road=[('Tám hòn đá', '540 lít mỗi giây chảy ra'), ('Sự cân bằng', 'mạch − thay đổi = ra'), ('Mọi cái hộp nhỏ', 'biểu thức bằng 0 mọi nơi'),
              ('Hơi nóng trong tường', '10 − 2·30 + 80 = 30'), ('Một quả cầu nặng', 'chỉ tính khối lượng bên trong'), ('Chong chóng đứng yên', 'trường từ đâu mà ra?')],
        titles=['Một vùng đất có tám hòn đá đánh số ở rìa. Ở bảy hòn mũi tên chỉ ra, ở hòn 3 mũi tên chỉ vào, mỗi mũi tên có số lít',
                'Ba vùng đất có cùng một cái rìa: một vùng có mạch nước, một vùng có hồ đang hạ xuống, một vùng có mạch nước và một cái hố. Lần nào cũng có 540 chảy ra',
                'Một đường cong cao 0,2 ở một điểm. Trên một cái hộp nhỏ quanh điểm ấy nó nằm phía trên mức 0,1',
                'Ba lớp của một bức tường có 10, 30 và 80 độ. Từ phía nóng 50 đơn vị đến chỗ ở giữa, và 20 đơn vị đi sang phía lạnh',
                'Đường cong của lực kéo đi lên thẳng tới 1 ở khoảng cách a, sau đó giảm còn một phần tư ở 2a và một phần chín ở 3a',
                'Sáu ô: tám hòn đá, sự cân bằng, mọi cái hộp nhỏ, hơi nóng trong tường, một quả cầu nặng, chong chóng đứng yên']),
}


def streams(s, x0, y0, u, long, width, labels=None):
    """The land with its eight stones and streams. The corner (0, 0) of the map is at (x0, y0) on the sheet."""
    def q(x, y):
        return x0 + u * x, y0 - u * y
    mx, my = 4.6, 4.6
    s.poly([q(*p) for p in STONES], GRASS, INK, 2)
    for k, ((x, y), value) in enumerate(zip(STONES, STREAMS, strict=True)):
        size = hypot(x - mx, y - my)
        c, d = (x - mx) / size, (y - my) / size
        ends = q(x, y), (q(x, y)[0] + long * c, q(x, y)[1] - long * d)
        a, b = ends if value > 0 else ends[::-1]
        gap = long * .28
        s.arrow(a[0] + (gap * c if value > 0 else 0), a[1] - (gap * d if value > 0 else 0), b[0] + (gap * c if value < 0 else 0), b[1] - (gap * d if value < 0 else 0),
                BLUE if value > 0 else ORANGE, width, head=3.2 * width)
        if labels:
            s.dot(*q(x, y), INK, 12, k + 1)
            s.text(ends[1][0] + 30 * c, ends[1][1] - 20 * d + 5, labels(value, 0, True), bold=True)
        else:
            s.dot(*q(x, y), INK, 3.5)
    return q


def land(t, num):
    s = Sheet(700, 530)
    q = streams(s, 180, 432, 37, 52, 4, num)
    x, y = q(4.6, 4.6)
    s.text(x, y - 4, '?', GREY, size=60, bold=True), s.text(x, y + 28, t['unknown'], size=15)
    s.arrow(54, 110, 54, 50, GREY, 2.5), s.text(54, 38, t['north'], size=15)
    s.text(34, 506, t['unit'], at='start', size=15)
    return s


def lands(t, num):
    s = Sheet(700, 320)
    for k, words in enumerate((t['springs'], t['lake'], t['holes'])):
        q = streams(s, 34 + 226 * k, 228, 20, 20, 2.5)
        if k != 1:
            for p in ((3, 3.2), (5.6, 2.6), (4.2, 6.6), (6.6, 5.6)) if k else ((2.8, 5.2), (6, 4)):
                s.dot(*q(*p), BLUE, 7)
                s.ring(*q(*p), 12, 12, BLUE, 1.5, '')
        if k == 2:
            s.dot(*q(3.1, 5.4), ORANGE, 8), s.ring(*q(3.1, 5.4), 13, 13, ORANGE, 2, '')
        if k == 1:
            x, y = q(4.6, 4.5)
            s.path(f'M{x - 42} {y}C{x - 40} {y - 34} {x + 18} {y - 30} {x + 40} {y - 12}C{x + 52} {y + 22} {x - 6} {y + 36} {x - 42} {y}Z', BLUE, BLUE, 2, .3)
            s.arrow(x, y - 16, x, y + 18, INK, 2.5)
        x = 34 + 226 * k + 20 * 4.6
        s.text(x, 284, words, size=15), s.text(x, 307, t['out'], bold=True)
    return s


def bump(x):
    return .185 * exp(-(x - 4)**2 / 2.2) - .05 * exp(-(x - 7.6)**2) + .015


def bracket(t, num):
    s = Sheet(700, 300)
    x0, y0, u, v = 90, 230, 60, 850
    half = .78
    s.rect(x0 + (4 - half) * u, y0 - .2 * v - 12, 2 * half * u, .2 * v + 12, ORANGE, r=2, opacity=.16)
    s.arrow(x0, y0, 640, y0, GREY, 1.5), s.line(x0, y0, x0, 40, GREY, 1.5)
    s.text(646, y0 + 24, t['place'], at='end', size=15), s.text(x0 - 8, 26, t['value'], at='start', size=15)
    for k in (.1, .2):
        s.line(x0, y0 - k * v, x0 + (8.6 if k < .2 else 4) * u, y0 - k * v, GREY, 1.3, '6 5'), s.text(x0 - 10, y0 - k * v + 5, num(k), at='end', size=15)
    s.text(x0 - 10, y0 + 5, '0', at='end', size=15)
    s.curve([(x0 + k / 20 * u, y0 - v * bump(k / 20)) for k in range(175)], BLUE, 3.5)
    s.dot(x0 + 4 * u, y0 - v * .2, INK, 6)
    s.size(x0 + (4 - half) * u, y0 + 14, x0 + (4 + half) * u, y0 + 14, t['box'])
    return s


def wall(t, num):
    s = Sheet(700, 290)
    for k, (degrees, o) in enumerate(((10, .08), (30, .22), (80, .6))):
        s.rect(140 + 140 * k, 50, 140, 150, '#ffffff'), s.rect(140 + 140 * k, 50, 140, 150, ORANGE, INK, 2, opacity=o)
        s.text(210 + 140 * k, 84, t['degrees'].format(degrees), bold=True)
    s.arrow(466, 140, 374, 140, INK, 6, head=18), s.arrow(304, 140, 236, 140, INK, 3, head=12)
    s.text(474, 145, t['gets'], at='start', size=15), s.text(228, 145, t['gives'], at='end', size=15)
    s.text(350, 228, t['keeps'], bold=True), s.text(350, 262, '10 − 2·30 + 80 = 30', size=18)
    s.text(70, 130, t['open'], size=15)
    s.rect(584, 92, 84, 108, SAND, INK, 2, r=4), s.text(626, 80, t['stove'], size=15)
    s.rect(600, 120, 52, 36, '#ffffff', INK, 2, r=3)
    s.path('M626 126C638 138 634 152 626 152C618 152 614 138 626 126Z', ORANGE)
    return s


def strength(t, num):
    s = Sheet(700, 350)
    x0, y0, u, v = 100, 280, 165, 210
    s.rect(x0, y0 - 1.12 * v, u, 1.12 * v, BLUE, opacity=.1)
    s.text(x0 + u / 2, y0 - 1.16 * v, t['inside'], size=15), s.text(x0 + 2 * u, y0 - 1.16 * v, t['outside'], size=15)
    s.arrow(x0, y0, x0 + 3.3 * u, y0, GREY, 1.5), s.line(x0, y0, x0, y0 - 1.12 * v, GREY, 1.5)
    s.text(x0 + 3.3 * u, y0 + 52, t['far'], at='end', size=15), s.text(x0 - 64, 24, t['pull'], at='start', size=15)
    for r, name, high in ((.5, 'a/2', '1/2'), (1, 'a', '1'), (2, '2a', '1/4'), (3, '3a', '1/9')):
        y = y0 - v * float(pull(r))
        s.line(x0, y, x0 + r * u, y, PALE, 1.5), s.line(x0 + r * u, y, x0 + r * u, y0, GREY, 1.2, '4 4')
        s.text(x0 - 10, y + 5, high, at='end', size=15), s.text(x0 + r * u, y0 + 22, name, size=16)
    s.curve([(x0, y0), (x0 + u, y0 - v)] + [(x0 + k / 40 * u, y0 - v * (40 / k)**2) for k in range(41, 128)], BLUE, 4)
    for r in (.5, 1, 2, 3):
        s.dot(x0 + r * u, y0 - v * float(pull(r)), ORANGE, 6)
    s.text(x0 - 10, y0 + 5, '0', at='end', size=15)
    return s


def draw(lang, t, num):
    assert OUT == 540 and bump(4 - .78) > .1 < bump(4 + .78)
    for i, make in enumerate((land, lands, bracket, wall, strength)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('06', lang, t['titles'][5])


both(draw, TEXT)
