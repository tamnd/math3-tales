"""The six pictures of A1 11.6: the map, one push twice, the dough, the sixteen figures, the look from the side and the road."""
from math import cos, pi, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import TRUE

GREEN = '#4c8a57'
TEXT = {
    'en': dict(
        north='north, y', east='east, x', km='km', house='to the house, 10 km', home='observatory', first='page 1: (1, 1)', second='page 2: (0, 2)', lines='the two lines of the letter', one_line='(they look like one)',
        same='two looks from one house', side='one look from the side', one='the first line', before='the second line', push='the second line, pushed', run='The crossing runs away.', stay='The crossing hardly moves.',
        big='stretched the most, σ max', small='stretched the least, σ min', figures='sixteen figures', lost='can be lost', safe='safe', qr='QR', normal='normal equations', worst='κ =',
        mill='the mill', tower='church tower', third='the third line', box='the box', holes=('hole 1', 'hole 2'),
        road=[('Nearly parallel', 'two looks, one house'), ('A small residual', 'does not prove much'), ('κ', 'long stretch : short'),
              ('Figures lost', 'one for each zero of κ'), ('AᵀA squares κ', 'QR does not'), ('Look from the side', 'or change the units')],
        titles=['A map with the observatory, a slanted double line that looks like one, Oliver in a hole at (1, 1) and a cross at (0, 2)',
                'Two nearly parallel lines whose crossing moves far when one is pushed, beside two lines at a right angle whose crossing moves as little as the push',
                'Three round pieces of dough become a circle, an oval and a noodle, with the condition numbers 1, 3 and 20',
                'Rows of sixteen boxes. For kappa 1000 QR can lose 3 and the normal equations 6. For kappa 100,000,000 they can lose 8 and 16',
                'The map with a third line from the mill to the church tower. It crosses the double line at (0.5, 1.5), halfway between the two holes',
                'Six steps from nearly parallel lines to a look from the side']),
    'vi': dict(
        north='bắc, y', east='đông, x', km='km', house='tới nhà, 10 km', home='đài thiên văn', first='trang 1: (1; 1)', second='trang 2: (0; 2)', lines='hai đường ngắm trong thư', one_line='(trông như một)',
        same='hai lần ngắm từ một nhà', side='ngắm từ phía bên hông', one='đường thứ nhất', before='đường thứ hai', push='đường thứ hai, đã xê dịch', run='Giao điểm chạy mất.', stay='Giao điểm hầu như đứng yên.',
        big='phương giãn nhiều nhất, σ max', small='phương giãn ít nhất, σ min', figures='mười sáu chữ số', lost='có thể mất', safe='còn tin được', qr='QR', normal='phương trình chuẩn', worst='κ =',
        mill='cối xay', tower='tháp nhà thờ', third='đường thứ ba', box='cái hộp', holes=('hố 1', 'hố 2'),
        road=[('Gần như song song', 'hai lần ngắm, một nhà'), ('Phần dư nhỏ', 'chưa chứng tỏ gì nhiều'), ('κ', 'giãn nhiều nhất : giãn ít nhất'),
              ('Chữ số bị mất', 'κ thêm một số 0, mất một'), ('AᵀA bình phương κ', 'QR thì không'), ('Ngắm từ bên hông', 'hoặc đổi đơn vị')],
        titles=['Bản đồ có đài thiên văn, một đường xiên gồm hai đường trông như một, Oliver đứng trong hố ở (1; 1) và dấu chéo ở (0; 2)',
                'Hai đường gần song song có giao điểm chạy xa khi một đường xê dịch, bên cạnh hai đường vuông góc có giao điểm chỉ dời đúng bằng khoảng xê dịch',
                'Ba miếng bột tròn biến thành hình tròn, hình bầu dục và sợi mì, với số điều kiện 1, 3 và 20',
                'Các hàng mười sáu ô. Với kappa 1000, QR có thể mất 3 và phương trình chuẩn mất 6. Với kappa 100 000 000 thì mất 8 và 16',
                'Bản đồ có thêm đường thứ ba từ cối xay tới tháp nhà thờ. Đường này cắt đường đôi ở (0,5; 1,5), chính giữa hai cái hố',
                'Sáu bước từ hai đường gần song song tới một lần ngắm từ bên hông']),
}


