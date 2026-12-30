"""The pictures of tale 2.1. All places are in metres from the bank of the inn."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import lamp, north, south

WATER, NIGHT, GLOW = '#e3eef7', '#34465a', '#f6c945'
PALSEV = ('clara', dict(coat='#e2b714', hair='#5a4632'))
TEXT = {
    'en': dict(t1='A river from above with six lamps on posts', near='bank of the inn, 0 metres', far='the far bank', inn='inn', up='up the river', metres='metres',
               t2='Numbers go into a rule and places come out', number='number of the lamp', place='place in metres', rule='the rule',
               t3='Two arms with the same two lights and two different charts', north='north arm', south='south arm', lamp='lamp', view='seen from the landing stage',
               t4='Three lamps hang in a plum tree, the others stand on their posts', tree='plum tree', empty='empty posts', tail='the tail from lamp 4 on',
               t5='A mail boat has come through the kitchen wall', kitchen='kitchen', river='river', post='mail',
               t6='The lamps on a chart with the marks 20, 15 and 0', stay5='always more than 5', stay20='always more than 20', none='no gap that stays',
               t7='The road of tale 2.1',
               road=[('one lamp', 'a place in metres'), ('a rule', 'one place for each n'), ('the sequence', 'all places, in order'),
                     ('the tail', 'forget the first lamps'), ('nearer and nearer', 'true for many places'), ('how near?', 'the next tale')]),
    'vi': dict(t1='Dòng sông nhìn từ trên cao với sáu ngọn đèn trên cọc', near='bờ có quán trọ, 0 mét', far='bờ bên kia', inn='quán', up='lên thượng nguồn', metres='mét',
               t2='Đưa số vào quy tắc thì nhận được vị trí', number='đèn số', place='vị trí (mét)', rule='quy tắc',
               t3='Hai nhánh sông có hai đốm sáng như nhau nhưng biểu đồ khác nhau', north='nhánh bắc', south='nhánh nam', lamp='đèn số', view='nhìn từ cầu bến',
               t4='Ba ngọn đèn treo trên cây mận, các đèn khác vẫn ở trên cọc', tree='cây mận', empty='cọc trống', tail='đuôi của dãy từ đèn 4 trở đi',
               t5='Chiếc thuyền thư chui qua vách bếp', kitchen='bếp', river='sông', post='thư',
               t6='Các ngọn đèn trên biểu đồ cùng ba mốc 20, 15 và 0', stay5='luôn hơn 5', stay20='luôn hơn 20', none='không quãng hở nào còn lại',
               t7='Con đường của truyện 2.1',
               road=[('một ngọn đèn', 'một vị trí tính bằng mét'), ('quy tắc', 'mỗi n một vị trí'), ('dãy số', 'mọi vị trí, theo thứ tự'),
                     ('đuôi của dãy', 'bỏ qua các đèn đầu'), ('mỗi lúc một gần', 'đúng với nhiều nơi'), ('gần đến đâu?', 'truyện tiếp theo')]),
}


def light(s, x, y, r=8, on=True):
    if on:
        s.dot(x, y, GLOW, r + 6)
        s.dot(x, y, ORANGE, r)
    else:
        s.ring(x, y, r, colour=GREY, dash='4 4')


def inn(s, x, y, words):
    s.rect(x - 30, y - 34, 60, 34, '#c9a27a')
    s.poly([(x - 38, y - 34), (x, y - 58), (x + 38, y - 34)], fill='#8a4b32')
    s.text(x, y - 11, words, size=15, bold=True)


def channel(s, t, num, zero, unit, places):
    """The river from above: the bank of the inn is at the bottom. places has (x, number of the lamp, on the post)."""
    top = zero - 48 * unit
    s.rect(0, top, 700, zero - top, WATER)
    s.rect(0, top - 26, 700, 26, '#d8e3c4')
    s.rect(0, zero, 700, 76, '#d8e3c4')
    s.text(690, top - 8, t['far'], at='end', size=15)
    s.arrow(560, zero - 22, 676, zero - 22, INK, 2)
    s.text(550, zero - 17, t['up'], at='end', size=15)
    for x, n, on in places:
        y = zero - float(lamp(n)) * unit
        light(s, x, y, on=on)
        s.text(x, y - 20, f'{n}', bold=True)
        if on:
            s.text(x + 20, y + 6, num(float(lamp(n)), 0 if lamp(n).denominator == 1 else 1), at='start', size=15)


def draw(lang, t, num):
    # 1: the channel from above
    s = Sheet(700, 350)
    xs = [70 + 105 * k for k in range(6)]
    channel(s, t, num, 274, 5, [(x, n + 1, True) for n, x in enumerate(xs)])
    for x, n in ((xs[0], 1), (xs[1], 2)):
        s.line(x, 274 - float(lamp(n)) * 5 + 16, x, 272, INK, 1.5, '3 5')
    inn(s, 330, 340, t['inn'])
    s.text(12, 300, t['near'], at='start', size=15)
    s.save('01', lang, t['t1'])

    # 2: the rule
    s = Sheet(700, 300)
    s.text(110, 26, t['number'], bold=True)
    s.text(590, 26, t['place'], bold=True)
    s.rect(270, 46, 160, 238, SAND, INK, 2, 12)
    s.text(350, 172, t['rule'], bold=True, size=18)
    for k, n in enumerate((1, 2, 3, 4, 100)):
        y = 46 + 48 * k
        s.cell(70, y, 80, 38, f'{n}', BLUE, .15, bold=True)
        s.arrow(158, y + 19, 264, y + 19, INK, 2)
        s.arrow(436, y + 19, 542, y + 19, INK, 2)
        s.cell(550, y, 80, 38, num(float(lamp(n)), 0 if lamp(n).denominator == 1 else 1), ORANGE, .18, bold=True)
    s.save('02', lang, t['t2'])

    # 3: two arms
    s = Sheet(700, 440)
    for x0, name, row, colour in ((20, 'north', north, BLUE), (370, 'south', south, ORANGE)):
        s.text(x0 + 155, 22, t[name], bold=True, size=18)
        s.rect(x0, 34, 310, 96, NIGHT, r=8)
        s.poly([(x0 + 60, 128), (x0 + 250, 128), (x0 + 190, 60), (x0 + 120, 60)], fill='#50657c')
        for x, words in ((x0 + 110, '12'), (x0 + 200, '28')):
            s.dot(x, 82, '#8d7c45', 15)
            s.dot(x, 82, GLOW, 9)
            s.text(x, 118, words, '#fff', bold=True)
        s.text(x0 + 155, 150, t['view'], size=14)
        p = s.plane(x0 + 40, 390, 40, (0, 6), (0, 30), step=10, unit_y=6.2, names=('', t['metres']), numbers=False)
        for v in (10, 20, 30):
            s.line(*p(0, v), *p(6, v), PALE, 1)
            s.text(x0 + 32, p(0, v)[1] + 5, str(v), GREY, at='end', size=14)
        s.poly([p(n, row(n)) for n in range(1, 7)], stroke=PALE, width=2, closed=False)
        for n in range(1, 7):
            s.dot(*p(n, row(n)), colour, 7)
            s.text(p(n, 0)[0], 410, str(n), size=14)
        s.text(x0 + 160, 430, t['lamp'], size=14)
    s.save('03', lang, t['t3'])

    # 4: the plum tree
    s = Sheet(700, 360)
    xs = [150 + 78 * k for k in range(7)]
    channel(s, t, num, 274, 5, [(x, n + 1, n > 2) for n, x in enumerate(xs)])
    s.rect(xs[3] - 26, 90, 700 - xs[3] + 20, 118, 'none', INK, 1.5, 12)
    s.text((xs[3] + 690) / 2, 80, t['tail'], size=15, bold=True)
    s.text(12, 200, t['empty'], at='start', size=15)
    s.arrow(84, 184, xs[0] - 6, 274 - 200 + 14, GREY, 1.5, head=8)
    s.line(60, 340, 60, 300, '#7a5a3a', 8)
    s.dot(60, 292, '#7ea35a', 38)
    for x, y, n in ((38, 290, 1), (62, 272, 2), (82, 296, 3)):
        light(s, x, y, 6)
        s.text(x, y + 26, str(n), size=14, bold=True)
    s.text(110, 338, t['tree'], at='start', size=15)
    inn(s, 330, 340, t['inn'])
    s.text(390, 300, t['near'], at='start', size=15)
    s.save('04', lang, t['t4'])

    # 5: the boat in the kitchen
    s = Sheet(700, 320)
    s.rect(0, 0, 330, 262, NIGHT)
    s.rect(0, 216, 330, 104, '#7fa3bf')
    for x, y in ((30, 44), (80, 74), (130, 94), (175, 106)):
        s.dot(x, y, '#8d7c45', 13)
        s.dot(x, y, GLOW, 7)
    s.text(16, 306, t['river'], at='start', bold=True)
    s.rect(330, 0, 370, 280, '#fbf3e2')
    s.rect(330, 262, 370, 58, '#c9a27a')
    s.rect(330, 0, 20, 262, '#a9785a')
    s.text(684, 306, t['kitchen'], at='end', bold=True)
    s.poly([(300, 84), (362, 98), (374, 150), (362, 226), (300, 262)], fill='#fbf3e2')
    s.path('M128 196 H452 L408 254 H164 Z', '#fff', INK, 2.5)
    s.path('M128 196 H452 L440 212 H140 Z', '#c2402e')
    s.text(388, 236, t['post'], size=17, bold=True)
    s.line(276, 196, 276, 40, INK, 5)
    s.poly([(284, 52), (284, 178), (366, 178)], fill='#fff', stroke=INK, width=2)
    s.add(kit.person('sorrel', 220, 198, .95, 1, 20))
    s.line(488, 214, 610, 214, '#7a4a2b', 8)
    s.line(504, 216, 504, 264, '#7a4a2b', 6)
    s.line(594, 216, 594, 264, '#7a4a2b', 6)
    s.path('M522 194 H562 L554 210 H530 Z', '#fff', INK, 2)
    for x in (532, 542, 552):
        s.path(f'M{x} 186 q-6 -8 0 -16 q6 -8 0 -16', stroke=GREY, width=2)
    s.add(kit.person('nell', 652, 284, 1.1, -1, 40))
    s.path('M588 142 h22 v20 h-22 z M588 148 l-12 -6 M610 146 q10 6 0 12', '#fff', INK, 2)
    s.save('05', lang, t['t5'])

    # 6: three marks
    s = Sheet(700, 380)
    p = s.plane(56, 340, 37, (0, 12), (0, 40), step=10, unit_y=7.4, names=('', t['metres']), numbers=False)
    for v in (10, 20, 30, 40):
        s.line(*p(0, v), *p(12, v), PALE, 1)
        s.text(46, p(0, v)[1] + 5, str(v), GREY, at='end', size=14)
    s.text(46, 345, '0', GREY, at='end', size=14)
    s.text(46, p(0, 15)[1] + 5, '15', GREY, at='end', size=14)
    s.line(*p(0, 20), *p(12, 20), ORANGE, 3)
    s.line(*p(0, 15), *p(12, 15), BLUE, 2.5, '9 6')
    s.line(*p(0, 0), *p(12, 0), INK, 3)
    for n in range(1, 13):
        s.dot(*p(n, float(lamp(n))), INK, 6)
        s.text(p(n, 0)[0], 362, str(n), size=14)
    s.text(p(12, 0)[0] + 16, 362, t['lamp'], at='start', size=14)
    x = p(12, 0)[0]
    s.size(x + 26, p(0, 20)[1], x + 26, p(0, 15)[1], t['stay5'], 12)
    s.size(x + 10, p(0, 20)[1], x + 10, p(0, 0)[1] - 1)
    s.text(x + 24, p(0, 7)[1], t['stay20'], at='start', size=15)
    s.text(x + 8, p(0, 23)[1], t['none'] if lang == 'en' else 'không còn quãng hở', at='start', size=15)
    s.save('06', lang, t['t6'])

    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('07', lang, t['t7'])


both(draw, TEXT)
