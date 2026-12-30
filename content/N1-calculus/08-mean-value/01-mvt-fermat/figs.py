import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Plane, Sheet, both
from sums import coal, path, path_slope, volume, volume_slope

RUST, NAVY, TIN = '#a8492e', '#1f4f7a', '#dfe5e8'

TEXT = {
    'en': dict(
        side='12 cm', bend='bend up', high='x high', bottom='12 − 2x', cube='the cube, x = 4', low='the box, x = 2',
        size='x in cm', holds='volume in cm³', up='slope 60', down='slope −36', level='slope 0', lost='the bottom is gone',
        river='river', bump='bump', dip='dip', door='doorstep', metres='metres', tens='tens of metres',
        flat=['x³ at 0', 'level, no top'], fold=['|x| at 0', 'lowest, no slope'], end=['the end', 'highest, slope 6'],
        coal='kg of coal for 1 km', speed='km/h', best='level at 10',
        steps=[('The sheet of tin', 'x from 0 to 6'), ('One more step', 'down on both sides'), ('Fermat’s rule', 'slope 0 at an inner top'),
               ('The bump', 'only a local maximum'), ('The list', 'flat places, corners, ends'), ('Compare', 'the largest value wins')],
        titles=['A square sheet of tin with a small square marked in each corner, and the open box that is bent from it',
                'A cube of 4 centimetres that holds 64 and a low box of 8 by 8 by 2 that holds 128',
                'The curve of the volume for x from 0 to 6 with its tangents at 1, 2 and 3. The tangent at 2 is level',
                'The garden path from the river to the doorstep with a bump at 1, a dip at 2 and the cat on the doorstep at 3',
                'Three small curves: level without a top, a corner at the lowest place, and a steep end that is the highest place',
                'The coal for one kilometre as a curve over the speed from 5 to 20, lowest and level at 10',
                'The steps of the tale in six boxes']),
    'vi': dict(
        side='12 cm', bend='bẻ lên', high='cao x', bottom='12 − 2x', cube='hình lập phương, x = 4', low='hộp có x = 2',
        size='x (cm)', holds='thể tích (cm³)', up='độ dốc 60', down='độ dốc −36', level='độ dốc 0', lost='không còn đáy',
        river='bờ sông', bump='cái gò', dip='chỗ trũng', door='bậc cửa', metres='mét', tens='x (chục mét)',
        flat=['x³ tại 0', 'phẳng, không phải đỉnh'], fold=['|x| tại 0', 'thấp nhất, không có độ dốc'], end=['đầu mút', 'cao nhất, độ dốc 6'],
        coal='kg than cho 1 km', speed='km/h', best='nằm ngang ở 10',
        steps=[('Tấm sắt tây', 'x từ 0 đến 6'), ('Bước thử', 'bên nào cũng xuống'), ('Định lý Fermat', 'đỉnh bên trong thì phẳng'),
               ('Cái gò', 'chỉ là cực đại địa phương'), ('Danh sách', 'chỗ phẳng, gãy góc, đầu mút'), ('So sánh', 'giá trị lớn nhất thắng')],
        titles=['Tấm sắt tây hình vuông có bốn ô vuông nhỏ ở bốn góc, và cái hộp không nắp bẻ từ tấm sắt ấy',
                'Hình lập phương cạnh 4 xentimét đựng được 64 và cái hộp thấp 8 nhân 8 nhân 2 đựng được 128',
                'Đường cong thể tích với x từ 0 đến 6 và các tiếp tuyến tại 1, 2 và 3. Tiếp tuyến tại 2 nằm ngang',
                'Con đường trong vườn từ bờ sông đến bậc cửa, có cái gò ở 1, chỗ trũng ở 2 và con mèo trên bậc cửa ở 3',
                'Ba đường cong nhỏ: phẳng mà không phải đỉnh, chỗ thấp nhất bị gãy góc, và đầu mút vừa dốc vừa cao nhất',
                'Lượng than cho một kilômét theo vận tốc từ 5 đến 20, thấp nhất và nằm ngang ở 10',
                'Sáu ô ghi lại các bước của câu chuyện']),
}


def box(s, x, y, a, h, k):
    """An open box with the square bottom a and the height h, in centimetres; (x, y) is the front corner on the left."""
    dx, dy, w, up = a * k * .45, a * k * .3, a * k, h * k
    p = [(x, y), (x + w, y), (x + w + dx, y - dy), (x + dx, y - dy)]
    s.poly(p, SAND, INK, 1.5)
    s.poly([p[3], p[2], (p[2][0], p[2][1] - up), (p[3][0], p[3][1] - up)], '#cfd8dc', INK, 1.5)
    s.poly([p[0], p[3], (p[3][0], p[3][1] - up), (p[0][0], p[0][1] - up)], TIN, INK, 1.5)
    s.poly([p[1], p[2], (p[2][0], p[2][1] - up), (p[1][0], p[1][1] - up)], TIN, INK, 1.5, .85)
    s.poly([p[0], p[1], (p[1][0], p[1][1] - up), (p[0][0], p[0][1] - up)], TIN, INK, 1.5, .85)