def land(t, west=-2, height=450):
    """The map: kilometres to the east and to the north of the observatory, with the two sight lines."""
    s, u, x0, y0 = Sheet(700, height), 105, 290, height - 70

    def p(x, y):
        return x0 + x * u, y0 - y * u
    for k in range(west, 4):
        s.line(*p(k, 0), *p(k, 3.2), '#ddd', 1)
        s.text(p(k, 0)[0], y0 + 22, str(k).replace('-', '−'), size=14)
    for k in range(4):
        s.line(*p(west, k), *p(3.2, k), '#ddd', 1)
        if k:
            s.text(p(west, k)[0] - 10, y0 - k * u + 5, k, at='end', size=14)
    s.arrow(*p(west, 0), *p(3.45, 0), GREY, 1.5, head=8)
    s.arrow(*p(0, 0), *p(0, 3.4), GREY, 1.5, head=8)
    s.text(690, y0 - 12, f"{t['east']} ({t['km']})", at='end', size=14)
    s.text(p(0, 3.4)[0] + 10, p(0, 3.4)[1] + 6, f"{t['north']} ({t['km']})", at='start', size=14)
    s.line(*p(-1.1, 3.1), *p(2.3, -.3), BLUE, 3)
    # the observatory
    s.path(f'M{x0 - 15} {y0 - 14}A15 15 0 0 1 {x0 + 15} {y0 - 14}Z', fill='#8fb0c9', stroke=INK, width=1.5)
    s.rect(x0 - 15, y0 - 14, 30, 14, '#d9cfb8', INK, 1.5)
    s.text(x0 - 6, y0 + 44, t['home'], size=14)
    return s, p


def lines(s, p, t):
    x, y = p(1.62, .62)
    s.text(x, y, t['lines'], BLUE, 'start', size=14)
    s.text(x, y + 18, t['one_line'], BLUE, 'start', size=14)


def hole(s, x, y):
    s.ring(x, y, 17, 6, INK, 2, '')
    s.path(f'M{x - 17} {y}A17 6 0 0 0 {x + 17} {y}A17 6 0 0 0 {x - 17} {y}Z', fill='#5b4030')


def letter(t, num):
    s, p = land(t)
    s.arrow(*p(-1.1, 3.1), *p(-1.4, 3.4), BLUE, 3)
    s.text(p(-1.26, 3.4)[0], p(0, 3.4)[1] + 5, t['house'], BLUE, 'start', size=14)
    lines(s, p, t)
    x, y = p(1, 1)
    hole(s, x, y)
    s.add(kit.person('oliver', x, y + 3, .42, 1))
    s.text(x + 32, y - 8, t['first'], at='start', bold=True)
    x2, y2 = p(0, 2)
    for d in (-1, 1):
        s.line(x2 - 9, y2 - 9 * d, x2 + 9, y2 + 9 * d, ORANGE, 4)
    s.text(x2 - 20, y2 + 24, t['second'], ORANGE, 'end', bold=True)
    # the way of the cake, beside the line
    k = 26
    s.arrow(x + k - 14, y - k - 40 + 14, x2 + k + 14, y2 - k + 14, ORANGE, 2.2, '6 4')
    s.text((x + x2) / 2 + k + 22, (y + y2) / 2 - k - 4, f'{num(1.4)} km', ORANGE, 'start', bold=True)
    return s


def pushes(t, num):
    s = Sheet(700, 330)
    for x0, turn, words, end in ((110, 6, t['same'], t['run']), (525, 90, t['side'], t['stay'])):
        base, y0, d = radians(20), 185, 14
        a, b = (cos(base), -sin(base)), (cos(base + radians(turn)), -sin(base + radians(turn)))
        n = (-b[1], b[0])                                            # across the second line, downwards to the right
        px, py = (x0, y0) if turn == 6 else (x0, y0 - 20)
        run = d / (a[0] * n[0] + a[1] * n[1])                       # along the first line to the pushed one
        lo, hi = (-95, 230) if turn == 6 else (-100, 100)
        s.line(px + lo * a[0], py + lo * a[1], px + hi * a[0], py + hi * a[1], INK, 2.5)
        s.line(px + lo * b[0], py + lo * b[1], px + hi * b[0], py + hi * b[1], BLUE, 2.5)
        q = (px + d * n[0], py + d * n[1])
        s.line(q[0] + lo * b[0], q[1] + lo * b[1], q[0] + hi * b[0], q[1] + hi * b[1], ORANGE, 2.5, '8 5')
        s.dot(px, py, BLUE, 7)
        s.dot(px + run * a[0], py + run * a[1], ORANGE, 7)
        s.text(175 if turn == 6 else 525, 24, words, bold=True)
        s.text(175 if turn == 6 else 525, 285, end)
    for x, c, dash, words in ((24, INK, '', t['one']), (200, BLUE, '', t['before']), (440, ORANGE, '8 5', t['push'])):
        s.line(x, 314, x + 36, 314, c, 2.5, dash)
        s.text(x + 44, 319, words, at='start', size=14)
    return s


