"""The eight pictures of G1 10.5, drawn from the paintings, the floors and the distances in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import hermit, layer, rug, shade, stack

GREEN = '#2f7d6b'
TEXT = {
    'en': dict(
        house='house', painting='painting of', shade='shade', floor='floor', middle='middle at',
        sheets=['sheet 1', 'sheet 2', 'sheet 3', 'weighted sum'], rug='rug from 1 to 4',
        ballx='ball of radius r around x', bally='ball of radius 1/n around y', v='rug V of floor n',
        around=['open set around 0', 'open set around 0′'], both='both sets have these houses',
        ask=['Regular?', 'σ-locally finite basis?'], yes='yes', no='no', fits='a ruler fits', none='no ruler',
        cities=[['City of Hermits', 'Long Street', 'harbour town', 'palace with rooms 1, 2, 3, ...'], ['Arrow Street', 'palace with a lamp|for each edge point'],
                ['two stones with|the same open sets', 'street with two houses 0'], ['no city|of this chapter']],
        road=[('City of Hermits', 'too many for a list'), ('One weight per floor', 'the greatest difference'), ('Rugs on floors', 'σ-locally finite'),
              ('Regular', 'rug on rug, edge and all'), ('Balls of radius 1/n', 'floors from a ruler'), ('Nagata and Smirnov', 'exactly when')],
        titles=['Five houses with a hermit in each, each in its own dashed ring, and a table of five paintings with one black cell each',
                'The street from 0 to 2 with the overlapping rugs of floors 1, 2 and 3, and a thin strip around one house through all floors',
                'Three triangles with the middles 0.25, 0.375 and 0.5. Bars at 0.3 and 0.4 show their heights',
                'Three trapezoids with longer and longer tops over the piece from 1 to 4, and below them their weighted sum',
                'A large ball around x. In it a smaller ball around y, and in this one a rug V that contains x',
                'A street that divides at 0 into two houses with the names 0 and 0 prime, and two open sets that share everything but these houses',
                'A table with four fields: regular yes or no, floors yes or no. Each city of the chapter stands in one field',
                'Six steps: City of Hermits, one weight per floor, rugs on floors, regular, balls of radius 1/n, Nagata and Smirnov']),
    'vi': dict(
        house='nhà', painting='tranh của', shade='sắc độ', floor='tầng', middle='chính giữa:',
        sheets=['tờ 1', 'tờ 2', 'tờ 3', 'tổng có trọng số'], rug='tấm thảm từ 1 đến 4',
        ballx='quả cầu bán kính r quanh x', bally='quả cầu bán kính 1/n quanh y', v='tấm thảm V ở tầng n',
        around=['tập mở quanh 0', 'tập mở quanh 0′'], both='cả hai tập đều có các nhà này',
        ask=['Chính quy?', 'Cơ sở σ-hữu hạn địa phương?'], yes='có', no='không', fits='có thước vừa', none='không có thước',
        cities=[['thành phố Ẩn Sĩ', 'Phố Dài', 'thành phố cảng', 'cung điện có phòng 1, 2, 3, ...'], ['Phố Mũi Tên', 'cung điện mỗi điểm|mép thước một đèn'],
                ['hai viên đá có chung|mọi tập mở', 'phố có hai nhà số 0'], ['không thành phố nào|trong chương']],
        road=[('Thành phố Ẩn Sĩ', 'không danh sách nào đủ'), ('Mỗi tầng một trọng số', 'lấy độ lệch lớn nhất'), ('Thảm xếp theo tầng', 'σ-hữu hạn địa phương'),
              ('Chính quy', 'thảm trên thảm, kể cả mép'), ('Quả cầu bán kính 1/n', 'từ thước ra các tầng'), ('Nagata và Smirnov', 'khi và chỉ khi')],
        titles=['Năm ngôi nhà, mỗi nhà một ẩn sĩ và một vòng đứt nét riêng, cùng bảng năm bức tranh, mỗi bức có một ô đen',
                'Con phố từ 0 đến 2 với các tấm thảm gối nhau của tầng 1, 2 và 3, và một dải hẹp quanh một ngôi nhà xuyên qua mọi tầng',
                'Ba hình tam giác có đỉnh tại 0,25, 0,375 và 0,5. Các cột tại 0,3 và 0,4 cho biết chiều cao',
                'Ba hình thang có cạnh trên mỗi lúc một dài trên đoạn từ 1 đến 4, bên dưới là tổng có trọng số',
                'Một quả cầu lớn quanh x. Bên trong có quả cầu nhỏ hơn quanh y, trong đó có tấm thảm V chứa x',
                'Con phố tách đôi tại 0 thành hai nhà mang tên 0 và 0 phẩy, cùng hai tập mở có chung mọi thứ trừ hai nhà ấy',
                'Bảng bốn ô: chính quy hay không, có các tầng hay không. Mỗi thành phố trong chương đứng trong một ô',
                'Sáu bước: thành phố Ẩn Sĩ, mỗi tầng một trọng số, thảm xếp theo tầng, chính quy, quả cầu bán kính 1/n, Nagata và Smirnov']),
}


def ends(s, a, b, y, colour, r=5):
    for x in (a, b):
        s.add(f'<circle cx="{x:.1f}" cy="{y}" r="{r}" fill="#fff" stroke="{colour}" stroke-width="2" stroke-dasharray="3 2.5"/>')


def hermits(t, num):
    s = Sheet(700, 370)
    doors = (.1, .3, .5, .7, .9)
    looks = [dict(coat=c, hair=h) for c, h in (('#2f7d6b', '#ddd'), (BLUE, '#5a4632'), ('#8a5a2b', '#222'), (ORANGE, '#ddd'), ('#6b5b8c', '#8a5a2b'))]

    def x(k):
        return 230 + 100 * k
    for k, v in enumerate(doors):
        s.ring(x(k), 76, 45, 60, GREY, 1.8, '6 5')
        s.add(kit.person(('dealer', looks[k]), x(k), 116, .62, 1 if k % 2 else -1, 10))
        s.text(x(k), 158, num(v), size=17, bold=v in (.3, .7))
    s.text(24, 158, t['house'], at='start', size=15)
    for i, w in enumerate(doors):
        y = 176 + 35 * i
        s.text(24, y + 22, f'{t["painting"]} {num(w)}', at='start', size=15)
        for k, v in enumerate(doors):
            s.rect(x(k) - 46, y, 92, 29, INK if hermit(w, v) else '#fff', GREY, 1.2, 2)
        if hermit(w, .3) != hermit(w, .7):
            s.rect(x(0) - 50, y - 3, 500, 35, stroke=ORANGE, width=3, r=4)
    return s


def floors(t, num):
    s = Sheet(700, 370)

    def x(v):
        return 110 + 275 * float(v)
    place = .8
    for base in (44, 140, 236):
        s.rect(10, base - 18, 680, 72, SAND, r=6, opacity=.75)
    s.rect(x(place) - 8, 20, 16, 296, ORANGE, opacity=.35)
    for n, colour in ((3, GREEN), (2, BLUE), (1, '#6b5b8c')):
        base = {3: 44, 2: 140, 1: 236}[n]
        s.text(20, base + 26, f'{t["floor"]} {n}', at='start', bold=True)
        for k in range(0, 2 ** (n + 1) + 1):
            a, b = rug(n, k)
            a, b, y = max(a, 0), min(b, 2), base + 18 * (k % 3)
            hit = a < place < b
            s.line(x(a) + 5, y, x(b) - 5, y, colour, 6 if hit else 3.5)
            if a > 0:
                ends(s, x(a), x(a), y, colour)
            if b < 2:
                ends(s, x(b), x(b), y, colour)
    s.line(x(0), 324, x(2), 324, INK, 2)
    for v in (0, .5, 1, 1.5, 2):
        s.line(x(v), 319, x(v), 329, INK, 1.5)
        s.text(x(v), 350, num(v), size=15)
    s.dot(x(place), 324, ORANGE, 6)
    return s


def curves(t, num):
    s = Sheet(700, 330)

    def p(v, high):
        return 60 + 950 * float(v), 270 - 190 * float(high)
    s.arrow(*p(0, 0), 672, 270, INK, 1.5)
    s.arrow(*p(0, 0), 60, 40, INK, 1.5)
    s.text(676, 316, t['house'], at='end', size=15)
    s.text(60, 28, t['shade'], size=15)
    for v in (0, .1, .2, .3, .4, .5, .6):
        s.text(p(v, 0)[0], 292, num(v), size=15, bold=v in (.3, .4))
        s.line(p(v, 0)[0], 266, p(v, 0)[0], 274, INK, 1.5)
    s.text(60, p(0, 1)[1] + 5, 1, at='end', size=15)
    for k, colour in ((2, BLUE), (3, GREEN), (4, '#6b5b8c')):
        a, b = rug(3, k)
        s.poly([p(a, 0), p(k / 8, 1), p(b, 0)], colour, colour, 2.5, .1)
        s.text(p(k / 8, 1)[0], p(k / 8, 1)[1] - 28, f'{t["middle"]}', size=14)
        s.text(p(k / 8, 1)[0], p(k / 8, 1)[1] - 10, num(k / 8, 3 if k == 3 else None), size=15, bold=True)
        for place, side in ((.3, -1), (.4, 1)):
            high = float(shade(3, k, place))
            if high:
                q = p(place, high)
                s.dot(*q, colour, 6)
                s.text(q[0] + 11 * side, q[1] + 5, num(high), at='end' if side < 0 else 'start', size=15, bold=True)
    for place in (.3, .4):
        s.line(*p(place, 0), *p(place, .8 if place == .4 else .6), INK, 1.5, '3 5')
    return s


def victor(t, num):
    s = Sheet(700, 432)
    colours = [BLUE, GREEN, '#6b5b8c', ORANGE]

    def x(v):
        return 170 + 100 * float(v)
    s.rect(x(1), 14, x(4) - x(1), 358, SAND, opacity=.45)
    for i in range(4):
        base, high = (92, 176, 260, 372)[i], 56 if i < 3 else 84

        def f(v, i=i):
            return float(layer(i + 1, v) if i < 3 else stack(v))
        q = [(x(v / 200), base - high * f(v / 200)) for v in range(0, 1001)]
        s.poly(q, colours[i], opacity=.18)
        s.curve(q, colours[i], 3)
        s.line(x(0), base, x(5), base, GREY, 1)
        s.text(20, base - 22, t['sheets'][i], at='start', bold=True)
        if i < 3:
            s.text(20, base - 2, f'1/{2 ** (i + 1)}', at='start', size=15)
    s.text(x(5) + 6, 92 - 50, 1, at='start', size=15)
    s.text(x(5) + 6, 92 + 4, 0, at='start', size=15)
    s.line(x(0), 372, x(5), 372, INK, 2)
    for v in range(6):
        s.line(x(v), 367, x(v), 377, INK, 1.5)
        s.text(x(v), 397, v, size=15)
    ends(s, x(1), x(4), 372, INK)
    s.text(x(2.5), 422, t['rug'], size=15, bold=True)
    return s


def back(t, num):
    s = Sheet(700, 360)
    cx, cy, u = 210, 180, 68

    def ball(x, y, r, colour, fill):
        s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{colour}" fill-opacity="{fill}" stroke="{colour}" stroke-width="2.5" stroke-dasharray="7 5"/>')
    ball(cx, cy, 2.35 * u, GREY, .08)
    yx, yy = cx + .62 * u, cy - .45 * u
    ball(yx, yy, u, BLUE, .16)
    s.add(f'<path d="M{cx - 9} {cy + 9}C{cx - 24} {cy - 26} {cx + 2} {cy - 74} {cx + 40} {cy - 62}C{cx + 82} {cy - 50} {cx + 62} {cy + 4} {cx + 40} {cy + 14}C{cx + 24} {cy + 22} {cx + 4} {cy + 20} {cx - 9} {cy + 9}Z"'
          f' fill="{ORANGE}" fill-opacity=".45" stroke="{ORANGE}" stroke-width="2.5" stroke-dasharray="7 5"/>')
    s.dot(cx, cy, INK, 5)
    s.text(cx + 2, cy + 46, 'x', size=18, bold=True)
    s.line(cx + 1, cy + 6, cx + 2, cy + 32, INK, 1)
    s.dot(yx, yy, BLUE, 5)
    s.text(yx + 12, yy + 6, 'y', size=18, bold=True)
    for a, words, colour, tip in ((78, t['ballx'], GREY, (cx + 2.35 * u * .77, cy - 2.35 * u * .64)), (150, t['bally'], BLUE, (yx + u, yy + 2)), (222, t['v'], ORANGE, (cx + 50, cy + 6))):
        s.line(tip[0] + 2, tip[1], 404, a - 5, colour, 1.5)
        s.text(412, a, words, at='start', bold=True, colour=INK)
    s.text(412, 172, '1/n + 1/n = 2/n < r', at='start', size=16)
    return s


def zeros(t, num):
    s = Sheet(700, 300)

    def x(v):
        return 350 + 100 * v
    y = 150
    for a, b in ((-3, -.32), (.32, 3)):
        s.line(x(a), y, x(b), y, INK, 2.5)
    for side, colour in ((-1, BLUE), (1, ORANGE)):
        s.path(f'M{x(-1.5)} {y + side * 12}L{x(-.4)} {y + side * 12}C{x(-.2)} {y + side * 12} {x(-.2)} {y + side * 44} {x(0)} {y + side * 44}C{x(.2)} {y + side * 44} {x(.2)} {y + side * 12} {x(.4)} {y + side * 12}L{x(1.5)} {y + side * 12}',
               'none', colour, 9, .45)
        ends(s, x(-1.5), x(1.5), y + side * 12, colour, 6)
        s.path(f'M{x(-.32)} {y}C{x(-.18)} {y} {x(-.18)} {y + side * 44} {x(0)} {y + side * 44}C{x(.18)} {y + side * 44} {x(.18)} {y} {x(.32)} {y}', 'none', INK, 2)
        s.add(f'<path d="M{x(0) - 15} {y + side * 44 + 8}v-17l15 -13l15 13v17Z" fill="{colour}" stroke="{INK}" stroke-width="1.5"/>')
        s.text(x(0) + 26, y + side * 56 + (0 if side < 0 else 12), '0' if side < 0 else '0′', size=18, bold=True, at='start')
        s.text(x(-1.5), y + side * 12 + (-18 if side < 0 else 36), t['around'][0 if side < 0 else 1], size=15, bold=True, colour=colour)
    for v in (-3, -2, 2, 3):
        s.line(x(v), y - 5, x(v), y + 5, INK, 1.5)
        s.text(x(v), y + 26, num(v), size=15)
    s.size(x(.42), 238, x(1.5), 238, '', gap=6)
    s.size(x(-1.5), 238, x(-.42), 238, '', gap=6)
    s.text(350, 272, t['both'], size=15)
    return s


def lid(t, num):
    s = Sheet(700, 370)
    x, y, w, h = 140, 78, 272, 134
    s.text(x + w, 24, t['ask'][1], bold=True)
    s.text(20, y + h - 6, t['ask'][0], at='start', bold=True)
    for i, word in enumerate((t['yes'], t['no'])):
        s.text(x + w * i + w / 2, 58, word, bold=True)
        s.text(x - 14, y + h * i + h / 2 + (-20 if i == 0 else 20), word, at='end', bold=True)
    for i, names in enumerate(t['cities']):
        a, b = x + w * (i % 2), y + h * (i // 2)
        s.rect(a, b, w - 6, h - 6, GREEN if i == 0 else SAND, INK, 2.5 if i == 0 else 1.2, 6, .22 if i == 0 else .6)
        if i < 3:
            s.text(a + w / 2 - 3, b + 26, t['fits' if i == 0 else 'none'], bold=True, size=16)
        line = b + 47
        for name in names:
            for part in name.split('|'):
                s.text(a + w / 2 - 3, line, part, size=15)
                line += 17
            line += 4
    return s


def road(t, num):
    s = Sheet(700, 220)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for k, picture in enumerate((hermits, floors, curves, victor, back, zeros, lid, road)):
        picture(t, num).save(f'0{k + 1}', lang, t['titles'][k])


both(draw, TEXT)
