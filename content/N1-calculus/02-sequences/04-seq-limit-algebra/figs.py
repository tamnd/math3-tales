"""The pictures of tale 2.4. Places are in metres along the quay."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import LONG, LONG_N, SOUP, WIDE, WIDE_N, mail, second

TEXT = {
    'en': dict(t1='Two boats with a washing line between the masts', a='mail boat', b='second boat', line='the rope: 12 metres in the end', metres='metres along the quay',
               t2='Both boats settle, and the rope between them too', evening='evening', rope='rope', m='metres', to='goes to',
               t3='The allowed error is shared by the two boats', whole='rope: 10 cm', half='5 cm', ea='mail boat', eb='second boat', from41='from evening 41', from61='from evening 61', all61='rope: from evening 61',
               t4='A tarpaulin with two strips at its edges', end='in the end', top='strip 1', side='strip 2', area='area', corner='the corner alone',
               t5='Four strips with the same area', area1='area 1', width='width', length='length',
               t6='The number of portions against the size of the ladle', portions='portions', litres='litres in the ladle',
               t7='Two boats that jump in the same rhythm', always='12 metres',
               t8='The road of tale 2.4',
               road=[('half an error', 'for each boat'), ('the later day', 'the rope is right'), ('two strips', 'the error of a product'),
                     ('a carpet', 'strips cannot grow'), ('no division by 0', 'keep the ladle big'), ('a boat in the fog', 'the next tale')]),
    'vi': dict(t1='Hai con thuyền với dây phơi giữa hai cột buồm', a='thuyền thư', b='thuyền thứ hai', line='sợi dây: rốt cuộc dài 12 mét', metres='mét dọc bờ kè',
               t2='Hai thuyền lắng dần, và sợi dây ở giữa cũng vậy', evening='tối thứ', rope='sợi dây', m='mét', to='đi về',
               t3='Hai thuyền chia nhau sai số cho phép', whole='sợi dây: 10 cm', half='5 cm', ea='thuyền thư', eb='thuyền thứ hai', from41='từ tối 41', from61='từ tối 61', all61='sợi dây: từ tối 61',
               t4='Tấm bạt với hai dải mép', end='khi đã căng xong', top='dải 1', side='dải 2', area='diện tích', corner='riêng cái góc',
               t5='Bốn dải có cùng diện tích', area1='diện tích 1', width='rộng', length='dài',
               t6='Số suất súp theo cỡ muôi', portions='số suất', litres='số lít trong một muôi',
               t7='Hai thuyền nhảy cùng một nhịp', always='12 mét',
               t8='Con đường của truyện 2.4',
               road=[('nửa sai số', 'cho mỗi thuyền'), ('ngày muộn hơn', 'sợi dây đã ổn'), ('hai dải mép', 'sai số của tích'),
                     ('tấm thảm', 'dải không dài mãi'), ('không chia cho 0', 'giữ muôi đủ lớn'), ('thuyền trong sương', 'truyện tiếp theo')]),
}


def hull(s, x, y, colour):
    s.path(f'M{x - 70} {y} h140 l-20 34 h-100 z', '#fff', INK, 2.5)
    s.path(f'M{x - 70} {y} h140 l-7 11 h-126 z', colour)
    s.line(x, y, x, y - 130, INK, 5)


def draw(lang, t, num):
    # 1: the washing line
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 232, '#eef3f6')
    s.rect(0, 232, 700, 98, '#7fa3bf')
    xa, xb, y = 170, 560, 214
    s.rect(0, 212, 92, 118, '#9b9488')
    s.line(0, 212, 92, 212, INK, 2.5)
    hull(s, xa, y, BLUE)
    hull(s, xb, y, ORANGE)
    s.path(f'M{xa} 92 Q365 118 {xb} 92', stroke=INK, width=2)
    colours = ('#c2402e', '#2f6f8f', '#e2b714', '#6b5b8c', '#2f6b5e')
    for k in range(23):
        x = xa + 24 + k * 16
        u = (x - xa) / (xb - xa)
        top = 92 + 52 * u * (1 - u)
        s.path(f'M{x - 4} {top:.1f} v20 q0 7 6 7 h5 q4 -6 -3 -9 v-18 z', colours[k * 3 % 5], INK, 1)
    s.size(xa, 48, xb, 48)
    s.text(365, 36, t['line'], bold=True)
    for x, v, name in ((xa, 14, t['a']), (xb, 26, t['b'])):
        s.text(x, 282, name, bold=True)
        s.text(x, 306, str(v), bold=True)
    s.text(365, 306, t['metres'], size=15)
    s.add(kit.person('nell', 56, 212, .72, 1, 45))
    s.save('01', lang, t['t1'])

    # 2: the chart
    s = Sheet(700, 370)
    p = s.plane(56, 502, 37, (0, 14), (12, 28), step=40, unit_y=15, grid=False, names=('', t['m']), numbers=False)
    s.rect(0, 324, 700, 46, '#fff')
    s.line(56, 322, 584, 322, GREY, 1.5)
    for v, colour, name, low, high in ((14, BLUE, t['a'], 13.5, 14.5), (26, ORANGE, t['b'], 25.5, 26.5)):
        x, y = p(0, high)
        s.rect(x, y, 14 * 37, (high - low) * 15, colour, opacity=.4)
        s.line(*p(0, v), *p(14, v), colour, 1.5)
        s.text(46, p(0, v)[1] + 5, str(v), at='end', size=14, bold=True)
        s.text(p(14, 0)[0] + 10, p(0, v)[1] + 5, name, at='start', size=15)
    for n in range(1, 15):
        ya, yb = float(mail(n)), float(second(n))
        s.line(*p(n, ya), *p(n, yb), GREY, 2)
        s.dot(*p(n, ya), BLUE, 6)
        x, y = p(n, yb)
        s.rect(x - 5.5, y - 5.5, 11, 11, ORANGE)
        s.text(p(n, 0)[0], 343, str(n), size=14)
    s.text(p(14, 0)[0] + 24, 343, t['evening'], at='start', size=14)
    for n, dx in ((1, 6), (5, 6), (10, 6)):
        s.rect(p(n, 0)[0] + 3, p(0, 20)[1] - 14, 34, 20, '#fff')
        s.text(p(n, 0)[0] + dx, p(0, 20)[1] + 1, num(float(second(n) - mail(n))), at='start', size=15, bold=True)
    s.text(p(14, 0)[0] + 10, p(0, 20)[1] + 5, t['rope'], at='start', size=15)
    s.save('02', lang, t['t2'])

    # 3: half for each boat
    s = Sheet(700, 250)
    s.rect(60, 20, 580, 40, SAND, INK, 1.5, 4)
    s.text(350, 46, t['whole'], bold=True)
    s.arrow(205, 64, 205, 84, INK, 2, head=8)
    s.arrow(495, 64, 495, 84, INK, 2, head=8)
    s.rect(60, 88, 288, 40, BLUE, INK, 1.5, 4, .2)
    s.rect(352, 88, 288, 40, ORANGE, INK, 1.5, 4, .2)
    s.text(205, 114, f"{t['ea']}: {t['half']}", bold=True)
    s.text(495, 114, f"{t['eb']}: {t['half']}", bold=True)

    def day(d):
        return 60 + (d - 30) * 9
    s.arrow(60, 222, 660, 222, GREY, 1.5, head=8)
    for d in range(30, 91, 10):
        s.line(day(d), 218, day(d), 226, GREY, 1.5)
        s.text(day(d), 243, str(d), GREY, size=14)
    s.arrow(day(41), 164, 652, 164, BLUE, 6, head=16)
    s.text(day(41), 155, t['from41'], at='start', size=15)
    s.arrow(day(61), 198, 652, 198, ORANGE, 6, head=16)
    s.text(day(61) + 7, 189, t['from61'], at='start', size=15)
    s.line(day(61), 172, day(61), 226, INK, 1.5, '4 4')
    s.text(day(60), 210, t['all61'], at='end', size=15, bold=True)
    s.save('03', lang, t['t3'])

    # 4: the tarpaulin
    s = Sheet(700, 370)
    u, x0, y0 = 170, 80, 326
    w, h, wn, hn = WIDE * u, float(LONG) * u, float(WIDE_N) * u, float(LONG_N) * u
    s.rect(x0, y0 - h, w, h, SAND, INK, 2)
    s.rect(x0, y0 - hn, wn, hn - h, ORANGE, INK, 2, 0, .3)
    s.rect(x0 + w, y0 - h, wn - w, h, BLUE, INK, 2, 0, .3)
    s.text(x0 + w / 2, y0 - h / 2, t['end'], bold=True)
    s.text(x0 + w / 2, y0 - h / 2 + 26, f"{num(2)} · {num(1.5)} = {num(3)}")
    s.text(x0 + wn / 2, y0 - h - 12, f"{t['top']}: {num(2.3)} · {num(.2)} = {num(.46)}", size=15)
    s.size(x0, y0 + 14, x0 + w, y0 + 14, num(2), 3)
    s.size(x0 + w + 2, y0 + 14, x0 + wn, y0 + 14, num(.3), 3)
    s.size(x0 - 16, y0 - h, x0 - 16, y0, num(1.5), -10, 'end')
    s.size(x0 - 16, y0 - hn, x0 - 16, y0 - h - 2, num(.2), -10, 'end')
    s.arrow(x0 + wn + 32, y0 - 120, x0 + wn - 12, y0 - 120, INK, 1.8, head=9)
    s.text(x0 + wn + 38, y0 - 126, f"{t['side']}:", at='start', size=15)
    s.text(x0 + wn + 38, y0 - 106, f"{num(1.5)} · {num(.3)} = {num(.45)}", at='start', size=15)
    s.rect(x0 + w, y0 - hn, wn - w, hn - h, 'none', INK, 2)
    s.path(f'M{x0 + w} {y0 - h} l{wn - w} {h - hn} M{x0 + w} {y0 - hn} l{wn - w} {hn - h}', stroke=INK, width=1.2)
    s.arrow(x0 + wn + 32, y0 - hn + 18, x0 + wn + 4, y0 - hn + 18, INK, 1.8, head=9)
    s.text(x0 + wn + 38, y0 - hn + 12, t['corner'] + ':', at='start', size=15)
    s.text(x0 + wn + 38, y0 - hn + 32, f"{num(.3)} · {num(.2)} = {num(.06)}", at='start', size=15)
    s.save('04', lang, t['t4'])

    # 5: long thin strips
    s = Sheet(700, 280)
    unit, y = 74, 14
    for n in (1, 2, 4, 8):
        high = unit / n
        s.rect(20, y, unit * n, high, ORANGE, INK, 1.5, 0, .35)
        words = f"{t['length']} {n}, {t['width']} {num(1 / n, 3 if n == 8 else None)}, {t['area1']}"
        if n < 8:
            s.text(20 + unit * n + 14, y + high / 2 + 6, words, at='start', size=15)
        else:
            s.text(20, y + high + 24, words, at='start', size=15)
        y += high + 24
    s.save('05', lang, t['t5'])

    # 6: the soup
    s = Sheet(700, 350)
    p = s.plane(76, 296, 700, (0, 0), (0, 120), step=200, unit_y=2, grid=False, names=('', t['portions']), numbers=False)
    s.arrow(76, 296, 636, 296, GREY, 1.5, head=8)
    for v in (24, 30, 60, 120):
        s.line(*p(0, v), *p(SOUP / v, v), '#dddddd', 1)
        s.text(66, p(0, v)[1] + (9 if v == 24 else 3), str(v), at='end', size=14)
    for v in (.1, .2, .3, .4, .5, .6, .7):
        s.line(p(v, 0)[0], 292, p(v, 0)[0], 300, GREY, 1.5)
        s.text(p(v, 0)[0], 317, num(v), size=14)
    s.text(p(.4, 0)[0], 340, t['litres'], size=15)
    s.curve([p(x / 400, SOUP * 400 / x) for x in range(38, 300)], BLUE, 3)
    s.arrow(p(.0935, 0)[0], p(0, 128.3)[1], p(.087, 0)[0], p(0, 137.9)[1], BLUE, 3)
    for v in (.4, .5):
        s.line(*p(v, 0), *p(v, SOUP / v), ORANGE, 2, '5 5')
        s.dot(*p(v, SOUP / v), ORANGE, 7)
        s.text(p(v, 0)[0] + 4, p(0, SOUP / v)[1] - 14, str(round(SOUP / v)), at='start', bold=True)
    s.save('06', lang, t['t6'])

    # 7: jumping together
    s = Sheet(700, 340)
    p = s.plane(56, 296, 56, (0, 9), (0, 28), step=40, unit_y=9, grid=False, names=('', t['m']), numbers=False)
    for v in (12, 16, 24, 28):
        s.line(*p(0, v), *p(9, v), '#dddddd', 1)
        s.text(46, p(0, v)[1] + 5, str(v), GREY, at='end', size=14)
    for n in range(1, 10):
        a, b = (12, 24) if n % 2 else (16, 28)
        s.line(*p(n, a), *p(n, b), INK, 3)
        s.dot(*p(n, a), BLUE, 7)
        x, y = p(n, b)
        s.rect(x - 6.5, y - 6.5, 13, 13, ORANGE)
        s.text(p(n, 0)[0], 317, str(n), size=14)
        s.rect(x - 11, p(0, 20)[1] - 10, 22, 20, '#fff')
        s.text(x, p(0, 20)[1] + 5, '12', size=15, bold=True)
    s.text(p(9, 0)[0] + 24, 317, t['evening'], at='start', size=14)
    s.text(p(9, 0)[0] + 18, p(0, 26)[1] + 5, t['b'], at='start', size=15)
    s.text(p(9, 0)[0] + 18, p(0, 20)[1] + 5, t['rope'], at='start', size=15, bold=True)
    s.text(p(9, 0)[0] + 18, p(0, 14)[1] + 5, t['a'], at='start', size=15)
    s.save('07', lang, t['t7'])

    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('08', lang, t['t8'])


both(draw, TEXT)