def sheet_of_tin(t, num):
    s = Sheet(700, 300)
    x, y, a, c = 60, 40, 210, 44
    s.rect(x, y, a, a, TIN, INK, 2)
    for i in (0, 1):
        for j in (0, 1):
            s.rect(x + i * (a - c), y + j * (a - c), c, c, ORANGE, INK, 1.5, opacity=.35)
            s.text(x + i * (a - c) + c / 2, y + j * (a - c) + c / 2 + 6, 'x', bold=True, italic=True, size=18)
    s.line(x + c, y + c, x + a - c, y + c, GREY, 1.5, '5 5')
    s.line(x + c, y + a - c, x + a - c, y + a - c, GREY, 1.5, '5 5')
    s.line(x + c, y + c, x + c, y + a - c, GREY, 1.5, '5 5')
    s.line(x + a - c, y + c, x + a - c, y + a - c, GREY, 1.5, '5 5')
    s.text(x + a / 2, y + a / 2 + 6, t['bottom'], bold=True)
    s.size(x, y + a + 14, x + a, y + a + 14, t['side'], gap=8)
    s.arrow(300, 145, 388, 145, INK, 2.5)
    s.text(344, 132, t['bend'])
    box(s, 420, 220, 8, 2.9, 20)
    s.text(500, 246, t['bottom'], bold=True)
    s.size(406, 220, 406, 220 - 58)
    s.text(398, 196, t['high'], at='end', size=15)
    return s


def two_boxes(t, num):
    s = Sheet(700, 270)
    k = 25
    box(s, 70, 200, 4, 4, k)
    box(s, 340, 200, 8, 2, k)
    s.text(135, 230, t['cube'], bold=True)
    s.text(470, 230, t['low'], bold=True)
    s.text(135, 254, f'4 · 4 · 4 = {volume(4)} cm³', RUST)
    s.text(470, 254, f'8 · 8 · 2 = {volume(2)} cm³', NAVY)
    return s


def tops(t, num):
    s = Sheet(700, 370)
    x0, y0, u, v = 80, 318, 92, 1.95
    p = Plane(x0, y0, u, v)
    for y in (32, 64, 96, 128):
        s.line(*p(0, y), *p(6.1, y), '#e6e6e6', 1)
        s.text(x0 - 10, p(0, y)[1] + 5, y, GREY, at='end', size=14)
    for x in range(7):
        s.line(*p(x, 0), p(x, 0)[0], y0 + 5, GREY, 1.5)
        s.text(p(x, 0)[0], y0 + 22, x, GREY, size=14)
    s.arrow(x0, y0, 670, y0, GREY, 1.5, head=8)
    s.arrow(x0, y0, x0, 28, GREY, 1.5, head=8)
    s.text(x0 + 10, 30, t['holds'], at='start', size=15)
    s.text(670, y0 + 42, t['size'], at='end', size=15)
    s.curve([p(k / 50, volume(k / 50)) for k in range(301)], BLUE, 3.5)
    for c, r, colour in ((1, .42, GREY), (2, .85, ORANGE), (3, .62, GREY)):
        m = volume_slope(c)
        s.line(*p(c - r, volume(c) - m * r), *p(c + r, volume(c) + m * r), colour, 3)
        s.dot(*p(c, volume(c)), INK, 6)
    a, b, c = p(1, 100), p(2, 128), p(3, 108)
    s.text(a[0] + 16, a[1] + 20, t['up'], at='start', size=15)
    s.text(b[0], b[1] - 16, t['level'], RUST, bold=True, size=17)
    s.text(c[0] + 26, c[1] - 6, t['down'], at='start', size=15)
    s.text(p(6, 0)[0] + 24, y0 - 52, t['lost'], at='end', size=15)
    return s


