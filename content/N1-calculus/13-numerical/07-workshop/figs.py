"""The four pictures of the workshop of N1 Chapter 13. The first is the still picture of the play. The numbers come from sums.py."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import LANDS, folds, height, model

TEXT = {
    'en': dict(
        height='height of the curve', place='place (dm)', ball='the ball: 1.1341', side='the first fold, seen from the side',
        rows=['the guess', 'right end to it', 'left end to it', 'right end to it', 'left end to it'], ends=['left end', 'right end'], six='6 sides', twelve='12 sides', plate='the plate', small='the gap, enlarged',
        water='water', meadow='meadow', model='model',
        titles=['The curve with the eight starts 0.1, 0.3, 0.5, 1, 1.5, 1.8, 1.9 and 2 on it, all of one colour. The ball stands at 1.1341, where the curve is 0',
                'Above: the strip from the side, with its right end folded over to the crease at 12, so that the new crease is at 21. Below: five strips of paper, one below the other. The creases stand at 12, 21, 10.5, 20.25 and 10.125 and come nearer and nearer to 10 and 20',
                'Left: a circle with a hexagon and a figure with twelve sides in it. Right: one sixth of it, enlarged. The two short sides lie between the long side and the arc',
                'Four smooth curves from the water on the left to the meadow on the right. Each later one stays low for longer and rises more steeply at the end']),
    'vi': dict(
        height='độ cao của đường cong', place='vị trí (dm)', ball='quả bóng: 1,1341', side='lần gấp đầu, nhìn từ cạnh',
        rows=['chỗ đoán', 'gấp đầu phải vào', 'gấp đầu trái vào', 'gấp đầu phải vào', 'gấp đầu trái vào'], ends=['đầu trái', 'đầu phải'], six='6 cạnh', twelve='12 cạnh', plate='cái đĩa', small='khe hở, phóng to',
        water='mặt nước', meadow='đồng cỏ', model='mô hình',
        titles=['Đường cong với tám chỗ xuất phát 0,1; 0,3; 0,5; 1; 1,5; 1,8; 1,9 và 2, tất cả cùng một màu. Quả bóng ở 1,1341, nơi đường cong bằng 0',
                'Phía trên: băng giấy nhìn từ cạnh, đầu phải gấp vào nếp ở 12, nên nếp mới ở 21. Phía dưới: năm băng giấy xếp từ trên xuống. Các nếp gấp ở 12, 21, 10,5, 20,25 và 10,125, càng lúc càng gần 10 và 20',
                'Bên trái: hình tròn chứa một lục giác và một hình mười hai cạnh. Bên phải: một phần sáu của hình, phóng to. Hai cạnh ngắn nằm giữa cạnh dài và cung tròn',
                'Bốn đường cong trơn đi từ mặt nước ở bên trái lên đồng cỏ ở bên phải. Đường nào về sau cũng nằm thấp lâu hơn và cuối cùng dốc hơn hẳn']),
}


def starts(t, num):
    """One colour for all eight starts: the reader guesses first. The places go from -1.2 to 4.5, as in the play."""
    s = Sheet(700, 370)

    def at(x, y):
        return 176 + x * 108, 180 - y * 52
    s.text(20, 24, t['height'], at='start', size=15)
    for y in (-3, -2, -1, 1, 2):
        s.line(*at(-1.1, y), *at(4.5, y), PALE, 1)
    for y in (-2, 0, 2):
        s.text(48, at(0, y)[1] + 5, num(y), '#555', at='end', size=14)
    s.line(*at(-1.1, 0), *at(4.55, 0), INK, 1.8)
    for x in (-1, 0, 1, 2, 3, 4):
        s.line(at(x, 0)[0], 176, at(x, 0)[0], 184, INK, 1.4)
        s.text(at(x, 0)[0] - (12 if x in (-1, 1) else 0), 202, num(x), '#555', size=14)
    s.curve([at(k / 100, height(k / 100)) for k in range(-103, 311)], INK, 3)
    names = {.1: (-22, 24), .3: (4, 26), .5: (22, 16), 1: (22, 12), 1.5: (-20, -8), 1.8: (-26, -20), 1.9: (0, -34), 2: (28, -22)}
    for x in LANDS:
        px, py = at(x, height(x))
        dx, dy = names[x]
        if x in (1.8, 1.9, 2):
            s.line(px, py, px + dx * .7, py + dy + (5 if x == 1.9 else 3), GREY, 1.2)
        s.dot(px, py, BLUE, 5)
        s.text(px + dx, py + dy, num(x), size=15, bold=True)
    s.ring(*at(1.1341, 0), 8, 8, INK, 2.5, dash='none')
    s.line(at(1.1341, 0)[0] - 6, 173, 262, 142, GREY, 1.2)
    s.text(266, 136, t['ball'], at='end', size=15)
    s.text(at(4.5, 0)[0], 226, t['place'], '#555', at='end', size=14)
    return s


def strip(t, num):
    s = Sheet(700, 474)
    x0, unit = 170, 16.4
    # the first fold from the side: the part from 21 to 30 lies on the part from 12 to 21
    a, b = x0 + 12 * unit, x0 + 21 * unit
    s.text(20, 28, t['side'], at='start', size=15)
    s.line(x0, 104, b, 104, INK, 3)
    s.path(f'M{b:.1f} 104 A7 7 0 0 0 {b:.1f} 90 L{a:.1f} 90', 'none', ORANGE, 3)
    s.line(a, 98, a, 114, INK, 2)
    s.text(a, 132, num(12), size=15, bold=True)
    s.text(b, 132, num(21), size=15, bold=True)
    s.line(x0 + 30 * unit, 104, b + 14, 104, GREY, 1.5, '5 5')
    s.path(f'M{x0 + 30 * unit:.1f} 96 C{x0 + 28 * unit:.1f} 40 {x0 + 17 * unit:.1f} 40 {a + 8:.1f} 78', 'none', GREY, 1.5)
    s.arrow(a + 14, 71, a + 3, 83, GREY, 1.5)
    s.text(x0 + 30 * unit, 128, t['ends'][1], '#555', at='end', size=14)
    s.text(x0, 128, t['ends'][0], '#555', at='start', size=14)
    top = 130
    for x in (10, 20):
        s.line(x0 + x * unit, top + 34, x0 + x * unit, top + 322, GREY, 1.4, '5 5')
        s.text(x0 + x * unit, top + 338, num(x), '#555', size=14)
    for k, crease in enumerate(folds(12)):
        y = top + 40 + 57 * k
        s.rect(x0, y, 30 * unit, 34, SAND, INK, 1.3, opacity=.9)
        px, true = x0 + float(crease) * unit, x0 + (10 if k % 2 == 0 else 20) * unit
        s.rect(true, y, px - true, 34, ORANGE, opacity=.35)
        s.line(px, y - 4, px, y + 38, ORANGE, 3)
        s.text(px + 9, y + 23, num(float(crease), (0, 0, 1, 2, 3)[k]), at='start', bold=True, size=15)
        s.text(158, y + 23, t['rows'][k], at='end', size=15)
    return s


def plate(t, num):
    s = Sheet(700, 350)
    cx, cy, r = 180, 172, 140

    def on(a, radius=r, x=cx, y=cy):
        return x + radius * cos(a), y - radius * sin(a)
    s.ring(cx, cy, r, r, INK, 3, dash='none')
    s.poly([on(k * pi / 6) for k in range(12)], fill='none', stroke=ORANGE, width=2.5)
    s.poly([on(k * pi / 3) for k in range(6)], fill='none', stroke=BLUE, width=2.5)
    for k in range(12):
        s.dot(*on(k * pi / 6), INK, 4)
    s.line(cx, cy, *on(0), GREY, 1.3, '4 4')
    s.dot(cx, cy, INK, 3)
    big, x, y = 290, 520, 354
    arc = [on(pi / 3 + k * pi / 90, big, x, y) for k in range(31)]
    s.poly([*arc], fill=SAND, opacity=.7)
    s.curve(arc, INK, 3)
    a, b, c = arc[0], arc[15], arc[30]
    s.line(*a, *c, BLUE, 3)
    s.line(*a, *b, ORANGE, 3)
    s.line(*b, *c, ORANGE, 3)
    for p in (a, b, c):
        s.dot(*p, INK, 5)
    s.text(520, 34, t['small'], size=15)
    for k, (name, colour) in enumerate(((t['plate'], INK), (t['twelve'], ORANGE), (t['six'], BLUE))):
        s.line(440, 190 + 32 * k, 480, 190 + 32 * k, colour, 3)
        s.text(492, 195 + 32 * k, name, at='start', size=15)
    s.text(cx, 342, '24 cm', size=15)
    s.size(cx - r, 324, cx + r, 324)
    return s


def models(t, num):
    s = Sheet(700, 370)

    def at(x, y):
        return 80 + x * 520, 306 - y * 250
    for y in (.5, 1):
        s.line(*at(0, y), *at(1, y), PALE, 1.2)
    for y in (0, .5, 1):
        s.text(68, at(0, y)[1] + 5, num(y), '#555', at='end', size=14)
    s.line(*at(0, 0), *at(1.04, 0), INK, 1.8)
    for x in (0, .5, .9, 1):
        s.line(*at(x, 0), at(x, 0)[0], 312, INK, 1.4)
        s.text(at(x, 0)[0], 330, num(x), '#555', size=14)
    spots = {1: (.36, .36, -12, -14), 4: (.7, .7**4, -12, -10), 16: (.87, .87**16, -12, -8), 64: (1, .3, 10, 0)}
    for n, colour in ((1, GREY), (4, '#6b9ac4'), (16, BLUE), (64, ORANGE)):
        s.curve([at(1 - (1 - k / 200)**2, model(n, 1 - (1 - k / 200)**2)) for k in range(201)], colour, 3.5)
        x, y, dx, dy = spots[n]
        s.text(at(x, y)[0] + dx, at(x, y)[1] + dy, f"{t['model']} {n}", at='start' if n == 64 else 'end', size=15, bold=True)
    s.dot(*at(1, 1), INK, 7)
    s.text(at(0, 0)[0], 358, t['water'], BLUE, at='start', size=15)
    s.text(at(1, 0)[0], 358, t['meadow'], at='end', size=15)
    return s


PICTURES = [starts, strip, plate, models]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
