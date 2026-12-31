"""The six pictures of P1 6.2, drawn from the lamps and the candle in sums.py."""
from fractions import Fraction as F

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import candle, lit

GREEN, WALL, FLAME = '#398d76', '#eef2ea', '#f2c14e'
TEXT = {
    'en': dict(
        old='12 months old', new='new', months='months', lamps='lamps that still burn', left='301 at 12 months', half='half: 6.9 months', mean='mean: 10 months, 368 left',
        whole='the whole curve', cut='the first year is gone', rest='the rest, made 1000 high', again='it is the same curve', more='months from now',
        two='chance of two more', age='age, in hours or months', candle='candle', lamp='lamp', dead='the candle has burned out',
        door='lamp over the door', stairs='lamp on the stairs', pair='both', chance='chance that it still burns',
        road=[('1000 lamps', 'the same danger at each age'), ('Ask more often', 'the limit e to the minus t/10'), ('Rate and mean', '1/10 and 10 months'),
              ('The birthday', 'the age cancels'), ('Only one law', 'half a month: a square root'), ('Two lamps', 'the rates add')],
        titles=['A door in a wall. Over the door hangs a burning lamp, and beside it stands a cake with one candle. At the right a new lamp in an open box',
                'A curve falls from 1000 at month 0 to 50 at month 30. At 6.9 months it is at 500, at 10 months at 368, at 12 months at 301',
                'On the left the curve with its first year crossed out. On the right the rest of it, made taller, is equal to the whole curve',
                'A flat line at 0.82 for the lamp. The line of the candle is at 1 until age 6, falls to one half at age 8 and to 0 at age 10',
                'Three falling curves. The lamp on the stairs falls faster than the lamp over the door, and the curve for both falls fastest',
                'Six steps: a thousand lamps, ask more often, rate and mean, the birthday, only one law, two lamps']),
    'vi': dict(
        old='12 tháng tuổi', new='đèn mới', months='tháng', lamps='số đèn còn cháy', left='12 tháng: còn 301', half='một nửa: 6,9 tháng', mean='kỳ vọng: 10 tháng, còn 368',
        whole='cả đường cong', cut='bỏ năm đầu', rest='phần còn lại, kéo cao lên 1000', again='vẫn là đường cong ấy', more='tháng, kể từ bây giờ',
        two='xác suất cháy thêm hai', age='tuổi, tính bằng giờ hoặc tháng', candle='nến', lamp='đèn', dead='nến đã cháy hết',
        door='đèn trên cửa', stairs='đèn cầu thang', pair='cả hai', chance='xác suất còn cháy',
        road=[('1000 ngọn đèn', 'mối nguy không theo tuổi'), ('Xem dày hơn', 'giới hạn là e mũ trừ t/10'), ('Tốc độ và kỳ vọng', '1/10 và 10 tháng'),
              ('Ngày sinh nhật', 'tuổi triệt tiêu'), ('Chỉ một phân phối', 'nửa tháng: lấy căn bậc hai'), ('Hai ngọn đèn', 'hai tốc độ cộng lại')],
        titles=['Một cánh cửa trên tường. Phía trên treo ngọn đèn đang cháy, bên cạnh có chiếc bánh cắm một ngọn nến. Bên phải là chiếc đèn mới trong hộp mở',
                'Đường cong đi từ 1000 ở tháng 0 xuống 50 ở tháng 30. Ở 6,9 tháng là 500, ở 10 tháng là 368, ở 12 tháng là 301',
                'Bên trái là đường cong với năm đầu bị gạch bỏ. Bên phải, phần còn lại được kéo cao lên và trùng với cả đường cong',
                'Đường ngang ở mức 0,82 của đèn. Đường của nến ở mức 1 đến tuổi 6, xuống một nửa ở tuổi 8 và xuống 0 ở tuổi 10',
                'Ba đường cong đi xuống. Đèn cầu thang xuống nhanh hơn đèn trên cửa, còn đường của cả hai xuống nhanh nhất',
                'Sáu bước: một nghìn ngọn đèn, xem dày hơn, tốc độ và kỳ vọng, ngày sinh nhật, chỉ một phân phối, hai ngọn đèn']),
}