def dough(t, num):
    s, r = Sheet(700, 390), 42
    v = cos(pi / 4)
    for i, (big, small, k) in enumerate(((r, r, 1), (72, 24, 3), (110, 5.5, 20))):
        x = 120 + i * 230
        for y, a, b in ((62, r, r), (238, big, small)):
            s.add(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{SAND}" stroke="{INK}" stroke-width="1.5" transform="rotate(-45 {x} {y})"/>')
            s.arrow(x, y, x + a * v, y - a * v, BLUE, 3, head=9)
            s.arrow(x, y, x - b * v, y - b * v, ORANGE, 3, head=9 if b > 9 else 4)
        s.arrow(x, 116, x, 150, GREY, 2.5)
        s.text(x, 344, f'κ = {k}', bold=True, size=18)
    for x, c, words in ((70, BLUE, t['big']), (390, ORANGE, t['small'])):
        s.line(x, 374, x + 30, 374, c, 3.5)
        s.text(x + 38, 379, words, at='start', size=14)
    return s


def figures(t, num):
    s, x0, w = Sheet(700, 270), 262, 26
    s.text(x0 + 8 * w, 22, t['figures'], bold=True)
    rows = (('1,000' if t is TEXT['en'] else '1000', t['qr'], 3), ('', t['normal'], 6), ('100,000,000' if t is TEXT['en'] else '100 000 000', t['qr'], 8), ('', t['normal'], 16))
    for i, (kappa, way, lost) in enumerate(rows):
        y = 38 + i * 44 + (14 if i > 1 else 0)
        if kappa:
            s.text(12, y + 40, f"{t['worst']} {kappa}", at='start', bold=True, size=15)
        s.text(x0 - 10, y + 20, way, at='end', size=14)
        for j in range(16):
            s.rect(x0 + j * w, y, w - 3, 28, ORANGE if j >= 16 - lost else BLUE, r=2, opacity=.8 if j >= 16 - lost else .35)
    for x, c, o, words in ((262, BLUE, .35, t['safe']), (450, ORANGE, .8, t['lost'])):
        s.rect(x, 240, 22, 18, c, r=2, opacity=o)
        s.text(x + 30, 255, words, at='start', size=14)
    return s


def side(t, num):
    s, p = land(t)
    s.line(*p(-1, 0), *p(2, 3), GREEN, 3)
    s.text(*p(1.42, 2.28), t['third'], GREEN, 'start', bold=True)
    x, y = p(-1, 0)
    # the mill with its sails
    s.poly([(x - 13, y), (x - 9, y - 30), (x + 9, y - 30), (x + 13, y)], '#d9cfb8', INK, 1.5)
    for d in (-1, 1):
        s.line(x - 17, y - 32 - 17 * d, x + 17, y - 32 + 17 * d, INK, 2.5)
    s.text(x - 24, y - 26, t['mill'], at='end', size=14)
    x, y = p(1.8, 2.8)
    s.rect(x - 9, y - 22, 18, 36, '#d9cfb8', INK, 1.5)
    s.poly([(x - 11, y - 22), (x, y - 46), (x + 11, y - 22)], '#a05a48', INK, 1.5)
    s.text(x + 20, y + 8, t['tower'], at='start', size=14)
    for (a, b), words, at, dx in (((1, 1), t['holes'][0], 'start', 24), ((0, 2), t['holes'][1], 'end', -24)):
        x, y = p(a, b)
        hole(s, x, y)
        s.text(x + dx, y + (5 if dx > 0 else 14), words, at=at, size=14)
    x, y = p(float(TRUE[0]), float(TRUE[1]))
    s.rect(x - 10, y - 8, 20, 16, ORANGE, INK, 2, r=2)
    s.text(x + 22, y + 5, t['box'] + (' (0.5, 1.5)' if t is TEXT['en'] else ' (0,5; 1,5)'), ORANGE, 'start', bold=True)
    lines(s, p, t)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = [letter, pushes, dough, figures, side, road]
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
