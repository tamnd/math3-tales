"""The eight pictures of G1 12.1: machines, slips with tests, and the row x, x^2, x^3."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import ASKED, CARD, ROOM, WAIT, calm_curve, card_curve

ASCOLI = ('dealer', dict(h=140, coat='#2f5a5a', hair='#3b3b44'))
TEXT = {
    'en': dict(
        into='number in', out='answer out', crank='crank', card='x · x', at1='answer to 1', at2='answer to 2', x='x', answer='answer',
        square='square: (1, 4)', double='double: (2, 4)', square1='square', double1='double', tests='three windows',
        calm='calm machine', wild='wild machine', wait='machines to wait until the answer is below 1/100', inp='input', f1='fractions: 1', f0='others: 0',
        half='√2/5', root='√2/2', jump='jump', line='continuous machine',
        road=[('Machine', 'only answers count'), ('One point', 'a coordinate per input'), ('Slip', 'finitely many tests'),
              ('Row of machines', 'each input waits alone'), ('Limit', 'it can have a jump'), ('Question', 'one hour for all?')],
        titles=['Oliver and the librarian Ascoli beside a brass machine: the number 3 goes in on the left and 9 comes out on the right',
                'The square machine and the double machine as graphs over the inputs 1 and 2, and as the points (1, 4) and (2, 4) of the plane',
                'Three windows and two graphs that pass all of them, one calm and one that swings widely between them',
                'The graphs of x, x squared, x cubed, x to the 10 and x to the 50 from 0 to 1',
                'The limit: the value 0 below 1, an empty circle at (1, 0) and a full dot at (1, 1)',
                'Three bars with the lengths 7, 44 and 459, and a broken bar with the number 4603', 'Five points at the heights 1, 0, 1, 0, 1 and a line that joins them',
                'Six steps: machine, one point, slip, row of machines, limit, question']),
    'vi': dict(
        into='số đưa vào', out='câu trả lời', crank='tay quay', card='x · x', at1='câu trả lời ở số 1', at2='câu trả lời ở số 2', x='x', answer='câu trả lời',
        square='bình phương: (1; 4)', double='nhân đôi: (2; 4)', square1='bình phương', double1='nhân đôi', tests='ba ô cửa',
        calm='cỗ máy hiền', wild='cỗ máy quậy', wait='số máy phải chờ để câu trả lời nhỏ hơn 1/100', inp='số', f1='phân số: đáp 1', f0='số khác: đáp 0',
        half='√2/5', root='√2/2', jump='cú nhảy', line='cỗ máy liên tục',
        road=[('Cỗ máy', 'chỉ xét câu trả lời'), ('Một điểm', 'mỗi số một tọa độ'), ('Tờ phiếu', 'hữu hạn phép thử'),
              ('Dãy máy', 'mỗi số chờ một kiểu'), ('Giới hạn', 'có thể có cú nhảy'), ('Câu hỏi', 'chung một giờ hẹn?')],
        titles=['Oliver và ông thủ thư Ascoli đứng cạnh một cỗ máy bằng đồng: số 3 đi vào bên trái, số 9 hiện ra bên phải',
                'Máy bình phương và máy nhân đôi vẽ thành đồ thị trên hai số 1 và 2, và vẽ thành hai điểm (1; 4), (2; 4) của mặt phẳng',
                'Ba ô cửa và hai đồ thị cùng lọt qua cả ba, một đồ thị hiền và một đồ thị dao động mạnh ở giữa',
                'Đồ thị của x, x bình phương, x lập phương, x mũ 10 và x mũ 50 từ 0 đến 1',
                'Giới hạn: giá trị 0 ở các số nhỏ hơn 1, vòng tròn rỗng tại (1; 0) và chấm đặc tại (1; 1)',
                'Ba thanh có độ dài 7, 44, 459 và một thanh ngắt quãng ghi số 4603', 'Năm điểm ở các độ cao 1, 0, 1, 0, 1 và đường gấp khúc nối chúng',
                'Sáu bước: cỗ máy, một điểm, tờ phiếu, dãy máy, giới hạn, câu hỏi']),
}


def machine(s, x, y, into, out, plate='', k=1.0):
    """A brass machine with its left lower corner at (x, y): slot on the left, crank on the top, window on the right."""
    brass, dark = '#d8b25c', '#8a6a24'
    s.rect(x, y - 90 * k, 150 * k, 80 * k, brass, dark, 2.5, r=10)
    for d in (16, 118):
        s.rect(x + d * k, y - 10 * k, 16 * k, 10 * k, dark)
    s.path(f'M{x - 26 * k} {y - 78 * k}L{x + 4 * k} {y - 64 * k}V{y - 36 * k}L{x - 26 * k} {y - 22 * k}z', '#efd79a', dark)
    s.rect(x + 102 * k, y - 72 * k, 38 * k, 40 * k, '#fff', dark, 2, r=4)
    s.line(x + 60 * k, y - 90 * k, x + 60 * k, y - 104 * k, dark, 5)
    s.line(x + 60 * k, y - 104 * k, x + 84 * k, y - 112 * k, dark, 5)
    s.dot(x + 84 * k, y - 112 * k, INK, 6 * k)
    s.dot(x - 14 * k, y - 50 * k, '#fff', 13 * k)
    s.text(x - 14 * k, y - 50 * k + 6, into, bold=True)
    s.text(x + 121 * k, y - 52 * k + 7, out, bold=True, size=18)
    if plate:
        s.text(x + 52 * k, y - 46 * k, plate, bold=True)


def one(t, num):
    s = Sheet(700, 300)
    s.rect(40, 250, 620, 12, '#b98a55')
    s.add(kit.person('oliver', 110, 250, 1.25, 1, 5), kit.person(ASCOLI, 610, 250, 1.25, -1, 20))
    for x in (598, 612):  # catalogue cards in the hat band
        s.rect(x, 70, 10, 15, '#fff', INK, 1.2)
    machine(s, 262, 250, '3', '9', t['card'], 1.45)
    s.text(232, 280, t['into'])
    s.text(470, 280, t['out'])
    s.text(405, 82, t['crank'], at='start')
    return s


def two(t, num):
    s = Sheet(700, 356)
    p = s.plane(70, 280, 60, (0, 3), (0, 4), unit_y=48, names=(t['x'], t['answer']))
    for shift, ys, c in ((-9, (1, 4), BLUE), (9, (2, 4), ORANGE)):
        for x, y in zip((1, 2), ys, strict=True):
            a, b = p(x, y)
            s.line(a + shift, 280, a + shift, b, c, 3)
            s.dot(a + shift, b, c, 6)
    for x, c, name in ((76, BLUE, t['square1']), (212, ORANGE, t['double1'])):
        s.dot(x, 334, c, 6)
        s.text(x + 12, 339, name, at='start', size=15)
    q = s.plane(400, 280, 60, (0, 4), (0, 4), unit_y=48, names=('', ''))
    s.text(q(4, 0)[0] - 20, 320, t['at1'], size=15)
    s.text(356, 60, t['at2'], size=15)
    for x, c in ((1, BLUE), (2, ORANGE)):
        a, b = q(x, 4)
        s.line(a, 280, a, b, c, 1.5, '4 5')
        s.dot(a, b, c, 8)
    s.text(q(1, 4)[0] + 34, q(0, 4)[1] - 40, t['square'], size=15)
    s.line(q(1, 4)[0] + 14, q(0, 4)[1] - 34, q(1, 4)[0] + 4, q(0, 4)[1] - 10, GREY, 1.2)
    s.text(q(2, 4)[0] + 14, q(0, 4)[1] - 10, t['double'], at='start', size=15)
    return s


def unit(s, t, num, y0=290, k=540, high=230, x0=80):
    """The square from 0 to 1 with its axes and decimal marks."""
    s.arrow(x0, y0, x0 + k + 34, y0, GREY, 1.5, head=8)
    s.arrow(x0, y0, x0, y0 - high - 26, GREY, 1.5, head=8)
    s.text(x0 + k + 40, y0 + 5, t['x'], at='start')
    s.text(x0 - 10, y0 + 18, '0', at='end', size=14)
    s.text(x0 - 10, y0 - high + 5, '1', at='end', size=14)
    s.text(x0 + k, y0 + 20, '1', size=14)
    return lambda x, y: (x0 + k * x, y0 - high * y)


def three(t, num):
    s = Sheet(700, 340)
    p = unit(s, t, num)
    xs = [i / 400 for i in range(401)]
    s.curve([p(x, calm_curve(x)) for x in xs], BLUE, 3)
    s.curve([p(x, card_curve(x)) for x in xs], ORANGE, 2.5)
    for x, y in CARD:
        a, b = p(x, y + ROOM)
        c, d = p(x, y - ROOM)
        s.line(a, b, c, d, INK, 9)
        s.line(a, b + 2, c, d - 2, '#fff', 5)
        s.line(a, 290, a, d, GREY, 1.2, '3 5')
        s.text(a, 310, num(x), size=14)
        s.dot(*p(x, y), INK, 4)
    for x, c, name in ((210, BLUE, t['calm']), (420, ORANGE, t['wild'])):
        s.line(x, 22, x + 34, 22, c, 4)
        s.text(x + 44, 27, name, at='start')
    return s


def four(t, num):
    s = Sheet(700, 360)
    p = unit(s, t, num, 310, 500, 260)
    for n, where in ((1, .47), (2, .6), (3, .71), (10, .845), (50, .957)):
        s.curve([p(i / 300, (i / 300) ** n) for i in range(301)], BLUE, 2.5)
        a, b = p(where, where ** n)
        s.rect(a - 15, b - 14, 30, 25, '#fff', r=4, opacity=.94)
        s.text(a, b + 4, 'x' + {1: '', 2: '²', 3: '³', 10: '¹⁰', 50: '⁵⁰'}[n], bold=True)
    s.dot(*p(1, 1), ORANGE, 7)
    return s


def five(t, num):
    s = Sheet(700, 320)
    p = unit(s, t, num, 270, 500, 200)
    s.line(*p(0, 0), p(1, 0)[0] - 8, 270, BLUE, 5)
    s.line(p(1, 0)[0], 260, p(1, 0)[0], p(1, 1)[1] + 9, GREY, 1.5, '4 5')
    s.ring(*p(1, 0), 7, colour=BLUE, width=3, dash='')
    s.dot(*p(1, 1), BLUE, 8)
    s.text(p(1, .5)[0] - 12, p(1, .5)[1] + 5, t['jump'], at='end')
    return s


def six(t, num):
    s = Sheet(700, 280)
    s.text(110, 34, t['wait'], at='start')
    for i, x in enumerate((.5, .9, .99, .999)):
        y = 66 + i * 50
        wide = min(WAIT[x], 500)
        s.text(96, y + 17, f"{t['inp']} {num(x) if x < .999 else num(.99) + '9'}", at='end', size=15)
        s.bar(110, y, wide, 24, BLUE)
        s.text(110 + max(wide, 4) + 12, y + 18, str(WAIT[x]), at='start', bold=True)
        if wide < WAIT[x]:  # the bar is broken
            s.path(f'M540 {y - 6}l-10 18l10 18h12l-10 -18l10 -18z', '#fff', '#fff')
    return s


def seven(t, num):
    s = Sheet(700, 320)
    p = unit(s, t, num, 260, 520, 190)
    s.curve([p(x, y) for x, y in ASKED], BLUE, 3)
    for (x, y), name in zip(ASKED, ('', t['half'], '1/2', t['root'], ''), strict=True):
        s.dot(*p(x, y), ORANGE, 8)
        if name:
            s.line(p(x, 0)[0], 255, p(x, 0)[0], 266, INK, 2)
            s.text(p(x, 0)[0], 284, name, size=15)
    s.text(p(.5, 0)[0], p(0, 1)[1] - 16, t['f1'])
    s.text(p(.5, 0)[0], 308, t['f0'])
    s.text(p(.745, .5)[0], p(0, .8)[1], t['line'], size=15)
    return s


def eight(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, (pic, title) in enumerate(zip((one, two, three, four, five, six, seven, eight), t['titles'], strict=True), 1):
        pic(t, num).save(f'{i:02d}', lang, title)


both(draw, TEXT)
