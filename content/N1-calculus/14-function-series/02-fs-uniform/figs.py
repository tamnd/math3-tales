"""The six pictures of N1 14.2, drawn from the models in sums.py."""
import runpy
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import gorge, late, mole, scraped

yard = runpy.run_path(str(Path(__file__).parent.parent / 'yard.py'))
frame, fork, key = yard['frame'], yard['fork'], yard['key']

TEXT = {
    'en': dict(
        place='place x (m)', height='height (m)', day='day {}', days='day', plan='the plan', gap='largest gap (m)', tenth='height 0.1',
        long='height of the model', a='|x|', b='1/n', shown='day 10, x = 0.24',
        cliff='board with the cliff', short='board from 0 to 0.9', gorge='gorge',
        titles=['A V-shaped line from height 1 at the left down to 0 in the middle and up again. Three curves with rounded bottoms lie above it, the later the closer',
                'Three rising curves for days 5, 22 and 230 near the right end, and a horizontal line at height 0.1. The crossing points move to the right end',
                'A right-angled triangle with a side of length x at the bottom, a short side of length 1/n, and the long side marked as the height of the model',
                'Three rows of points over the days 1 to 60: one stays at 1, one sinks from 0.9 to nearly 0, and one sinks as 1 over n',
                'Four curves with a hill of height one half. On day 1 the top is at the right end, on day 5 at 0.2, on day 20 at 0.05',
                'A map: from the gap at each place one road goes over place first, then day, to pointwise convergence, and the other one over day first, then place, to uniform convergence and the painter'],
        road=[('The gap', 'between model and plan'), ('Name the place first', 'then its day'), ('Name the day first', 'then any place'), ('Pointwise', 'each place on its own'), ('Uniform', 'largest gap goes to 0'),
              ('Not enough', 'latecomers, the mole'), ('The painter', 'comes once')]),
    'vi': dict(
        place='vị trí x (m)', height='độ cao (m)', day='ngày {}', days='ngày', plan='bản vẽ', gap='khe hở lớn nhất (m)', tenth='độ cao 0,1',
        long='độ cao của mô hình', a='|x|', b='1/n', shown='ngày 10, x = 0,24',
        cliff='ván có vách đá', short='ván từ 0 đến 0,9', gorge='hẻm núi',
        titles=['Đường chữ V từ độ cao 1 bên trái xuống 0 ở giữa rồi lại lên. Ba đường cong đáy tròn nằm phía trên, càng về sau càng sát',
                'Ba đường cong đi lên của ngày 5, 22 và 230 gần mép phải, cùng một đường ngang ở độ cao 0,1. Các giao điểm dời dần về mép phải',
                'Tam giác vuông có cạnh nằm dưới dài x, cạnh ngắn dài 1/n, và cạnh dài ghi là độ cao của mô hình',
                'Ba hàng điểm từ ngày 1 đến ngày 60: một hàng đứng yên ở 1, một hàng giảm từ 0,9 xuống gần 0, một hàng giảm như 1 phần n',
                'Bốn đường cong có ụ cao một nửa. Ngày 1 đỉnh ở mép phải, ngày 5 ở 0,2, ngày 20 ở 0,05',
                'Sơ đồ: từ khe hở tại từng chỗ, một ngả nêu vị trí trước rồi ngày, dẫn đến hội tụ điểm. Ngả kia nêu ngày trước rồi vị trí, dẫn đến hội tụ đều và bác thợ sơn'],
        road=[('Khe hở', 'giữa mô hình và bản vẽ'), ('Nêu chỗ trước', 'rồi mới nêu ngày'), ('Nêu ngày trước', 'rồi đến chỗ bất kỳ'), ('Hội tụ điểm', 'mỗi chỗ một ngày riêng'), ('Hội tụ đều', 'khe hở lớn nhất về 0'),
              ('Chưa đủ', 'kẻ đến muộn, chuột chũi'), ('Bác thợ sơn', 'đến một lần')]),
}


