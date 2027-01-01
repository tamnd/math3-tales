"""The pictures of P1 10.1: a lamp in rounds, sixteen ferries on squared paper, a coin on glass and three meanings of "near"."""
from fractions import Fraction as F

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import SEEN, chance, flash, lit

YELLOW, NIGHT = '#f2b705', '#33415c'
ARTHUR = ('dealer', dict(coat='#4f6d5a', hair='#6b4a2f', legs='#3b3a36'))

TEXT = {
    'en': dict(
        titles=['A ferry at anchor in a mile of fog, and a lamp on the shore whose flash lights a quarter of the mile',
                'Four rounds of flashes over the same mile, with the place of the ferry as a dashed line through them',
                'Squared paper with sixteen ferries as rows and thirty minutes as columns, and a yellow square for each light',
                'The chance of light in minutes 1 to 62, a stair that goes down by half in each round',
                'The chances of two lamps laid end to end: the first adds one whole in each round, the second stays below 2',
                'Arthur sees heads from above and Oliver sees tails through the glass from below',
                'Four step functions: the clock on nights 1, 2 and 5, and the perfect clock with its step at 0',
                'Almost surely leads to in probability, and in probability leads to in distribution; both ways back are blocked'],
        lamp='the lamp', mile='the anchorage, one mile', now='minute 4', ferry='the ferry, somewhere', round='Round', ours='our ferry',
        left='left end', right='right end', minute='minute', row='one row', column='one column', light='light', sixteen='sixteen ferries',
        ch='chance of light', halves=('round 1', 'round 2', 'round 3', 'round 4', 'round 5'), first='First lamp', second='Second lamp', r='round',
        never='and so on without end', stays='never past 2', heads='heads', tails='tails', above='from above: heads', below='from below: tails', glass='glass table',
        night='night', perfect='perfect clock', late='lateness x in minutes', F='chance to be late by at most x',
        a=('Almost surely', 'one row, for good', 'Oliver'), b=('In probability', 'one late column', 'Alice'), c=('In distribution', 'only the lists', 'Arthur'),
        back1=('the lamp in rounds', 'blocks this way'), back2=('the coin on glass', 'blocks this way'), always='always'),
    'vi': dict(
        titles=['Con đò neo trong một dặm sương mù, và ngọn đèn trên bờ có chớp sáng chiếu một phần tư vùng neo',
                'Bốn vòng chớp đèn trên cùng một vùng neo, chỗ con đò là đường đứt nét chạy qua cả bốn vòng',
                'Giấy kẻ ô có mười sáu con đò là hàng, ba mươi phút là cột, ô vàng là lúc có ánh đèn',
                'Xác suất có ánh đèn từ phút 1 đến phút 62, một cầu thang mà qua mỗi vòng lại thấp đi một nửa',
                'Xác suất của hai ngọn đèn đặt nối đuôi nhau: đèn thứ nhất mỗi vòng thêm trọn 1, đèn thứ hai không quá 2',
                'Ông Arthur nhìn từ trên thấy mặt ngửa, Oliver nhìn qua kính từ dưới thấy mặt sấp',
                'Bốn hàm bậc thang: đồng hồ ở các đêm 1, 2, 5 và chiếc đồng hồ đúng tuyệt đối nhảy bậc tại 0',
                'Hầu chắc chắn dẫn tới theo xác suất, theo xác suất dẫn tới theo phân phối; cả hai đường về đều bị chặn'],
        lamp='ngọn đèn', mile='vùng neo, một dặm', now='phút 4', ferry='con đò, ở đâu đó', round='Vòng', ours='con đò của ta',
        left='đầu trái', right='đầu phải', minute='phút', row='một hàng', column='một cột', light='sáng', sixteen='mười sáu con đò',
        ch='xác suất được chiếu sáng', halves=('vòng 1', 'vòng 2', 'vòng 3', 'vòng 4', 'vòng 5'), first='Đèn thứ nhất', second='Đèn thứ hai', r='vòng',
        never='và cứ thế không dứt', stays='không vượt quá 2', heads='ngửa', tails='sấp', above='nhìn từ trên: ngửa', below='nhìn từ dưới: sấp', glass='bàn kính',
        night='đêm', perfect='đồng hồ đúng', late='độ chậm x, tính bằng phút', F='xác suất để chậm không quá x',
        a=('Hầu chắc chắn', 'một hàng, mãi mãi', 'Oliver'), b=('Theo xác suất', 'một cột thật khuya', 'Alice'), c=('Theo phân phối', 'chỉ so hai bảng', 'ông Arthur'),
        back1=('ngọn đèn từng vòng', 'chặn lối này'), back2=('đồng xu trên kính', 'chặn lối này'), always='luôn đúng'),
}


