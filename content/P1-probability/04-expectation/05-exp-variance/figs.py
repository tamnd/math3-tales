"""The six pictures of P1 4.5, drawn from the tables in sums.py."""
from math import cos, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import ONE_GUST, PIANO, PUFFS, TOAST, mean, spread

BRASS, IRON, SKIN = '#c9a24a', '#8d99a6', '#f0c9a4'
TEXT = {
    'en': dict(
        names=['the toast', 'the piano'], balance='balance point 10',
        near='near: turns easily', far='twice as far', way=['path', 'double path'], lever=['lever', 'double lever'],
        times=['distance 2', 'distance 4'], square=['square 4', 'square 16'], more='each square: 4 times as large',
        step='one step = {}', here='{} steps from the mean',
        winds=['one gust for all', 'many little puffs'], umb='broken umbrellas', sd='mean 5, spread {}',
        road=[('Two equal prices', 'toast and piano, mean 10'), ('Plain distances', 'they always cancel'), ('Turn the rod', 'far weights count squared'),
              ('Take the root', 'square pennies to pennies'), ('Double the paper', 'four times the variance'), ('Own ruler', 'steps of one spread')],
        titles=['Two rods with a finger at 10. Above weights at 8 and 12, below a big weight at 0 and a small one at 200',
                'A weight on a turning rod, and the same weight twice as far out, whose path and lever are twice as long',
                'Squares with the side 2 over the distances of the toast, and squares with the side 4 after doubling',
                'Two rulers. On the toast ruler 12 is one step from the mean, on the piano ruler 200 is 4.36 steps from it',
                'Six steps from two equal prices to a ruler for each table',
                'Two distributions with the mean 5. The bars of the little puffs stand close to it, the gust has bars at 0 and 50']),
    'vi': dict(
        names=['bánh mì', 'đàn'], balance='điểm thăng bằng 10',
        near='gần: quay nhẹ', far='xa gấp đôi', way=['quãng đường', 'quãng đường gấp đôi'], lever=['cánh tay đòn', 'cánh tay đòn gấp đôi'],
        times=['khoảng cách 2', 'khoảng cách 4'], square=['bình phương 4', 'bình phương 16'], more='mỗi hình vuông lớn gấp 4',
        step='một bước = {}', here='cách trung bình {} bước',
        winds=['một cơn gió giật chung', 'nhiều cơn gió nhỏ'], umb='số ô gãy', sd='trung bình 5, độ lệch chuẩn {}',
        road=[('Hai giá bằng nhau', 'bánh mì và đàn, đều là 10'), ('Khoảng cách có dấu', 'luôn triệt tiêu nhau'), ('Quay thanh cân', 'cân xa tính bình phương'),
              ('Lấy căn bậc hai', 'xu vuông trở lại thành xu'), ('Gấp đôi hợp đồng', 'phương sai gấp bốn'), ('Thước riêng', 'mỗi bước một độ lệch chuẩn')],
        titles=['Hai thanh có ngón tay ở 10. Trên là quả cân ở 8 và 12, dưới là quả cân to ở 0 và quả cân nhỏ ở 200',
                'Một quả cân trên thanh đang quay, và quả cân ấy treo xa gấp đôi, có quãng đường và cánh tay đòn dài gấp đôi',
                'Hình vuông cạnh 2 dựng trên khoảng cách của bánh mì, và hình vuông cạnh 4 sau khi gấp đôi',
                'Hai cây thước. Trên thước bánh mì, 12 cách trung bình một bước. Trên thước của đàn, 200 cách trung bình 4,36 bước',
                'Sáu bước, từ hai cái giá bằng nhau tới cây thước riêng của mỗi bảng',
                'Hai phân phối có trung bình 5. Các cột của gió nhỏ đứng sát trung bình, gió giật có cột ở 0 và 50']),
}


def finger(s, x, y):
    s.path(f'M{x - 7} {y + 40}v-32q0 -8 7 -8q7 0 7 8v32z', fill=SKIN, stroke=INK, width=1.5)
    s.path(f'M{x - 3.5} {y + 12}q0 -7 3.5 -7q3.5 0 3.5 7z', fill='#fbe6d3', stroke=INK, width=1)


def weight(s, x, y, r):
    s.line(x, y, x, y + 12, INK, 1.4)
    s.path(f'M{x - r * .7:.1f} {y + 12}h{r * 1.4:.1f}l{r * .4:.1f} {2 * r:.1f}h{-2.2 * r:.1f}z', fill=IRON, stroke=INK)


