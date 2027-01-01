"""The eight pictures of D11 9.2, drawn from the ten results in sums.py."""
from math import cos, hypot, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import ARRIVAL, BEAT, NAMES, WINS, row

ORDER = ('magnus', 'baker', 'gardener', 'tailor', 'sailor')
LOOKS = dict(magnus='magnus', baker=('bernard', dict(coat='#e8e0cf', hair='#6b4a2e')), gardener=('bernard', dict(coat='#55753a', hair='#3a2b20', h=140)),
             tailor=('oliver', dict(coat='#5b3f73', hair='#8d8a86', h=100)), sailor=('oliver', dict(coat='#26365e', hair='#c79a2b', h=130)))
TEXT = {
    'en': dict(names=dict(magnus='Magnus', baker='baker', gardener='gardener', tailor='tailor', sailor='sailor'), beat='beat', wins='wins', rule='the row beat the column',
               arrows='from the winner to the loser', lost='has beaten', has='{} wins', beatk='they have beaten K', beatl='they have beaten L', byk='K has beaten them', group='the s whom K has beaten', k='K: s wins', x='X: s + 1 wins',
               front='front', back='back', all='each beat the next two', one='how one of them reaches all', road=[
                   ('Ten results', 'who beat whom'), ('Posts and arrows', 'from winner to loser'), ('Up and round', 'a circle of three'),
                   ('The most wins', 'a number has a top'), ('One win more', 'so nobody is missed'), ('Kings and a row', 'never two, always a row')],
               titles=['Ten slips of paper, each with a winner and a loser. Below them the five wrestlers beside a cup with one handle',
                       'Left a table in which row beat column is marked. Right five names with ten arrows from the winner to the loser',
                       'Four numbered arrows from the winner to the loser: Magnus to the sailor, the tailor to Magnus, the baker to the tailor, Magnus to the baker',
                       'K has arrows to three people. X has arrows to the same three people and to K',
                       'Three groups of points in a row. P in the first group has an arrow to L in the second, L has an arrow to K, and K has arrows to the third group',
                       'Five people in one row: Magnus, baker, sailor, gardener, tailor. An arrow goes from each to the next, and one from the tailor back to Magnus',
                       'Left five points in a circle with arrows to the next two. Right the two arrows of one point and two more arrows that reach the rest',
                       'Six steps: ten results, posts and arrows, up and round, the most wins, one win more, kings and a row']),
    'vi': dict(names=dict(magnus='Magnus', baker='thợ bánh', gardener='làm vườn', tailor='thợ may', sailor='thủy thủ'), beat='thắng', wins='thắng', rule='hàng thắng cột',
               arrows='từ người thắng đến người thua', lost='đã thắng', has='{} trận thắng', beatk='nhóm đã thắng K', beatl='nhóm đã thắng L', byk='nhóm đã thua K', group='s người thua K', k='K: s trận thắng', x='X: s + 1 trận thắng',
               front='đầu hàng', back='cuối hàng', all='mỗi người thắng hai người kế tiếp', one='một người đến được tất cả', road=[
                   ('Mười kết quả', 'ai thắng ai'), ('Cọc và mũi tên', 'người thắng chỉ người thua'), ('Đi lên, vòng quanh', 'một vòng ba người'),
                   ('Thắng nhiều nhất', 'con số thì có số lớn nhất'), ('Hơn một trận', 'nên không sót ai'), ('Vua và hàng người', 'không bao giờ đúng hai vua')],
               titles=['Mười mẩu giấy, mỗi mẩu ghi một người thắng và một người thua. Bên dưới là năm đô vật và chiếc cúp một quai',
                       'Bên trái là bảng đánh dấu hàng thắng cột. Bên phải là năm cái tên với mười mũi tên từ người thắng đến người thua',
                       'Bốn mũi tên đánh số đi từ người thắng đến người thua: Magnus đến thủy thủ, thợ may đến Magnus, thợ bánh đến thợ may, Magnus đến thợ bánh',
                       'K có mũi tên đến ba người. X có mũi tên đến cả ba người ấy và đến K',
                       'Ba nhóm điểm nằm cạnh nhau. P ở nhóm thứ nhất có mũi tên đến L ở nhóm thứ hai, L có mũi tên đến K, K có mũi tên đến nhóm thứ ba',
                       'Năm người đứng thành một hàng: Magnus, thợ bánh, thủy thủ, làm vườn, thợ may. Mỗi người có mũi tên đến người kế tiếp, và một mũi tên từ thợ may về Magnus',
                       'Bên trái là năm điểm trên vòng tròn, mỗi điểm có mũi tên đến hai điểm kế tiếp. Bên phải là hai mũi tên của một điểm và hai mũi tên nữa để đến các điểm còn lại',
                       'Sáu bước: mười kết quả, cọc và mũi tên, đi lên rồi vòng quanh, thắng nhiều nhất, hơn một trận, vua và hàng người']),
}