def lamp(s, x, y, on=True, k=1.0):
    """A lamp that hangs with its hook at (x, y)."""
    s.add(f'<g transform="translate({x} {y}) scale({k})">' + ('<circle cx="0" cy="44" r="52" fill="#f8e7b0" opacity=".7"/>' if on else '')
          + f'<path d="M0 0V12M-13 20L0 10L13 20Z" fill="{INK}" stroke="{INK}" stroke-width="2.5"/><path d="M-16 20H16L20 64H-20Z" fill="#fff" fill-opacity=".85" stroke="{INK}" stroke-width="2.5"/>'
          + f'<rect x="-22" y="64" width="44" height="9" rx="2" fill="{INK}"/>' + (f'<path d="M0 32C9 44 9 56 0 60C-9 56 -9 44 0 32Z" fill="{ORANGE}"/>' if on else f'<path d="M0 52V62" stroke="{INK}" stroke-width="3"/>') + '</g>')


def door(t, num):
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, WALL)
    s.rect(0, 278, 700, 22, SAND)
    s.rect(82, 122, 104, 156, '#7a5a3e', INK, 2, 4)
    s.dot(170, 206, FLAME, 5)
    lamp(s, 134, 22)
    s.text(204, 74, t['old'], at='start', bold=True)
    s.rect(250, 226, 130, 9, '#8a6a4a')
    for x in (262, 362):
        s.rect(x, 235, 8, 43, '#8a6a4a')
    s.rect(276, 188, 78, 38, '#f7e3d2', INK, 2, 5)
    s.path('M276 200q9 10 19 0t20 0t20 0t19 0V190H276Z', '#fff', INK, 1.5)
    s.rect(312, 164, 6, 24, BLUE)
    s.path('M315 150c5 6 4 12 0 13c-4 -1 -5 -7 0 -13z', ORANGE)
    s.add(kit.person('oliver', 440, 278, 1.05, -1), kit.person(('clara', dict(coat='#4f6d7a', hair='#5c4a42')), 224, 278, .95, 1))
    lamp(s, 590, 128, False)
    s.rect(532, 200, 116, 78, '#c9a36b', INK, 2, 3)
    s.poly([(532, 200), (506, 180), (510, 172), (548, 200)], '#b98f55', INK, 2)
    s.poly([(648, 200), (674, 180), (670, 172), (632, 200)], '#b98f55', INK, 2)
    s.text(590, 246, t['new'], bold=True)
    return s


def axes(s, x0, y0, u, high, xs, name_x, name_y, ys, num, step=None):
    for v in ys:
        s.line(x0, y0 - v * high, x0 + xs[-1] * u, y0 - v * high, PALE if v else GREY, 1.5)
        s.text(x0 - 10, y0 - v * high + 5, step(v) if step else num(v), at='end', size=14)
    for v in xs:
        s.line(x0 + v * u, y0, x0 + v * u, y0 + 5, GREY, 1.5)
        s.text(x0 + v * u, y0 + 22, v, size=14)
    s.line(x0, y0, x0, y0 - high - 10, GREY, 1.5)
    s.text(x0 + xs[-1] * u, y0 + 42, name_x, at='end', size=14)
    if name_y:
        s.text(x0 - 8, y0 - high - 20, name_y, at='start', size=15, bold=True)
    return lambda a, b: (x0 + a * u, y0 - b * high)


def curve(s, p, g, a, b, colour, width=3.5):
    s.curve([p(a + (b - a) * k / 120, g(a + (b - a) * k / 120)) for k in range(121)], colour, width)


def thousand(t, num):
    s = Sheet(700, 330)
    p = axes(s, 90, 270, 18.5, 210, (0, 6, 12, 18, 24, 30), t['months'], t['lamps'], (0, .25, .5, .75, 1), num, lambda v: int(1000 * v))
    curve(s, p, lit, 0, 30, BLUE)
    for m, word, dy in ((6.93, 'half', -14), (10, 'mean', -14), (12, 'left', 0)):
        x, y = p(m, lit(m))
        s.line(x, y, x, p(0, 0)[1], ORANGE, 1.5, '4 4')
        s.dot(x, y, ORANGE)
        s.text(x + 12, y + dy + 2, t[word], at='start', size=15)
    return s


