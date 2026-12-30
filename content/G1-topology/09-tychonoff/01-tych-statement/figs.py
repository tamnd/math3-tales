"""The seven pictures of G1 9.1: a corridor of doors, a district, the rugs on two plans, and a walk."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import SLEEPER_READS, WALK

WOOD = '#c9a57a'
TEXT = {
    'en': dict(
        door='door', every='and so on', half='½', three="three o'clock", bed='bed', chair='chair', top='top', end='0',
        any='anything', isopen='dashed edge: not in the set', rug='rug', sleeper="the sleeper's rug", away='not needed', keep='needed', dots='and so on, without an end',
        below=['below 1', 'below ½', 'below ⅓', 'below ¼', 'below ⅕'], walker='the walker, at 0.3', outside='outside', inside='inside',
        whole='the palace', first='door 1', rest='the rest: the same corridor again',
        road=[('Address', 'a place in each room'), ('District', 'finitely many doors'), ('Lamps', 'five rugs are enough'),
              ('Second plan', 'no rug can go'), ('Step by step', 'never gets to the end'), ('Tychonoff', 'the palace is compact')],
        titles=['A corridor with five doors. Behind each door an orange point marks the place of the old lady: the middle of a string, three o\'clock at a table, the bed, the top of a ball, the end 0 of a string',
                'Seven doors. Doors 1, 3 and 7 have a small coloured part with a dashed edge, and the rooms behind the other doors are coloured as a whole',
                'Rows of zeros and ones. Four rows have their first 1 at door 1, 2, 3 and 4. All rows below, which begin with four zeros, lie on one large rug',
                'The same rows. The row with nothing but zeros has a rug to itself, and each other row has a rug that is needed',
                'Five strings side by side with allowed parts that become shorter: 1, one half, one third, one fourth, one fifth. A line at 0.3 is outside from door 4 on',
                'A corridor of doors, and below it door 1 apart from a second corridor that goes on in the same way',
                'Six steps from the address to the theorem of Tychonoff']),
    'vi': dict(
        door='cửa', every='cứ thế mãi', half='½', three='ba giờ', bed='giường', chair='ghế', top='đỉnh', end='0',
        any='tùy ý', isopen='mép nét đứt: không thuộc tập', rug='thảm', sleeper='thảm của người ngủ', away='không cần nữa', keep='phải giữ', dots='cứ thế mãi, không có tấm cuối',
        below=['dưới 1', 'dưới ½', 'dưới ⅓', 'dưới ¼', 'dưới ⅕'], walker='người đi dạo, ở 0,3', outside='ở ngoài', inside='ở trong',
        whole='cung điện', first='cửa 1', rest='phần còn lại: lại đúng hành lang ấy',
        road=[('Địa chỉ', 'mỗi phòng một chỗ'), ('Khu', 'chỉ hỏi hữu hạn cửa'), ('Những ngọn đèn', 'năm tấm thảm là đủ'),
              ('Bản thứ hai', 'không bỏ được tấm nào'), ('Xếp từng phòng', 'không bao giờ xong'), ('Tychonoff', 'tích cũng compact')],
        titles=['Hành lang có năm cánh cửa. Sau mỗi cửa có một chấm cam đánh dấu chỗ của bà cụ: giữa sợi dây, hướng ba giờ ở bàn tròn, cái giường, đỉnh quả bóng, đầu 0 của sợi dây',
                'Bảy cánh cửa. Ở cửa 1, 3 và 7 chỉ có một phần nhỏ được tô màu, mép vẽ nét đứt. Sau các cửa khác cả căn phòng đều được tô',
                'Những hàng số 0 và 1. Bốn hàng có số 1 đầu tiên ở cửa 1, 2, 3 và 4. Mọi hàng bên dưới bắt đầu bằng bốn số 0 và cùng nằm trên một tấm thảm lớn',
                'Vẫn những hàng ấy. Hàng toàn số 0 có một tấm thảm riêng, và mỗi hàng khác có một tấm thảm phải giữ lại',
                'Năm sợi dây đặt cạnh nhau, phần được phép ngắn dần: 1, một nửa, một phần ba, một phần tư, một phần năm. Đường ở mức 0,3 ra ngoài từ cửa 4 trở đi',
                'Một hành lang nhiều cửa, bên dưới là cửa 1 đứng riêng và một hành lang thứ hai kéo dài y như thế',
                'Sáu bước từ địa chỉ đến định lý Tychonoff']),
}


def dashed(s, x, y, w, h, colour=ORANGE, opacity=.3):
    s.path(f'M{x} {y}h{w}v{h}h{-w}z', colour, colour, 2, opacity, 'stroke-dasharray="6 5"')


def frame(s, x, y, w, h, label=None):
    """A door frame that stands on the floor of the corridor."""
    s.rect(x, y, w, h, '#fffdf8', WOOD, 5, r=4)
    if label is not None:
        s.text(x + w / 2, y + h + 24, label, size=15)


def string(s, x, top, bottom, a=None, b=None):
    """The string from 0 (below) to 1 (above). The part from a to b is open and coloured."""
    at = lambda v: bottom - (bottom - top) * v
    s.line(x, top, x, bottom, INK, 3)
    s.dot(x, top, INK, 5)
    s.dot(x, bottom, INK, 5)
    if a is not None:
        dashed(s, x - 13, at(b), 26, at(a) - at(b))
    return at


def bed(s, x, y, c=INK):
    s.path(f'M{x - 26} {y - 26}V{y}M{x - 26} {y - 10}H{x + 26}V{y}M{x - 24} {y - 17}h14v7', stroke=c, width=3.5)


def chair(s, x, y, c=INK):
    s.path(f'M{x - 10} {y - 34}V{y}M{x - 10} {y - 15}H{x + 12}V{y}', stroke=c, width=3.5)


def corridor(t):
    s, w, h = Sheet(700, 236), 116, 170
    for i in range(5):
        x = 14 + i * 126
        frame(s, x, 24, w, h, f"{t['door']} {i + 1}")
        m = x + w / 2
        if i in (0, 4):
            at = string(s, m - 14, 50, 172)
            v = (.5, 0)[i == 4]
            s.dot(m - 14, at(v), ORANGE, 9)
            s.text(m + 8, at(v) + 6, t['half'] if i == 0 else t['end'], at='start', size=18, bold=True)
        elif i == 1:
            s.ring(m, 108, 38, colour=INK, width=3, dash='')
            s.line(m, 108, m, 82, GREY, 2.5)
            s.line(m, 108, m + 26, 108, GREY, 2.5)
            s.dot(m + 38, 108, ORANGE, 9)
            s.text(m, 178, t['three'], size=14, bold=True)
        elif i == 2:
            chair(s, m - 26, 92)
            s.text(m + 18, 82, t['chair'], size=14)
            bed(s, m, 150)
            s.dot(m + 8, 138, ORANGE, 9)
            s.text(m, 178, t['bed'], size=14, bold=True)
        elif i == 3:
            s.ring(m, 112, 38, colour=INK, width=3, dash='')
            s.ring(m, 112, 38, 12, colour=GREY, width=1.5, dash='4 4')
            s.dot(m, 74, ORANGE, 9)
            s.text(m, 58, t['top'], size=14, bold=True)
    s.line(8, 200, 692, 200, INK, 2)
    for k in range(3):
        s.dot(656 + 14 * k, 110, INK, 3.5)
    return s


def district(t):
    s, w, h = Sheet(700, 262), 82, 150
    for i in range(7):
        x = 12 + i * 92
        frame(s, x, 24, w, h, f"{t['door']} {i + 1}")
        m = x + w / 2
        if i == 0:
            string(s, m, 46, 152, .4, .6)
        elif i == 2:
            chair(s, m - 12, 80)
            dashed(s, m - 34, 100, 68, 50)
            bed(s, m, 142)
        elif i == 6:
            s.ring(m, 100, 32, colour=INK, width=3, dash='')
            s.path(f'M{m - 32} 100A32 32 0 0 1 {m + 32} 100A32 11 0 0 1 {m - 32} 100z', ORANGE, opacity=.35)
            s.path(f'M{m - 32} 100A32 11 0 0 1 {m + 32} 100', stroke=GREY, width=1.5, extra='stroke-dasharray="3 4"')
            s.path(f'M{m - 32} 100A32 11 0 0 0 {m + 32} 100', stroke=ORANGE, width=2.5, extra='stroke-dasharray="6 5"')
        else:
            s.rect(x + 3, 27, w - 6, h - 6, BLUE, opacity=.16)
            s.text(m, 104, t['any'], size=15)
    for k in range(3):
        s.dot(664 + 12 * k, 100, INK, 3.5)
    dashed(s, 14, 226, 24, 18)
    s.text(48, 241, t['isopen'], at='start', size=15)
    s.rect(330, 226, 24, 18, BLUE, opacity=.16)
    s.text(364, 241, t['any'], at='start', size=15)
    return s


def rows(k, n=8):
    """The resident whose first lamp is behind door k, or the sleeper (None). After the first lamp the pattern goes on 0, 1, 1, 0."""
    if k is None:
        return [0] * n
    return ([0] * (k - 1) + [1] + [0, 1, 1, 0, 1, 1, 0, 1])[:n]


def lamps(s, x, y, row, first=None):
    for j, v in enumerate(row):
        on = first is not None and j == first - 1
        s.text(x + 28 * j, y, v, size=18, bold=on)
        if on:
            s.ring(x + 28 * j, y - 6, 12, colour=ORANGE, width=2.5, dash='')
    for k in range(3):
        s.dot(x + 28 * len(row) - 4 + 9 * k, y - 4, INK, 2)


def rugs(t, mine):
    """The rugs on the postman's plan (mine) or on Oliver's plan."""
    s, x = Sheet(700, 372), 220
    order = [1, 2, 3, 4, 5, 6, None]
    y = lambda i: 42 + 44 * i + (14 if i > 3 else 0) + (14 if i == 6 else 0)
    if mine:
        s.rect(x - 28, y(4) - 30, 300, y(6) - y(4) + 48, ORANGE, ORANGE, 2.5, r=14, opacity=.2)
        s.text(x + 292, y(5) + 4, t['sleeper'], at='start', bold=True)
        s.text(x + 292, y(5) + 26, f"{t['door']} 1, 2, 3, {SLEEPER_READS}: 0", at='start', size=15)
    else:
        s.rect(x - 28, y(6) - 24, 300, 36, ORANGE, ORANGE, 2.5, r=14, opacity=.3)
        s.text(x + 292, y(6), t['sleeper'], at='start', bold=True)
    for i, k in enumerate(order):
        needed = k is not None and (k <= SLEEPER_READS or not mine)
        if needed:
            s.rect(x - 28, y(i) - 24, 300, 36, BLUE, BLUE, 1.5, r=12, opacity=.16)
            s.text(x + 292, y(i), t['keep'], at='start', size=15)
        if k:
            s.text(x - 52, y(i), f"{t['rug']} {k}" + ('' if needed else f": {t['away']}"), at='end', bold=needed, size=16 if needed else 15)
        lamps(s, x, y(i), rows(k), k)
    for k in range(3):
        s.dot(x + 98, y(5) + 18 + 7 * k, GREY, 2)
    return s


def walk(t, num):
    s, left, base, high = Sheet(700, 330), 110, 262, 200
    at = lambda v: base - high * v
    for i in range(5):
        x = left + i * 118
        s.line(x, at(0), x, at(1), INK, 3)
        s.dot(x, at(0), INK, 5)
        s.dot(x, at(1), INK, 5)
        top = 1 / (i + 1)
        inside = float(WALK) < top
        s.rect(x - 15, at(top), 30, high * top, BLUE, opacity=.22)
        s.line(x - 19, at(top), x + 19, at(top), BLUE, 3, '6 5')
        s.dot(x, at(float(WALK)), ORANGE, 9)
        s.text(x, 288, f"{t['door']} {i + 1}", size=15)
        s.text(x, 310, t['below'][i], size=15)
        s.text(x + 22, at(float(WALK)) - 12, t['inside' if inside else 'outside'], at='start', size=15, bold=not inside)
    s.line(left - 40, at(float(WALK)), 640, at(float(WALK)), ORANGE, 2, '2 6')
    s.text(left - 40, 30, t['walker'], at='start', size=16, bold=True)
    s.dot(left - 56, 24, ORANGE, 7)
    s.text(left - 48, at(float(WALK)) + 5, num(float(WALK)), at='end', size=16)
    s.text(left - 28, at(1) + 5, '1', at='end', size=15)
    s.text(left - 28, at(0) + 5, '0', at='end', size=15)
    for k in range(3):
        s.dot(660 + 12 * k, 130, INK, 3.5)
    return s


def again(t):
    s = Sheet(700, 300)

    def row(y, xs, start, dots=True):
        for j, x in enumerate(xs):
            s.rect(x, y, 48, 76, SAND, WOOD, 4, r=4)
            s.dot(x + 38, y + 42, INK, 3)
            s.text(x + 24, y + 30, start + j, size=17, bold=True)
        for k in range(3 * dots):
            s.dot(xs[-1] + 66 + 12 * k, y + 42, INK, 3.5)

    s.text(20, 26, t['whole'], at='start', bold=True)
    row(40, [20 + 66 * j for j in range(9)], 1)
    s.line(10, 118, 690, 118, INK, 2)
    s.text(44, 164, t['first'], bold=True)
    s.text(400, 164, t['rest'], bold=True)
    row(178, [20], 1, False)
    row(178, [130 + 66 * j for j in range(8)], 2)
    s.line(10, 256, 78, 256, INK, 2)
    s.line(120, 256, 690, 256, INK, 2)
    s.text(99, 226, '+', size=26, bold=True)
    return s


def draw(lang, t, num):
    road = Sheet(700, 214)
    road.road(t['road'], w=204)
    pictures = [corridor(t), district(t), rugs(t, True), rugs(t, False), walk(t, num), again(t), road]
    for i, s in enumerate(pictures, 1):
        s.save(f'{i:02}', lang, t['titles'][i - 1])


both(draw, TEXT)
