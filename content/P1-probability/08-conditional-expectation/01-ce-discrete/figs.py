"""The seven pictures of P1 8.1: the orchard, the sorted trees, the table, the row that becomes chances, the column, the two rods, and the road."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import ALL, SOILS, TREES, VALUES, G, count

GREEN, BARK = '#5b8a3c', '#7a4a2b'
GROUND = {'sand': '#ecd9a0', 'clay': '#d9a587', 'loam': '#b79b7c'}
MAN = ('edmund', dict(coat='#55753a', hair='#8d8a86'))
TEXT = {
    'en': dict(soil=dict(sand='sand', clay='clay', loam='loam'), well='the well', all='all 20', mean='mean {}', baskets='baskets from one tree', sum='trees',
               before='the row of the loam in the large table', after='divided by the sum of the row, 1/4', known='4 baskets seen: which soil?', three='1 of 3', two='2 of 3', none='0 of 3',
               right='weights 1/2, 1/4, 1/4', wrong='three equal weights', road=[('One word', 'the soil of the tree'), ('Take the row', 'the others go away'), ('Divide', 'by the sum of the row'), ('Balance', 'one mean for each soil'), ('Weigh the means', 'more trees, more weight'), ('Mean of all', 'four baskets')],
               titles=['An orchard with ten trees on sand, five on clay and five on loam. Each crown has its number of baskets. One tree on the sand, beside the well, has 4',
                       'The trees as dots over their numbers of baskets, one line for each soil. The lines balance at 2, 5 and 7, all twenty together at 4',
                       'A table with three rows for the soils and nine columns for the baskets. The cells count trees, and the rows have the sums 10, 5 and 5',
                       'The row of the loam: a low bar of one twentieth each at 5, 6, 7, 8 and 9 baskets. Divided by one quarter, each bar becomes one fifth',
                       'The column of four baskets: one tree on the sand and two on the clay',
                       'Two rods with weights at 2, 5 and 7. With half of the weight at 2 the rod balances at 4, with equal weights at 4.67',
                       'The road of the tale in six steps, from one word of the gardener to the mean of all']),
    'vi': dict(soil=dict(sand='đất cát', clay='đất sét', loam='đất thịt'), well='cái giếng', all='cả 20 cây', mean='trung bình {}', baskets='số giỏ của một cây', sum='số cây',
               before='dòng đất thịt trong bảng lớn', after='chia cho tổng của dòng, 1/4', known='thấy 4 giỏ: đất nào?', three='1 trong 3', two='2 trong 3', none='0 trong 3',
               right='quả nặng 1/2, 1/4, 1/4', wrong='ba quả nặng bằng nhau', road=[('Một lời mách', 'cây mọc trên đất nào'), ('Giữ một dòng', 'các dòng khác bỏ đi'), ('Đem chia', 'cho tổng của dòng'), ('Tìm điểm thăng bằng', 'mỗi loại đất một số'), ('Gộp theo trọng số', 'nhiều cây thì nặng hơn'), ('Trung bình chung', 'bốn giỏ')],
               titles=['Vườn táo có mười cây trên đất cát, năm cây trên đất sét và năm cây trên đất thịt. Mỗi tán cây ghi số giỏ. Cây bên giếng trên đất cát ghi số 4',
                       'Mỗi cây là một chấm đặt trên số giỏ của nó, mỗi loại đất một dòng. Các dòng thăng bằng ở 2, 5 và 7, cả hai mươi cây thăng bằng ở 4',
                       'Bảng ba dòng cho ba loại đất và chín cột cho số giỏ. Mỗi ô đếm số cây, tổng các dòng là 10, 5 và 5',
                       'Dòng đất thịt: ở mỗi số giỏ 5, 6, 7, 8, 9 có một cột thấp, cao một phần hai mươi. Chia cho một phần tư, mỗi cột cao một phần năm',
                       'Cột bốn giỏ: một cây trên đất cát và hai cây trên đất sét',
                       'Hai thanh cân có quả nặng ở 2, 5 và 7. Nếu nửa sức nặng ở số 2 thì thanh cân bằng ở 4, nếu ba quả bằng nhau thì ở 4,67',
                       'Sáu bước của câu chuyện, từ một lời của bác làm vườn đến trung bình chung']),
}


def tree(s, x, y, n, k=1.0):
    s.rect(x - 3 * k, y - 16 * k, 6 * k, 18 * k, BARK)
    s.add(f'<circle cx="{x}" cy="{y - 32 * k:.1f}" r="{20 * k:.1f}" fill="{GREEN}" stroke="{INK}" stroke-width="1.3"/>')
    s.text(x, y - 32 * k + 6, n, '#fff', size=17, bold=True)


def orchard(t, num):
    s = Sheet(700, 330)
    for soil, x, w in (('sand', 14, 330), ('clay', 352, 164), ('loam', 524, 162)):
        s.rect(x, 24, w, 232, GROUND[soil], r=8)
        s.text(x + w / 2, 48, t['soil'][soil], bold=True)
        for i, y in enumerate(TREES[soil]):
            cols = 4 if soil == 'sand' else 2
            c, r = i % cols, i // cols
            tree(s, x + (42 + 80 * c if soil == 'sand' else 46 + 72 * c), 118 + 62 * r, y)
    s.add(f'<ellipse cx="238" cy="240" rx="22" ry="7" fill="#9cc3d8" stroke="{INK}"/>')
    s.path('M216 240v12a22 7 0 0 0 44 0v-12', fill='#cfc9bb', stroke=INK, width=1.3)
    s.text(272, 248, t['well'], at='start', size=14)
    s.add(kit.person(MAN, 640, 325, .52, -1), kit.cat(40, 322, .55))
    s.add('<ellipse cx="640" cy="261" rx="17" ry="4" fill="#d9b65a" stroke="#3b3a36"/><path d="M631 260q1 -10 9 -10t9 10z" fill="#d9b65a" stroke="#3b3a36"/>')
    s.line(14, 326, 686, 326, GREY, 1.2)
    return s


def dots(s, row, ys, x, u, colour):
    seen = {}
    for y in ys:
        k = seen[y] = seen.get(y, 0) + 1
        s.dot(x(y), row - 8 - (k - 1) * u, colour, 5.5)


def sorted_trees(t, num):
    s = Sheet(700, 420)

    def x(v):
        return 170 + 54 * (v - 1)
    for i, soil in enumerate((*SOILS, None)):
        row = (110, 190, 270, 372)[i]
        ys = TREES[soil] if soil else ALL
        m = float(G[soil]) if soil else 4
        s.line(x(.6), row, x(9.4), row, INK, 2)
        dots(s, row, ys, x, 13, ORANGE if soil else BLUE)
        s.text(130, row + 2, t['soil'][soil] if soil else t['all'], at='end', bold=True)
        s.poly([(x(m), row + 2), (x(m) - 11, row + 20), (x(m) + 11, row + 20)], BLUE)
        s.text(x(m) + 18, row + 19, t['mean'].format(num(m)), at='start', size=15)
    for v in VALUES:
        s.text(x(v), 408, v, size=15)
    s.text(690, 408, '', size=14)
    s.text(x(9.4), 22, t['baskets'], at='end', size=15)
    return s


def table(t, num):
    s, w, h = Sheet(700, 262), 48, 40
    x0, y0 = 118, 62
    s.text(x0 + 4.5 * (w + 5), 24, t['baskets'], size=15)
    s.text(x0 + 9 * (w + 5) + 38, 50, t['sum'], size=15, bold=True)
    for j, y in enumerate(VALUES):
        s.text(x0 + j * (w + 5) + w / 2, 50, y, bold=True)
    for i, soil in enumerate(SOILS):
        s.text(x0 - 12, y0 + i * (h + 5) + 26, t['soil'][soil], at='end', bold=True)
        for j, y in enumerate(VALUES):
            n = count(soil, y)
            s.cell(x0 + j * (w + 5), y0 + i * (h + 5), w, h, n or '', ORANGE if n else SAND, .15 + .1 * min(n, 6) if n else .7)
        s.text(x0 + 9 * (w + 5) + 38, y0 + i * (h + 5) + 26, len(TREES[soil]), bold=True)
    y = y0 + 3 * (h + 5) + 6
    s.line(x0, y, x0 + 9 * (w + 5) + 60, y, INK, 1.6)
    for j, v in enumerate(VALUES):
        s.text(x0 + j * (w + 5) + w / 2, y + 26, sum(count(q, v) for q in SOILS))
    s.text(x0 + 9 * (w + 5) + 38, y + 26, 20, bold=True)
    s.text(x0 - 12, y + 26, t['sum'], at='end', bold=True)
    return s


def row(t, num):
    s, u = Sheet(700, 330), 420                                     # u is the height of the chance 1
    for title, words, chance, y in ((t['before'], '1/20', .05, 120), (t['after'], '1/5', .2, 292)):
        s.text(60, y - 82 if chance < .1 else y - 116, title, at='start', bold=True)
        s.line(56, y, 640, y, INK, 2)
        for j, v in enumerate(VALUES):
            if count('loam', v):
                s.rect(66 + j * 64, y - chance * u, 46, chance * u, ORANGE if chance < .1 else BLUE, opacity=.5)
                s.text(89 + j * 64, y - chance * u - 8 if chance < .1 else y - 36, words, bold=True)
            s.text(89 + j * 64, y + 20, v, size=15)
    s.arrow(610, 146, 610, 196, INK, 2.5)
    s.text(626, 176, ': 1/4', at='start', bold=True)
    return s


def column(t, num):
    s = Sheet(700, 250)
    s.text(350, 28, t['known'], bold=True)
    for i, (soil, n, words) in enumerate((('sand', 1, t['three']), ('clay', 2, t['two']), ('loam', 0, t['none']))):
        x = 30 + i * 220
        s.rect(x, 48, 200, 130, GROUND[soil], r=8)
        s.text(x + 100, 72, t['soil'][soil], bold=True)
        for k in range(n):
            tree(s, x + 100 + (k - (n - 1) / 2) * 70, 160, 4)
        s.text(x + 100, 208, words, size=18, bold=True)
    return s


def rods(t, num):
    s = Sheet(700, 330)

    def x(v):
        return 90 + 66 * v
    for r, (weights, m, title) in enumerate((((2, 1, 1), 4, t['right']), ((1, 1, 1), 14 / 3, t['wrong']))):
        y = 118 + r * 160
        s.line(x(0), y, x(8), y, BARK, 7)
        for (soil, g), w in zip(G.items(), weights, strict=True):
            side = 44 if r == 0 and w == 2 else 32 if r == 0 else 36
            s.rect(x(float(g)) - side / 2, y - 4 - side, side, side, GROUND[soil], INK, 1.4, r=3)
            s.text(x(float(g)), y - 12 - side, t['soil'][soil], size=15)
        for v in range(9):
            s.line(x(v), y + 4, x(v), y + 9, INK, 1.2)
            if abs(v - m) > .5 or r == 0 and v != 4:
                s.text(x(v), y + 26, v, size=14)
        s.poly([(x(m), y + 4), (x(m) - 13, y + 26), (x(m) + 13, y + 26)], BLUE if r == 0 else GREY)
        s.text(x(m), y + 46, num(round(m, 2)), bold=True)
        s.text(690, y - 70, title, at='end', size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((orchard, sorted_trees, table, row, column, rods, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