def valley(t, num):
    s = Sheet(700, 370)
    at = frame(s, (70, 50, 460, 250), (-1, -.5, 0, .5, 1), (0, .5, 1, 1.5), t['place'], t['height'], num)
    for n, colour in ((1, GREY), (3, BLUE), (10, ORANGE)):
        s.curve([at(k / 100, gorge(n, k / 100)) for k in range(-100, 101)], colour, 3)
    s.line(*at(-1, 1), *at(0, 0), INK, 3)
    s.line(*at(0, 0), *at(1, 1), INK, 3)
    key(s, 560, 110, [(t['day'].format(1), GREY), (t['day'].format(3), BLUE), (t['day'].format(10), ORANGE), (t['plan'], INK)])
    return s


def latecomers(t, num):
    s = Sheet(700, 340)
    at = frame(s, (70, 50, 560, 220), (.5, .6, .7, .8, .9, 1), (0, .1, .2, .3, .4), t['place'], t['height'], num)
    s.line(*at(.5, .1), *at(1, .1), INK, 1.6, '6 5')
    for n, colour in ((5, GREY), (22, BLUE), (230, ORANGE)):
        end = .4**(1 / n)
        s.curve([at(.5 + (end - .5) * k / 300, scraped(n, .5 + (end - .5) * k / 300)) for k in range(301)], colour, 3)
        s.dot(*at(late(n, .1), .1), colour, 7)
        s.text(at(late(n, .1), 0)[0] - 8, at(0, .1)[1] - 14, t['day'].format(n), at='end', size=15, bold=True)
    return s


def triangle(t, num):
    s = Sheet(700, 270)
    a, b, c = (120, 210), (440, 210), (440, 77)
    s.poly([a, b, c], BLUE, INK, 2.5, .12)
    s.rect(424, 194, 16, 16, 'none', INK, 1.5)
    s.text(280, 238, t['a'], bold=True, size=18)
    s.text(456, 150, t['b'], at='start', bold=True, size=18)
    s.text(262, 122, t['long'], at='end', bold=True)
    s.text(560, 238, t['shown'], '#666', size=14)
    return s


def gaps(t, num):
    s = Sheet(700, 350)
    at = frame(s, (70, 50, 560, 230), (0, 10, 20, 30, 40, 50, 60), (0, .5, 1), t['days'], t['gap'], num)
    for n in range(1, 61):
        for y, colour in ((1, GREY), (.9**n, BLUE), (1 / n, ORANGE)):
            s.dot(*at(n, y), colour, 3.6)
    key(s, 420, 100, [(t['cliff'], GREY), (t['short'], BLUE), (t['gorge'], ORANGE)])
    return s


def hill(t, num):
    s = Sheet(700, 350)
    at = frame(s, (70, 50, 460, 230), (0, .2, .4, .6, .8, 1), (0, .25, .5), t['place'], t['height'], num)
    for n, colour in ((1, GREY), (5, BLUE), (20, ORANGE), (100, INK)):
        s.curve([at((k / 400)**2, mole(n, (k / 400)**2)) for k in range(401)], colour, 3)
        s.dot(*at(1 / n, .5), colour, 5.5)
    key(s, 560, 110, [(t['day'].format(n), c) for n, c in ((1, GREY), (5, BLUE), (20, ORANGE), (100, INK))])
    return s


def road(t, num):
    s = Sheet(700, 354)
    r = t['road']
    fork(s, [(0, 1, *r[0]), (1, .5, *r[1]), (1, 1.5, *r[2]), (2, 0, *r[3]), (2, 2, *r[4]), (2, 1, *r[5]), (2, 3, *r[6])], [(0, 1), (0, 2), (1, 3), (2, 4), (3, 5), (4, 6)], down=88)
    return s


PICTURES = [valley, latecomers, triangle, gaps, hill, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