def birthday(t, num):
    s = Sheet(700, 330)
    p = axes(s, 62, 260, 10, 190, (0, 12, 24, 30), t['months'], None, (0, .5, 1), num, lambda v: int(1000 * v))
    s.rect(*p(0, 1), 12 * 10, 190, GREY, opacity=.18)
    s.poly([p(12, 0)] + [p(12 + k * .3, lit(12 + k * .3)) for k in range(61)] + [p(30, 0)], ORANGE, opacity=.35)
    curve(s, p, lit, 0, 12, GREY, 2.5)
    curve(s, p, lit, 12, 30, ORANGE)
    s.dot(*p(12, lit(12)), ORANGE)
    s.text(p(12, 0)[0] + 10, p(0, lit(12))[1] - 12, '301', at='start', bold=True)
    s.text(62, 30, t['whole'], at='start', bold=True)
    s.text(p(13, 0)[0], 92, t['cut'], at='start', size=15)
    s.line(p(13, 0)[0] - 4, 88, p(8, 0)[0], 104, INK, 1.2)
    s.arrow(376, 160, 430, 160, INK, 3)
    p = axes(s, 486, 260, 10, 190, (0, 6, 12, 18), t['more'], None, (0, .5, 1), num, lambda v: int(1000 * v))
    s.poly([p(0, 0)] + [p(k * .3, lit(k * .3)) for k in range(61)] + [p(18, 0)], ORANGE, opacity=.35)
    curve(s, p, lit, 0, 18, ORANGE)
    s.text(676, 30, t['rest'], at='end', bold=True)
    s.dot(*p(6, lit(6)), INK, 5)
    s.text(p(6, 0)[0] + 10, p(0, lit(6))[1] - 8, '549', at='start', bold=True)
    s.text(676, 92, t['again'], at='end', size=15)
    return s


def ages(t, num):
    s = Sheet(700, 310)
    p = axes(s, 80, 240, 46, 170, (0, 2, 4, 6, 8, 10, 12), t['age'], t['two'], (0, .5, 1), num)
    s.line(*p(0, lit(2)), *p(12, lit(2)), BLUE, 3.5)
    s.curve([p(k / 100, float(candle(F(k, 100), 2))) for k in range(0, 1000, 5)] + [p(10, 0)], ORANGE, 3.5)
    for a in (0, 6, 8, 9):
        s.dot(*p(a, float(candle(F(a), 2))), ORANGE)
        s.dot(*p(a, lit(2)), BLUE, 5)
    s.text(p(8, 0)[0] + 14, p(0, .5)[1] - 4, '1/2', at='start', bold=True)
    s.text(p(9, 0)[0] + 14, p(0, 1 / 3)[1] - 2, '1/3', at='start', bold=True)
    s.text(p(5, 0)[0], p(0, 1)[1] - 10, t['candle'], size=16, bold=True)
    s.text(p(12, 0)[0], p(0, lit(2))[1] - 12, f"{t['lamp']}: {num(lit(2), 2)}", at='end', size=16, bold=True)
    return s


def pair(t, num):
    s = Sheet(700, 330)
    p = axes(s, 80, 270, 48, 210, (0, 3, 6, 9, 12), t['months'], t['chance'], (0, .25, .5, .75, 1), num)
    s.line(*p(3, 0), *p(3, lit(3)), GREY, 1.5, '4 4')
    for rate, colour, name, at, dy in ((.1, BLUE, 'door', 7.2, -14), (.2, GREEN, 'stairs', 7.2, -14), (.3, ORANGE, 'pair', 5.4, 34)):
        curve(s, p, lambda v, rate=rate: lit(v, rate), 0, 12, colour)
        s.dot(*p(3, lit(3, rate)), colour)
        s.text(p(3, 0)[0] + (10 if rate < .3 else -10), p(0, lit(3, rate))[1] + (-6 if rate < .3 else 20), num(lit(3, rate), 3), at='start' if rate < .3 else 'end', size=14, bold=True)
        s.text(p(at, 0)[0], p(0, lit(at, rate))[1] + dy, t[name], at='start' if rate < .3 else 'end', size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'], w=208)
    return s


def draw(lang, t, num):
    for n, (make, title) in enumerate(zip((door, thousand, birthday, ages, pair, road), t['titles'], strict=True), 1):
        make(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