def scene(t, num):
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, NIGHT)
    s.rect(0, 212, 700, 118, '#22304a')
    x0, w = 60, 580
    _, a, b = flash(4)
    # the beam goes from the lamp to its piece of the mile
    s.poly([(350, 62), (x0 + w * float(a), 236), (x0 + w * float(b), 236)], fill=YELLOW, opacity=.35)
    s.add('<path d="M338 92 L343 60 L357 60 L362 92 Z" fill="#fff"/><path d="M320 100 Q350 82 380 100 Z" fill="#5d7a56"/>')
    s.dot(350, 54, YELLOW, 9)
    s.text(380, 58, t['lamp'], '#fff', at='start')
    s.add(kit.boat(x0 + w * .6, 224, '#8d3b2e', .9))
    s.text(x0 + w * .6 + 32, 196, t['ferry'], '#fff', at='start')
    for k in range(5):
        x = x0 + w * k / 4
        s.line(x, 250, x, 262, '#fff', 2)
    s.line(x0, 256, x0 + w, 256, '#fff', 2)
    s.rect(x0 + w * float(a), 252, w * float(b - a), 8, YELLOW)
    s.text(x0 + w * float(a + b) / 2, 284, t['now'], '#fff', bold=True)
    s.text(x0, 312, t['mile'], '#fff', at='start')
    s.text(x0 + w, 284, t['right'], '#fff', at='end', size=14)
    s.text(x0, 284, t['left'], '#fff', at='start', size=14)
    return s


def rounds(t, num):
    s = Sheet(700, 300)
    x0, w, h = 104, 560, 44
    for n in range(1, 31):
        k, a, b = flash(n)
        y = 44 + (k - 1) * 56
        on = n in SEEN
        s.rect(x0 + w * float(a) + 1, y, w * float(b - a) - 2, h, YELLOW if on else SAND, INK if on else GREY, 1.5, r=3)
        s.text(x0 + w * float(a + b) / 2, y + 28, n, size=16 if k < 4 else 14, bold=on)
    for k in range(1, 5):
        s.text(92, 44 + (k - 1) * 56 + 28, f"{t['round']} {k}", at='end')
    x = x0 + w * .6
    s.line(x, 30, x, 266, BLUE, 2, '7 5')
    s.text(x, 22, t['ours'], bold=True)
    s.text(x0, 288, t['left'], at='start', size=14)
    s.text(x0 + w, 288, t['right'], at='end', size=14)
    return s


def paper(t, num):
    s = Sheet(700, 420)
    x0, y0, c, d = 84, 62, 19.6, 19
    for i in range(16):
        for n in range(1, 31):
            on = lit(n, F(2 * i + 1, 32))
            s.rect(x0 + (n - 1) * c, y0 + i * d, c, d, YELLOW if on else '#fff', PALE if not on else '#b78a00', 1)
    for n in (1, 5, 10, 15, 20, 25, 30):
        s.text(x0 + (n - .5) * c, y0 + 16 * d + 20, n, size=14, bold=n == 20)
    s.text(x0 + 15 * c, y0 + 16 * d + 44, t['minute'])
    s.rect(x0, y0 + 9 * d, 30 * c, d, stroke=BLUE, width=3, r=3)
    s.rect(x0 + 19 * c, y0, c, 16 * d, stroke=ORANGE, width=3, r=3)
    s.text(x0 - 8, y0 + 9 * d + 15, t['row'], at='end', size=14, bold=True)
    s.text(x0 + 19.5 * c, y0 - 10, t['column'], size=14, bold=True)
    s.add(f'<text x="30" y="{y0 + 4 * d}" font-size="14" fill="{INK}" text-anchor="middle" transform="rotate(-90 30 {y0 + 4 * d})">{t['sixteen']}</text>')
    s.rect(x0, 18, 14, 14, YELLOW, '#b78a00', 1)
    s.text(x0 + 22, 30, t['light'], at='start', size=14)
    return s