def cup(s, x, y, k=1.0):
    s.path(f'M{x - 20 * k} {y - 56 * k}H{x + 20 * k}C{x + 20 * k} {y - 26 * k} {x + 8 * k} {y - 22 * k} {x + 4 * k} {y - 18 * k}V{y - 8 * k}H{x + 14 * k}V{y}H{x - 14 * k}V{y - 8 * k}'
           f'H{x - 4 * k}V{y - 18 * k}C{x - 8 * k} {y - 22 * k} {x - 20 * k} {y - 26 * k} {x - 20 * k} {y - 56 * k}Z', '#e3c15c', INK, 2)
    s.path(f'M{x + 19 * k} {y - 50 * k}C{x + 42 * k} {y - 52 * k} {x + 38 * k} {y - 26 * k} {x + 14 * k} {y - 29 * k}', 'none', INK, 3)


def pill(s, x, y, words, fill='#fff', w=78, edge=INK):
    s.rect(x - w / 2, y - 14, w, 28, fill, edge, 1.8, 13)
    s.text(x, y + 5, words, size=14, bold=True)


def between(a, b, w=78, h=28, gap=3):
    """The two points where the line from pill a to pill b leaves and meets the pills."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    k = min((w / 2 + gap) / abs(dx) if dx else 9, (h / 2 + gap) / abs(dy) if dy else 9)
    return (a[0] + k * dx, a[1] + k * dy, b[0] - k * dx, b[1] - k * dy)


def trim(a, b, r=12):
    d = hypot(b[0] - a[0], b[1] - a[1])
    u, v = (b[0] - a[0]) / d * r, (b[1] - a[1]) / d * r
    return a[0] + u, a[1] + v, b[0] - u, b[1] - v


def slips(t, num):
    s = Sheet(700, 350)
    s.rect(14, 12, 672, 156, '#c9a574', INK, 2, 6)
    fights = [(a, b) for a in ORDER for b in ORDER if b in BEAT[a]]
    for i, (a, b) in enumerate(fights):
        x, y = 30 + 130 * (i % 5), 26 + 68 * (i // 5)
        s.rect(x, y, 120, 58, '#fffdf7', GREY, 1)
        s.dot(x + 60, y + 7, ORANGE, 3.5)
        s.text(x + 60, y + 27, t['names'][a], size=15, bold=True)
        s.text(x + 60, y + 47, f"{t['beat']} {t['names'][b]}", size=14)
    for n, x in zip(('magnus', 'baker', 'gardener', 'tailor', 'sailor'), (80, 190, 480, 575, 650), strict=False):
        s.add(kit.person(LOOKS[n], x, 322, .88, 1 if x < 350 else -1, 20))
        s.text(x - 6 if n == 'tailor' else x, 343, t['names'][n], size=14)
    s.rect(300, 282, 84, 40, '#b08a5b', INK, 1.5, 3)
    cup(s, 338, 282, 1.25)
    return s


def net(s, x, y, rx, ry, t, pale=False):
    at = {n: (x + rx * sin(radians(72 * i)), y - ry * cos(radians(72 * i))) for i, n in enumerate(NAMES)}
    for a in NAMES:
        for b in sorted(BEAT[a]):
            s.arrow(*between(at[a], at[b]), PALE if pale else BLUE, 2)
    for n in NAMES:
        pill(s, *at[n], t['names'][n], '#fdebd8' if n == 'magnus' else '#fff')
    return at


def translation(t, num):
    s, x0, y0, w, h = Sheet(700, 320), 78, 84, 58, 38
    for j, n in enumerate(ORDER):
        for k, word in enumerate(reversed(t['names'][n].split())):
            s.text(x0 + (j + .5) * w, y0 - 9 - 16 * k, word, size=14)
        s.text(x0 - 8, y0 + (j + .5) * h + 5, t['names'][n], at='end', size=14, bold=True)
        s.text(x0 + 5 * w + 24, y0 + (j + .5) * h + 6, WINS[n], ORANGE, size=18, bold=True)
        for i, m in enumerate(ORDER):
            fill = '#cfcfcf' if i == j else ('#bcd3ec' if n in BEAT[m] else '#fff')
            s.rect(x0 + j * w, y0 + i * h, w, h, fill, INK, 1)
            if n in BEAT[m]:
                s.curve([(x0 + (j + .36) * w, y0 + (i + .5) * h), (x0 + (j + .47) * w, y0 + (i + .72) * h), (x0 + (j + .66) * w, y0 + (i + .25) * h)], INK, 2.5)
    s.text(x0 + 5 * w + 24, y0 - 10, t['wins'], ORANGE, size=14, bold=True)
    s.text(x0 + 2.5 * w, 32, t['rule'], size=16, bold=True)
    net(s, 560, 184, 92, 104, t)
    s.text(560, 32, t['arrows'], size=16, bold=True)
    return s


def climb(t, num):
    s = Sheet(700, 270)
    at = dict(sailor=(110, 60), magnus=(300, 60), tailor=(560, 60), baker=(430, 210))
    for i, (a, b) in enumerate((('sailor', 'magnus'), ('magnus', 'tailor'), ('tailor', 'baker'), ('baker', 'magnus'))):
        x1, y1, x2, y2 = between(at[b], at[a], 84, 30, 6)
        s.arrow(x1, y1, x2, y2, ORANGE, 3.5, head=14)
        s.dot((x1 + x2) / 2, (y1 + y2) / 2, INK, 12, i + 1)
    for n, p in at.items():
        pill(s, *p, t['names'][n], '#fdebd8' if n == 'magnus' else '#fff', 84)
    s.arrow(60, 214, 110, 214, ORANGE, 3.5, head=14)
    s.text(122, 219, t['lost'], at='start', size=15)
    return s


def reason(t, num):
    s = Sheet(700, 300)
    k, x, mid = (110, 180), (590, 180), [(350, 110), (350, 180), (350, 250)]
    s.ring(350, 180, 66, 106, GREY, 2)
    s.text(350, 62, t['group'], size=15, bold=True)
    for p in mid:
        s.arrow(*trim(k, p, 24), BLUE, 2.5)
        s.arrow(*trim(x, p, 24), ORANGE, 2.5, '8 5')
        s.dot(*p, GREY, 13)
    s.path('M590 152C580 -2 130 -2 112 146', 'none', ORANGE, 2.5, extra='stroke-dasharray="8 5"')
    s.arrow(113, 138, 111, 156, ORANGE, 2.5)
    s.dot(*k, BLUE, 20, 'K')
    s.dot(*x, ORANGE, 20, 'X')
    s.text(k[0], 230, t['k'], BLUE, size=16, bold=True)
    s.text(x[0], 230, t['x'], ORANGE, size=16, bold=True)
    return s


def three(t, num):
    s, y = Sheet(700, 260), 150
    p, l, k = (90, y - 44), (290, y - 44), (480, y)
    for x, name in ((90, 'beatl'), (290, 'beatk'), (625, 'byk')):
        s.ring(x, y, 62, 88, GREY, 2)
        s.text(x, 40, t[name], size=15, bold=True)
    for (x, top), goal in ((p, l), (l, k)):
        for dx in (-26, 26):
            q = (x + dx, y + 36)
            s.arrow(*trim((x, top), q, 20), PALE, 2)
            s.dot(*q, GREY, 9)
        s.arrow(*trim((x, top), goal, 24), ORANGE, 3.5)
    for dy in (-46, 0, 46):
        s.arrow(*trim(k, (625, y + dy), 22), BLUE, 2.5)
        s.dot(625, y + dy, GREY, 9)
    for q, name in ((p, 'P'), (l, 'L'), (k, 'K')):
        s.dot(*q, ORANGE if name != 'K' else BLUE, 20, name)
    return s


def photo(t, num):
    s = Sheet(700, 300)
    people = row(BEAT, ARRIVAL)[-1]
    xs = [80 + 135 * i for i in range(5)]
    for x, n in zip(xs, people, strict=False):
        s.add(kit.person(LOOKS[n], x, 236, .9, -1))
        s.text(x, 284, t['names'][n], size=15, bold=True)
    for a, b in zip(xs, xs[1:], strict=False):
        s.arrow(a + 34, 178, b - 34, 178, BLUE, 3)
    s.path('M620 128C590 20 130 10 88 66', 'none', ORANGE, 3)
    s.arrow(96, 58, 84, 76, ORANGE, 3)
    s.line(30, 238, 670, 238, GREY, 2)
    s.text(80, 260, t['front'], GREY, size=14)
    s.text(620, 260, t['back'], GREY, size=14)
    return s


def circle(t, num):
    s = Sheet(700, 300)
    for side, x in enumerate((180, 520)):
        p = [(x + 100 * sin(radians(72 * i)), 172 - 100 * cos(radians(72 * i))) for i in range(5)]
        for i in range(5):
            for d in (1, 2):
                here = side == 0 or i == 0
                s.arrow(*trim(p[i], p[(i + d) % 5], 16), BLUE if here else PALE, 2.5 if side else 2)
        if side:
            s.arrow(*trim(p[1], p[3], 16), ORANGE, 3, '8 5')
            s.arrow(*trim(p[2], p[4], 16), ORANGE, 3, '8 5')
        for i, q in enumerate(p):
            s.dot(*q, INK if side and i == 0 else (BLUE if side and i < 3 else (ORANGE if side else INK)), 13, 2 if not side else None)
        s.text(x, 30, t['one'] if side else t['all'], size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, f in enumerate((slips, translation, climb, reason, three, photo, circle, road)):
        f(t, num).save(f'0{i + 1}', lang, t['titles'][i])


both(draw, TEXT)
