"""The eight pictures of P1 3.3, drawn from the harbour book of the lamp ship."""
from fractions import Fraction

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Plane, Sheet, both
from sums import BOOK, BY, F, clock

GOLD, PEA = '#a87b00', '#7f9a4a'
TEXT = {
    'en': dict(
        book='one dot = one afternoon', time='arrival', chance='chance', F='F(t): the chance that', G='the ship is in by then', h='.', oliver="Oliver's curve", down='fewer ships in than before?',
        by='by', by510='by 5.10: 1/2', late='later than 6.10: 1/4', between='after 4.40, by 5.40: 1/4', exact='exactly 4.10: 1/4', of='of 200',
        after=['by 1 hour after 4.10', 'by half an hour after', 'by 1 minute after', 'by 4.10'], punctual='punctual', some='late',
        road=[('Stories', 'a ship, a delay'), ('By then', 'peas in a jar'), ('Curve F', 'never goes down'), ('Heights', 'by, later than'), ('Differences', 'between'), ('Jumps', 'exactly at')],
        titles=['A column of 50 dots at 4.10, and 25 dots in each of the six half hours after it', 'Four jars with peas at 4.10, 5.10, 6.10 and 7.10: 50, 100, 150 and 200 of 200',
                'The distribution function: 0 before 4.10, a jump to 1/4 at 4.10, then a straight climb to 1 at 7.10', 'A curve that climbs until five and then falls, and a ship that sails out to sea',
                'Five strips from the left, one below the other. Each strip is longer than the one before', 'The distribution function with four answers: a height, a missing part, a difference and a jump',
                'Four bars. Each has the punctual quarter, and the late part shrinks from 1/4 to 1/8, to 1/240 and to nothing',
                'Six steps: stories, by then, curve, heights, differences, jumps']),
    'vi': dict(
        book='một chấm = một buổi chiều', time='giờ vào bến', chance='xác suất', F='F(t): xác suất tàu đã vào,', G='muộn nhất là lúc t', h='h', oliver='đường của Oliver', down='ít tàu hơn lúc trước?',
        by='muộn nhất', by510='muộn nhất 5h10: 1/2', late='muộn hơn 6h10: 1/4', between='sau 4h40, muộn nhất 5h40: 1/4', exact='đúng 4h10: 1/4', of='trên 200',
        after=['muộn nhất 1 giờ sau 4h10', 'muộn nhất nửa giờ sau', 'muộn nhất 1 phút sau', 'muộn nhất 4h10'], punctual='đúng giờ', some='muộn',
        road=[('Câu chuyện', 'con tàu và độ trễ'), ('Muộn nhất lúc t', 'hạt đậu trong lọ'), ('Đường cong F', 'không đi xuống'), ('Độ cao', 'muộn nhất, muộn hơn'), ('Hiệu', 'tàu vào giữa hai giờ'), ('Bước nhảy', 'đúng một thời điểm')],
        titles=['Một cột 50 chấm tại 4 giờ 10, và 25 chấm trong mỗi nửa giờ của sáu nửa giờ sau đó', 'Bốn lọ đậu lúc 4 giờ 10, 5 giờ 10, 6 giờ 10 và 7 giờ 10: 50, 100, 150 và 200 trên 200',
                'Hàm phân phối: 0 trước 4 giờ 10, nhảy lên 1/4 lúc 4 giờ 10, rồi đi thẳng lên 1 lúc 7 giờ 10', 'Đường cong đi lên đến năm giờ rồi đi xuống, và một con tàu đi ra khơi',
                'Năm dải kẻ từ bên trái, xếp chồng nhau. Dải sau dài hơn dải trước', 'Hàm phân phối và bốn câu trả lời: một độ cao, một phần còn thiếu, một hiệu và một bước nhảy',
                'Bốn thanh. Thanh nào cũng có phần tư đúng giờ, còn phần muộn co từ 1/4 xuống 1/8, 1/240 rồi hết hẳn',
                'Sáu bước: câu chuyện, muộn nhất lúc t, đường cong, độ cao, hiệu, bước nhảy']),
}


def when(t, hours):
    return clock(hours).replace('.', t['h'])


