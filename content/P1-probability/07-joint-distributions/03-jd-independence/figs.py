"""The six pictures of P1 7.3, drawn from the winds and the kites in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import KITES, MAY, STORM, edges

MAKER = ('clara', dict(coat='#2f7a78', hair='#4a3528'))

TEXT = {
    'en': dict(
        sea='sea wind', hill='hill wind', want=['fair', 'calm'],
        x=['sea calm', 'sea fair', 'sea wild'], y=['hill calm', 'hill fair', 'hill wild'], may='days in a thousand',
        h=['height 1', 'height 2', 'height 3'], p='pull 1 at the bottom, pull 2 in the middle, pull 3 on top',
        good='product of the edges', bad='not the product', all='together',
        field='the kite on the field', tri='the two ribbons', same='every slice from 0 to 1', other='each slice starts at x',
        road=[('Two books', 'sea wind, hill wind'), ('Multiply', '0.55 · 0.5 = 0.275'), ('Every cell', 'independent'),
              ('A mosaic', 'straight cuts'), ('One 0', 'not independent'), ('A flag, a bell', 'g(X) and h(Y)')],
        titles=['The kite maker holds a kite. From the left comes the sea wind with the word fair, from the right behind a hill the hill wind with the word calm',
                'A square cut into three strips with the widths 0.12, 0.55 and 0.33. All strips are cut at the same heights, 0.5 and 0.9. The tiles hold 60, 48, 12, 275, 220, 55, 165, 132 and 33',
                'A square cut into three strips with the widths 0.27, 0.37 and 0.36. The cuts are at different heights in each strip. The tiles hold 17, 9, 1, 6, 23, 8, 2, 13 and 21',
                'The table of a May with thunderstorms. Five cells are blue, the products. Four cells are orange: 0, 45, 72 and 153',
                'A square field and a triangle, each with two vertical slices. On the field both slices are alike, on the triangle they begin at different heights',
                'Six steps: two books, multiply, every cell, a mosaic, one 0, a flag and a bell']),
    'vi': dict(
        sea='gió biển', hill='gió đồi', want=['vừa', 'lặng'],
        x=['biển lặng', 'biển vừa', 'biển mạnh'], y=['đồi lặng', 'đồi vừa', 'đồi mạnh'], may='số ngày trong một nghìn ngày',
        h=['cao 1', 'cao 2', 'cao 3'], p='kéo 1 ở dưới cùng, kéo 2 ở giữa, kéo 3 ở trên cùng',
        good='là tích hai mép', bad='không phải tích', all='tổng',
        field='con diều trên bãi cỏ', tri='hai dải ruy băng', same='lát nào cũng từ 0 đến 1', other='lát nào cũng bắt đầu từ x',
        road=[('Hai cuốn sổ', 'gió biển, gió đồi'), ('Nhân', '0,55 · 0,5 = 0,275'), ('Mọi ô', 'độc lập'),
              ('Hình lát gạch', 'vết cắt thẳng'), ('Một số 0', 'không độc lập'), ('Lá cờ, cái chuông', 'g(X) và h(Y)')],
        titles=['Bác thợ diều cầm một con diều. Từ bên trái là gió biển với chữ vừa, từ bên phải sau ngọn đồi là gió đồi với chữ lặng',
                'Hình vuông cắt thành ba dải rộng 0,12; 0,55 và 0,33. Mọi dải bị cắt ở cùng độ cao 0,5 và 0,9. Các viên gạch ghi 60, 48, 12, 275, 220, 55, 165, 132 và 33',
                'Hình vuông cắt thành ba dải rộng 0,27; 0,37 và 0,36. Trong mỗi dải vết cắt ở độ cao khác nhau. Các viên gạch ghi 17, 9, 1, 6, 23, 8, 2, 13 và 21',
                'Bảng tháng Năm có dông. Năm ô xanh là tích. Bốn ô cam là 0, 45, 72 và 153',
                'Bãi cỏ hình vuông và hình tam giác, mỗi hình có hai lát dọc. Trên bãi cỏ hai lát giống nhau, trên tam giác chúng bắt đầu ở độ cao khác nhau',
                'Sáu bước: hai cuốn sổ, nhân, mọi ô, hình lát gạch, một số 0, lá cờ và cái chuông']),
}


def kite(s, x, y, c, size=26):
    s.poly([(x, y - size), (x + size * .7, y - size * .2), (x, y + size), (x - size * .7, y - size * .2)], c, INK, 1.5, .9)
    s.line(x, y - size, x, y + size, INK, 1)
    s.line(x - size * .7, y - size * .2, x + size * .7, y - size * .2, INK, 1)
    s.path(f'M{x + size * .7:.0f} {y - size * .2:.0f}q18 -10 26 4t24 6', stroke=INK, width=1.5)


def winds(t, num):
    s = Sheet(700, 320)
    s.rect(0, 0, 700, 320, PALE)
    s.path('M0 236H250V320H0z', fill=BLUE, opacity=.45)
    for y in (256, 280, 304):
        s.path(f'M10 {y}q14 -9 28 0t28 0t28 0t28 0t28 0t28 0t28 0', stroke='#fff', width=2.5)
    s.path('M250 250Q470 262 560 150Q600 108 646 128Q680 140 700 128V320H250z', fill='#a9c08c')
    for k, y in enumerate((70, 100, 130)):
        s.path(f'M{40 + 14 * k} {y}q32 -16 64 0t64 0', stroke=BLUE, width=5)
        s.poly([(170 + 14 * k, y - 9), (188 + 14 * k, y + 4), (166 + 14 * k, y + 9)], BLUE)
    s.text(116, 38, t['sea'], size=18, bold=True)
    s.text(116, 176, '“' + t['want'][0] + '”', size=18)
    s.text(590, 38, t['hill'], size=18, bold=True)
    s.text(590, 66, '“' + t['want'][1] + '”', size=18)
    for x, y in ((610, 158), (640, 176), (580, 186)):
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="13" ry="9" fill="#fff" stroke="{INK}"/>')
        s.dot(x - 14, y - 4, INK, 5)
        s.line(x - 6, y + 8, x - 6, y + 16, INK, 2)
        s.line(x + 6, y + 8, x + 6, y + 16, INK, 2)
    s.curve([(414, 233), (424, 190), (440, 114)], INK, 1.5)
    kite(s, 440, 76, ORANGE, 38)
    s.add(kit.person(MAKER, 370, 300, 1.1, 1, -30), kit.cat(300, 302, .9, INK, 1))
    return s


def mosaic(table, scale):
    """A square with one strip for each column; the shares of the rows go upward."""
    s, a, x0, y0 = Sheet(700, 420), 330, 185, 368
    rows, columns = edges(table)
    n, x = sum(rows), x0
    for j, c in enumerate(columns):
        w, y = a * c / n, y0
        for i in range(3):
            h = a * table[i][j] / c
            s.rect(x, y - h, w, h, (BLUE, SAND, ORANGE)[i], '#fff', 3, 0, .75 if i != 1 else 1)
            if h > 14:
                s.text(x + w / 2, y - h / 2 + 5, table[i][j], size=16 if h > 20 else 14, bold=True)
            else:
                s.text(x - 8, y - h / 2 + 5, table[i][j], at='end', size=16, bold=True)
            y -= h
        s.text(x + w / 2, 26, scale(c / n), size=15)
        x += w
    return s, x0, y0, a


def may(t, num):
    s, x, y, a = mosaic([[int(v) for v in r] for r in MAY], lambda v: num(float(v), 2))
    for i, h in enumerate((0, .5, .9)):
        s.text(x - 10, y - h * a - (.25, .2, .05)[i] * a + 5, t['y'][i], at='end', size=15)
    for h in (.5, .9):
        s.line(x - 6, y - h * a, x + a + 30, y - h * a, INK, 2, '7 5')
        s.text(x + a + 36, y - h * a + 5, num(h), at='start', size=15)
    for v, w in ((.06, 0), (.395, 1), (.835, 2)):
        s.text(x + v * a - (12 if w == 0 else 0), y + 22, t['x'][w], size=14)
    s.text(x + a / 2, y + 44, t['may'], size=15)
    return s


def kites(t, num):
    s, x, y, a = mosaic(KITES, lambda v: num(v, 2))
    for v, w in ((.135, 0), (.455, 1), (.82, 2)):
        s.text(x + v * a, y + 22, t['h'][w], size=14)
    s.text(x + a / 2, y + 44, t['p'], size=15)
    return s


def storm(t, num):
    s = Sheet(700, 290)
    rows, columns = edges(STORM)
    x0, y0, w, h = 130, 56, 100, 46
    for j in range(3):
        s.text(x0 + j * (w + 5) + w / 2, 42, t['x'][j], size=15)
        s.cell(x0 + j * (w + 5), y0 + 3 * (h + 5) + 6, w, h, columns[j], SAND, 1, bold=True)
    for k, i in enumerate((2, 1, 0)):
        y = y0 + k * (h + 5)
        s.text(x0 - 10, y + h / 2 + 5, t['y'][i], at='end', size=15)
        for j in range(3):
            good = STORM[i][j] == MAY[i][j]
            s.cell(x0 + j * (w + 5), y, w, h, STORM[i][j], BLUE if good else ORANGE, .25 if good else .75, bold=not good)
        s.cell(x0 + 3 * (w + 5) + 6, y, w, h, rows[i], SAND, 1, bold=True)
    s.text(x0 + 3 * (w + 5) + 6 + w / 2, 42, t['all'], size=15)
    s.text(x0 - 10, y0 + 3 * (h + 5) + 6 + h / 2 + 5, t['all'], at='end', size=15)
    s.cell(x0 + 3 * (w + 5) + 6, y0 + 3 * (h + 5) + 6, w, h, 1000, SAND, 1, bold=True)
    s.rect(566, 74, 24, 24, BLUE, INK, 1, 3, .25)
    s.rect(566, 134, 24, 24, ORANGE, INK, 1, 3, .75)
    s.text(566, 118, t['good'], at='start', size=14)
    s.text(566, 178, t['bad'], at='start', size=14)
    return s


def regions(t, num):
    s, a, y = Sheet(700, 310), 200, 250
    for k, x in enumerate((90, 420)):
        if k == 0:
            s.rect(x, y - a, a, a, BLUE, INK, 2, 0, .25)
        else:
            s.poly([(x, y), (x + a, y - a), (x, y - a)], BLUE, INK, 2, .4)
        for q in (.25, .7):
            low = q if k else 0
            s.rect(x + q * a - 6, y - a, 12, (1 - low) * a, ORANGE, INK, 1, opacity=.9)
            s.text(x + q * a, y + 20, num(q, 2 if q == .25 else 1), size=14)
        s.line(x, y, x + a, y, GREY, 1.5)
        s.text(x + a / 2, 32, (t['field'], t['tri'])[k], size=16, bold=True)
        s.text(x + a / 2, y + 48, (t['same'], t['other'])[k], size=15)
        s.text(x - 10, y + 5, '0', GREY, at='end', size=14)
        s.text(x - 10, y - a + 5, '1', GREY, at='end', size=14)
        s.text(x + a + 14, y + 5, 'x', at='start', size=15, italic=True)
        s.text(x - 14, y - a / 2, 'y', at='end', size=15, italic=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((winds, may, kites, storm, regions, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
