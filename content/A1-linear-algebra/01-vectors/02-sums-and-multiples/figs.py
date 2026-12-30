"""The six pictures of A1 1.2: the statue with two ropes, the parallelogram, five angles, multiples, the missing rope."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ANGLES, GOAL, NEED, REST, UNIT, A, B, W, both_pull, magnus

STONE = '#c9c5ba'
TEXT = {
    'en': dict(
        c=',', sep=',', west='west', east='east', north='north', card=['pull over', '1,700 N'], force='1,000', first='first a, then b', second='first b, then a', yes='slides', no='stays',
        goal='1,700', scale='length of the sum', wanted='the sum: w', given='Boris: a', missing='Magnus: w − a', half='½a', twice='2a', turned='−a', nothing='0',
        road=[('A pull', 'is an arrow'), ('Add entries', 'or go tip to tail'), ('Stretch', 'multiply each entry'), ('Subtract', 'find what is missing'), ('Old rules', 'entries are numbers')],
        titles=['Magnus pulls the statue to the west and Boris pulls it to the east, and a pigeon sleeps on the hat',
                'The arrows a = (3, 1) and b = (1, 2) in both orders form a parallelogram, and the diagonal is a + b = (4, 3)',
                'Two pulls of 1,000 at the angles 0, 60, 90, 120 and 180 degrees, with a bar for the length of each sum and a line at 1,700',
                'The arrow a, twice a, half of a and minus a on one straight line', 'The arrow w - a = (2, 2) goes from the tip of a to the tip of w',
                'Five steps: a pull is an arrow, add entries, stretch, subtract, old rules']),
    'vi': dict(
        c=';', sep='', west='tây', east='đông', north='bắc', card=['phải kéo', 'hơn 1700 N'], force='1000', first='a trước, b sau', second='b trước, a sau', yes='trượt', no='đứng yên',
        goal='1700', scale='độ dài của tổng', wanted='tổng cần có: w', given='Boris: a', missing='Magnus: w − a', half='½a', twice='2a', turned='−a', nothing='0',
        road=[('Lực kéo', 'là một mũi tên'), ('Cộng', 'theo từng thành phần'), ('Nhân với số', 'dài ra hay ngắn lại'), ('Trừ', 'tìm phần còn thiếu'), ('Quy tắc cũ', 'chỉ là cộng, nhân các số')],
        titles=['Magnus kéo tượng sang phía tây, Boris kéo sang phía đông, một con bồ câu ngủ trên mũ tượng',
                'Mũi tên a = (3; 1) và b = (1; 2) nối theo hai thứ tự làm thành hình bình hành, đường chéo là a + b = (4; 3)',
                'Hai lực 1000 đặt ở các góc 0, 60, 90, 120 và 180 độ, mỗi tổng có một thanh chỉ độ dài và một vạch ở 1700',
                'Mũi tên a, hai lần a, nửa a và trừ a trên cùng một đường thẳng', 'Mũi tên w - a = (2; 2) đi từ ngọn của a đến ngọn của w',
                'Năm bước: lực kéo là mũi tên, cộng, nhân với số, trừ, quy tắc cũ']),
}


def pair(t, v):
    return '(' + (t['c'] + ' ').join(str(x).replace('-', '−') for x in v) + ')'


def lean(who, x, y, k, look, turn, arm):
    return f'<g transform="rotate({turn} {x} {y})">' + kit.person(who, x, y, k, look, arm) + '</g>'


def pigeon(s, x, y):
    s.path(f'M{x - 20} {y - 4}Q{x - 6} {y - 24} {x + 12} {y - 14}Q{x + 16} {y - 2} {x + 4} {y}H{x - 6}Z', '#8d97a5')
    s.path(f'M{x - 12} {y - 5}Q{x - 2} {y - 18} {x + 6} {y - 8}Q{x - 2} {y - 2} {x - 12} {y - 5}Z', '#6f7a8a')
    s.add(f'<circle cx="{x + 10}" cy="{y - 17}" r="6.5" fill="#8d97a5"/>')
    s.poly([(x + 16, y - 18), (x + 16, y - 14), (x + 23, y - 15)], fill='#d9a441')
    s.path(f'M{x + 8} {y - 18}q3 3 6 0', stroke=INK, width=1.4)


def statue(s, t):
    s.rect(300, 248, 100, 62, STONE, INK, 1.5)
    s.rect(290, 306, 120, 16, STONE, INK, 1.5)
    s.rect(306, 256, 88, 42, '#fff', INK, 1.2)
    for i, line in enumerate(t['card']):
        s.text(350, 273 + 18 * i, line, size=14)
    s.path('M326 248L332 150H368L374 248Z', STONE, INK, 1.5)
    s.path('M332 156Q306 176 322 206', stroke=STONE, width=12)
    s.path('M368 156Q394 176 378 206', stroke=STONE, width=12)
    s.add(f'<circle cx="350" cy="130" r="20" fill="{STONE}" stroke="{INK}" stroke-width="1.5"/>')
    s.path('M322 116H378L370 112L364 92H336L330 112Z', STONE, INK, 1.5)
    s.path('M343 132h3M354 132h3M344 141h12', stroke=INK, width=1.5)
    pigeon(s, 348, 92)


def square(t, num):
    s = Sheet(700, 370)
    s.rect(0, 322, 700, 48, SAND)
    s.line(134, 209, 330, 226, '#9a7b4f', 5)
    s.line(566, 209, 370, 226, '#9a7b4f', 5)
    statue(s, t)
    s.rect(326, 220, 48, 11, '#9a7b4f')
    s.add(lean('magnus', 125, 326, .95, 1, -16, 2), lean('boris', 575, 326, .95, -1, 16, 2))
    s.text(70, 352, 'Magnus', size=16, bold=True)
    s.text(630, 352, 'Boris', size=16, bold=True)
    s.arrow(275, 352, 155, 352, ORANGE, 6, head=18)
    s.arrow(425, 352, 545, 352, BLUE, 6, head=18)
    s.text(215, 338, t['force'], size=16, bold=True)
    s.text(485, 338, t['force'], size=16, bold=True)
    s.text(285, 200, t['west'], size=15)
    s.text(415, 200, t['east'], size=15)
    return s


def parallelogram(t, num):
    s = Sheet(700, 360)
    p = s.plane(190, 305, 78, (0, 4), (0, 3), num=num)
    s.text(p(4, 0)[0] + 24, 310, t['east'], at='start', size=15)
    s.text(p(0, 3)[0] - 14, p(0, 3)[1] - 14, t['north'], size=15, at='end')
    s.poly([p(0, 0), p(*A), p(*W), p(*B)], PALE, opacity=.6)
    s.arrow(*p(0, 0), *p(*A), BLUE, 4, head=16)
    s.arrow(*p(*A), *p(*W), ORANGE, 4, head=16)
    s.arrow(*p(0, 0), *p(*B), ORANGE, 3, '7 6', head=14)
    s.arrow(*p(*B), *p(*W), BLUE, 3, '7 6', head=14)
    s.arrow(*p(0, 0), *p(*W), INK, 5, head=18)
    s.text(p(1.9, .5)[0], p(1.9, .35)[1] + 4, 'a', BLUE, bold=True, size=20)
    s.text(p(3.65, 1.9)[0], p(3.65, 1.9)[1] + 6, 'b', ORANGE, bold=True, size=20)
    s.text(p(.35, 1.2)[0], p(.35, 1.2)[1] + 6, 'b', ORANGE, bold=True, size=20)
    s.text(p(2.3, 2.7)[0], p(2.3, 2.7)[1] + 6, 'a', BLUE, bold=True, size=20)
    s.text(p(4, 3)[0] + 14, p(4, 3)[1] + 4, 'a + b = ' + pair(t, W), at='start', bold=True, size=18)
    s.line(545, 160, 580, 160, INK, 3)
    s.text(590, 165, t['first'], at='start', size=14)
    s.line(545, 190, 580, 190, INK, 3, '7 6')
    s.text(590, 195, t['second'], at='start', size=14)
    return s


def five(t, num):
    s, k = Sheet(700, 400), .062
    base = 345
    y = base - NEED * .055
    s.line(20, y, 680, y, '#c0392b', 2, '8 6')
    for i, angle in enumerate(ANGLES):
        cx = 72 + 139 * i
        x0, y0 = cx - (62 if angle < 100 else 31 if angle < 150 else 0), 190
        (mx, my), (sx, sy) = magnus(angle), both_pull(angle)
        tip = x0 + k * sx, y0 - k * sy
        length = (sx * sx + sy * sy) ** .5
        if angle in (0, 180):
            up = 9 if angle == 0 else 0
            s.arrow(x0, y0 - up, x0 + k * 1000, y0 - up, BLUE, 3, head=11)
            s.arrow(x0 + (k * 1000 if angle == 0 else 0), y0 - up, x0 + (k * 1000 if angle == 0 else 0) + k * mx, y0 - up, ORANGE, 3, head=11)
        else:
            s.line(x0 + k * 1000, y0, *tip, ORANGE, 1.5, '5 4')
            s.line(x0 + k * mx, y0 - k * my, *tip, BLUE, 1.5, '5 4')
            s.arrow(x0, y0, x0 + k * 1000, y0, BLUE, 3, head=11)
            s.arrow(x0, y0, x0 + k * mx, y0 - k * my, ORANGE, 3, head=11)
        if length > 1:
            s.arrow(x0, y0, *tip, INK, 5, head=15)
        else:
            s.dot(x0, y0, INK, 7)
        s.text(cx, 60, f'{angle}°', bold=True, size=20)
        high = length * .055
        s.rect(cx - 24, base - high, 48, high, INK if length > NEED else GREY, opacity=.75 if length > NEED else .5)
        s.text(cx, base - 12, f'{length:,.0f}'.replace(',', t['sep']), '#fff' if length > NEED else INK, size=15, bold=True)
        s.text(cx, 368, t['yes'] if length > NEED else t['no'], size=15)
    s.line(20, base, 680, base, INK, 1.5)
    s.text(676, y + 18, t['goal'], '#c0392b', at='end', size=15, bold=True)
    s.line(222, 24, 250, 24, BLUE, 4)
    s.text(256, 29, 'Boris', at='start', size=15)
    s.line(312, 24, 340, 24, ORANGE, 4)
    s.text(346, 29, 'Magnus', at='start', size=15)
    s.line(424, 24, 452, 24, INK, 6)
    s.text(458, 29, t['scale'].split(' ')[-1] if t['c'] == ',' else 'tổng', at='start', size=15)
    s.text(350, 392, t['scale'], size=15)
    return s


def multiples(t, num):
    s = Sheet(700, 330)
    p = s.plane(270, 225, 58, (-4, 6), (-1, 3), num=num)
    s.text(p(6, 0)[0] + 24, 230, t['east'], at='start', size=15)
    s.text(p(0, 3)[0] - 14, p(0, 3)[1] - 14, t['north'], size=15, at='end')
    s.line(*p(-4, -4 / 3), *p(6.7, 6.7 / 3), GREY, 1.5, '5 5')

    def shifted(x, y, d):
        a, b = p(x, y)
        return a - .316 * d, b - .949 * d
    s.arrow(*shifted(0, 0, 9), *shifted(6, 2, 9), INK, 4, head=16)
    s.arrow(*p(0, 0), *p(*A), BLUE, 5, head=17)
    s.arrow(*shifted(0, 0, -9), *shifted(1.5, .5, -9), GREY, 4, head=14)
    s.arrow(*p(0, 0), *p(-3, -1), ORANGE, 5, head=17)
    s.text(p(6, 2)[0] - 14, p(6, 2)[1] - 28, f"{t['twice']} = {pair(t, (6, 2))}", at='end', bold=True)
    s.text(p(3, 1)[0] + 12, p(3, 1)[1] + 20, f"a = {pair(t, A)}", BLUE, at='start', bold=True)
    s.text(p(1.5, 0)[0] + 4, p(0, 0)[1] + 42, f"{t['half']} = " + ('(1.5, 0.5)' if t['c'] == ',' else '(1,5; 0,5)'), '#444', bold=True)
    s.text(p(-3, -1)[0] + 64, p(-3, -1)[1] + 26, f"{t['turned']} = {pair(t, (-3, -1))}", ORANGE, bold=True)
    return s


def missing(t, num):
    s = Sheet(700, 350)
    p = s.plane(100, 300, 76, (0, 5), (0, 3), num=num)
    s.text(p(5, 0)[0] + 24, 305, t['east'], at='start', size=15)
    s.text(p(0, 3)[0] - 14, p(0, 3)[1] - 14, t['north'], size=15, at='end')
    s.arrow(*p(0, 0), *p(*GOAL), INK, 4, head=17)
    s.arrow(*p(0, 0), *p(*A), BLUE, 4, head=16)
    s.arrow(*p(*A), *p(*GOAL), ORANGE, 5, head=18)

    def newtons(v):
        return f'{UNIT * (v[0] ** 2 + v[1] ** 2) ** .5:,.0f} N'.replace(',', t['sep'])
    s.text(p(*GOAL)[0] + 14, p(*GOAL)[1] + 4, f"{t['wanted']} = {pair(t, GOAL)}", at='start', bold=True)
    s.text(p(*GOAL)[0] + 14, p(*GOAL)[1] + 28, newtons(GOAL), at='start', size=16)
    s.text(p(1.55, .3)[0], p(1.55, .3)[1] + 6, f"{t['given']} = {pair(t, A)}", BLUE, at='start', bold=True)
    s.text(p(3.7, .3)[0], p(3.7, .3)[1] + 6, newtons(A), BLUE, at='start', size=16)
    s.text(p(4, 1.7)[0] + 14, p(4, 1.7)[1] + 6, f"{t['missing']} = {pair(t, REST)}", ORANGE, at='start', bold=True)
    s.text(p(4, 1.7)[0] + 14, p(4, 1.7)[1] + 30, newtons(REST), ORANGE, at='start', size=16)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (square, parallelogram, five, multiples, missing, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
