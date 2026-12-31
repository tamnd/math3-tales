"""Pictures of the tale "When Are Two Curves Nearly One?"."""
from math import comb, cos, exp, pi, sin, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import below, stair

TEXT = {
    'en': dict(stair='stair', ramp='ramp', harbour='harbour', market='market', glide='The hand glides', jump='The hand jumps', atmost='chance of at most x', x='x, part of the round',
               half='1/2', half4='1/4', half34='3/4', open='chance that he is open', clock='clock', days=['day 1', 'day 2', 'day 3', 'day 10'], ok='punctual: 1', no='late days: 0', nine='9:00', ten='10:00', before='8:30', halfpast='9:30',
               mark=['mark at 4/10', 'mark at 5/10'], m='m', tenth='1/10', box='the stair is caught here', coins='{} coins', mean='mean number of buns', true='true scale', glass='enlarged {} times', guests='{} customers',
               road=[('Two clocks', 'marks or no marks'), ('At most x', 'a stair and a ramp'), ('The late baker', 'do not ask at a jump'),
                     ('Nine chalk marks', 'one gap for all places'), ('4, 16, 64 coins', 'half the middle step'), ('Magnifying glass', 'the errors are a hill')],
               titles=['A stair and a ramp between the harbour and the market, with a donkey and the market master', 'Two clock faces, one with twelve marks', 'The distribution functions of the two clocks',
                       'The steps of the baker on days 1, 2, 3 and 10 and of a punctual baker', 'The stair between two chalk marks on the ramp', 'The stairs of 4, 16 and 64 coins beside the normal ramp',
                       'The law of the mean number of buns on the true scale and enlarged', 'The road of this tale']),
    'vi': dict(stair='cầu thang', ramp='dốc', harbour='bến cảng', market='chợ', glide='Kim trôi', jump='Kim nhảy', atmost='xác suất chưa đi quá x', x='x, tính theo phần vòng',
               half='1/2', half4='1/4', half34='3/4', open='xác suất đã mở', clock='giờ', days=['ngày 1', 'ngày 2', 'ngày 3', 'ngày 10'], ok='người đúng giờ: 1', no='ngày trễ: 0', nine='9 giờ', ten='10 giờ', before='8 giờ 30', halfpast='9 giờ 30',
               mark=['vạch 4/10', 'vạch 5/10'], m='m', tenth='1/10', box='cầu thang bị kẹp ở đây', coins='{} đồng xu', mean='số bánh trung bình', true='tỉ lệ thật', glass='phóng to {} lần', guests='{} khách',
               road=[('Hai chiếc đồng hồ', 'có vạch, không vạch'), ('Không quá x', 'cầu thang và dốc'), ('Bác thợ bánh trễ', 'chỗ nhảy thì bỏ qua'),
                     ('Chín vạch phấn', 'một số cho mọi chỗ'), ('4, 16, 64 đồng xu', 'nửa bậc ở giữa'), ('Chiếc kính lúp', 'sai số thành đồi')],
               titles=['Cầu thang và con dốc giữa bến cảng và chợ, có con lừa và ông quản chợ', 'Hai mặt đồng hồ, một chiếc có mười hai vạch', 'Hàm phân phối của hai chiếc đồng hồ',
                       'Các bậc của bác thợ bánh vào ngày 1, 2, 3, 10 và của người đúng giờ', 'Cầu thang giữa hai vạch phấn trên dốc', 'Cầu thang của 4, 16 và 64 đồng xu bên cạnh con dốc chuẩn',
                       'Phân phối của số bánh trung bình theo tỉ lệ thật và sau khi phóng to', 'Con đường của câu chuyện này']),
}
STONE, SEA, FUR = '#d9d2c3', '#cfe3ec', '#a39b90'


def master(x, y, s=1.0, look=1):
    """The market master, with the chalk behind his ear."""
    man = kit.person(('edmund', dict(coat='#6d5a43', hair='#4a4038', h=134)), x, y, s, look)
    chalk = f'<g transform="translate({x} {y}) scale({s * look} {s})"><line x1="-15" y1="-120" x2="0" y2="-128" stroke="#8a8a8a" stroke-width="5" stroke-linecap="round"/><line x1="-15" y1="-120" x2="0" y2="-128" stroke="#fff" stroke-width="3" stroke-linecap="round"/></g>'
    return man + chalk


