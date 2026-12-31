"""The six pictures of N1 14.4, drawn from the models in sums.py."""
import runpy
from fractions import Fraction as F
from math import pi, sin
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import tower

yard = runpy.run_path(str(Path(__file__).parent.parent / 'yard.py'))
frame, fork, key = yard['frame'], yard['fork'], yard['key']

TEXT = {
    'en': dict(
        place='place x (m)', height='height (cm)', day='day {}', plan='the plan', model='the model', gap='M', a='a', b='b', blanket='the blanket', same='the same length', thick='thickness M',
        tower='the tower', pastry='the pastry', kilo='1 kg', cm='place x (cm)', one='slope 1 at 0', at03='height at the place 0.3 (cm)', weight='weight (kg)', days='day',
        titles=['Four triangles on the same foot point at the left. Each is half as wide or less and higher than the one before, and all have the same area',
                'Two rows of bars for days 1 to 8. Above, the height at 0.3: it is 1.2, 3.2, 1.2 and then 0. Below, the weight: it is 1 every day',
                'Left: a curve and its plan, and around the plan a strip that reaches M up and M down. Right: a flat strip of thickness M and the same length',
                'Left: three towers, each narrower and higher. Right: three flat rectangles, each longer and thinner. Each of the six weighs 1 kg',
                'Three waves through the point 0. The first is high and long, the second a quarter as high and as long, the third a sixteenth',
                'A map with two ways. A common day for the heights leads to the weight on a board of finite length. A common day for the slopes together with one place leads to the slope'],
        road=[('One day for all?', 'ask before you exchange'), ('For the heights', 'a blanket over the board'), ('For the slopes', 'and one place that settles'), ('The weight passes', 'if the length is finite'),
              ('The slope passes', 'height from areas'), ('No common day', 'the tower: 1 kg gets lost')]),
    'vi': dict(
        place='vị trí x (m)', height='độ cao (cm)', day='ngày {}', plan='bản vẽ', model='mô hình', gap='M', a='a', b='b', blanket='tấm chăn', same='dài bằng tấm ván', thick='dày M',
        tower='cái tháp', pastry='tấm bánh', kilo='1 kg', cm='vị trí x (cm)', one='độ dốc 1 tại 0', at03='độ cao tại chỗ 0,3 (cm)', weight='cân nặng (kg)', days='ngày',
        titles=['Bốn tam giác cùng bắt đầu từ mép trái. Tam giác sau hẹp hơn và cao hơn tam giác trước, diện tích đều bằng nhau',
                'Hai hàng cột từ ngày 1 đến ngày 8. Hàng trên là độ cao tại 0,3: 1,2 rồi 3,2 rồi 1,2, sau đó là 0. Hàng dưới là cân nặng: ngày nào cũng 1',
                'Bên trái: đường cong của mô hình và bản vẽ, quanh bản vẽ có một dải lên M và xuống M. Bên phải: một dải phẳng dày M, dài bằng thế',
                'Bên trái: ba cái tháp, cái sau hẹp hơn và cao hơn. Bên phải: ba hình chữ nhật dẹt, cái sau dài hơn và mỏng hơn. Cái nào cũng nặng 1 kg',
                'Ba đường sóng qua điểm 0. Đường thứ nhất cao và dài, đường thứ hai thấp và ngắn bằng một phần tư, đường thứ ba bằng một phần mười sáu',
                'Sơ đồ hai ngả. Độ cao có ngày chung thì cân nặng qua được, trên tấm ván dài hữu hạn. Độ dốc có ngày chung và thêm một chỗ ổn định thì độ dốc qua được'],
        road=[('Có ngày chung không?', 'hỏi trước khi đổi chỗ'), ('Cho độ cao', 'tấm chăn trùm lên ván'), ('Cho độ dốc', 'và một chỗ ổn định'), ('Cân nặng qua được', 'nếu ván dài hữu hạn'),
              ('Độ dốc qua được', 'từ diện tích ra độ cao'), ('Không có ngày chung', 'cái tháp: mất 1 kg')]),
}


def tents(t, num):
    s = Sheet(700, 370)
    at = frame(s, (70, 50, 460, 250), (0, .2, .4, .6, .8, 1), (0, 5, 10, 15, 20), t['place'], t['height'], num)
    rows = []
    for n, colour in ((1, GREY), (2, BLUE), (5, ORANGE), (10, INK)):
        s.poly([at(0, 0), at(1 / (2 * n), tower(n, .5 / n)), at(1 / n, 0)], colour, colour, 2.5, .12)
        rows.append((t['day'].format(n), colour))
    key(s, 560, 110, rows)
    return s