def rods(t, num):
    s = Sheet(700, 290)
    unit, left = 2.7, 100
    for y, table, name in ((60, TOAST, t['names'][0]), (190, PIANO, t['names'][1])):
        s.text(40, y - 22, name, at='start', bold=True)
        s.rect(left - 14, y - 5, 200 * unit + 28, 8, BRASS, INK, 1.2)
        for v in (0, 50, 100, 150, 200):
            s.line(left + v * unit, y - 5, left + v * unit, y + 3, INK, 1)
            if v:
                s.text(left + v * unit, y - 13, v, GREY, size=14)
        for v, p in table.items():
            if table is PIANO:
                weight(s, left + v * unit, y + 3, 5 + 14 * float(p) ** .5)
            else:
                s.path(f'M{left + v * unit - 3:.1f} {y + 4}h6v26h-6z', fill=IRON, stroke=INK, width=1)
        if table is PIANO:
            finger(s, left + 10 * unit, y + 5)
        else:                                                                    # the same place under a lens
            x, low = left + 87 * unit, y + 54
            s.line(left + 10 * unit + 14, y + 17, x - 58, low, GREY, 1.4, '4 4')
            s.ring(x, low, 58, 50, GREY, 3)
            s.rect(x - 54, low - 23, 108, 8, BRASS, INK, 1.2)
            for v in (8, 10, 12):
                s.text(x + (v - 10) * 15, low - 28, v, ORANGE if v == 10 else INK, size=14, bold=v == 10)
            weight(s, x - 30, low - 15, 13)
            weight(s, x + 30, low - 15, 13)
            finger(s, x, low - 14)
            s.text(x + 72, low + 20, t['balance'], ORANGE, 'start', 15)
        s.text(left + 10 * unit + 4, y - 13, 10, ORANGE, bold=True)
    s.text(left + 10 * unit, 277, t['balance'], ORANGE, at='middle', size=15)
    return s


def turn(t, num):
    s = Sheet(700, 330)
    for cx, r, k in ((165, 62, 0), (490, 124, 1)):
        cy = 165
        s.ring(cx, cy, r, r, PALE, 2)
        a, b = -75, -15
        s.arc(cx, cy, r, -b, -a, ORANGE, 5)
        x, y = cx + r * cos(radians(b)), cy + r * sin(radians(b))
        s.line(cx - (x - cx) * .55, cy - (y - cy) * .55, x, y, BRASS, 8)
        s.dot(cx, cy, INK, 5)
        s.dot(x, y, IRON, 13)
        if k:
            s.text(cx, cy - 70, t['way'][k], ORANGE, size=15)
        else:
            s.text(cx + (r + 18) * cos(radians(-52)), cy + (r + 18) * sin(radians(-52)), t['way'][k], ORANGE, at='start', size=15)
        s.text(cx, cy + (32 if k == 0 else 50), t['lever'][k], BLUE, size=15)
    s.text(165, 300, t['near'], bold=True)
    s.text(490, 316, t['far'], bold=True)
    return s


def squares(t, num):
    s = Sheet(700, 300)
    base, u = 210, 34
    for cx, side, k, (lo, hi) in ((165, 2, 0, (8, 12)), (470, 4, 1, (16, 24))):
        w = side * u
        for x in (cx - w, cx):
            s.rect(x, base - w, w, w, BLUE, INK, 1.4, opacity=.18)
            s.text(x + w / 2, base - w / 2 + 6, num(side * side), BLUE, size=20, bold=True)
        s.line(cx - w - 20, base, cx + w + 20, base, INK, 2.5)
        for x, v in ((cx - w, lo), (cx + w, hi)):
            s.dot(x, base, INK, 5)
            s.text(x, base + 23, v)
        s.dot(cx, base, ORANGE, 6)
        s.text(cx, base + 23, (lo + hi) // 2, ORANGE, bold=True)
        s.text(cx, base + 48, t['times'][k], size=15)
    s.text(350, 288, t['more'], ORANGE, bold=True)
    return s


def rulers(t, num):
    s = Sheet(700, 270)
    zero, unit = 130, 110
    for y, table, far, name in ((80, TOAST, 12, t['names'][0]), (205, PIANO, 200, t['names'][1])):
        sd = spread(table)
        s.text(24, y - 46, name, at='start', bold=True)
        s.rect(zero - unit - 8, y - 12, 6 * unit + 16, 24, '#f6e7bf', INK, 1.3, 4)
        for k in range(-1, 6):
            x = zero + k * unit
            s.line(x, y - 12, x, y + (2 if k else 12), INK, 1.4)
            s.text(x, y + 31, num(k), INK if k else ORANGE, size=15, bold=not k)
        s.text(zero + 5 * unit, y - 46, t['step'].format(num(round(sd, 1))), GREY, at='end', size=15)
        for v in table:
            x = zero + (v - 10) / sd * unit
            s.dot(x, y, BLUE if v != far else ORANGE, 7)
            s.text(x, y - 21, v, BLUE if v != far else ORANGE, bold=True)
    return s


def winds(t, num):
    s = Sheet(700, 370)
    left, unit = 150, 10.2
    for base, table, name, high in ((150, ONE_GUST, t['winds'][0], 100), (320, PUFFS, t['winds'][1], 480)):
        m, sd = float(mean(table)), spread(table)
        low = max(0, m - sd)
        s.rect(left + low * unit, base - 100, (m + sd - low) * unit, 100, GREY, opacity=.2)
        s.line(left - 11 * unit, base, left + 51.5 * unit, base, INK, 1.8)
        for k, p in table.items():
            if p > .0004:
                s.rect(left + k * unit - 4.2, base - float(p) * high, 8.4, float(p) * high, BLUE)
        for k in range(0, 51, 10):
            s.text(left + k * unit, base + 20, k, size=15)
        s.path(f'M{left + m * unit - 7:.1f} {base + 15}h14l-7 -13z', fill=ORANGE)
        s.text(left + 35 * unit, base - 76, name, bold=True)
        s.text(left + 35 * unit, base - 52, t['sd'].format(num(round(sd, 1))), GREY, size=15)
    s.text(left + 25 * unit, 362, t['umb'], size=15)
    return s


def way(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    for i, make in enumerate((rods, turn, squares, rulers, way, winds)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
