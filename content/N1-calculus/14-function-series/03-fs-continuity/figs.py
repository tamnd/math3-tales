"""The six pictures of N1 14.3, drawn from the models in sums.py."""
import runpy
from math import sqrt
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import ramp, root

yard = runpy.run_path(str(Path(__file__).parent.parent / 'yard.py'))
frame, fork, key, hole = yard['frame'], yard['fork'], yard['key'], yard['hole']

TEXT = {
    'en': dict(
        place='place (cm)', height='height (cm)', day='day {}', plan='the plan', number='number x', value='value', root='the root',
        strip='10 cm around the plan', way='a curve without a jump', out='this place is outside the strip', model='the model of one day', steps=['step 1', 'step 2', 'step 3'],
        gap='gap to the plan', width='the width that was named', d40='day 40', later='later days', piece='nobody is late here',
        titles=['Three ramps that begin at 50 and lead up to height 30, each steeper than the one before, and the plan with a cliff at 50',
                'A coloured strip around a low line on the left and a high line on the right. A curve that goes from the low part to the high part must leave the strip on its way',
                'Two curves, one above the other. An arrow goes from the upper one at x down to the lower one, a second arrow along it to c, a third one up again',
                'The gap of day 40 is a curve that lies below the named width in a small piece around c. The curve of later days lies below it',
                'Four curves from 0 that rise from day to day toward the curve of the square root',
                'A map: smooth models with a common day lead to a plan without a tear. From there a way back is closed by the mole, and a second way back is open with the promises of Dini'],
        road=[('Common day', 'and models without a jump'), ('Three steps', 'a third for each'), ('Plan without a tear', 'the limit is continuous'), ('And the way back?', 'from the plan to the day'),
              ('Not always', 'the mole'), ('Dini', 'only sinking, both ends')]),
    'vi': dict(
        place='vị trí (cm)', height='độ cao (cm)', day='ngày {}', plan='bản vẽ', number='số x', value='giá trị', root='căn bậc hai',
        strip='dải 10 cm quanh bản vẽ', way='không có bước nhảy', out='chỗ này ở ngoài dải', model='mô hình của một ngày', steps=['bước 1', 'bước 2', 'bước 3'],
        gap='khe hở so với bản vẽ', width='độ rộng đã nêu', d40='ngày 40', later='các ngày sau', piece='ở đây không ai muộn',
        titles=['Ba con dốc bắt đầu từ chỗ 50 và lên đến độ cao 30, dốc sau đứng hơn dốc trước, cùng bản vẽ có vách đá tại 50',
                'Một dải màu quanh đoạn thẳng thấp bên trái và đoạn thẳng cao bên phải. Đường cong đi từ phần thấp lên phần cao phải ra khỏi dải ở giữa đường',
                'Hai đường cong, đường này trên đường kia. Mũi tên thứ nhất đi từ đường trên tại x xuống đường dưới, mũi tên thứ hai đi dọc đến c, mũi tên thứ ba đi lên lại',
                'Khe hở ngày 40 là một đường cong nằm dưới độ rộng đã nêu trong một khúc nhỏ quanh c. Đường của các ngày sau nằm thấp hơn nữa',
                'Bốn đường cong từ 0, mỗi ngày một cao hơn, tiến lên đường cong của căn bậc hai',
                'Sơ đồ: mô hình trơn có ngày chung thì dẫn đến bản vẽ không rách. Từ đó một lối về bị con chuột chũi chặn, một lối về khác mở ra nhờ các lời hứa của Dini'],
        road=[('Ngày chung', 'mô hình không bước nhảy'), ('Ba bước', 'mỗi bước một phần ba'), ('Bản vẽ không rách', 'giới hạn liên tục'), ('Còn lối về?', 'từ bản vẽ đến ngày chung'),
              ('Có khi không có', 'con chuột chũi'), ('Dini', 'chỉ giảm, đủ hai mép')]),
}


def ramps(t, num):
    s = Sheet(700, 330)
    at = frame(s, (70, 50, 460, 210), (0, 25, 50, 75, 100), (0, 10, 20, 30), t['place'], t['height'], num)
    for n, colour in ((1, GREY), (4, BLUE), (20, ORANGE)):
        s.curve([at(0, 0), at(50, 0), at(50 + 20 / n, 30), at(100, 30)], colour, 3)
        assert ramp(n, 50 + 20 / n) == 30
    s.line(*at(0, 0), *at(50, 0), INK, 5)
    s.line(*at(50, 30), *at(100, 30), INK, 5)
    hole(s, *at(50, 30), INK)
    s.dot(*at(50, 0), INK, 6)
    key(s, 560, 110, [(t['day'].format(1), GREY), (t['day'].format(4), BLUE), (t['day'].format(20), ORANGE), (t['plan'], INK)])
    return s


