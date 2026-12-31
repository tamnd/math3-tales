"""The pictures of tale 7.6."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import ROWS

STONE = '#dcd8cc'
TEXT = {
    'en': dict(row='row', l='left', r='right', L='L', R='R', a='Euclid at a stone', a1='left or right, turn after turn', b='A row of brackets', b1='a or b, bracket after bracket',
               m='The same rows of letters', m1='row n, stone k: k times R, or k times b', x='Sum of the two above', x1='the last letter: L or R', y='Choose k out of n', y1='the places of the R', z='Binomial theorem', z1='(a + b) to the n',
               t1='A triangle of stones, rows 0 to 4, with the cat at the top', t2='Two stones of row 3 and the middle stone of row 4', t3='A triangle of numbers, rows 0 to 6', t4='A square floor of 8 by 8 tiles with two square carpets', t5='Row 4 and row 5 with two arrows from each number of row 4', t6='Boxes that carry the results'),
    'vi': dict(row='hàng', l='trái', r='phải', L='T', R='P', a='Euclid trên phiến đá', a1='trái hoặc phải, hết lần này đến lần khác', b='Một dãy dấu ngoặc', b1='a hoặc b, hết ngoặc này đến ngoặc khác',
               m='Chung một loại dãy chữ', m1='hàng n, phiến k: có k chữ P, hay k chữ b', x='Tổng của hai số ở trên', x1='chữ cuối cùng: T hoặc P', y='Chọn k trong n', y1='chỗ của các chữ P', z='Định lý nhị thức', z1='(a + b) mũ n',
               t1='Tam giác các phiến đá, hàng 0 đến hàng 4, con mèo ở trên đỉnh', t2='Hai phiến của hàng 3 và phiến giữa của hàng 4', t3='Tam giác các số, hàng 0 đến hàng 6', t4='Nền vuông 8 nhân 8 viên gạch với hai tấm thảm vuông', t5='Hàng 4 và hàng 5, mỗi số của hàng 4 có hai mũi tên', t6='Các ô đỡ lấy kết luận'),
}


def stone(s, x, y, words='', w=30, h=19, fill=STONE, colour=INK, size=18):
    s.path(f'M{x - w} {y + 2}Q{x - w + 2} {y - h} {x - w * .4} {y - h}L{x + w * .5} {y - h + 2}Q{x + w} {y - h + 3} {x + w} {y}Q{x + w - 3} {y + h} {x + w * .4} {y + h}L{x - w * .5} {y + h - 1}Q{x - w} {y + h - 2} {x - w} {y + 2}z',
           fill=fill, stroke=INK, width=1.5)
    if words != '':
        s.text(x, y + 6, words, colour, bold=True, size=size)


def triangle(s, rows, cx, y, dx, dy, colours, numbers=True, **stones):
    """The stones of the triangle. The left turn goes half a place to the left, the right turn half a place to the right."""
    at = lambda n, k: (cx + (k - n / 2) * dx, y + n * dy)
    for n in range(rows - 1):
        for k in range(n + 1):
            for m in (k, k + 1):
                (a, b), (c, d) = at(n, k), at(n + 1, m)
                s.line(a, b, c, d, GREY, 1.8)
    for n in range(rows):
        for k in range(n + 1):
            stone(s, *at(n, k), ROWS[n][k] if numbers else '', fill=colours.get((n, k), STONE), colour='#fff' if (n, k) in colours else INK, **stones)
    return at


def draw(lang, t, num):
    s = Sheet(700, 354)
    at = triangle(s, 5, 366, 64, 112, 64, {}, numbers=False, w=36, h=19)
    for n in range(5):
        s.text(66, 70 + 64 * n, f"{t['row']} {n}", bold=True)
    s.add(kit.cat(366, 58, .8, look=1))
    for k in range(5):
        s.text(at(4, k)[0], 326, k, bold=True)
    s.text(322, 96, t['l'], at='end', size=15)
    s.text(410, 96, t['r'], at='start', size=15)
    s.save('01', lang, t['t1'])

    s = Sheet(700, 300)
    words = lambda w: w.replace('L', t['L']).replace('R', t['R'])
    for x, ways, last, c in ((200, ('RLL', 'LRL', 'LLR'), 'R', BLUE), (500, ('RRL', 'RLR', 'LRR'), 'L', ORANGE)):
        for i, w in enumerate(ways):
            s.text(x + 76 * (i - 1), 34, words(w), c, bold=True, size=17)
            s.arrow(x + 76 * (i - 1), 44, x + 22 * (i - 1), 78, GREY, 1.8, head=9)
        stone(s, x, 104, 3, 46, 23)
        side = 1 if x < 350 else -1
        s.arrow(x + 40 * side, 128, 350 - 46 * side, 194, c, 3)
        s.text(x + 60 * side, 178, words(last), c, bold=True, size=20)
    stone(s, 350, 214, 6, 52, 25, size=22)
    for i, w in enumerate(('RLLR', 'LRLR', 'LLRR', 'RRLL', 'RLRL', 'LRRL')):
        s.text(100 + 100 * i, 276, words(w), BLUE if i < 3 else ORANGE, bold=True, size=17)
    s.save('02', lang, t['t2'])

    s = Sheet(700, 392)
    triangle(s, 7, 372, 32, 86, 54, {(3, 1): BLUE, (3, 2): BLUE, (4, 2): ORANGE}, w=29, h=18)
    for n in range(7):
        s.text(52, 38 + 54 * n, f"{t['row']} {n}")
    s.save('03', lang, t['t3'])

    s = Sheet(700, 336)
    u, x, y = 34, 214, 46
    for i in range(8):
        for j in range(8):
            s.rect(x + i * u, y + j * u, u, u, '#f4efe2', '#b9ae97', 1.2)
    for a, n, c in ((0, 5, BLUE), (5, 3, ORANGE)):
        s.rect(x + a * u + 1, y + a * u + 1, n * u - 2, n * u - 2, c, c, 1, r=4, opacity=.8)
        s.rect(x + a * u + 8, y + a * u + 8, n * u - 16, n * u - 16, 'none', '#fff', 2, r=3)
        s.text(x + (a + n / 2) * u, y - 14, n, c, bold=True, size=19)
        s.text(x - 18, y + (a + n / 2) * u + 6, n, c, bold=True, size=19)
        s.line(x + a * u + 3, y - 6, x + (a + n) * u - 3, y - 6, c, 3)
        s.line(x - 6, y + a * u + 3, x - 6, y + (a + n) * u - 3, c, 3)
    s.add(kit.cat(x + 6.4 * u, y + 3.6 * u, .8, look=-1))
    s.rect(x, y, 8 * u, 8 * u, 'none', INK, 2.4)
    s.save('04', lang, t['t4'])

    s = Sheet(700, 250)
    up, down = ('a⁴', 'a³b', 'a²b²', 'ab³', 'b⁴'), ('a⁵', 'a⁴b', 'a³b²', 'a²b³', 'ab⁴', 'b⁵')
    for k in range(5):
        a = 126 + 112 * k
        for m, c in ((k, BLUE), (k + 1, ORANGE)):
            s.arrow(a + (-14 if m == k else 14), 90, 70 + 112 * m + (12 if m == k else -12), 164, c, 2.6)
        stone(s, a, 66, ROWS[4][k], 34, 20)
        s.text(a, 34, up[k], size=17)
    for k in range(6):
        stone(s, 70 + 112 * k, 188, ROWS[5][k], 34, 20)
        s.text(70 + 112 * k, 232, down[k], size=17)
    s.text(76, 122, '· a', BLUE, bold=True, size=18)
    s.text(626, 122, '· b', ORANGE, bold=True, size=18)
    s.save('05', lang, t['t5'])

    s = Sheet(700, 372)
    for i, k in enumerate('ab'):
        x = 20 + 340 * i
        s.rect(x, 288, 320, 72, SAND, INK, r=9)
        s.text(x + 160, 318, t[k], bold=True)
        s.text(x + 160, 342, t[k + '1'], size=15)
        s.arrow(x + 160, 284, 280 + 140 * i, 228, INK, 2)
    s.rect(150, 152, 400, 72, '#fff', BLUE, 2.5, r=9)
    s.text(350, 182, t['m'], bold=True, size=18)
    s.text(350, 206, t['m1'], size=15)
    for i, k in enumerate('xyz'):
        x = 8 + 230 * i
        s.arrow(260 + 90 * i, 148, x + 112, 94, INK, 2)
        s.rect(x, 16, 224, 72, '#fff', ORANGE, 2.5, r=9)
        s.text(x + 112, 46, t[k], bold=True)
        s.text(x + 112, 70, t[k + '1'], size=15)
    s.save('06', lang, t['t6'])


both(draw, TEXT)
