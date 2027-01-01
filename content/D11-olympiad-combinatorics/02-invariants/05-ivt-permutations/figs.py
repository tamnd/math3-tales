"""The seven pictures of D11 2.5, drawn from the boxes of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BOTH, CUPS, GOAL, OLIVER, PRIZE, ring, walk, wrong

TEXT = {
    'en': dict(
        counter='on the counter', wins='wins the lamp', gap='gap', pairs='wrong pairs', home='home', after='after 16 steps', even='2 wrong pairs', first='1, 2, 3 in order', second='3 and 2 swapped',
        road=[('A prize', '14 and 15 stand wrong'), ('Wrong pairs', 'one of them: odd'), ('Each swap', 'odd to even and back'),
              ('The gap at home', 'even number of steps'), ('Never 0', 'the lamp stays'), ('Two pairs wrong', 'nothing is forbidden')],
        titles=['Two boxes with fifteen tiles. Left 15 stands before 14, right all tiles are in order',
                'A box in which 14 and 15 are right and 12 stands before 11',
                'Six rows of cups: 5 walks three steps to the right, then 1 walks two steps to the left. The numbers of wrong pairs are 7, 6, 7, 6, 5, 4',
                'A box with white and grey squares. The gap walks eight steps and comes back to its corner, numbered 0 to 8',
                'A box in which 2 stands before 1 and 15 stands before 14',
                'Two rings with twelve small boxes each. No line joins the two rings',
                'Six steps: a prize, wrong pairs, each swap, the gap at home, never 0, two pairs wrong']),
    'vi': dict(
        counter='trên quầy', wins='đúng thứ tự', gap='trống', pairs='số cặp ngược', home='nhà', after='sau 16 bước', even='2 cặp ngược', first='1, 2, 3 đúng thứ tự', second='3 và 2 đổi chỗ',
        road=[('Giải thưởng', '14 và 15 đứng sai'), ('Cặp ngược', 'có một cặp: lẻ'), ('Mỗi phép đổi chỗ', 'đảo chẵn và lẻ'),
              ('Ô trống ở nhà', 'số bước chẵn'), ('Không bao giờ 0', 'chiếc đèn ở lại'), ('Hai cặp ngược', 'không có gì bị cấm')],
        titles=['Hai chiếc hộp mười lăm viên. Bên trái 15 đứng trước 14, bên phải mọi viên đúng thứ tự',
                'Chiếc hộp có 14 và 15 đúng chỗ, còn 12 đứng trước 11',
                'Sáu hàng cốc: cốc 5 đi ba bước sang phải, rồi cốc 1 đi hai bước sang trái. Số cặp ngược là 7, 6, 7, 6, 5, 4',
                'Chiếc hộp có ô trắng và ô xám. Ô trống đi tám bước rồi về góc của mình, đánh số từ 0 đến 8',
                'Chiếc hộp có 2 đứng trước 1 và 15 đứng trước 14',
                'Hai vòng, mỗi vòng mười hai chiếc hộp nhỏ. Không đường nào nối hai vòng',
                'Sáu bước: giải thưởng, cặp ngược, mỗi phép đổi chỗ, ô trống ở nhà, không bao giờ 0, hai cặp ngược']),
}


def box(s, x, y, tiles, wide, u=52, mark=(), size=18):
    """A box with the tiles; the largest number is the gap."""
    high = len(tiles) // wide
    s.rect(x - 6, y - 6, wide * u + 12, high * u + 12, SAND, INK, 2, 8)
    for i, n in enumerate(tiles):
        a, b = x + u * (i % wide), y + u * (i // wide)
        if n == len(tiles):
            s.add(f'<rect x="{a + 3}" y="{b + 3}" width="{u - 6}" height="{u - 6}" rx="4" fill="#fff" stroke="{GREY}" stroke-width="1.5" stroke-dasharray="4 4"/>')
            continue
        s.rect(a + 2, b + 2, u - 4, u - 4, '#fff', INK, 1.5, 4)
        s.rect(a + 2, b + 2, u - 4, u - 4, ORANGE if n in mark else BLUE, None, 1, 4, .4 if n in mark else .12)
        s.text(a + u / 2, b + u / 2 + size * .35, n, bold=True, size=size)


def two(t, num):
    s = Sheet(700, 275)
    for x, tiles, mark, name in ((80, PRIZE, (14, 15), t['counter']), (412, GOAL, (), t['wins'])):
        box(s, x, 16, tiles, 4, 52, mark)
        s.text(x + 104, 258, name, bold=True)
    s.arrow(312, 120, 384, 120, ORANGE, 3, '7 6')
    s.text(348, 106, '?', bold=True, size=22)
    return s


def one(t, num, tiles, mark, name):
    s = Sheet(700, 275)
    box(s, 246, 16, tiles, 4, 52, mark)
    s.text(350, 258, name, bold=True)
    return s


def cup(s, x, y, n, on):
    shape = [(x - 20, y - 17), (x + 20, y - 17), (x + 14, y + 17), (x - 14, y + 17)]
    s.poly(shape, '#fff', INK, 1.5)
    s.poly(shape, ORANGE if on else BLUE, None, 1, .45 if on else .15)
    s.text(x, y + 6, n, bold=True, size=17)


def stroll(t, num):
    rows = walk(CUPS, 5, 1)
    s = Sheet(700, 72 * len(rows) + 30)
    s.text(610, 24, t['pairs'], size=15)
    for i, row in enumerate(rows):
        y = 60 + 72 * i
        for k, n in enumerate(row):
            cup(s, 80 + 84 * k, y, n, n in (5, 1))
        s.text(610, y + 6, len(wrong(row)), bold=True, size=20)
        if i + 1 < len(rows):
            a, b = [k for k in range(6) if row[k] != rows[i + 1][k]]
            for p, q in ((a, b), (b, a)):
                strong = row[p] == (5 if i < 3 else 1)
                s.arrow(80 + 84 * p, y + 21, 80 + 84 * q, y + 49, ORANGE if strong else GREY, 3 if strong else 1.5)
    return s


def trip(t, num):
    s = Sheet(700, 290)
    u, x0, y0 = 62, 226, 16
    for r in range(4):
        for c in range(4):
            s.rect(x0 + u * c, y0 + u * r, u, u, PALE if (r + c) % 2 else '#fff', INK, 1.5)
    way = [(3, 3), (3, 2), (2, 2), (2, 1), (1, 1), (1, 2), (1, 3), (2, 3), (3, 3)]

    def mid(p):
        return x0 + u * p[1] + u / 2, y0 + u * p[0] + u / 2
    for p, q in zip(way, way[1:], strict=False):
        (a, b), (c, d) = mid(p), mid(q)
        f = 17 / u
        s.arrow(a + (c - a) * f, b + (d - b) * f, c - (c - a) * f, d - (d - b) * f, ORANGE, 2.5)
    for k, p in enumerate(way[:-1]):
        x, y = mid(p)
        s.text(x, y + 6, k if k else '0, 8', bold=True, size=17 if k else 14)
    s.text(x0 + 4 * u + 14, y0 + 3.5 * u + 6, t['home'], at='start', bold=True)
    return s


def rings(t, num):
    s = Sheet(700, 400)
    for cx, start, name in ((178, (1, 2, 3, 4), t['first']), (522, (1, 3, 2, 4), t['second'])):
        states = ring(start)
        side = [(0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (3, 3), (2, 3), (1, 3), (0, 3), (0, 2), (0, 1)]
        places = [(cx - 126 + 84 * a, 44 + 88 * b) for a, b in side]
        for (a, b), (c, d) in zip(places, places[1:] + places[:1], strict=True):
            s.line(a, b, c, d, ORANGE, 2.5)
        for (x, y), state in zip(places, states, strict=True):
            u = 32
            for i, n in enumerate(state):
                a, b = x - u + u * (i % 2), y - u + u * (i // 2)
                s.rect(a, b, u, u, SAND if n == 4 else '#fff', INK, 1.3)
                if n < 4:
                    s.text(a + u / 2, b + u / 2 + 7.5, n, bold=True, size=21)
        s.text(cx, 378, name, bold=True)
    s.line(350, 20, 350, 385, GREY, 1.5, '5 6')
    return s


def road(t, num):
    s = Sheet(700, 220)
    s.road(t['road'])
    return s


PICTURES = (two, lambda t, num: one(t, num, OLIVER, (11, 12), t['after']), stroll, trip,
            lambda t, num: one(t, num, BOTH, (1, 2, 14, 15), t['even']), rings, road)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
