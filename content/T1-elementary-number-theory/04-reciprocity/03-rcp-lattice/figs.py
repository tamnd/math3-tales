"""The six pictures of T1 4.3: two slates, the field with the rope, the three steps, the shapes of the fields, a tree on the rope."""
from math import cos, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import PAIRS, ROWS, field, strokes

HE, SHE = ('bernard', dict(coat='#5d7a3a')), ('nell', dict(coat='#a9772a', hair='#c9c5bd'))
STONE, GRASS, SLATE = '#efece4', '#d5e2c4', '#3f4a4d'
TEXT = {
    'en': dict(
        hers='her slate', his='his slate, turned', walk='walk', strokes='strokes',
        left='trees of Pirrakarr', right='trees of Quennadom', rope='rope', near='15 cm', to='towards (11, 7)',
        steps=[('two bells', '7 strokes and', '8 strokes'), ('two heaps', '7 trees below,', '8 above the rope'), ('one field', '5 columns, 3 rows', '15 trees')],
        odd=['odd number of trees:', 'one count even, one odd,', 'answers opposite'], even=['even number of trees:', 'both even or both odd,', 'answers agree'],
        opp='opposite', agree='agree', trees='trees', on='claimed by both', count='14 + 15 strokes, but 28 trees',
        road=[('Two slates', 'one turned on its side'), ('One stone', 'decides whose tree'), ('The rope', 'touches no tree'),
              ('Fifteen', '7 + 8 = 5 times 3'), ('The shape', 'odd only for two threes'), ('Common factor', 'a tree on the rope')],
        titles=['Two slates with five columns and three rows. On hers the dots stand at the bottom right, on his at the top left',
                'A field with five columns and three rows of trees. A rope runs from the corner between the trees towards the point (11, 7). Seven trees below it are blue, eight above it are orange. Pirrakarr stands above and Quennadom below. A round window shows how close the rope passes to the tree at (3, 2)',
                'Three boxes joined by arrows: two bells, two heaps of trees, one field. Below them the two cases, odd and even',
                'Five small fields with blue and orange trees. The fields with 15 and 3 trees are marked as opposite, those with 6, 10 and 18 trees as agree',
                'A field of seven columns and four rows. The rope goes through the tree at (5, 3), which is half blue and half orange',
                'Six steps: two slates, one stone, the rope, fifteen, the shape, the common factor']),
    'vi': dict(
        hers='bảng của bà', his='bảng của ông, xoay ngang', walk='chuyến', strokes='tiếng chuông',
        left='cây của ông Pirrakarr', right='cây của bà Quennadom', rope='sợi dây', near='15 cm', to='về phía (11, 7)',
        steps=[('hai quả chuông', '7 tiếng và', '8 tiếng'), ('hai phần cây', '7 cây dưới dây,', '8 cây trên dây'), ('một thửa ruộng', '5 cột, 3 hàng', '15 cây')],
        odd=['tổng số cây lẻ:', 'một bên chẵn, một bên lẻ,', 'trả lời trái nhau'], even=['tổng số cây chẵn:', 'cùng chẵn hoặc cùng lẻ,', 'trả lời giống nhau'],
        opp='trái nhau', agree='giống nhau', trees='cây', on='cả hai cùng nhận', count='14 + 15 tiếng chuông, mà chỉ có 28 cây',
        road=[('Hai tấm bảng', 'một tấm xoay ngang'), ('Một phiến đá', 'định cây của ai'), ('Sợi dây', 'không chạm cây nào'),
              ('Mười lăm', '7 + 8 = 5 nhân 3'), ('Hình dạng', 'lẻ khi cùng dư 3'), ('Ước chung', 'một cây trên dây')],
        titles=['Hai tấm bảng năm cột ba hàng. Trên bảng của bà các chấm nằm ở góc phải phía dưới, trên bảng của ông ở góc trái phía trên',
                'Thửa ruộng năm cột ba hàng cây. Sợi dây chạy từ góc ruộng, luồn giữa các cây, về phía điểm (11, 7). Bảy cây dưới dây màu xanh, tám cây trên dây màu cam. Ông Pirrakarr đứng phía trên, bà Quennadom đứng phía dưới. Một khung tròn cho thấy dây đi sát cây ở (3, 2) đến mức nào',
                'Ba ô nối bằng mũi tên: hai quả chuông, hai phần cây, một thửa ruộng. Bên dưới là hai trường hợp lẻ và chẵn',
                'Năm thửa ruộng nhỏ với cây xanh và cây cam. Ruộng 15 cây và 3 cây ghi trái nhau, ruộng 6, 10 và 18 cây ghi giống nhau',
                'Thửa ruộng bảy cột bốn hàng. Sợi dây đi xuyên qua cây ở (5, 3), cây này nửa xanh nửa cam',
                'Sáu bước: hai tấm bảng, một phiến đá, sợi dây, mười lăm, hình dạng, ước chung']),
}