def stair(t, num):
    s = Sheet(700, 300)
    x0, y0, c, v = 70, 244, 9.6, 380
    s.line(x0, y0, x0 + 62 * c + 14, y0, GREY, 1.5)
    s.line(x0, y0, x0, 38, GREY, 1.5)
    for n in range(1, 63):
        h = float(chance(n)) * v
        s.rect(x0 + (n - 1) * c + .8, y0 - h, c - 1.6, h, ORANGE, opacity=.85)
    for label, p in (('1/2', 1 / 2), ('1/4', 1 / 4), ('1/8', 1 / 8)):
        s.line(x0 - 5, y0 - p * v, x0, y0 - p * v, GREY, 1.5)
        s.text(x0 - 10, y0 - p * v + 5, label, at='end', size=14)
    s.text(x0 - 10, y0 + 5, 0, at='end', size=14)
    for n in (1, 10, 20, 30, 40, 50, 62):
        s.text(x0 + (n - .5) * c, y0 + 20, n, size=14)
    s.text(x0 + 31 * c, y0 + 44, t['minute'])
    s.text(x0 + 8, 28, t['ch'], at='start')
    for (a, b), words, y in zip(((3, 6), (7, 14), (15, 30), (31, 62)), t['halves'][1:], (134, 180, 204, 216), strict=True):
        s.text(x0 + ((a + b) / 2 - .5) * c + (14 if a == 3 else 0), y, words, size=14)
    s.text(x0 + 2 * c + 8, 66, t['halves'][0], at='start', size=14)
    return s


def sums(t, num):
    s = Sheet(700, 270)
    x0, u = 30, 190
    s.text(x0, 28, t['first'], at='start', bold=True)
    for k in range(1, 4):
        for j in range(2 ** k):
            s.rect(x0 + (k - 1 + j / 2 ** k) * u + 1, 42, u / 2 ** k - 2, 40, ORANGE, '#fff', 1, opacity=.35 + .12 * k)
        s.text(x0 + (k - .5) * u, 104, f"{t['r']} {k}: 1", size=15)
    s.arrow(x0 + 3 * u + 6, 62, x0 + 3 * u + 60, 62, ORANGE, 3)
    s.text(x0, 158, t['second'], at='start', bold=True)
    x = 0.
    for n in range(1, 40):
        w = 1 / n ** 2
        s.rect(x0 + x * u + .7, 172, max(w * u - 1.4, .4), 40, BLUE, opacity=.75 if n % 2 else .5)
        if n < 3:
            s.text(x0 + (x + w / 2) * u, 198, ('1', '1/4')[n - 1], '#fff', bold=True)
        if n == 3:
            s.text(x0 + (x + w / 2) * u, 166, '1/9', size=14)
        x += w
    s.line(x0 + 2 * u, 150, x0 + 2 * u, 226, INK, 2, '6 5')
    s.text(x0 + 2 * u + 12, 198, t['stays'], at='start')
    for k in range(4):
        s.line(x0 + k * u, 232, x0 + k * u, 240, GREY, 1.5)
        s.text(x0 + k * u, 258, k, size=14)
    s.line(x0, 236, x0 + 3 * u, 236, GREY, 1.5)
    return s