def view(t, num):
    s = Sheet(700, 330)
    for y, words, colour, high in ((140, t['at03'], ORANGE, lambda n: float(tower(n, F(3, 10)))), (270, t['weight'], BLUE, lambda n: 1.0)):
        s.text(60, y - 104 if colour == ORANGE else y - 66, words, at='start', size=15, bold=True)
        s.line(60, y, 640, y, GREY, 1.6)
        for n in range(1, 9):
            x, v = 40 + 72 * n - 16, high(n)
            if v:
                s.rect(x - 18, y - 24 * v, 36, 24 * v, colour, INK, 1.4, opacity=.35)
            s.text(x, y - 24 * v - 7, num(v), size=15)
    for n in range(1, 9):
        s.text(24 + 72 * n, 292, str(n), '#666', size=14)
    s.text(350, 316, t['days'], size=15)
    return s


def blanket(t, num):
    s = Sheet(700, 320)
    x0, x1, m = 50, 350, 26

    def plan(x):
        return 170 - 45 * sin((x - x0) / 300 * 2.2 * pi) - (x - x0) * .08

    def model(x):
        return plan(x) - 22 * sin((x - x0) / 300 * 5.3 * pi + .6)
    xs = range(x0, x1 + 1, 4)
    s.poly([(x, plan(x) - m) for x in xs] + [(x, plan(x) + m) for x in reversed(xs)], BLUE, 'none', opacity=.16)
    s.curve([(x, plan(x)) for x in xs], INK, 3.5)
    s.curve([(x, model(x)) for x in xs], ORANGE, 2.8)
    s.line(x0, 268, x1, 268, GREY, 1.6)
    s.text(x0, 292, t['a'], italic=True, bold=True)
    s.text(x1, 292, t['b'], italic=True, bold=True)
    s.line(60, 36, 84, 36, INK, 4)
    s.text(94, 41, t['plan'], at='start', size=15)
    s.line(210, 36, 234, 36, ORANGE, 4)
    s.text(244, 41, t['model'], at='start', size=15)
    s.rect(390, 268 - m, 300, m, BLUE, INK, 1.6, opacity=.3)
    s.text(540, 226, t['blanket'], bold=True)
    s.text(540, 262, t['thick'], size=15)
    s.text(540, 292, t['same'], size=15)
    return s


def two(t, num):
    s = Sheet(700, 330)
    s.text(150, 30, t['tower'], bold=True)
    s.text(480, 30, t['pastry'], bold=True)
    s.line(40, 280, 270, 280, GREY, 1.6)
    for i, n in enumerate((1, 2, 4)):
        x, w, h = (44, 142, 212)[i], 80 / n, 56 * n
        s.poly([(x, 280), (x + w / 2, 280 - h), (x + w, 280)], ORANGE, INK, 2, .3)
        s.text(x + w / 2, 304, t['day'].format(n), size=14)
    for i, n in enumerate((1, 2, 4)):
        y = 110 + 85 * i
        s.line(300, y, 690, y, GREY, 1.6)
        s.rect(306, y - 32 / n, 92 * n, 32 / n, BLUE, INK, 1.6, opacity=.3)
        s.text(306, y + 24, t['day'].format(n) + ':  ' + t['kilo'], at='start', size=14)
    return s


def marks(t, num):
    s = Sheet(700, 350)
    at = frame(s, (70, 50, 460, 230), (0, 1, 2, 3, 4, 5, 6), (-1, -.5, 0, .5, 1), t['cm'], t['height'], num)
    s.line(*at(0, 0), *at(.95, .95), GREY, 1.6, '6 4')
    rows = []
    for n, colour in ((1, GREY), (4, BLUE), (16, ORANGE)):
        s.curve([at(k / 160, sin(n * k / 160) / n) for k in range(961)], colour, 2.8)
        rows.append((t['day'].format(n), colour))
    key(s, 560, 120, rows)
    s.text(at(1, 0)[0] + 4, at(0, 1)[1] - 8, t['one'], at='start', size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 266)
    r = t['road']
    fork(s, [(0, .5, *r[0]), (1, 0, *r[1]), (1, 1, *r[2]), (2, 0, *r[3]), (2, 1, *r[4]), (1, 2, *r[5])], [(0, 1), (0, 2), (1, 3), (2, 4), (0, 5)], down=88)
    return s


PICTURES = [tents, view, blanket, two, marks, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