def tree(s, x, y, colour, r=13):
    s.line(x, y + r * .5, x, y + r * 1.45, '#7a5a3c', max(2.5, r / 4))
    s.dot(x, y, colour, r)


def slates(t, num):
    s = Sheet(700, 300)
    for x0, name, names, side in ((70, t['hers'], (t['walk'], t['strokes']), 0), (400, t['his'], (t['strokes'], t['walk']), 1)):
        s.rect(x0 - 8, 44, 266, 176, '#b98a55', INK, 1.5, 6)
        s.rect(x0, 52, 250, 160, SLATE)
        s.text(x0 + 125, 28, name, size=17, bold=True)
        for x in range(1, 6):
            s.text(x0 + 45 * x - 10, 242, x, bold=not side)
        for y in range(1, 4):
            s.text(x0 - 22, 218 - 46 * y + 5, y, bold=bool(side))
        s.text(x0 + 125, 270, names[0], size=15, italic=True)
        s.add(f'<text x="{x0 - 44}" y="132" text-anchor="middle" font-size="15" font-style="italic" fill="{INK}" transform="rotate(-90 {x0 - 44} 132)">{names[1]}</text>')
        for a, n in enumerate(strokes(11, 7) if side else strokes(7, 11), 1):
            for b in range(1, n + 1):
                x, y = (b, a) if side else (a, b)
                s.dot(x0 + 45 * x - 10, 218 - 46 * y, '#f0b98c' if side else '#a9cdf0', 9)
    return s