def coin(t, num):
    s = Sheet(700, 330)
    s.add(kit.person(ARTHUR, 150, 318, 1.55, 1, 18))
    s.rect(250, 166, 400, 9, '#a9cfdd', '#5b93a8', 1.5, r=4)
    s.line(278, 176, 278, 318, INK, 5)
    s.line(626, 176, 626, 318, INK, 5)
    s.add(f'<ellipse cx="400" cy="160" rx="26" ry="6" fill="{YELLOW}" stroke="{INK}" stroke-width="1.5"/>')
    s.text(642, 156, t['glass'], at='end', size=15)
    s.add('<g transform="translate(520 306) rotate(-90)">' + kit.person('oliver', 0, 0, 1.15, 1, 40) + '</g>')
    s.arrow(400, 74, 400, 146, ORANGE, 2.5)
    s.arrow(400, 252, 400, 186, BLUE, 2.5)
    s.text(414, 82, t['above'], at='start', bold=True)
    s.text(414, 222, t['below'], at='start', bold=True)
    return s


def clocks(t, num):
    s = Sheet(700, 310)
    x0, y0, u, v = 150, 240, 400, 170
    s.arrow(60, y0, 650, y0, GREY, 1.5, head=8)
    s.arrow(x0, y0 + 8, x0, 34, GREY, 1.5, head=8)
    s.text(x0 - 10, y0 - v + 5, 1, at='end', size=14)
    s.line(x0 - 5, y0 - v, x0, y0 - v, GREY, 1.5)
    for x, label in ((0, '0'), (.2, num(.2)), (.5, num(.5)), (1, '1')):
        s.line(x0 + x * u, y0, x0 + x * u, y0 + 6, GREY, 1.5)
        s.text(x0 + x * u, y0 + 24, label, size=14)
    s.text(x0 + .5 * u, y0 + 52, t['late'])
    s.text(x0 + 14, 34, t['F'], at='start', size=15)
    for n, colour, dash in ((1, '#9db8dc', ''), (2, '#5f8fcb', ''), (5, BLUE, '')):
        x = x0 + u / n
        s.line(x, y0, x, y0 - v, colour, 3, dash)
        s.text(x + 8, y0 - v / 2 + 20, f"{t['night']} {n}", at='start', size=15)
    s.line(x0 + u / 5, y0 - v, x0 + 1.2 * u, y0 - v, BLUE, 3)
    s.line(66, y0, x0, y0, ORANGE, 4)
    s.line(x0, y0 - v, x0 + u / 5, y0 - v, ORANGE, 4)
    s.line(x0, y0, x0, y0 - v, ORANGE, 2, '5 5')
    s.dot(x0, y0 - v, ORANGE, 6)
    s.ring(x0, y0, 6, colour=ORANGE, width=2.5, dash='')
    s.text(x0 - 12, y0 - v / 2 + 20, t['perfect'], at='end', size=15, bold=True)
    return s


def map_(t, num):
    s = Sheet(700, 280)
    for i, (title, line, who) in enumerate((t['a'], t['b'], t['c'])):
        x = 12 + i * 252
        s.rect(x, 34, 172, 104, SAND, INK, r=9)
        s.text(x + 86, 66, title, bold=True)
        s.text(x + 86, 92, line, size=14)
        s.text(x + 86, 120, who, size=15, italic=True)
        if i < 2:
            s.arrow(x + 178, 72, x + 246, 72, BLUE, 3)
            s.text(x + 212, 60, t['always'], size=14)
            s.arrow(x + 246, 112, x + 178, 112, GREY, 2, '6 5')
            s.line(x + 203, 100, x + 221, 124, ORANGE, 4)
            s.line(x + 221, 100, x + 203, 124, ORANGE, 4)
            back = t[f'back{i + 1}']
            s.text(x + 212, 176, back[0], size=15, bold=True)
            s.text(x + 212, 196, back[1], size=15)
            s.line(x + 212, 132, x + 212, 158, GREY, 1.5)
    y = 236
    for k in range(8):
        s.rect(118 + k * 36, y, 32, 18, YELLOW if k == 5 else PALE, GREY, 1)
    s.add(f'<ellipse cx="516" cy="240" rx="24" ry="6" fill="{YELLOW}" stroke="{INK}" stroke-width="1.5"/>')
    s.rect(456, 247, 120, 6, '#a9cfdd', '#5b93a8', 1)
    return s


def draw(lang, t, num):
    pictures = (scene, rounds, paper, stair, sums, coin, clocks, map_)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