def strip(t, num):
    s = Sheet(700, 360)
    at = frame(s, (70, 50, 460, 240), (0, 25, 50, 75, 100), (-10, 0, 10, 20, 30, 40), t['place'], t['height'], num)
    for a, b, y in ((0, 50, 0), (50, 100, 30)):
        (u, v), (w, z) = at(a, y + 10), at(b, y - 10)
        s.rect(u, v, w - u, z - v, BLUE, 'none', opacity=.16)
        s.line(*at(a, y), *at(b, y), INK, 4)
    s.dot(*at(50, 0), INK, 6)
    hole(s, *at(50, 30), INK)
    s.curve([at(x, 30 / (1 + 2.718281828**(-(x - 52) / 4.5))) for x in range(101)], ORANGE, 3)
    s.dot(*at(52, 15), ORANGE, 6)
    s.text(at(56, 0)[0], at(0, 14)[1], t['out'], at='start', size=15, bold=True)
    s.text(at(75, 0)[0], at(0, 34)[1], t['strip'], size=15)
    s.text(at(20, 0)[0], at(0, 5)[1], t['plan'], size=15)
    s.text(at(3, 0)[0], at(0, 23)[1], t['way'], at='start', size=14)
    return s


def steps(t, num):
    s = Sheet(700, 340)

    def upper(x):
        return 100 - 26 * ((x - 330) / 230)**2 - 14 * (x - 330) / 230

    def lower(x):
        return 230 - 34 * ((x - 330) / 230)**2 - 22 * (x - 330) / 230
    s.curve([(x, upper(x)) for x in range(80, 581, 5)], INK, 4)
    s.curve([(x, lower(x)) for x in range(80, 581, 5)], BLUE, 3)
    a, c = 250, 420
    s.arrow(a, upper(a) + 6, a, lower(a) - 8, ORANGE, 3)
    s.arrow(a + 8, lower(a) + 14, c - 6, lower(c) + 14, ORANGE, 3)
    s.arrow(c, lower(c) - 6, c, upper(c) + 9, ORANGE, 3)
    for x in (a, c):
        s.dot(x, upper(x), INK, 6)
        s.dot(x, lower(x), BLUE, 6)
        s.line(x, lower(x) + 24, x, 292, GREY, 1.4, '4 4')
    s.line(80, 292, 590, 292, GREY, 1.6)
    s.text(a, 318, 'x', bold=True, italic=True, size=18)
    s.text(c, 318, 'c', bold=True, italic=True, size=18)
    s.text(a - 12, 164, t['steps'][0], ORANGE, at='end', bold=True)
    s.text((a + c) / 2, lower(a) + 42, t['steps'][1], ORANGE, bold=True)
    s.text(c + 12, 160, t['steps'][2], ORANGE, at='start', bold=True)
    s.text(90, 48, t['plan'], at='start', bold=True)
    s.text(436, 244, t['model'], BLUE, at='start', bold=True, size=15)
    return s


def crowd(t, num):
    s = Sheet(700, 330)
    x0, y0, y1 = 80, 260, 110
    s.line(x0, y0, 620, y0, GREY, 1.6)
    s.line(x0, y1, 620, y1, INK, 2, '7 5')
    s.text(x0, y1 - 12, t['width'], at='start', size=15, bold=True)
    s.text(x0, 30, t['gap'], at='start', size=15)
    s.rect(280, y1, 140, y0 - y1, BLUE, 'none', opacity=.14)

    def day40(x):
        return y0 - 78 - 72 * ((x - 350) / 70)**2 * (1 - .25 * abs(x - 350) / 270)

    def later(x):
        return y0 - 30 - 9 * ((x - 350) / 70)**2
    s.curve([(x, day40(x)) for x in range(255, 446, 3)], ORANGE, 3)
    s.curve([(x, later(x)) for x in range(90, 611, 5)], BLUE, 3)
    s.dot(350, day40(350), ORANGE, 6)
    s.line(350, day40(350), 350, y0, GREY, 1.4, '4 4')
    s.text(350, y0 + 24, 'c', bold=True, italic=True, size=18)
    s.text(350, y0 + 48, t['piece'], size=15, bold=True)
    s.text(456, 62, t['d40'], at='start', size=15, bold=True)
    s.text(500, 215, t['later'], BLUE, at='start', size=15, bold=True)
    return s


def roots(t, num):
    s = Sheet(700, 370)
    at = frame(s, (70, 50, 460, 250), (0, .25, .5, .75, 1), (0, .5, 1), t['number'], t['value'], num)
    s.curve([at((k / 200)**2, k / 200) for k in range(201)], INK, 3.5)
    assert sqrt(.25) == .5
    rows = [(t['root'], INK)]
    for n, colour in ((16, '#5b8c3e'), (4, ORANGE), (2, BLUE), (1, GREY)):
        s.curve([at((k / 200)**2, root(n, (k / 200)**2)) for k in range(201)], colour, 2.6)
        rows.append((t['day'].format(n), colour))
    key(s, 556, 90, rows)
    return s


def road(t, num):
    s = Sheet(700, 266)
    r = t['road']
    fork(s, [(0, 0, *r[0]), (1, 0, *r[1]), (2, 0, *r[2]), (2, 1, *r[3]), (2, 2, *r[4]), (1, 1, *r[5])], [(0, 1), (1, 2), (2, 3), (3, 4), (3, 5), (5, 0, 'foot')], down=88)
    return s


PICTURES = [ramps, strip, steps, crowd, roots, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
