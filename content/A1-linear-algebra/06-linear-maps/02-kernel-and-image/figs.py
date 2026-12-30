"""The six pictures of A1 6.2, drawn from the numbers of sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import APPLES, CAT, LAMP, MOUSE, S, T, slope

BRASS = '#b58b45'
TEXT = {
    'en': dict(
        inn='before the gate', out='after the gate', height='steps up', right='steps to the right', lying='(2, 0, 0) lying', standing='(0, 0, 2) upright', whole='(2, 0) whole', dot='(0, 0) a dot',
        ker='kernel: (0, 0, z)', im='image: the whole floor', room='the room', floor='the floor', nail='nail',
        things=['the cat', 'the lamp', 'the mouse'], up='steps up', shelf='3 to the right, 1 forward', all3='all three',
        a='first apple (g)', b='second apple (g)', reads='pointer', kernel='kernel', change='(−50, 50), in the kernel',
        x='place x', y='height', low='y = x²', high='y = x² + 3', diff='always 3', slope='slope 2 at x = 1, both',
        zero='0', start='start space', target='target space', same='differ by the kernel', one='one place', img='image', miss='nothing comes here',
        titles=['An umbrella that lies down passes the gate whole, an umbrella that stands upright becomes a dot',
                'A room with an upright line through the nail, a gate, and a floor',
                'A cat, a lamp and a mouse one above the other, and one single spot behind the gate',
                'Parallel lines for the readings 0, 100, 300 and 500, with four pairs of apples on the line 300',
                'Two parabolas, one three steps above the other, with equal slopes at the same place',
                'An egg for the start space with the kernel in it, a gate, and an egg for the target space with the image in it']),
    'vi': dict(
        inn='trước cổng', out='sau cổng', height='số bước lên cao', right='số bước sang phải', lying='(2, 0, 0) nằm', standing='(0, 0, 2) đứng', whole='(2, 0) còn nguyên', dot='(0, 0) dấu chấm',
        ker='hạt nhân: (0, 0, z)', im='ảnh: cả mặt sàn', room='căn phòng', floor='mặt sàn', nail='đinh',
        things=['con mèo', 'cái đèn', 'con chuột'], up='số bước lên cao', shelf='3 sang phải, 1 lên trước', all3='cả ba',
        a='quả thứ nhất (g)', b='quả thứ hai (g)', reads='kim chỉ', kernel='hạt nhân', change='(−50, 50), thuộc hạt nhân',
        x='vị trí x', y='độ cao', low='y = x²', high='y = x² + 3', diff='luôn cách 3', slope='độ dốc 2 tại x = 1, cả hai',
        zero='0', start='không gian nguồn', target='không gian đích', same='chênh nhau một vector của hạt nhân', one='một chỗ', img='ảnh', miss='không vật nào tới đây',
        titles=['Cái ô nằm qua cổng còn nguyên, cái ô đứng qua cổng thành dấu chấm',
                'Căn phòng có đường thẳng đứng qua chiếc đinh, một cánh cổng, và một mặt sàn',
                'Mèo, đèn và chuột con trên con dưới, và một chỗ duy nhất sau cổng',
                'Các đường thẳng song song ứng với số cân 0, 100, 300 và 500, có bốn cặp táo trên đường 300',
                'Hai parabol, đường nọ cao hơn đường kia ba bước, dốc như nhau tại cùng một chỗ',
                'Một hình bầu dục là không gian nguồn có hạt nhân bên trong, một cánh cổng, và một hình bầu dục là không gian đích có ảnh bên trong']),
}


def arch(s, x, y, w=50, h=96, colour=BRASS):
    r = w / 2
    s.path(f'M{x-r} {y}V{y-h+r}A{r} {r} 0 0 1 {x+r} {y-h+r}V{y}', '#fbf3df', colour, 7)
    s.line(x, y - 4, x, y - h + 6, colour, 1.5)
    s.dot(x + 7, y - h * .42, colour, 3)


def umbrella(s, x, y, length, upright, colour):
    """A closed umbrella whose point is away from (x, y)."""
    turn = -90 if upright else 0
    n = length
    s.add(f'<g transform="translate({x} {y}) rotate({turn})">'
          f'<path d="M0 0H{n}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
          f'<path d="M{n*.3} -9L{n*.92} -2V2L{n*.3} 9L{n*.36} 0z" fill="{colour}" stroke="{INK}" stroke-width="1.5"/>'
          f'<path d="M0 0c-14 0 -14 14 -4 14" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/></g>')


def umbrellas(t, num):
    s = Sheet(700, 250)
    y, u = 190, 60
    s.rect(10, y, 680, 4, GREY)
    s.text(150, 26, t['inn'], size=16, bold=True)
    s.text(550, 26, t['out'], size=16, bold=True)
    s.dot(50, y, INK, 5)
    umbrella(s, 50, y - 4, 2 * u, True, ORANGE)
    s.text(74, 100, t['standing'], ORANGE, at='start', size=15)
    umbrella(s, 50, y - 6, 2 * u, False, BLUE)
    s.text(110, y + 28, t['lying'], BLUE, size=15)
    arch(s, 350, y, 66, 140)
    umbrella(s, 480, y - 6, 2 * u, False, BLUE)
    s.dot(480, y - 2, ORANGE, 8)
    s.text(480, y - 34, t['dot'], ORANGE, size=15)
    s.text(540, y + 28, t['whole'], BLUE, size=15)
    return s


def slab(s, x, y, w, d, fill=SAND, stroke=GREY, opacity=1):
    """A piece of floor seen from the side: width w, depth d."""
    s.poly([(x, y), (x + w, y), (x + w + d, y - d * .8), (x + d, y - d * .8)], fill, stroke, 1.5, opacity)


def two_sides(t, num):
    s = Sheet(700, 300)
    slab(s, 30, 230, 170, 70)
    slab(s, 30, 90, 170, 70, 'none', PALE)
    for a, b in ((30, 230), (200, 230), (270, 174), (100, 174)):
        s.line(a, b, a, b - 140, PALE)
    s.line(150, 32, 150, 260, ORANGE, 5)
    s.dot(150, 202, INK, 6)
    s.text(140, 218, t['nail'], at='end', size=14)
    s.text(150, 22, t['ker'], ORANGE, size=16, bold=True)
    s.text(120, 288, t['room'] + ', ' + t['inn'], GREY, size=14)
    arch(s, 350, 240, 60, 120)
    s.text(350, 268, 'T', size=18, bold=True)
    slab(s, 430, 230, 170, 70, BLUE, BLUE, .25)
    s.dot(550, 202, INK, 6)
    s.arrow(290, 202, 312, 202, INK)
    s.arrow(390, 202, 420, 202, INK)
    s.text(550, 154, t['im'], BLUE, size=16, bold=True)
    s.text(530, 268, t['floor'] + ', ' + t['out'], GREY, size=14)
    return s


def shelf(t, num):
    s = Sheet(700, 330)
    y, u, x = 270, 38, 170
    s.arrow(60, y, 60, y - 6 * u, GREY, 1.5, head=9)
    for k in range(6):
        s.line(56, y - k * u, 64, y - k * u, GREY)
        s.text(46, y - k * u + (5 if k else -5), str(k), GREY, size=14)
    s.text(60, y - 6 * u - 12, t['up'], GREY, size=14)
    s.rect(20, y, 660, 4, GREY)
    s.rect(x - 40, y - 5 * u, 80, 5 * u, SAND, GREY)
    s.line(x - 40, y - 2 * u, x + 40, y - 2 * u, GREY, 2)
    s.add(kit.cat(x, y - CAT[2] * u, .85))
    s.path(f'M{x-9} {y-2*u}h18l-4 -8h-10z', INK)
    s.path(f'M{x-14} {y-2*u-10}h28l-7 -20h-14z', ORANGE, INK, 1.5)
    s.add(f'<ellipse cx="{x}" cy="{y-7}" rx="14" ry="7" fill="{GREY}"/><circle cx="{x+13}" cy="{y-10}" r="5.5" fill="{GREY}"/><circle cx="{x+15}" cy="{y-11}" r="1.2" fill="#fff"/>')
    s.path(f'M{x-14} {y-6}c-12 4 -14 -8 -22 -2', 'none', GREY, 2)
    for v, word in zip((CAT, LAMP, MOUSE), t['things'], strict=True):
        s.text(x + 52, y - v[2] * u - (12 if v[2] < 5 else 18), f'{word} ({v[0]}, {v[1]}, {v[2]})', at='start', size=15)
    s.text(x, y + 26, t['shelf'], GREY, size=14)
    arch(s, 430, y, 62, 130)
    s.text(430, y + 28, 'T', size=18, bold=True)
    s.dot(580, y, ORANGE, 8)
    a, b = T(CAT)
    s.text(580, y - 40, f'({a}, {b})', ORANGE, size=18, bold=True)
    s.text(580, y - 18, t['all3'], size=15)
    s.text(580, 40, t['out'], size=16, bold=True)
    return s


def streets(t, num):
    s = Sheet(700, 372)
    u = .72
    p = s.plane(90, 310, u, (0, 420), (0, 340), step=100, num=num)
    s.text(p(210, 0)[0], 354, t['a'], GREY, size=14)
    s.text(p(0, 340)[0] + 10, p(0, 340)[1] - 16, t['b'], GREY, at='start', size=14)
    for total, c, w in ((100, GREY, 2), (300, BLUE, 4), (500, GREY, 2)):
        lo, hi = max(0, total - 330), min(total, 410)
        s.line(*p(lo, total - lo), *p(hi, total - hi), c, w)
        s.text(p(hi, total - hi)[0] + 8, p(hi, total - hi)[1] - 14, str(total), c, at='start', size=16, bold=True)
    s.line(*p(-60, 60), *p(60, -60), ORANGE, 4)
    s.text(p(60, -60)[0] + 8, p(60, -60)[1] + 6, '0', ORANGE, at='start', size=16, bold=True)
    for a in APPLES:
        assert S(a) == 300
        x, y = p(*a)
        s.dot(x, y, INK, 6)
        s.text(x + 9, y - 8, f'({a[0]}, {a[1]})', at='start', size=14)
    for i, (c, word) in enumerate(((BLUE, f"{t['reads']} 300"), (GREY, f"{t['reads']} 100, 500"), (ORANGE, f"{t['reads']} 0: {t['kernel']}"))):
        s.line(450, 120 + 28 * i, 486, 120 + 28 * i, c, 4)
        s.text(496, 125 + 28 * i, word, c, at='start', size=15)
    s.arrow(*p(146, 154), *p(105, 195), ORANGE, 3)
    s.arrow(450, 204, 486, 204, ORANGE, 3)
    s.text(496, 209, t['change'], ORANGE, at='start', size=15)
    return s


def hills(t, num):
    s = Sheet(700, 330)
    p = s.plane(300, 280, 62, (-2, 2), (0, 7), step=1, unit_y=33, num=lambda k: '' if k == 3 else num(k))
    s.text(290, p(0, 3)[1] - 5, '3', GREY, at='end', size=14)
    s.text(300, 322, t['x'], GREY, size=14)
    s.text(312, p(0, 7)[1] - 16, t['y'], GREY, at='start', size=14)
    xs = [x / 20 for x in range(-38, 39)]
    for lift, c in ((0, BLUE), (3, ORANGE)):
        s.curve([p(x, x * x + lift) for x in xs], c, 3.5)
        m = slope([lift, 0, 1])[1]  # the slope at x = 1
        s.line(*p(.4, 1 + lift - .6 * m), *p(1.6, 1 + lift + .6 * m), INK, 2, '6 4')
        s.dot(*p(1, 1 + lift), INK, 5)
        s.text(p(1.9, 3.6 + lift)[0] + 14, p(1.9, 3.3 + lift)[1], t['high' if lift else 'low'], c, at='start', size=17, bold=True)
    for x in (-1.7, -1):
        s.arrow(*p(x, x * x + .15), *p(x, x * x + 2.85), GREY, 2)
    s.text(p(-1.8, 0)[0] - 8, p(0, 4.4)[1] + 4, t['diff'], GREY, at='end', size=14)
    s.line(450, 230, 486, 230, INK, 2, '6 4')
    s.text(496, 235, t['slope'], at='start', size=15)
    return s


def eggs(t, num):
    s = Sheet(700, 310)
    s.add(f'<ellipse cx="165" cy="160" rx="150" ry="122" fill="{SAND}" stroke="{GREY}" stroke-width="2"/><ellipse cx="555" cy="160" rx="132" ry="122" fill="{SAND}" stroke="{GREY}" stroke-width="2"/>')
    s.text(165, 26, t['start'], size=16, bold=True)
    s.text(555, 26, t['target'], size=16, bold=True)
    s.add(f'<ellipse cx="165" cy="222" rx="80" ry="34" fill="{ORANGE}" fill-opacity=".3" stroke="{ORANGE}" stroke-width="2"/>')
    s.text(150, 214, t['kernel'], ORANGE, size=16, bold=True)
    s.dot(165, 236, INK, 5)
    s.add(f'<ellipse cx="555" cy="188" rx="86" ry="74" fill="{BLUE}" fill-opacity=".22" stroke="{BLUE}" stroke-width="2"/>')
    s.text(555, 166, t['img'], BLUE, size=16, bold=True)
    s.dot(540, 236, INK, 5)
    s.text(554, 241, t['zero'], at='start', size=16)
    s.text(555, 84, t['miss'], GREY, size=14)
    for x, y in ((234, 206), (172, 236), (205, 246)):
        s.dot(x - 7, y, ORANGE if y != 236 else INK, 4)
        s.arrow(x, y, 528, 236, ORANGE, 2)
    for x in (120, 210):
        s.dot(x, 110, BLUE, 6)
        s.arrow(x + 8, 111, 518, 190, BLUE, 2)
    s.dot(526, 192, BLUE, 6)
    s.text(540, 198, t['one'], BLUE, at='start', size=14)
    s.arrow(128, 104, 202, 104, INK, 1.8, head=8)
    words = t['same'].split(' ')
    half = len(words) // 2 if len(words) > 4 else len(words)
    s.text(165, 74 if half < len(words) else 90, ' '.join(words[:half]), size=14)
    if half < len(words):
        s.text(165, 92, ' '.join(words[half:]), size=14)
    return s


PICTURES = [umbrellas, two_sides, shelf, streets, hills, eggs]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