def book(t, num):
    s, x0, y0 = Sheet(700, 330), 110, 280
    step = 80
    s.arrow(40, y0, 680, y0, GREY, 1.5, head=8)
    for i in range(7):
        s.line(x0 + i * step, y0, x0 + i * step, y0 + 6, GREY, 1.5)
        s.text(x0 + i * step, y0 + 26, when(t, i / 2), size=16)
    for j in range(BOOK[0]):
        s.dot(x0 - 10 + (j % 3) * 10, y0 - 10 - (j // 3) * 10.5, ORANGE, 4.6)
    for i, n in enumerate(BOOK[1:]):
        for j in range(n):
            s.dot(x0 + i * step + 24 + (j % 5) * 12 + 2, y0 - 10 - (j // 5) * 12, BLUE, 4.6)
        s.text(x0 + i * step + 45, y0 - 82, n, bold=True)
    s.text(x0, y0 - 194, BOOK[0], bold=True)
    s.text(676, 36, t['book'], at='end', size=15)
    s.text(676, 326, t['time'], at='end', size=15)
    return s


def jars(t, num):
    s = Sheet(700, 290)
    for i, k in enumerate((0, 2, 4, 6)):
        x, top, w, h = 40 + i * 168, 50, 104, 170
        level = h * BY[k] / 200 * .94
        s.rect(x + 3, top + h - level, w - 6, level, PEA, r=6, opacity=.3)
        for j in range(BY[k]):
            row, col = divmod(j, 10)
            s.dot(x + 9 + col * 9.6, top + h - 5 - row * 8, PEA, 3.9)
        s.path(f'M{x + 8} {top - 14}H{x + w - 8}V{top - 4}Q{x + w} {top} {x + w} {top + 12}V{top + h - 10}Q{x + w} {top + h} {x + w - 10} {top + h}H{x + 10}Q{x} {top + h} {x} {top + h - 10}V{top + 12}Q{x} {top} {x + 8} {top - 4}Z', stroke=INK, width=2.4)
        s.text(x + w / 2, top + h + 28, f"{t['by']} {when(t, k / 2)}", bold=True)
        s.text(x + w / 2, top + h + 50, f'{BY[k]} {t["of"]}', size=15)
    return s


def axes(s, t, x0, y0, u, v, last=4):
    p = Plane(x0, y0, u, v)
    for h, words in ((.25, '1/4'), (.5, '1/2'), (.75, '3/4'), (1, '1')):
        s.line(*p(-.7, h), *p(last - .45, h), PALE, 1)
        s.text(p(-.7, h)[0] - 10, p(0, h)[1] + 5, words, at='end', size=15)
    s.arrow(*p(-.7, 0), *p(last - .2, 0), GREY, 1.5, head=8)
    s.arrow(*p(-.7, 0), *p(-.7, 1.16), GREY, 1.5, head=8)
    s.text(p(-.7, 0)[0] - 10, y0 + 5, '0', at='end', size=15)
    for k in range(4):
        s.line(*p(k, 0), p(k, 0)[0], y0 + 6, GREY, 1.5)
        s.text(p(k, 0)[0], y0 + 26, when(t, k), size=16)
    return p


def lamp_ship(s, p, end=3.6):
    s.curve([p(-.7, 0), p(0, 0)], BLUE, 3.5)
    s.curve([p(0, .25), p(3, 1), p(end, 1)], BLUE, 3.5)
    x, y = p(0, 0)
    s.add(f'<circle cx="{x}" cy="{y}" r="6" fill="#fff" stroke="{BLUE}" stroke-width="2.5"/>')
    s.dot(*p(0, .25), BLUE, 7)


def curve(t, num):
    s = Sheet(700, 370)
    p = axes(s, t, 210, 320, 125, 240)
    s.line(*p(0, .03), *p(0, .22), BLUE, 1.5, '3 5')
    lamp_ship(s, p)
    s.text(p(-.7, 0)[0], 28, t['chance'], size=15)
    s.text(*p(1.75, .52), t['F'], at='start', size=15, bold=True)
    s.text(*p(1.75, .43), t['G'], at='start', size=15, bold=True)
    assert abs(float(F(1)) - .5) < 1e-9
    return s


def falling(t, num):
    s = Sheet(700, 370)
    p = axes(s, t, 210, 320, 125, 240)
    top = 5 / 6
    pts = []
    for i in range(101):
        x = -.7 + 4.2 * i / 100
        y = .86 * 2.718281828 ** (-(((x - top) / (.62 if x < top else 1.5)) ** 2))
        pts.append(p(x, y))
    s.curve(pts, ORANGE, 3.5)
    s.text(p(-.7, 0)[0], 28, t['chance'], size=15)
    s.text(*p(1.35, .9), t['oliver'], at='start', bold=True)
    s.arrow(*p(2.5, .55), *p(3.1, .28), INK, 2)
    s.text(676, p(0, .6)[1], t['down'], at='end', size=15)
    s.add(kit.boat(618, 306, '#c2410c', .62, 1))
    s.arrow(640, 330, 688, 330, INK, 2)
    return s


def strips(t, num):
    s, x0, u = Sheet(700, 270), 190, 120
    for i, k in enumerate((0, .5, 1, 2, 3)):
        y = 22 + i * 42
        end = x0 + k * u
        s.rect(60, y, end - 60, 28, BLUE, r=0, opacity=.18 + .14 * i)
        s.line(end, y, end, y + 28, INK, 2.5)
        s.text(end + 10, y + 20, f"{t['by']} {when(t, k)}", at='start', size=15, bold=True)
    s.arrow(60, 238, 680, 238, GREY, 1.5, head=8)
    for k in range(4):
        s.text(x0 + k * u, 262, when(t, k), size=15)
    return s


def span(s, x, y1, y2, colour):
    """A height or a difference of heights: an arrow with two tips."""
    mid = (y1 + y2) / 2
    s.arrow(x, mid, x, y1, colour, 4, head=13)
    s.arrow(x, mid, x, y2, colour, 4, head=13)


def answers(t, num):
    s = Sheet(700, 424)
    p = axes(s, t, 210, 320, 125, 240)
    lamp_ship(s, p)
    s.line(*p(.5, .375), *p(1.5, .375), INK, 1.5, '4 4')
    span(s, p(2, 0)[0], p(2, 1)[1], p(2, .755)[1], GOLD)
    span(s, p(1.5, 0)[0], p(0, .615)[1], p(0, .375)[1], ORANGE)
    span(s, p(1, 0)[0], p(0, .49)[1], 320, INK)
    span(s, p(0, 0)[0], p(0, .22)[1], p(0, .03)[1], PEA)
    for i, (c, words) in enumerate(((INK, t['by510']), (GOLD, t['late']), (ORANGE, t['between']), (PEA, t['exact']))):
        x, y = (60, 360)[i % 2], 372 + 28 * (i // 2)
        s.rect(x, y, 16, 16, c)
        s.text(x + 23, y + 14, words, at='start', size=15)
    return s


def shrink(t, num):
    s, x0, u = Sheet(700, 250), 226, 720
    s.text(x0 + u / 8, 24, t['punctual'], size=15)
    s.text(x0 + u * 3 / 8, 24, t['some'], size=15)
    for i, (h, late, height) in enumerate(((Fraction(1), '1/4', '1/2'), (Fraction(1, 2), '1/8', '3/8'), (Fraction(1, 60), '1/240', '61/240'), (Fraction(0), '', '1/4'))):
        y, part = 36 + i * 52, F(h) - F(0)
        assert F(h) == Fraction(height) and part == Fraction(late or 0)
        s.text(x0 - 14, y + 25, t['after'][i], at='end', size=15)
        s.rect(x0, y, u / 4, 38, ORANGE, opacity=.75)
        s.text(x0 + u / 8, y + 25, '1/4', bold=True)
        s.rect(x0 + u / 4, y, float(part * u), 38, BLUE, opacity=.75)
        end = x0 + float(F(h) * u)
        if part > Fraction(1, 100):
            s.text(end - float(part * u) / 2, y + 25, late, '#fff', bold=True)
        elif part:
            s.text(end + 12, y + 25, '+ ' + late, at='start', size=15)
            end += 66
        s.text(end + 14, y + 25, '= ' + height, at='start', bold=True)
    return s


def draw(lang, t, num):
    for i, picture in enumerate((book, jars, curve, falling, strips, answers, shrink)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('08', lang, t['titles'][7])


both(draw, TEXT)