def garden(t, num):
    s = Sheet(700, 330)
    p = Plane(70, 270, 175, 44)
    pts = [p(k / 100, path(k / 100)) for k in range(301)]
    s.poly([p(0, -.5)] + pts + [p(3, -.5)], '#dfe9d2')
    # the doorstep: a stone in front of the house, and the path ends at its edge
    s.rect(p(3, 0)[0], p(3, 4.5)[1], 60, p(0, -.5)[1] - p(3, 4.5)[1], '#cfd0cc')
    s.rect(p(3, 0)[0] + 60, 14, 40, p(0, -.5)[1] - 14, '#a47a4c', INK, 1.5)
    s.rect(0, 262, 70, 30, '#dcebf0')
    s.curve(pts, '#6c8a4a', 5)
    s.line(*p(3, 0), *p(3, 4.5), GREY, 1.5, '4 5')
    for x in (1, 2):
        s.line(*p(x, 0), *p(x, path(x)), GREY, 1.5, '4 5')
        s.line(p(x, 0)[0] - 62, p(x, path(x))[1], p(x, 0)[0] + 62, p(x, path(x))[1], ORANGE, 3)
        s.dot(*p(x, path(x)), INK, 6)
    s.dot(*p(3, 4.5), INK, 6)
    for x, w, high in ((1, 'bump', 2.5), (2, 'dip', 2), (3, 'door', 4.5)):
        s.text(p(x, 0)[0] + 6, 262, f'{num(high)} m', at='start', size=15)
        s.text(p(x, 0)[0], 312, t[w], bold=True)
    s.text(8, 312, t['river'], at='start', bold=True)
    s.add(kit.person('oliver', p(1, 0)[0], p(1, 2.5)[1] - 6, .78, arm=20))
    s.add(kit.cat(p(3, 0)[0] + 28, p(3, 4.5)[1] - 3, .72, look=-1))
    return s


def suspects(t, num):
    s = Sheet(700, 270)
    for i, key in enumerate(('flat', 'fold', 'end')):
        x = 122 + i * 228
        s.rect(x - 106, 16, 212, 176, SAND, r=8)
        if key == 'flat':
            s.curve([(x + 84 * k / 50, 104 - 74 * (k / 50) ** 3) for k in range(-50, 51)], BLUE, 3.5)
            s.line(x - 44, 104, x + 44, 104, ORANGE, 2.5)
            s.dot(x, 104, INK, 6)
        elif key == 'fold':
            s.curve([(x - 84, 66), (x, 150), (x + 84, 66)], BLUE, 3.5)
            s.dot(x, 150, INK, 6)
        else:
            q = Plane(x - 150, 210, 78, 37)
            s.curve([q(k / 50, path(k / 50)) for k in range(65, 151)], BLUE, 3.5)
            m = path_slope(3)
            s.line(*q(2.62, 4.5 - .38 * m), *q(3.03, 4.5 + .03 * m), ORANGE, 2.5)
            s.dot(*q(3, 4.5), INK, 6)
        s.text(x, 220, t[key][0], bold=True)
        s.text(x, 244, t[key][1], size=15)
    return s


def steamer(t, num):
    s = Sheet(700, 310)
    p = Plane(10, 250, 31, 28)

    def at(v, c):
        return p(v, c - 18)
    for c in (20, 22, 24):
        s.line(*at(4.5, c), *at(20.5, c), '#e6e6e6', 1)
        s.text(at(4.5, c)[0] - 10, at(4.5, c)[1] + 5, c, GREY, at='end', size=14)
    s.text(at(4.5, 18)[0] - 10, 255, 18, GREY, at='end', size=14)
    s.arrow(at(4.5, 18)[0], 250, 676, 250, GREY, 1.5, head=8)
    s.arrow(at(4.5, 18)[0], 250, at(4.5, 18)[0], 34, GREY, 1.5, head=8)
    for v in (5, 8, 10, 12.5, 15, 20):
        s.line(at(v, 18)[0], 250, at(v, 18)[0], 255, GREY, 1.5)
        s.text(at(v, 18)[0], 272, num(v), GREY, size=14)
    s.curve([at(5 + k / 10, coal(5 + k / 10)) for k in range(151)], BLUE, 3.5)
    s.line(*at(7.6, 20), *at(12.4, 20), ORANGE, 3)
    for v in (5, 8, 10, 12.5, 20):
        s.dot(*at(v, coal(v)), INK, 5)
        side = -1 if v > 12 else 1
        s.text(at(v, 0)[0] + 12 * side, at(v, coal(v))[1] + (6 if v == 5 else -11), num(coal(v)), at='start' if side > 0 else 'end', size=15, bold=v == 10)
    s.text(at(10, 0)[0], at(10, 20)[1] + 28, t['best'], RUST, bold=True)
    s.text(at(4.5, 0)[0] + 10, 30, t['coal'], at='start', size=15)
    s.text(676, 294, t['speed'], at='end', size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['steps'], w=206)
    return s


PICTURES = [sheet_of_tin, two_boxes, tops, garden, suspects, steamer, road]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