def donkey(x, y, turn, s=1.0):
    """A donkey with a round cheese on its back and its nose near the ground, its feet at (x, y)."""
    legs = ''.join(f'<line x1="{dx}" y1="-30" x2="{dx + 2}" y2="0" stroke="{FUR}" stroke-width="7" stroke-linecap="round"/>' for dx in (-28, -18, 18, 28))
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({s})">{legs}<path d="M-36 -44q-14 8 -12 24" fill="none" stroke="{INK}" stroke-width="3"/>'
            f'<ellipse cx="0" cy="-42" rx="38" ry="18" fill="{FUR}"/><path d="M26 -50L56 -30" stroke="{FUR}" stroke-width="17" stroke-linecap="round"/>'
            f'<ellipse cx="62" cy="-20" rx="9" ry="16" fill="{FUR}" transform="rotate(-24 62 -20)"/><ellipse cx="67" cy="-9" rx="7" ry="6" fill="#ded7cb"/>'
            f'<path d="M50 -38L42 -62M56 -36L54 -62" stroke="{FUR}" stroke-width="6" stroke-linecap="round"/><circle cx="60" cy="-25" r="2.2" fill="{INK}"/>'
            f'<rect x="-22" y="-76" width="40" height="18" rx="4" fill="#f2c14e" stroke="{INK}" stroke-width="2"/></g>')


def ways(t, num):
    s = Sheet(700, 330)
    s.rect(0, 286, 700, 44, SEA)
    x0, y0, x1, y1, n = 130, 280, 570, 90, 20
    dx, dy = (x1 - x0) / n, (y0 - y1) / n
    s.poly([(x0, y0 + 22), (x0, y0), (x1, y1), (690, y1), (690, y0 + 22)], '#eee6d6')
    steps = [(x0, y0)]
    for k in range(n):
        steps += [(x0 + k * dx, y0 - (k + 1) * dy), (x0 + (k + 1) * dx, y0 - (k + 1) * dy)]
    s.poly([*steps, (x1, y0 + 22), (x0, y0 + 22)], STONE, opacity=.55)
    s.curve(steps, BLUE, 2.5)
    s.line(x0, y0, x1, y1, ORANGE, 3)
    s.line(x1, y1, 690, y1, INK, 2.5)
    s.line(20, y0, x0, y0, INK, 2.5)
    for x, y in ((x0, y0), (x1, y1)):
        s.line(x, y, x, y - 44, INK, 5)
    s.text(70, 306, t['harbour'], bold=True)
    s.text(636, 120, t['market'], bold=True)
    s.text(300, 176, t['stair'], bold=True)
    s.arrow(300, 184, 316, 192, BLUE, 2, head=8)
    s.text(452, 222, t['ramp'], bold=True)
    s.arrow(446, 206, 408, 164, ORANGE, 2, head=8)
    s.add(master(70, 280, .95), donkey(486, 126.3, -23.4, .9))
    return s


def clocks(t, num):
    s = Sheet(700, 300)
    for cx, name, marks in ((180, 'glide', 0), (520, 'jump', 12)):
        cy, r = 158, 104
        s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{SAND}" stroke="{INK}" stroke-width="3"/>')
        s.text(cx, 32, t[name], bold=True)
        if marks:
            for k in range(marks):
                a = 2 * pi * k / marks
                s.line(cx + (r - 16) * sin(a), cy - (r - 16) * cos(a), cx + (r - 4) * sin(a), cy - (r - 4) * cos(a), BLUE, 4)
        else:
            s.ring(cx, cy, r - 10, colour=ORANGE, width=7, dash='')
        a = 2 * pi * (.29 if not marks else 4 / 12)
        s.line(cx, cy, cx + (r - 22) * sin(a), cy - (r - 22) * cos(a), INK, 5)
        s.dot(cx, cy, INK, 7)
    return s