def rope(t, num):
    s, u = Sheet(700, 470), 54
    x0, y0 = 66, 420

    def p(x, y):
        return x0 + u * x, y0 - u * y
    s.rect(*p(0, 3.5), 5.5 * u, 3.5 * u, GRASS, GREY, 1.5)
    for k in range(1, 12):
        s.text(p(k, 0)[0], y0 + 22, k, size=14, colour=INK if k < 6 else GREY)
    for k in range(1, 8):
        s.text(x0 - 16, p(0, k)[1] + 5, k, size=14, colour=INK if k < 4 else GREY)
    s.line(*p(0, 0), *p(11.4, 0), GREY, 1.5)
    s.line(*p(0, 0), *p(0, 7.4), GREY, 1.5)
    s.line(*p(0, 0), *p(11, 7), '#8a6a45', 3.5)
    s.dot(*p(0, 0), INK, 6)
    s.dot(*p(11, 7), INK, 6)
    s.text(p(11, 7)[0] - 16, p(11, 7)[1] + 2, t['to'], at='end', size=15)
    s.text(p(7.4, 4.9)[0] - 8, p(7, 5)[1] - 4, t['rope'], at='end', size=15, italic=True)
    below, _, above = field(11, 7)
    for c, trees in ((BLUE, below), (ORANGE, above)):
        for x, y in trees:
            tree(s, *p(x, y), c, 12)
    # the two keepers, back to back
    s.add(kit.person(HE, 150, 222, .72, -1))
    s.add(kit.person(SHE, 408, 416, .72, 1))
    s.line(182, 214, 182, 152, '#7a5a3c', 4)
    s.poly([(175, 214), (189, 214), (187, 232), (177, 232)], '#9aa3a8', INK, 1.2)
    s.text(212, 178, t['left'], ORANGE, at='start', size=15, bold=True)
    # the window on the tree at (3, 2)
    cx, cy, r, m = 566, 276, 84, 300
    s.add(f'<clipPath id="loupe"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>')
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{GRASS}" stroke="{INK}" stroke-width="2"/><g clip-path="url(#loupe)">')
    tx, ty = cx - 14, cy - 12
    # the rope passes through (3, 21/11): a little below the tree
    s.line(tx - m, ty + m / 11 + m * 7 / 11, tx + m, ty + m / 11 - m * 7 / 11, '#8a6a45', 6)
    s.add('</g>')
    s.dot(tx, ty, ORANGE, 8)
    d = m / 11 * cos(radians(32.47))
    fx, fy = tx + d * sin(radians(32.47)), ty + d * cos(radians(32.47))
    s.line(tx, ty, fx, fy, INK, 2)
    s.text(tx + 20, ty + 48, t['near'], at='start', size=15, bold=True)
    s.text(tx - 12, ty - 14, '(3, 2)', size=15)
    s.ring(*p(3, 2), 19, 19, INK, 1.5)
    s.line(p(3, 2)[0] + 19, p(3, 2)[1] - 3, cx - r, cy - 10, GREY, 1.2, '4 4')
    s.text(p(7, 0)[0] + 10, p(0, .4)[1] + 4, t['right'], BLUE, at='start', size=15, bold=True)
    return s


def steps(t, num):
    s = Sheet(700, 300)
    for i, (head, a, b) in enumerate(t['steps']):
        x = 20 + 236 * i
        s.rect(x, 20, 188, 118, (STONE, STONE, GRASS)[i], INK, 1.5, 8)
        s.text(x + 94, 50, head, size=17, bold=True)
        s.text(x + 94, 84, a)
        s.text(x + 94, 110, b)
        if i < 2:
            s.arrow(x + 192, 79, x + 232, 79, INK, 2.5)
    for x, words, c in ((90, t['odd'], ORANGE), (390, t['even'], BLUE)):
        s.rect(x, 184, 260, 100, '#fff', c, 2, 8)
        for j, w in enumerate(words):
            s.text(x + 130, 212 + 27 * j, w, bold=j == 2)
    s.arrow(585, 142, 540, 180, INK, 2.5)
    s.arrow(500, 142, 290, 182, INK, 2.5)
    return s


def shapes(t, num):
    s, u = Sheet(700, 330), 30
    for (p, q, cols, rows, below, above, *_), (x0, top) in zip(ROWS, ((60, 40), (320, 40), (520, 40), (130, 200), (410, 200)), strict=True):
        s.rect(x0, top, cols * u, rows * u, GRASS, GREY, 1.5)
        lo, _, hi = field(p, q)
        for c, trees in ((BLUE, lo), (ORANGE, hi)):
            for x, y in trees:
                s.dot(x0 + (x - .5) * u, top + (rows - y + .5) * u, c, 9)
        mid = x0 + cols * u / 2
        s.text(mid, top - 12, f"{p} | {q}", size=16, bold=True)
        s.text(mid, top + 90 + 22 if top < 100 else top + rows * u + 22, f"{below} + {above} = {cols * rows}: {t['opp'] if cols * rows % 2 else t['agree']}", ORANGE if cols * rows % 2 else INK, size=15, bold=bool(cols * rows % 2))
    assert len(PAIRS) == 5
    return s


def blame(t, num):
    s, u = Sheet(700, 330), 62
    x0, y0 = 60, 286

    def p(x, y):
        return x0 + u * x, y0 - u * y
    s.rect(*p(0, 4.5), 7.5 * u, 4.5 * u, GRASS, GREY, 1.5)
    s.line(*p(0, 0), *p(7.5, 4.5), '#8a6a45', 3.5)
    s.dot(*p(0, 0), INK, 6)
    below, on, above = field(15, 9)
    for c, trees in ((BLUE, below), (ORANGE, above)):
        for x, y in trees:
            tree(s, *p(x, y), c, 13)
    (x, y), = on
    tx, ty = p(x, y)
    tree(s, tx, ty, BLUE, 16)
    s.path(f'M{tx} {ty - 16}A16 16 0 0 0 {tx} {ty + 16}Z', ORANGE)
    s.ring(tx, ty, 24, 24, INK, 2)
    s.line(tx + 24, ty, 560, ty, INK, 1.5, '4 4')
    s.text(566, ty - 4, '(5, 3)', at='start', bold=True)
    s.text(566, ty + 18, t['on'], at='start', size=15)
    for k in range(1, 8):
        s.text(p(k, 0)[0], y0 + 20, k, size=14)
    for k in range(1, 5):
        s.text(x0 - 14, p(0, k)[1] + 5, k, size=14)
    s.text(p(3.75, 0)[0], y0 + 41, t['count'], size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for k, make in enumerate((slates, rope, steps, shapes, blame, road)):
        make(t, num).save(f'{k + 1:02d}', lang, t['titles'][k])


both(draw, TEXT)
