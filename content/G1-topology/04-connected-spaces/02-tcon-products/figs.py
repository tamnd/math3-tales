"""The seven pictures of the organ. The lists of the inspectors and the height of the rope come from sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ROPE, SHORT_LIST, SILENT, TARGET, alice, first_rod_out, gate

DASH = '7 5'
RED = '#9b2f3f'
KING = ('bernard', dict(coat='#9b2f3f', hair='#e9e6de'))
SETTING = (.5, 1, -1, 0, 1.5, -.5, .5, -1)

TEXT = {
    'en': dict(rod='rod', height='height', start='start', mid='turn', first='only the first rod moves', second='only the second rod moves', room='a small room', r1='rod 1', r2='rod 2',
               cheap='Both rods of the sort H, C', mixed='One rod and one switch', none='each open set except ∅ contains HH', cut='two open parts', off='switch off', on='switch on',
               d="Alice's setting", want='the height 1', gate_='gate', free=['no gate: this rod', 'may be anywhere'],
               ceil='With a ceiling: 1, 1, 1 and so on', noceil='Without a ceiling: 1, 2, 3 and so on', m='ceiling 1', m2='ceiling 2 for all that pass', on_='and so on',
               rope='the rope', out='outside', inside='inside',
               titles=['The King at the organ. Each rod stands at its own height', 'Two straight moves in the plane from one setting to another', 'Two products of two small spaces with their open sets', 'A row of rods with gates at the rods 1, 3 and 6',
                       'A setting with a ceiling and a setting without one, each with a gate at every rod', 'Rods at the height 0.15 with gates that become smaller', 'The steps of the tale'],
               road=[('A setting', 'is one point'), ('One rod', 'keeps the flag'), ('The set D', 'finitely many rods'), ('Short list', 'D is near everything'), ('One colour', 'product connected'), ('Every rod', 'the box is cut')]),
    'vi': dict(rod='thanh', height='độ cao', start='đầu', mid='rẽ', first='chỉ thanh 1 di chuyển', second='chỉ thanh 2 di chuyển', room='một vùng nhỏ', r1='thanh 1', r2='thanh 2',
               cheap='Cả hai thanh loại H, C', mixed='Một thanh và một công tắc', none='trừ ∅, tập mở nào cũng chứa HH', cut='hai phần mở', off='công tắc tắt', on='công tắc bật',
               d='Thế đàn của Alice', want='độ cao 1', gate_='cổng', free=['không có cổng:', 'thanh này ở đâu cũng được'],
               ceil='Có trần: 1, 1, 1 và cứ thế', noceil='Không có trần: 1, 2, 3 và cứ thế', m='trần 1', m2='thế đàn lọt cổng đều dưới trần 2', on_='cứ thế',
               rope='sợi dây', out='ở ngoài', inside='ở trong',
               titles=['Nhà vua ngồi đàn. Mỗi thanh ở một độ cao riêng', 'Hai chặng đường thẳng trên mặt phẳng từ thế đàn này đến thế đàn kia', 'Hai tích của hai không gian nhỏ cùng các tập mở', 'Một dãy thanh kéo có cổng ở các thanh 1, 3 và 6',
                       'Một thế đàn có trần và một thế đàn không có trần, thanh nào cũng có cổng', 'Các thanh ở độ cao 0,15 với những cái cổng hẹp dần', 'Các bước của câu chuyện'],
               road=[('Một thế đàn', 'là một điểm'), ('Kéo một thanh', 'cờ không đổi'), ('Tập D', 'hữu hạn thanh'), ('Danh sách ngắn', 'D ở gần tất cả'), ('Một màu cờ', 'tích liên thông'), ('Xem mọi thanh', 'hộp bị cắt đôi')]),
}


def king(s, x, y, k=1.0, look=1, arm=None):
    s.add(kit.person(KING, x, y, k, look, arm))
    s.poly([(x + k * a, y - 131 * k + k * b) for a, b in [(-15, 0), (-17, -17), (-8, -8), (0, -20), (8, -8), (17, -17), (15, 0)]], '#e3b23c', INK, 1.3)


def rod(s, x, y, colour=INK, foot=0, r=8):
    s.line(x, foot, x, y, GREY, 5)
    s.dot(x, y, colour, r)


def bracket(s, x, y1, y2, colour=ORANGE, w=30):
    """An open gate: a band with a dashed edge."""
    s.path(f'M{x - w / 2} {min(y1, y2)}H{x + w / 2}V{max(y1, y2)}H{x - w / 2}Z', colour, 'none', 2, .16)
    s.path(f'M{x - w / 2} {min(y1, y2)}H{x + w / 2}V{max(y1, y2)}H{x - w / 2}Z', stroke=INK, width=1.6, extra='stroke-dasharray="6 4"')


def organ(t, num):
    s = Sheet(700, 330)
    x0, step, zero, unit = 215, 54, 165, 58
    s.rect(180, 262, 500, 14, SAND, INK, 1.8, 2)
    s.line(180, zero, 672, zero, PALE, 2, '2 6')
    for v in (-1, 0, 1):
        s.text(172, zero - unit * v + 5, num(v), at='end', size=15)
    s.text(150, 40, t['height'], size=15)
    for n, h in enumerate(SETTING, 1):
        x = x0 + step * (n - 1)
        rod(s, x, zero - unit * h, BLUE, 262, 11)
        s.text(x, 297, num(h), size=16, bold=True)
        s.text(x, 319, f'{t["rod"]} {n}' if n == 1 else str(n), size=14, colour=GREY)
    for k in range(3):
        s.dot(x0 + step * 8 - 12 + 13 * k, 230, INK, 2.5)
    king(s, 70, 318, 1.15, 1, 70)
    return s


def two(t, num):
    s = Sheet(700, 370)
    p = s.plane(300, 300, 62, (-3, 4), (-1, 4), grid=True, step=1, names=(t['r1'], t['r2']), numbers=False)
    for v in (-2, -1, 1, 2, 3):
        s.text(p(v, 0)[0], p(v, 0)[1] + 20, num(v), GREY, size=14)
    for v in (1, 2, 3):
        s.text(p(0, v)[0] - 9, p(0, v)[1] + (20 if v == 1 else 5), num(v), GREY, at='end', size=14)
    a, b, c = p(-1, 1), p(2, 1), p(2, 3)
    x, y = p(1, 1)
    s.path(f'M{x - 40} {y - 28}H{x + 40}V{y + 28}H{x - 40}Z', '#fff', 'none', 1, .8)
    s.path(f'M{x - 40} {y - 28}H{x + 40}V{y + 28}H{x - 40}Z', stroke=INK, width=2, extra=f'stroke-dasharray="{DASH}"')
    s.arrow(*a, b[0] - 9, b[1], BLUE, 4)
    s.arrow(*b, c[0], c[1] + 9, BLUE, 4)
    for q, name, colour in ((a, f'({num(-1)}{t["sep"]} {num(1)})', BLUE), (b, f'({num(2)}{t["sep"]} {num(1)})', INK), (c, f'({num(2)}{t["sep"]} {num(3)})', BLUE)):
        s.dot(*q, colour, 7)
        s.text(q[0] + (-12 if q == a else 13), q[1] - 11, name, at='end' if q == a else 'start', bold=True)
    s.text(x, y - 38, t['room'], size=15)
    s.text(438, 268, t['first'], at='start', size=15)
    s.text(438, 176, t['second'], at='start', size=15)
    return s


def bubble(s, x, y, rx, ry, colour=BLUE, op=.12):
    s.add(f'<rect x="{x - rx}" y="{y - ry}" width="{2 * rx}" height="{2 * ry}" rx="26" fill="{colour}" fill-opacity="{op}" stroke="{INK}" stroke-width="1.8" stroke-dasharray="{DASH}"/>')


def lists(t, num):
    s = Sheet(700, 330)
    s.text(175, 28, t['cheap'], bold=True)
    s.text(525, 28, t['mixed'], bold=True)
    bubble(s, 175, 165, 135, 115)
    bubble(s, 113, 165, 58, 100)
    bubble(s, 175, 222, 120, 46)
    bubble(s, 113, 222, 42, 34)
    s.path('M74 57H153Q179 57 179 83V168H277Q303 168 303 194V248Q303 274 277 274H74Q48 274 48 248V83Q48 57 74 57Z', stroke=RED, width=2.2, extra=f'stroke-dasharray="{DASH}"')
    for x, y, name in ((113, 222, 'HH'), (237, 222, 'CH'), (113, 110, 'HC'), (237, 110, 'CC')):
        s.dot(x, y - 6, INK, 5)
        s.text(x, y + 17, name, bold=True)
    s.text(175, 310, t['none'], size=15)
    bubble(s, 525, 222, 130, 48)
    bubble(s, 463, 222, 46, 34)
    bubble(s, 525, 110, 130, 48, RED)
    bubble(s, 463, 110, 46, 34, RED)
    for x, y, name in ((463, 222, 'H0'), (587, 222, 'C0'), (463, 110, 'H1'), (587, 110, 'C1')):
        s.dot(x, y - 6, INK, 5)
        s.text(x, y + 17, name, bold=True)
    s.text(525, 53, t['on'], size=15)
    s.text(525, 289, t['off'], size=15)
    s.text(525, 310, t['cut'], size=15)
    return s


def short(t, num):
    s = Sheet(700, 320)
    x0, step, zero, unit = 110, 66, 240, 130
    for v in (0, 1):
        s.line(75, zero - unit * v, 660, zero - unit * v, PALE, 2, '2 6')
        s.text(62, zero - unit * v + 5, num(v), at='end', size=16)
    setting = alice(SHORT_LIST)
    for n in range(1, 9):
        x, h = x0 + step * (n - 1), setting(n)
        if n in SHORT_LIST:
            bracket(s, x, zero - unit * (TARGET - SHORT_LIST[n]), zero - unit * (TARGET + SHORT_LIST[n]), GREY, 38)
        rod(s, x, zero - unit * h, BLUE if h != SILENT else INK, 268, 10)
        s.text(x, 292, str(n), size=16)
    for k in range(3):
        s.dot(x0 + step * 8 - 20 + 13 * k, 268, INK, 2.5)
    s.text(x0 + 26, 62, t['gate_'], at='start', size=15)
    for k, line in enumerate(t['free']):
        s.text(341, 188 + 18 * k, line, size=14)
    s.line(314, 211, x0 + step * 3 + 1, 227, GREY, 1.2)
    s.text(62, 292, t['rod'], at='middle', size=15)
    s.text(20, 28, t['d'], at='start', bold=True)
    return s


def ceilings(t, num):
    s = Sheet(700, 370)
    zero, unit = 310, 44
    for x0, title, height in ((62, t['ceil'], lambda n: 1), (412, t['noceil'], lambda n: n)):
        s.text(x0 + 110, 28, title, bold=True, size=15)
        s.line(x0 - 20, zero, x0 + 262, zero, GREY, 1.5)
        for n in range(1, 6):
            x, h = x0 + 48 * (n - 1) + 6, height(n)
            bracket(s, x, zero - unit * (h - 1), zero - unit * (h + 1), BLUE if height(5) == 1 else RED, 30)
            rod(s, x, zero - unit * h, BLUE if height(5) == 1 else RED, zero, 8)
            s.text(x, zero + 24, num(h), size=16)
        for k in range(3):
            s.dot(x0 + 236 + 10 * k, zero + 19, INK, 2)
    s.line(42, zero - 2 * unit, 324, zero - 2 * unit, INK, 2.5)
    s.text(48, zero - 2 * unit - 12, t['m2'], at='start', size=15)
    return s


def rope(t, num):
    s = Sheet(700, 330)
    x0, step, zero, unit = 110, 62, 165, 118
    s.line(70, zero, 668, zero, GREY, 1.5)
    s.text(60, zero + 5, num(0), at='end', size=16)
    y = zero - unit * ROPE
    out = first_rod_out(ROPE)
    for n in range(1, 10):
        x = x0 + step * (n - 1)
        bracket(s, x, zero - unit * gate(n), zero + unit * gate(n), GREY, 34)
        s.text(x, 310, str(n), size=16, bold=n == out)
    s.line(70, y, 668, y, BLUE, 2)
    for n in range(1, 10):
        s.dot(x0 + step * (n - 1), y, BLUE if n < out else ORANGE, 6.5)
    s.text(60, y + 1, num(ROPE), at='end', size=16)
    s.text(62, 310, t['rod'], at='end', size=15)
    s.text(x0 + step * 6, 70, t['out'], bold=True)
    s.line(x0 + step * 6, 78, x0 + step * 6, y - 11, INK, 1.4)
    s.text(x0 + step * 2.5, 70, t['inside'], bold=True)
    s.text(668, y - 12, t['rope'], at='end', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    t = dict(t, sep=';' if lang == 'vi' else ',')
    for n, (picture, title) in enumerate(zip((organ, two, lists, short, ceilings, rope, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
