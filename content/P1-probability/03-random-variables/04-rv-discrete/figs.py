"""The seven pictures of P1 3.4, drawn from the bars of the noon ferry, the Sunday ferry, the first noon and the lamp ship."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import NOON, SUNDAY, first, fractions, stair

LAMP = '#f5cf5b'
TEXT = {
    'en': dict(
        people='passengers', most='at most x', half='height at 1/2: 1/8', nojump='no jump here', stair='the stair F', curve='the curve F', bars='the bars p', eight='people in the boat', out='stories out of 256', enough='four cushions are enough', borrow='borrow cushions: 93 of 256',
        noon='noon', loaf='the ribbon', rest='rest', where='no bars here', climbs='climbs, no jump', h='.',
        road=[('Stair F', 'heights: at most'), ('Jumps', 'exactly this number'), ('Bars', 'add up to 1'), ('Short list', 'eight tickets'), ('Endless list', 'the first noon'), ('No list', 'the lamp ship')],
        titles=['A stair with jumps at 0, 1, 2 and 3 to the heights 1/8, 4/8, 7/8 and 1. At one half it is level at the height 1/8',
                'Above, the stair with its four jumps. Below, the four jumps stand on the floor as bars', 'Nine bars: 1, 8, 28, 56, 70, 56, 28, 8 and 1. The last four are orange',
                'Bars for the noons 1 to 7, each half as long as the one before, and a ribbon cut into the same parts', 'Bars at the fractions between 0 and 1. The longest one stands at one half',
                'Above, a curve that jumps to one quarter at 4.10 and then climbs to 1 without a jump. Below, one bar of a quarter at 4.10 and no other bar', 'Six steps: stair, jumps, bars, short list, endless list, no list']),
    'vi': dict(
        people='số khách', most='không quá x', half='độ cao tại 1/2: 1/8', nojump='ở đây không nhảy', stair='cầu thang F', curve='đường cong F', bars='các cột p', eight='số khách', out='số câu chuyện trên 256', enough='bốn chiếc đệm là đủ', borrow='phải mượn đệm: 93 trên 256',
        noon='buổi trưa thứ', loaf='dải ruy băng', rest='còn lại', where='ở đây không có cột', climbs='đi lên, không nhảy', h='h',
        road=[('Cầu thang F', 'độ cao: không quá'), ('Bước nhảy', 'đúng bằng số ấy'), ('Các cột', 'cộng lại bằng 1'), ('Danh sách ngắn', 'tám tấm vé'), ('Danh sách vô tận', 'buổi trưa đầu tiên'), ('Không danh sách', 'tàu dầu đèn')],
        titles=['Cầu thang có bước nhảy tại 0, 1, 2 và 3, lên các độ cao 1/8, 4/8, 7/8 và 1. Tại một phần hai, cầu thang nằm ngang ở độ cao 1/8',
                'Phía trên là cầu thang với bốn bước nhảy. Phía dưới, bốn bước nhảy đứng trên sàn thành bốn cột', 'Chín cột: 1, 8, 28, 56, 70, 56, 28, 8 và 1. Bốn cột cuối màu cam',
                'Các cột cho buổi trưa thứ 1 đến thứ 7, cột sau bằng nửa cột trước, và một dải ruy băng cắt thành những phần như thế', 'Các cột tại những phân số nằm giữa 0 và 1. Cột cao nhất ở một phần hai',
                'Phía trên, đường cong nhảy lên một phần tư tại 4h10 rồi đi lên đến 1 mà không nhảy nữa. Phía dưới, một cột cao một phần tư tại 4h10, ngoài ra không có cột nào', 'Sáu bước: cầu thang, bước nhảy, cột, danh sách ngắn, danh sách vô tận, không danh sách']),
}


def steps(s, p, jumps=ORANGE, low=-.7, high=3.7):
    """The stair F over the plane p."""
    edge = [low, 0, 1, 2, 3, high]
    for a, b in zip(edge, edge[1:], strict=False):
        h = float(stair(NOON, a))
        s.line(*p(a, h), *p(b, h), BLUE, 3.5)
    for k in range(4):
        a, b = float(stair(NOON, k - .5)), float(stair(NOON, k))
        s.line(*p(k, a), *p(k, b), jumps, 5)
        x, y = p(k, a)
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#fff" stroke="{BLUE}" stroke-width="2"/>')
        s.dot(*p(k, b), BLUE, 6)


def grid(s, p, y0, left=-.7, right=3.7, marks=((1, '1/8'), (4, '4/8'), (7, '7/8'), (8, '1'))):
    for n, words in marks:
        s.line(*p(left, n / 8), *p(right, n / 8), PALE, 1)
        s.text(p(left, 0)[0] - 10, p(0, n / 8)[1] + 5, words, at='end', size=15)
    s.arrow(*p(left, 0), *p(right + .3, 0), GREY, 1.5, head=8)
    for k in range(4):
        s.line(*p(k, 0), p(k, 0)[0], y0 + 6, GREY, 1.5)
        s.text(p(k, 0)[0], y0 + 26, k, size=16)


def staircase(t, num):
    s = Sheet(700, 360)
    p = Plane(200, 304, 118, 250)
    grid(s, p, 304)
    s.arrow(*p(.5, 0), *p(.5, .112), INK, 2)
    s.text(p(.5, 0)[0], 330, '1/2', size=15)
    steps(s, p)
    s.text(p(.2, 0)[0], p(0, .28)[1], t['half'], size=15, bold=True)
    s.text(p(.2, 0)[0], p(0, .2)[1], t['nojump'], size=15)
    s.text(676, 350, t['people'], at='end', size=15)
    return s


def fall(t, num):
    s = Sheet(700, 520)
    top, low = Plane(200, 250, 118, 200), Plane(200, 470, 118, 200)
    grid(s, top, 250)
    grid(s, low, 470, marks=((1, '1/8'), (3, '3/8')))
    for k in range(4):
        a = float(stair(NOON, k))
        s.line(*top(k, 0), *low(k, float(NOON[k])), GREY, 1.5, '3 6')
        assert abs(a - sum(map(float, NOON[:k + 1]))) < 1e-9
        s.rect(low(k, 0)[0] - 11, low(0, float(NOON[k]))[1], 22, 200 * float(NOON[k]), ORANGE, INK, 1.3)
    for k in range(4):
        s.rect(top(k, 0)[0] - 14, 257, 28, 24, '#fff')
        s.text(top(k, 0)[0], 276, k, size=16)
    steps(s, top)
    s.text(24, 30, t['stair'], at='start', size=17, bold=True)
    s.text(24, 330, t['bars'], at='start', size=17, bold=True)
    s.text(676, 512, t['people'], at='end', size=15)
    return s


def sunday(t, num):
    s, x0, y0 = Sheet(700, 370), 74, 304
    s.arrow(30, y0, 684, y0, GREY, 1.5, head=8)
    for k, n in enumerate(SUNDAY):
        x = x0 + k * 68
        s.rect(x - 20, y0 - 3 * n, 40, 3 * n, ORANGE if k > 4 else BLUE, INK, 1.2, opacity=.9 if k > 4 else .45)
        s.text(x, y0 - 3 * n - 9, n, size=16, bold=True)
        s.text(x, y0 + 24, k, size=16)
    s.text(24, 28, t['out'], at='start', size=15)
    s.text(676, 356, t['eight'], at='end', size=15)
    s.rect(446, 42, 16, 16, ORANGE, INK, 1, opacity=.9)
    s.text(470, 56, t['borrow'], at='start', size=15)
    s.rect(24, 60, 16, 16, BLUE, INK, 1, opacity=.45)
    s.text(48, 74, t['enough'], at='start', size=15)
    return s


def noons(t, num):
    s, x0, y0 = Sheet(700, 400), 150, 244
    s.arrow(40, y0, 684, y0, GREY, 1.5, head=8)
    for n in range(1, 8):
        x, h = x0 + (n - 1) * 72, 200 * 2 * float(first(n)) * .98
        s.rect(x - 18, y0 - h, 36, h, ORANGE, INK, 1.2, opacity=.85)
        s.text(x, y0 - h - 9, f'1/{2 ** n}', size=15, bold=True)
        s.text(x, y0 + 24, n, size=16)
    s.text(650, y0 - 14, '. . .', size=20, bold=True)
    s.text(24, y0 + 24, t['noon'], at='start', size=15)
    s.text(24, 302, t['loaf'], at='start', size=15)
    x, w = 24, 652
    s.rect(x, 322, w, 46, SAND, INK, 2)
    left = x
    for n in range(1, 8):
        part = w * float(first(n))
        if n < 7:
            s.line(left + part, 322, left + part, 368, INK, 1.8)
        if n < 6:
            s.text(left + part / 2, 351, n, size=16, bold=True)
        left += part
    s.arrow(620, 298, 664, 317, INK, 1.8, head=8)
    s.text(612, 300, t['rest'], at='end', size=15)
    return s


def dense(t, num):
    s = Sheet(700, 330)
    p = Plane(50, 274, 600, 420)
    s.arrow(30, 274, 684, 274, GREY, 1.5, head=8)
    row = fractions(400)
    for n, q in enumerate(row, 1):
        h = float(first(n))
        if n < 9:
            s.line(*p(float(q), 0), *p(float(q), h), ORANGE, 6)
        s.line(p(float(q), 0)[0], 275, p(float(q), 0)[0], 283, GREY, .7)
    for n, q in enumerate(row[:8], 1):
        s.text(p(float(q), 0)[0], p(0, float(first(n)))[1] - 9, f'1/{2 ** n}', size=13 if n > 5 else 15, bold=True)
        s.text(p(float(q), 0)[0], 304, str(q), size=15)
    for v in (0, 1):
        s.text(p(v, 0)[0], 304, v, size=16)
    return s


def ship(t, num):
    s = Sheet(700, 480)
    top, low = Plane(190, 236, 130, 170), Plane(190, 440, 130, 170)
    for p, marks in ((top, ((.25, '1/4'), (1, '1'))), (low, ((.25, '1/4'),))):
        for h, words in marks:
            s.line(*p(-.8, h), *p(3.5, h), PALE, 1)
            s.text(p(-.8, 0)[0] - 10, p(0, h)[1] + 5, words, at='end', size=15)
        s.arrow(*p(-.8, 0), *p(3.7, 0), GREY, 1.5, head=8)
        for k in range(4):
            s.line(*p(k, 0), p(k, 0)[0], p(0, 0)[1] + 6, GREY, 1.5)
            s.text(p(k, 0)[0], p(0, 0)[1] + 26, f'{4 + k}{t["h"]}10', size=16)
    s.curve([top(0, .25), top(3, 1), top(3.5, 1)], BLUE, 3.5)
    s.curve([top(-.8, 0), top(0, 0)], BLUE, 3.5)
    s.line(*top(0, 0), *top(0, .25), ORANGE, 5)
    x, y = top(0, 0)
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#fff" stroke="{BLUE}" stroke-width="2"/>')
    s.dot(*top(0, .25), BLUE, 6)
    s.rect(low(0, 0)[0] - 11, low(0, .25)[1], 22, 170 * .25, ORANGE, INK, 1.3)
    s.text(24, 30, t['curve'], at='start', size=17, bold=True)
    s.text(24, 320, t['bars'], at='start', size=17, bold=True)
    s.text(*low(1.75, .1), t['where'], size=16, bold=True)
    s.text(*top(1.8, .5), t['climbs'], at='start', size=15)
    s.add(kit.boat(top(0, 0)[0], 130, '#c2410c', .8, -1))
    return s


def draw(lang, t, num):
    for i, picture in enumerate((staircase, fall, sunday, noons, dense, ship)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
