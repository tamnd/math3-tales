"""The pictures of tale 2.7. Heights are in metres above the bank."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import anchor, kite, pull, tea

PALSEV = ('officer', dict(coat='#e2b714', hair='#5a4632'))
TEXT = {
    'en': dict(t1='A lamp on a kite above the bank of the river', evening='evening', metre='m',
               t2='The square root of n passes the height 3 and stays above it', metres='metres', named='named height 3', from_='from evening 10 on: always higher',
               t3='The number of evenings for each new metre', nth=['metre 1', 'metre 2', 'metre 3', 'metre 4', 'metre 5'], count='evenings', single='evening',
               t4='A kite that lies on the grass on odd evenings', ten='named height 10', yes='higher', no='tea',
               t5='One divided by a sequence that changes its sign', value='value', up='kite', down='anchor',
               t6='A fraction that stays above n/2', fraction='the fraction', half='n/2',
               t7='Three pairs of kites with three different gaps', gaps=['the gap stays 3', 'the gap grows upwards', 'the gap grows downwards'], first='first kite', second='second kite',
               t8='The road of tale 2.7',
               road=[('name how high', 'in place of how near'), ('small steps', 'but no ceiling'), ('kite and tea', 'unbounded is less'),
                     ('∞ is no number', 'and no place'), ('two kites', '∞ − ∞ is not fixed'), ('a wet postcard', 'the workshop')]),
    'vi': dict(t1='Ngọn đèn treo trên cái diều, phía trên bờ sông', evening='tối', metre='m',
               t2='Căn bậc hai của n vượt mức 3 rồi ở luôn phía trên', metres='mét', named='độ cao được nêu: 3', from_='từ tối 10 trở đi: luôn cao hơn',
               t3='Số buổi tối cho mỗi mét mới', nth=['mét thứ 1', 'mét thứ 2', 'mét thứ 3', 'mét thứ 4', 'mét thứ 5'], count='tối', single='tối',
               t4='Cái diều nằm trên cỏ vào các tối lẻ', ten='độ cao được nêu: 10', yes='cao hơn', no='uống trà',
               t5='Số một chia cho một dãy đổi dấu', value='giá trị', up='diều', down='mỏ neo',
               t6='Một phân số luôn ở trên n/2', fraction='phân số', half='n/2',
               t7='Ba cặp diều với ba kiểu khoảng cách', gaps=['cách nhau đúng 3', 'hiệu lên cao mãi', 'hiệu xuống sâu mãi'], first='diều thứ nhất', second='diều thứ nhì',
               t8='Con đường của truyện 2.7',
               road=[('nói cao bao nhiêu', 'thay cho gần bao nhiêu'), ('bước đi ngắn', 'nhưng không có trần'), ('diều và trà', 'không bị chặn: yếu hơn'),
                     ('∞ không là số', 'cũng không là chỗ'), ('hai cái diều', '∞ − ∞ không cố định'), ('tấm thiếp ướt', 'phòng thí nghiệm')]),
}


def pipe(s, x, y, look=1):
    s.line(x, y, x + 13 * look, y + 5, '#4a2f1e', 3)
    s.rect(x + 13 * look - 4, y - 3, 9, 12, '#4a2f1e', r=2)


def axis(s, p, ns, name, y=0):
    for n in ns:
        s.text(p(n, 0)[0], p(0, y)[1] + 21, str(n), size=14)
    s.text(p(ns[-1], 0)[0] + 22, p(0, y)[1] + 21, name, at='start', size=14)


def draw(lang, t, num):
    # 1: the kite
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#34465a')
    s.rect(0, 352, 420, 48, '#5d7a4e')
    s.rect(420, 352, 280, 48, '#1f3b57')
    base, one = 352, 70

    def high(v):
        return base - v * one
    for x, y in ((60, 40), (150, 90), (330, 30), (640, 60), (600, 170), (40, 200), (400, 110)):
        s.dot(x, y, '#f3ecd9', 1.8)
    s.line(230, base, 230, 30, '#c7d2dc', 1.5)
    for v, n in ((0, None), (1, 1), (2, 4), (3, 9), (4, 16)):
        s.line(224, high(v), 236, high(v), '#c7d2dc', 1.5)
        s.text(216, high(v) + 5, f"{v} {t['metre']}", '#fff', 'end', 15)
        if n:
            s.line(244, high(v), 500, high(v), '#8fa3b5', 1, '3 6')
            s.text(246, high(v) - 7, f"{t['evening']} {n}", '#fff', 'start', 15)
    x, y = 520, high(4)
    s.path(f'M390 {base - 121} Q480 {base - 170} {x} {y}', stroke='#f3ecd9', width=1.6)
    s.poly([(x, y - 34), (x + 34, y - 58), (x + 62, y - 28), (x + 28, y)], '#f3ecd9', INK, 2)
    s.line(x, y - 34, x + 62, y - 28, '#a9a39a', 1.5)
    s.line(x + 34, y - 58, x + 28, y, '#a9a39a', 1.5)
    s.ring(x + 42, y - 38, 9, 6, '#8a5a2b', 2, '')
    s.path(f'M{x + 62} {y - 28} q22 14 10 34 q-12 18 8 34', stroke='#f3ecd9', width=2)
    s.dot(x, y, '#f6c945', 14)
    s.dot(x, y, ORANGE, 8)
    s.add(kit.person(PALSEV, 352, base, 1, 1, 48), kit.person('oliver', 70, base, 1, 1, 50), kit.person('nell', 140, base, .95, 1, -40))
    pipe(s, 362, base - 104)
    s.save('01', lang, t['t1'])

    # 2: the height 3
    s = Sheet(700, 320)
    p = s.plane(56, 276, 27, (0, 20), (0, 5), grid=False, unit_y=46, names=('', t['metres']), numbers=False)
    x, y = p(0, 5)
    s.rect(x, y, 540, 2 * 46, BLUE, opacity=.12)
    for v in (1, 2, 4, 5):
        s.line(*p(0, v), *p(20, v), '#e0e0e0', 1)
    for v in range(1, 6):
        s.text(46, p(0, v)[1] + 5, str(v), at='end', size=14, bold=v == 3)
    s.line(*p(0, 3), *p(20, 3), ORANGE, 2.5)
    s.text(p(0, 0)[0] + 10, p(0, 3)[1] - 9, t['named'], ORANGE, 'start', 15, True)
    s.line(p(9.5, 0)[0], p(0, 0)[1], p(9.5, 0)[0], p(0, 5)[1], INK, 1.5, '6 4')
    s.text(p(9.5, 0)[0] + 10, p(0, 4.6)[1], t['from_'], at='start', size=15, bold=True)
    for n in range(1, 21):
        if n > 9:
            s.dot(*p(n, kite(n)), BLUE, 6)
        else:
            s.dot(*p(n, kite(n)), BLUE, 6)
            s.dot(*p(n, kite(n)), '#fff', 3.8)
    axis(s, p, range(0, 21, 2), t['evening'])
    s.save('02', lang, t['t2'])

    # 3: the price of a metre
    s = Sheet(700, 250)
    for k in range(5):
        y = 20 + k * 44
        s.text(120, y + 21, t['nth'][k], at='end', size=16)
        for j in range(2 * k + 1):
            s.rect(134 + j * 46, y, 40, 30, BLUE if k % 2 == 0 else ORANGE, INK, 1.2, 3, .3)
            s.text(154 + j * 46, y + 21, str(k * k + j + 1), size=15)
        s.text(134 + (2 * k + 1) * 46 + 12, y + 21, f"{2 * k + 1} {t['count' if k else 'single']}", at='start', bold=True)
    s.save('03', lang, t['t3'])

    # 4: tea
    s = Sheet(700, 330)
    p = s.plane(56, 286, 27, (0, 20), (0, 20), grid=False, step=40, unit_y=11.5, names=('', t['metres']), numbers=False)
    for v in (5, 10, 15, 20):
        if v != 10:
            s.line(*p(0, v), *p(20, v), '#e0e0e0', 1)
        s.text(46, p(0, v)[1] + 5, str(v), at='end', size=14, bold=v == 10)
    s.line(*p(0, 10), *p(20, 10), ORANGE, 2.5)
    s.text(p(0, 0)[0] + 10, p(0, 10)[1] - 9, t['ten'], ORANGE, 'start', 15, True)
    for n in range(1, 20):
        s.line(*p(n, tea(n)), *p(n + 1, tea(n + 1)), '#a9bccd', 1.5)
    for n in range(1, 21):
        s.dot(*p(n, tea(n)), BLUE if n % 2 == 0 else '#6b5b8c', 6)
    s.text(p(20, 0)[0] + 12, p(0, 16)[1], t['yes'], BLUE, 'start', 15, True)
    s.text(p(20, 0)[0] + 12, p(0, 0)[1] - 8, t['no'], '#6b5b8c', 'start', 15, True)
    axis(s, p, range(0, 21, 2), t['evening'])
    s.save('04', lang, t['t4'])

    # 5: kite and anchor
    s = Sheet(700, 340)
    s.rect(56, 20, 560, 150, '#eef3f6')
    s.rect(56, 170, 560, 150, '#c9dbe8')
    s.line(56, 170, 616, 170, INK, 2)
    for v in (-10, -5, 5, 10):
        s.line(56, 170 - 14 * v, 616, 170 - 14 * v, '#fff', 1.5)
    for v in (-10, -5, 0, 5, 10):
        s.text(46, 175 - 14 * v, num(v), at='end', size=14)
    spots = [(56 + 54 * n, 170 - 14 * anchor(n)) for n in range(1, 11)]
    s.curve(spots, '#8fa9b8', 1.5)
    for n, (x, y) in enumerate(spots, 1):
        s.dot(x, y, ORANGE if n % 2 == 0 else BLUE, 6.5)
        s.text(x + 11, y + (-6 if n % 2 == 0 else 14), num(anchor(n)), at='start', size=14)
        s.line(x, 166, x, 174, INK, 1.5)
        s.text(x, 188 if n % 2 == 0 else 162, str(n), GREY, size=13)
    s.text(626, 175, 'n', GREY, 'start', 15)
    s.text(76, 48, t['up'], ORANGE, 'start', 16, True)
    s.text(76, 294, t['down'], BLUE, 'start', 16, True)
    s.save('05', lang, t['t5'])

    # 6: one neighbour from below
    s = Sheet(700, 320)
    p = s.plane(56, 276, 27, (0, 20), (0, 16), grid=False, step=40, unit_y=14, names=('', t['value']), numbers=False)
    for v in (4, 8, 12, 16):
        s.line(*p(0, v), *p(20, v), '#e0e0e0', 1)
        s.text(46, p(0, v)[1] + 5, str(v), at='end', size=14)
    s.line(*p(0, 0), *p(20, 10), ORANGE, 2.5)
    s.line(*p(5, 0), *p(5, 16), INK, 1.5, '6 4')
    s.text(p(5, 0)[0] + 8, p(0, 14.6)[1], 'n = 5', at='start', size=15)
    for n in range(1, 21):
        s.dot(*p(n, float(pull(n))), BLUE, 5.5)
    s.text(p(20, 0)[0] + 12, p(0, float(pull(20)))[1] + 5, t['fraction'], BLUE, 'start', 15, True)
    s.text(p(20, 0)[0] + 12, p(0, 10)[1] + 5, t['half'], ORANGE, 'start', 15, True)
    axis(s, p, range(0, 21, 5), 'n')
    s.save('06', lang, t['t6'])

    # 7: three pairs
    s = Sheet(700, 300)
    pairs = [(lambda n: n + 3, lambda n: n, 'n + 3', 'n'), (lambda n: n * n, lambda n: n, 'n²', 'n'), (lambda n: n, lambda n: n * n, 'n', 'n²')]
    for k, (f, g, one, two) in enumerate(pairs):
        x0 = 30 + k * 232
        s.rect(x0 - 14, 14, 212, 226, '#f6f6f2', '#d5d5d5', 1, 5)
        s.line(x0, 206, x0 + 184, 206, GREY, 1.5)
        for n in range(1, 5):
            x, ya, yb = x0 + n * 34, 206 - 10 * f(n), 206 - 10 * g(n)
            if f(n) != g(n):
                s.line(x, ya, x, yb, '#b9b9b9', 4)
            s.dot(x, ya, BLUE, 6)
            s.rect(x - 5.5, yb - 5.5, 11, 11, ORANGE)
            s.text(x, 227, str(n), size=14)
        s.text(x0 + 148, 206 - 10 * f(4) + 5, one, BLUE, 'start', 16, True)
        s.text(x0 + 148, 206 - 10 * g(4) + 5, two, ORANGE, 'start', 16, True)
        s.text(x0 + 92, 260, t['gaps'][k], size=15, bold=True)
    s.dot(196, 284, BLUE, 6)
    s.text(208, 289, t['first'], at='start', size=14)
    s.rect(374, 278.5, 11, 11, ORANGE)
    s.text(392, 289, t['second'], at='start', size=14)
    s.save('07', lang, t['t7'])

    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('08', lang, t['t8'])


both(draw, TEXT)
