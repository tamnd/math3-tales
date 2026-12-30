"""The six pictures of G1 10.1, drawn from the harbour town, the matchbox and Arrow Street in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BAKERY, LIGHTHOUSE, crane, crow, postman, topologies

GREEN = '#2f7d6b'
DASH = 'stroke-dasharray="6 5"'
TEXT = {
    'en': dict(
        bakery='bakery', light='lighthouse', east='east', north='north',
        ways=['the crow, straight', 'the postman, by streets', 'the crane, by time'], sums=['√(3² + 4²) = ', '3 + 4 = ', 'the longer of 3 and 4 = '],
        balls=['crane, radius 1', 'crow, radius 1', 'postman, radius 1', 'crane, radius ½'], block='1 block',
        yes='a ruler fits', no='no ruler', open='edge of an open set',
        three=['Hausdorff', 'first countable', 'normal'], under=['two balls of half the distance', 'radius 1, 1/2, 1/3, 1/4, …', 'closed sets A and C'],
        look='the windows look to the right', wants='wants', first='first house, in the piece', last='last house, not in it',
        road=[('Four promises', 'what a distance is'), ('Balls', 'and a list of open sets'), ('Two lists', 'the same: the ruler fits'),
              ('Two stones', 'no ruler fits'), ('Three tests', 'every ruler brings them'), ('Arrow Street', 'tests passed, no ruler')],
        titles=['A map with square blocks. Three ways lead from the bakery at (0, 0) to the lighthouse at (3, 4). Their numbers are 5, 7 and 4',
                'Around one point lie a large square, a circle, a square on its corner and a small square, each inside the one before',
                'Four small worlds with the stones a and b and dashed edges around the open sets. Only the last world has a ruler',
                'Three pictures: two balls that do not meet, four balls one inside the other, two closed sets with an open set around each',
                'A row of houses with windows to the right. Three residents have a piece of street that starts at their own house',
                'Six steps: four promises, balls, two lists, two stones, three tests, Arrow Street']),
    'vi': dict(
        bakery='lò bánh', light='hải đăng', east='đông', north='bắc',
        ways=['con quạ, bay thẳng', 'người đưa thư, theo phố', 'cần cẩu, tính thời gian'], sums=['√(3² + 4²) = ', '3 + 4 = ', 'số lớn hơn trong 3 và 4 = '],
        balls=['cần cẩu, bán kính 1', 'quạ, bán kính 1', 'người đưa thư, bán kính 1', 'cần cẩu, bán kính ½'], block='1 ô phố',
        yes='có thước vừa', no='không có thước', open='mép của một tập mở',
        three=['Hausdorff', 'đếm được thứ nhất', 'chuẩn tắc'], under=['bán kính bằng nửa khoảng cách', 'bán kính 1, 1/2, 1/3, 1/4, …', 'hai tập đóng A và C'],
        look='cửa sổ nhìn sang phải', wants='đòi', first='nhà đầu, thuộc đoạn phố', last='nhà cuối, không thuộc',
        road=[('Bốn lời hứa', 'thế nào là khoảng cách'), ('Quả cầu', 'và danh sách tập mở'), ('Hai danh sách', 'giống nhau: thước vừa'),
              ('Hai viên đá', 'không có thước vừa'), ('Ba bài kiểm tra', 'có thước thì phải đỗ'), ('Phố Mũi Tên', 'đỗ cả, mà không có thước')],
        titles=['Bản đồ chia ô vuông. Ba đường đi từ lò bánh ở (0; 0) đến hải đăng ở (3; 4). Ba con số là 5, 7 và 4',
                'Quanh một điểm có hình vuông lớn, hình tròn, hình vuông đứng trên góc và hình vuông nhỏ, hình sau nằm trong hình trước',
                'Bốn thế giới nhỏ với hai viên đá a và b, mép đứt nét bao quanh các tập mở. Chỉ thế giới cuối có thước',
                'Ba hình: hai quả cầu không chạm nhau, bốn quả cầu lồng nhau, hai tập đóng có hai tập mở bọc ngoài',
                'Một dãy nhà có cửa sổ nhìn sang phải. Ba cư dân, mỗi người có một đoạn phố bắt đầu từ nhà mình',
                'Sáu bước: bốn lời hứa, quả cầu, hai danh sách, hai viên đá, ba bài kiểm tra, phố Mũi Tên']),
}


def ways(t, num):
    s, u = Sheet(700, 350), 62
    x0, y0 = 90, 306

    def p(a, b):
        return x0 + a * u, y0 - b * u
    for i in range(4):
        for j in range(4):
            s.rect(x0 + i * u + 5, y0 - (j + 1) * u + 5, u - 10, u - 10, SAND, r=4)
    s.curve([p(*BAKERY), p(3, 0), p(*LIGHTHOUSE)], ORANGE, 4)
    s.line(*p(*BAKERY), *p(*LIGHTHOUSE), BLUE, 3.5)
    a, b, c = p(*BAKERY), p(3, 3), p(*LIGHTHOUSE)
    s.line(*a, *b, GREEN, 4, '3 8')
    s.line(b[0] - 7, b[1], c[0] - 7, c[1], GREEN, 4, '3 8')
    s.dot(*a, INK, 8)
    s.dot(*c, INK, 8)
    s.text(a[0], a[1] + 28, t['bakery'], size=15, bold=True)
    s.text(c[0], c[1] - 16, t['light'], size=15, bold=True)
    s.size(x0 - 20, y0, x0 - 20, y0 - u, '1', gap=-10, at='end')
    for k, (colour, d) in enumerate(((BLUE, crow), (ORANGE, postman), (GREEN, crane))):
        y = 80 + 84 * k
        s.line(376, y - 5, 416, y - 5, colour, 4, '3 8' if k == 2 else '')
        s.text(430, y, t['ways'][k], at='start', size=17, bold=True)
        s.text(430, y + 26, t['sums'][k] + num(d(LIGHTHOUSE)), at='start', size=16)
    return s


def balls(t, num):
    s, u, x, y = Sheet(700, 330), 135, 190, 165

    def box(r, colour):
        s.path(f'M{x - r * u} {y - r * u}h{2 * r * u}v{2 * r * u}h{-2 * r * u}z', colour, colour, 2.5, .10, DASH)
    box(1, GREEN)
    s.add(f'<circle cx="{x}" cy="{y}" r="{u}" fill="{BLUE}" fill-opacity=".12" stroke="{BLUE}" stroke-width="2.5" {DASH}/>')
    s.path(f'M{x} {y - u}L{x + u} {y}L{x} {y + u}L{x - u} {y}z', ORANGE, ORANGE, 2.5, .15, DASH)
    box(.5, GREEN)
    s.line(x, y, x + u, y, INK, 1.5)
    s.text(x + u * .74, y - 7, '1', size=15, bold=True)
    s.dot(x, y, INK, 6)
    s.text(x, y + 24, t['bakery'], size=15)
    ends = [(x + u, y - .82 * u), (x + u * .8, y - u * .6), (x + u * .72, y + u * .28), (x + u * .5, y + u * .42)]
    for k, (a, b) in enumerate(ends):
        v = 56 + 72 * k
        s.line(a, b, 412, v - 5, GREY, 1.2)
        s.dot(a, b, (GREEN, BLUE, ORANGE, GREEN)[k], 4)
        s.text(420, v, t['balls'][k], at='start', size=16, bold=True)
    return s


def stones(t, num):
    s = Sheet(700, 250)
    lists = sorted(topologies('ab'), key=lambda f: (len(f), sorted(map(sorted, f))))
    for k, family in enumerate(lists):
        x = 12 + 172 * k
        a, b, y = x + 48, x + 112, 100
        s.path(f'M{x + 26} 44h108q18 0 18 18v76q0 18 -18 18h-108q-18 0 -18 -18v-76q0 -18 18 -18z', PALE, INK, 2, .45, DASH)
        for q, name, colour in ((a, 'a', BLUE), (b, 'b', ORANGE)):
            if frozenset(name) in family:
                s.add(f'<circle cx="{q}" cy="{y}" r="27" fill="{colour}" fill-opacity=".2" stroke="{colour}" stroke-width="2.5" {DASH}/>')
            s.dot(q, y, INK, 13, name)
        good = len(family) == 4
        s.text(x + 80, 28, '∅, ' + ', '.join('{' + ('; ' if num(.5) == '0,5' else ', ').join(sorted(m)) + '}' for m in sorted(family, key=lambda m: (len(m), sorted(m))) if m), size=14)
        s.text(x + 80, 186, t['yes'] if good else t['no'], size=16, bold=good)
        if good:
            s.text(x + 80, 208, 'd(a, b) = 1', size=15)
    s.line(226, 236, 262, 236, INK, 2, '6 5')
    s.text(272, 241, t['open'], at='start', size=14)
    return s


def tests(t, num):
    s = Sheet(700, 280)
    for k in range(3):
        s.text(118 + 232 * k, 28, t['three'][k], size=17, bold=True)
        s.text(118 + 232 * k, 262, t['under'][k], size=14)
    a, b, y, r = 64, 172, 140, 54
    for q, colour, name in ((a, BLUE, 'x'), (b, ORANGE, 'y')):
        s.add(f'<circle cx="{q}" cy="{y}" r="{r - 2}" fill="{colour}" fill-opacity=".14" stroke="{colour}" stroke-width="2.5" {DASH}/>')
        s.dot(q, y, INK, 5)
        s.text(q, y - 12, name, size=16, italic=True)
    s.size(a, y + 76, b, y + 76, 'r')
    x = 350
    for n, colour in ((1, .10), (2, .16), (3, .22), (4, .3)):
        s.add(f'<circle cx="{x}" cy="{y}" r="{96 / n:.1f}" fill="{BLUE}" fill-opacity="{colour}" stroke="{BLUE}" stroke-width="2" {DASH}/>')
    s.dot(x, y, INK, 5)
    for q, colour, name in ((530, BLUE, 'A'), (634, ORANGE, 'C')):
        s.add(f'<ellipse cx="{q}" cy="{y}" rx="47" ry="92" fill="{colour}" fill-opacity=".12" stroke="{colour}" stroke-width="2.5" {DASH}/>')
        s.add(f'<ellipse cx="{q}" cy="{y}" rx="25" ry="66" fill="{colour}" fill-opacity=".35" stroke="{INK}" stroke-width="2.5"/>')
        s.text(q, y + 6, name, size=18, bold=True)
    return s


def street(t, num):
    s, y = Sheet(700, 330), 110
    s.line(20, y, 680, y, INK, 3)
    s.text(350, 28, t['look'], size=16, bold=True)
    for i in range(14):
        x = 34 + 46 * i
        s.rect(x, y - 38, 28, 38, SAND, INK, 1.5)
        s.poly([(x - 3, y - 38), (x + 14, y - 56), (x + 31, y - 38)], '#c9b48a', INK, 1.5)
        s.rect(x + 19, y - 29, 8, 10, '#9cc3d8', INK, 1)
    s.arrow(300, 44, 400, 44, GREY, 2)
    for k, (i, colour) in enumerate(((1, BLUE), (3, ORANGE), (4, GREEN))):
        x, v, w = 34 + 46 * i + 14, 156 + 46 * k, 276
        s.line(x, y + 6, x, v, colour, 1.2, '2 5')
        s.line(x, v, x + w - 8, v, colour, 6)
        s.dot(x, v, colour, 9)
        s.add(f'<circle cx="{x + w}" cy="{v}" r="8" fill="#fff" stroke="{colour}" stroke-width="3" stroke-dasharray="4 3"/>')
        name = 'xyz'[k]
        sep = '; ' if num(.5) == '0,5' else ', '
        s.text(x + w + 22, v + 6, f'{name} {t["wants"]} [{name}{sep}{name} + 1)', at='start', size=16)
    s.dot(62, 306, GREY, 8)
    s.text(78, 311, t['first'], at='start', size=15)
    s.add(f'<circle cx="372" cy="306" r="8" fill="#fff" stroke="{GREY}" stroke-width="3" stroke-dasharray="4 3"/>')
    s.text(388, 311, t['last'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 220)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for k, picture in enumerate((ways, balls, stones, tests, street, road)):
        picture(t, num).save(f'0{k + 1}', lang, t['titles'][k])


both(draw, TEXT)