def functions(t, num):
    s = Sheet(700, 340)
    x0, y0, w, h = 110, 280, 480, 220
    for k, name in ((.25, 'half4'), (.5, 'half'), (.75, 'half34'), (1, None)):
        s.line(x0 + k * w, y0, x0 + k * w, y0 - h, PALE, 1)
        s.line(x0, y0 - k * h, x0 + w, y0 - k * h, PALE, 1)
        s.text(x0 + k * w, y0 + 21, t[name] if name else '1', size=15)
        s.text(x0 - 12, y0 - k * h + 5, t[name] if name else '1', at='end', size=15)
    s.text(x0 - 12, y0 + 21, '0', at='end', size=15)
    s.arrow(x0, y0, x0 + w + 40, y0, GREY, 1.5, head=8)
    s.arrow(x0, y0, x0, y0 - h - 26, GREY, 1.5, head=8)
    pts = [(x0, y0)]
    for k in range(12):
        pts += [(x0 + k / 12 * w, y0 - (k + 1) / 12 * h), (x0 + (k + 1) / 12 * w, y0 - (k + 1) / 12 * h)]
    s.curve(pts, BLUE, 3)
    s.line(x0, y0, x0 + w, y0 - h, ORANGE, 3)
    s.text(x0 + 10, y0 - h - 22, t['atmost'], at='start', size=15)
    s.text(x0 + w / 2, y0 + 46, t['x'], size=15)
    s.text(x0 + 180, y0 - 146, t['jump'], bold=True)
    s.text(x0 + 330, y0 - 90, t['glide'], bold=True)
    return s


def late(t, num):
    s = Sheet(700, 320)
    x0, y0, w, h = 190, 246, 400, 150          # x0 is nine o'clock and w is one hour
    s.line(40, y0, 670, y0, GREY, 1.5)
    s.line(40, y0 - h, 670, y0 - h, PALE, 1.5)
    s.text(30, y0 + 5, '0', at='end', size=15)
    s.text(30, y0 - h + 5, '1', at='end', size=15)
    for day, words, shade in zip((1, 2, 3, 10), t['days'], (.35, .5, .7, 1), strict=True):
        x = x0 + w / day
        s.add(f'<polyline points="{x:.1f},{y0} {x:.1f},{y0 - h} 664,{y0 - h}" fill="none" stroke="{BLUE}" stroke-opacity="{shade}" stroke-width="3"/>')
        s.text(x, y0 - h - (12 if day < 10 else 12), words, size=15)
    s.curve([(44, y0), (x0, y0), (x0, y0 - h), (664, y0 - h)], ORANGE, 3)
    for day in (1, 2, 3, 10):
        x = x0 + w / day
        s.dot(x, y0 - h, BLUE, 4)
        s.add(f'<circle cx="{x:.1f}" cy="{y0}" r="4" fill="#fff" stroke="{BLUE}" stroke-width="2"/>')
    s.dot(x0, y0 - h, ORANGE, 7)
    s.dot(x0, y0, BLUE, 7)
    s.text(x0 - 12, y0 - h + 24, t['ok'], ORANGE, at='end', bold=True, size=15)
    s.text(x0 - 12, y0 - 12, t['no'], BLUE, at='end', bold=True, size=15)
    for x, name in ((-.5, 'before'), (0, 'nine'), (.5, 'halfpast'), (1, 'ten')):
        if x0 + x * w > 0:
            s.line(x0 + x * w, y0, x0 + x * w, y0 + 7, INK, 1.5)
        s.text(max(x0 + x * w, 46), y0 + 26, t[name], size=15)
    s.text(40, 32, t['open'], at='start', size=15)
    s.text(660, y0 + 52, t['clock'], at='end', size=15)
    return s


