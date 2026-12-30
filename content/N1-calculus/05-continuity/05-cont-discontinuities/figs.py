"""The nine pictures of N1 5.5: a museum of broken sheets and a barrel that only fills."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import barrel, halves

GREEN = '#398d76'
SHADES = ['#c9834e', '#7fa3c7', '#b9a14a', '#7fae96', '#b48bb0', '#c96f6a', '#8f9bb3']
TEXT = {
    'en': dict(
        notice=('Do not touch', 'the gaps'), hours='hours', coins='coins', before='before', after='after', noon='noon', time='hours after noon', level='level (cm)', pile='pile',
        far='4 cm', q1='Limits from both sides?', q2='The same number?', q3='Is the value that number?', yes='yes', no='no', r0='CONTINUOUS', s0='nothing to mend', r1='REMOVABLE', r2='JUMP', r3='ESSENTIAL', s1='one drop of ink', s2='a stair', s3='it trembles or runs away', bucket='a bucket',
        road=[('Left side', 'has it a limit?'), ('Right side', 'has it a limit?'), ('Compare', 'the same number?'), ('The value', 'is it that number?'), ('It never sinks?', 'then only jumps')],
        titles=['Five numbered sheets on a wall. Oliver holds a brush before them, Alice looks at them. A notice hangs beside the door',
                'A stair of prices: 2 coins up to one hour, 4 up to two, 6 up to three, 8 up to four',
                'Two sheets. Before: a hole in the curve and a blot above it. After: the curve with a dot in its place',
                'Two level lines at 230 and 238, and a drop at 234 at noon, 4 cm from each of them',
                'A tree with three questions. A no leads to one of three rooms: essential, jump, removable. Three times yes means continuous',
                'The level of the barrel around noon. From 12 minutes before noon it is between 39 and 40, after the bucket it starts at 52',
                'The level of the barrel through the afternoon, and at the left the jumps piled on each other',
                'Steps of 50, 25, 12.5 and 6.25 cm at shorter and shorter intervals before two o’clock',
                'Four steps: left side, right side, compare, the value. Below them a separate question: a curve that never sinks has only jumps']),
    'vi': dict(
        notice=('Xin đừng chạm', 'vào khoảng hở'), hours='giờ', coins='đồng', before='trước', after='sau', noon='trưa', time='số giờ sau trưa', level='mực nước (cm)', pile='chồng sách',
        far='4 cm', q1='Hai bên đều có giới hạn?', q2='Cùng một số?', q3='Giá trị cũng là số ấy?', yes='có', no='không', r0='LIÊN TỤC', s0='chẳng cần chữa', r1='BỎ ĐƯỢC', r2='BƯỚC NHẢY', r3='CỐT YẾU', s1='một giọt mực', s2='một bậc thang', s3='rung hoặc bỏ chạy', bucket='một xô nước',
        road=[('Bên trái', 'có giới hạn không?'), ('Bên phải', 'có giới hạn không?'), ('So sánh', 'cùng một số?'), ('Giá trị', 'cũng là số ấy?'), ('Không bao giờ giảm?', 'thì chỉ có bước nhảy')],
        titles=['Năm tờ giấy có đánh số trên tường. Oliver cầm bút lông đứng trước, Alice đang nhìn. Cạnh cửa treo một tấm biển',
                'Bậc thang giá tiền: 2 đồng đến hết một giờ, 4 đồng đến hết hai giờ, 6 đồng đến hết ba giờ, 8 đồng đến hết bốn giờ',
                'Hai tờ giấy. Trước: đường cong có một lỗ và một vết mực ở phía trên. Sau: đường cong có một chấm đúng chỗ',
                'Hai đường ngang ở 230 và 238, một giọt mực ở 234 lúc trưa, cách mỗi đường 4 cm',
                'Cây ba câu hỏi. Mỗi câu "không" dẫn tới một trong ba phòng: cốt yếu, bước nhảy, bỏ được. Ba lần "có" là liên tục',
                'Mực nước trong thùng quanh giữa trưa. Từ 12 phút trước trưa nó nằm giữa 39 và 40, sau xô nước nó bắt đầu từ 52',
                'Mực nước trong thùng suốt buổi chiều, và bên trái là các bước nhảy xếp chồng lên nhau',
                'Các bậc 50; 25; 12,5 và 6,25 cm với những quãng nghỉ ngắn dần trước hai giờ',
                'Bốn bước: bên trái, bên phải, so sánh, giá trị. Bên dưới là một câu hỏi riêng: đường cong không bao giờ giảm thì chỉ có bước nhảy']),
}


def graph(s, x0, y0, w, h, xs, ys, xticks, yticks, num, names=('', '')):
    """A frame with its lower left corner at (x0, y0). It returns the map from a point (x, y) to its place on the sheet."""
    def p(x, y):
        return x0 + w * float(x - xs[0]) / (xs[1] - xs[0]), y0 - h * float(y - ys[0]) / (ys[1] - ys[0])
    for x in xticks:
        s.line(p(x, ys[0])[0], y0, p(x, ys[0])[0], y0 - h, PALE, 1)
        s.text(p(x, ys[0])[0], y0 + 20, num(x), size=14)
    for y in yticks:
        s.line(x0, p(xs[0], y)[1], x0 + w, p(xs[0], y)[1], PALE, 1)
        s.text(x0 - 8, p(xs[0], y)[1] + 5, num(y), at='end', size=14)
    s.line(x0, y0, x0 + w, y0, INK, 1.6)
    s.line(x0, y0, x0, y0 - h, INK, 1.6)
    s.text(x0 + w / 2, y0 + 42, names[0], size=15)
    s.text(x0 - 8, y0 - h - 12, names[1], at='start', size=15)
    return p


def ring(s, xy, colour=BLUE):
    s.dot(*xy, colour, 7)
    s.dot(*xy, '#fff', 4.5)


def small(s, x, y, n):
    """Sheet number n of the museum, 104 wide and 84 high, with its upper left corner at (x, y)."""
    from math import pi, sin
    s.rect(x, y, 104, 84, SAND, INK, 1.8, r=3)
    m = x + 52
    if n == 1:
        for k in range(4):
            s.line(x + 26 * k, y + 70 - 17 * k, x + 26 * k + 26, y + 70 - 17 * k, BLUE, 3)
    if n == 2:
        s.curve([(x + 104 * k / 20, y + 62 - 14 * k / 20 - 8 * (k / 20) ** 2) for k in range(21)], BLUE, 3)
        s.dot(m, y + 53, '#fff', 4)
        s.dot(m, y + 20, INK, 5)
    if n == 3:
        s.line(x, y + 58, m, y + 58, BLUE, 3)
        s.line(m, y + 28, x + 104, y + 28, BLUE, 3)
    if n == 4:
        s.curve([(m + 26 - 78 / u, y + 42 + 25 * sin(pi * u)) for u in (1 + k / 20 for k in range(20 * 16))], BLUE, 1.8)
    if n == 5:
        s.curve([(x + 14 + 90 * k / 40, y + 80 - 72 * .09 / (.09 + .91 * k / 40)) for k in range(41)], BLUE, 3)
        s.dot(x + 6, y + 78, INK, 4)
    s.dot(m, y - 9, GREY, 4)
    s.text(m, y + 104, str(n), size=16, bold=True)


def museum(t, num):
    s = Sheet(700, 330)
    s.line(0, 300, 700, 300, INK, 2.5)
    for n, x in enumerate((20, 142, 264, 386, 508), 1):
        small(s, x, 40, n)
    s.rect(628, 130, 62, 170, '#c9a877', INK, 2)
    s.dot(640, 218, INK, 4)
    s.rect(500, 176, 116, 50, '#fff', INK, 1.6, r=3)
    s.text(558, 197, t['notice'][0], size=14)
    s.text(558, 216, t['notice'][1], size=14)
    s.add(kit.person('oliver', 186, 298, 1.0), kit.person('alice', 330, 298, 1.0, -1))
    s.line(217, 244, 226, 212, '#8b6720', 4)
    s.line(226, 212, 229, 202, INK, 6)
    return s


def boats(t, num):
    s = Sheet(700, 330)
    p = graph(s, 80, 270, 560, 220, (0, 4), (0, 9), (0, 1, 2, 3, 4), (2, 4, 6, 8), num, (t['hours'], t['coins']))
    for k in range(4):
        s.line(*p(k, 2 * k + 2), *p(k + 1, 2 * k + 2), BLUE, 3.5)
        ring(s, p(k, 2 * k + 2))
        s.dot(*p(k + 1, 2 * k + 2), BLUE, 7)
    a, b = p(1, 2), p(1, 4)
    s.line(a[0], a[1] - 9, b[0], b[1] + 9, ORANGE, 2.5, '5 4')
    return s


def mend(t, num):
    s = Sheet(700, 250)
    for i, word in enumerate((t['before'], t['after'])):
        x = 40 + 330 * i
        s.rect(x, 40, 290, 160, SAND, INK, 1.8, r=5)
        s.line(x + 145, 40, x + 145, 200, PALE, 2)
        s.curve([(x + 290 * k / 40, 172 - 36 * k / 40 - 26 * (k / 40) ** 2) for k in range(41)], BLUE, 3.2)
        y = 172 - 18 - 6.5
        if i == 0:
            ring(s, (x + 145, y))
            s.dot(x + 145, 66, INK, 9)
            s.text(x + 162, 72, '318', at='start', size=15)
        else:
            s.dot(x + 145, y, INK, 7)
        s.text(x + 145, y + 30, '240', size=15)
        s.text(x + 145, 28, word, bold=True)
        s.text(x + 145, 222, t['noon'], size=15)
    s.arrow(336, 120, 364, 120, INK, 2.5)
    return s


def middle(t, num):
    s = Sheet(700, 310)
    p = graph(s, 80, 250, 580, 200, (-1, 1), (227, 241), (-1, 0, 1), (230, 234, 238), num, (t['time'], t['level']))
    s.line(*p(-1, 230), *p(0, 230), BLUE, 3.5)
    s.line(*p(0, 238), *p(1, 238), BLUE, 3.5)
    ring(s, p(0, 230))
    ring(s, p(0, 238))
    s.dot(*p(0, 234), INK, 8)
    x = p(0, 0)[0]
    s.arrow(x - 40, p(0, 234)[1], x - 40, p(0, 230.3)[1], ORANGE, 2.5)
    s.arrow(x + 40, p(0, 234)[1], x + 40, p(0, 237.7)[1], ORANGE, 2.5)
    s.text(x - 50, p(0, 232)[1] + 5, t['far'], at='end', size=16)
    s.text(x + 50, p(0, 236)[1] + 5, t['far'], at='start', size=16)
    return s


def tree(t, num):
    s = Sheet(700, 390)
    for i, word in enumerate((t['q1'], t['q2'], t['q3'])):
        y = 20 + i * 98
        s.rect(60, y, 270, 50, '#fff', INK, 2, r=10)
        s.text(195, y + 31, word, bold=True, size=17)
        s.arrow(195, y + 50, 195, y + 95, INK, 2.2)
        s.text(207, y + 78, t['yes'], at='start')
        s.arrow(330, y + 25, 446, y + 25, INK, 2.2)
        s.text(388, y + 16, t['no'])
    for x, y, head, line, colour in ((450, 12, t['r3'], t['s3'], '#e9d5dd'), (450, 110, t['r2'], t['s2'], '#f3dfc4'), (450, 208, t['r1'], t['s1'], '#d5e6da'), (82, 314, t['r0'], t['s0'], '#fff')):
        s.rect(x, y, 225, 66, colour, INK, 2, r=4)
        s.text(x + 112, y + 28, head, bold=True, size=17)
        s.text(x + 112, y + 52, line, size=15)
    return s


def rain(t, num):
    s = Sheet(700, 340)
    p = graph(s, 80, 280, 580, 230, (-1, .6), (33, 56), (-1, -.5, -.2, 0, .5), (40, 52), num, (t['time'], t['level']))
    s.text(p(0, 39)[0] + 14, p(0, 39)[1] + 9, num(39), at='start', size=14)
    a, b = p(-.2, 40), p(0, 39)
    s.rect(80, a[1], b[0] - 80, b[1] - a[1], ORANGE, opacity=.35)
    s.rect(a[0], 50, b[0] - a[0], 230, BLUE, opacity=.15)
    s.line(*p(-1, barrel(-1)), *p(0, 40), BLUE, 3.2)
    s.line(*p(0, 52), *p(.6, barrel(.6)), BLUE, 3.2)
    ring(s, p(0, 40))
    s.dot(*p(0, 52), BLUE, 7)
    s.arrow(p(0, 0)[0] + 16, p(0, 41)[1], p(0, 0)[0] + 16, p(0, 51)[1], INK, 2)
    s.text(p(0, 0)[0] + 26, p(0, 46)[1] + 5, t['bucket'], at='start', size=16)
    return s


def books(t, num):
    s = Sheet(700, 340)
    p = graph(s, 170, 280, 490, 240, (-4, 4), (0, 100), (-4, -2, 0, 2, 4), (0, 40, 52, 58, 66, 100), num, (t['time'], t['level']))
    for lo, hi, x, c in ((40, 52, 0, SHADES[0]), (58, 66, 2, SHADES[1])):
        top, low = p(0, hi)[1], p(0, lo)[1]
        s.rect(40, top, 80, low - top, c, INK, 1.6)
        for y, v in ((top, hi), (low, lo)):
            s.line(120, y, 140, y, GREY, 1.2, '4 4')
            s.line(172, y, p(x, v)[0], y, GREY, 1.2, '4 4')
        s.text(80, (top + low) / 2 + 5, num(hi - lo), size=15, bold=True)
    s.line(40, 280, 120, 280, INK, 2)
    s.line(40, 280, 40, 40, INK, 1.2)
    s.line(120, 280, 120, 40, INK, 1.2)
    s.text(80, 304, t['pile'], size=15)
    for a, b in ((-4, 0), (0, 2), (2, 4)):
        y = barrel(b) if b == 4 else {0: 40, 2: 58}[b]
        s.line(*p(a, barrel(a)), *p(b, y), BLUE, 3.2)
        if b != 4:
            ring(s, p(b, y))
    for a in (0, 2):
        s.dot(*p(a, barrel(a)), BLUE, 7)
    return s


def endless(t, num):
    s = Sheet(700, 340)
    p = graph(s, 80, 280, 560, 230, (.75, 2.1), (0, 104), (1, 1.5, 1.75, 2), (0, 50, 75, 100), num, (t['time'], t['level']))
    s.line(*p(.75, 100), *p(2.1, 100), ORANGE, 2, '6 5')
    level, last = 0, .75
    for k, (x, leap) in enumerate(halves(12)):
        s.line(*p(last, level), *p(x, level), BLUE, 3.2)
        a, b = p(x, level), p(x, level + leap)
        s.line(*a, *b, GREY, 1.4, '4 4')
        if k < 4:
            if k < 3:
                s.text(a[0] + 8, (a[1] + b[1]) / 2 + 5, num(leap), at='start', size=15, bold=True)
            ring(s, a)
            s.dot(*b, BLUE, 6)
        level, last = level + leap, x
    return s


def road(t, num):
    s = Sheet(700, 190)
    s.road(t['road'][:4], each=4, w=150)
    title, line = t['road'][4]
    s.rect(250, 108, 200, 68, '#fff', INK, r=9)
    s.text(350, 137, title, bold=True)
    s.text(350, 159, line, size=14)
    return s


def draw(lang, t, num):
    pictures = (museum, boats, mend, middle, tree, rain, books, endless, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