def caught(t, num):
    s = Sheet(700, 380)
    xa, xb, ya, yb, m = 210, 500, 262, 142, 46
    s.rect(xa, yb - m, xb - xa, ya + m - (yb - m), ORANGE, opacity=.13)
    for x, y, words in ((xa, ya, t['mark'][0]), (xb, yb, t['mark'][1])):
        s.line(x, 40, x, 334, GREY, 1.5, '6 5')
        s.text(x, 356, words, size=15)
        s.dot(x, y, ORANGE, 6)
    s.line(xa - 120, ya + 120 * 120 / 290, xb + 120, yb - 120 * 120 / 290, ORANGE, 3)
    points = [(xa - 120, ya + 60), (xa - 50, ya + 60), (xa - 50, ya + 18), (xa + 60, ya + 18), (xa + 60, ya - 52), (xa + 170, ya - 52), (xa + 170, yb - 22), (xb + 60, yb - 22), (xb + 60, yb - 62), (xb + 120, yb - 62)]
    s.curve(points, BLUE, 3)
    for y in (yb - m, yb, ya, ya + m):
        s.line(xa if y == ya else xb, y, xb + 132, y, GREY, 1, '3 4')
    s.size(xb + 138, yb, xb + 138, yb - m, t['m'])
    s.size(xb + 138, ya, xb + 138, yb, t['tenth'])
    s.size(xb + 138, ya + m, xb + 138, ya, t['m'])
    s.text((xa + xb) / 2, 74, t['box'], size=15, bold=True)
    s.text(xa - 96, ya + 82, t['stair'], size=15)
    s.text(xa - 90, ya + 22, t['ramp'], size=15)
    return s


def coins(t, num):
    s = Sheet(700, 300)
    y0, h, u = 240, 180, 32
    for i, n in enumerate((4, 16, 64)):
        cx = 120 + 230 * i
        s.line(cx - 100, y0, cx + 100, y0, GREY, 1.5)
        s.line(cx - 100, y0 - h, cx + 100, y0 - h, PALE, 1.5)
        pts = [(cx - 100, y0)]
        for x, a, b in stair(n):
            if abs(x) <= 3.1:
                pts += [(cx + x * u, y0 - a * h), (cx + x * u, y0 - b * h)]
        pts.append((cx + 100, pts[-1][1]))
        s.curve(pts, BLUE, 2.5)
        s.curve([(cx + x / 10 * u, y0 - below(x / 10) * h) for x in range(-31, 32)], ORANGE, 2.5)
        for x in range(-3, 4):
            s.line(cx + x * u, y0, cx + x * u, y0 + 5, INK, 1.5)
            s.text(cx + x * u, y0 + 22, num(x), size=14)
        s.text(cx, 32, t['coins'].format(n), bold=True)
        g = comb(n, n // 2) / 2 ** (n + 1)
        s.line(cx + 7, y0 - h / 2, cx + 7, y0 - (.5 + g) * h, INK, 5)
        s.text(cx + 16, y0 - h / 2 + 18, num(g, 4), at='start', size=15, bold=True)
    s.text(12, y0 - h - 8, '1', at='start', size=14)
    return s


def glass(t, num):
    s = Sheet(700, 430)
    u = 21                                      # pixels for one bun on the true scale
    for i, n in enumerate((25, 100, 400)):
        cx, r = 125 + 225 * i, int(sqrt(n))
        s.text(cx, 30, t['guests'].format(n), bold=True)
        for y0, big, top, colour in ((206, 1, 8 * r, BLUE), (376, r, 104, ORANGE)):
            wide = sqrt(2.4 / n) * big * u
            s.poly([(cx - 3.2 * wide, y0)] + [(cx + x / 20 * wide, y0 - top * exp(-(x / 20) ** 2 / 2)) for x in range(-64, 65)] + [(cx + 3.2 * wide, y0)], colour, opacity=.75)
            s.line(cx - 104, y0, cx + 104, y0, INK, 2)
            for k in (-1, 0, 1):
                step = 1 if big == 1 else 2
                s.line(cx + k * step * u, y0, cx + k * step * u, y0 + 6, INK, 1.5)
                s.text(cx + k * step * u, y0 + 23, num(1 + k * step / big), size=14)
        s.text(cx, 256, t['glass'].format(r), bold=True, size=15)
    s.text(350, 422, t['mean'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (ways, clocks, functions, late, caught, coins, glass, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
