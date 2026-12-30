"""The eight pictures of G1 5.1: the rugs, Oliver's thousand, Alice's walk and the two streets."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import KEPT, MISSED, SEVEN, rug

GREEN = '#3f8f5b'
TEXT = {
    'en': dict(
        string='string', home='sent home', keep='kept', edge='A dashed edge does not belong to the rug.', first='The first customer: one rug, and it covers the whole line', next='The next customer: rugs that grow for ever',
        house='house', rug='rug', bare='bare', lost='lost end', reach='the rug over 0', over1='the rug over 1', short='The left end, enlarged', green='green: a few rugs are enough', overc='the rug over c', stop='The green wants to stop here',
        own='A rug for each house: not one of them can go home', large='One large rug, and three more rugs for the houses that it misses',
        without='Without the point 0', withit='With the point 0', nothing='nothing is common to all', common='0 is common to all', closed='solid edge: belongs to the piece', hole='hollow point: is missing', piece='bare piece',
        road=[('Rugs', 'open sets that cover'), ('A few are enough', 'whatever anybody brings'), ('Without the ends', '1000 rugs, 1 mm bare'),
              ('With the ends', 'the green never stops'), ('The list decides', 'two stocks, one street'), ('Bare pieces', 'a point in all of them')],
        titles=['Seven open rugs over a string. Three of them are kept and still cover it, four go home',
                'The endless line twice: once under one rug, once under the rugs from −1 to 1, −2 to 2 and −3 to 3, which leave the rest bare',
                'Five rugs that begin at 1/2, 1/3, 1/4, 1/5 and 1/6 and end at 1. The piece next to 0 is bare. Oliver stands on a ladder',
                'The left end enlarged: a rug over 0 reaches to 1/50, rug 50 begins at 1/51, and they overlap',
                'A string that is green from 0 to c. A rug over c reaches to the left and to the right of c. Alice holds the pencil',
                'Eight houses of an endless street. Above, each has its own rug. Below, one large rug misses the houses 2, 5 and 6, and three small rugs cover them',
                'Nested pieces from the lost end to 1/2, 1/3, 1/4 and 1/5. On the left without the point 0, on the right with it',
                'Six steps from the rugs to a point that lies in all closed pieces']),
    'vi': dict(
        string='sợi dây', home='trả về', keep='giữ lại', edge='Mép kẻ nét đứt không thuộc về tấm thảm.', first='Người khách thứ nhất: một tấm thảm phủ kín cả đường thẳng', next='Người khách kế tiếp: những tấm thảm dài mãi ra',
        house='nhà', rug='tấm', bare='hở', lost='đầu bị mất', reach='tấm thảm ở điểm 0', over1='tấm thảm ở điểm 1', short='Đầu bên trái, phóng to', green='màu xanh: vài tấm là đủ', overc='tấm thảm trùm lên c', stop='Màu xanh định dừng ở đây',
        own='Mỗi nhà một tấm thảm: không trả về được tấm nào', large='Một tấm thảm lớn, thêm ba tấm cho những nhà còn hở',
        without='Thiếu điểm 0', withit='Có điểm 0', nothing='không có điểm chung', common='0 là điểm chung', closed='mép nét liền: thuộc về đoạn', hole='vòng tròn rỗng: điểm bị thiếu', piece='đoạn hở',
        road=[('Thảm', 'tập mở phủ kín thế giới'), ('Vài tấm là đủ', 'dù ai mang phủ nào'), ('Mất hai đầu', '1000 tấm, hở 1 mm'),
              ('Đủ hai đầu', 'màu xanh không dừng'), ('Danh sách quyết định', 'hai kho thảm, một phố'), ('Những đoạn hở', 'một điểm chung cho tất cả')],
        titles=['Bảy tấm thảm mở trên một sợi dây. Ba tấm được giữ lại vẫn phủ kín, bốn tấm được trả về',
                'Đường thẳng vẽ hai lần: một lần nằm dưới một tấm thảm, một lần dưới các tấm từ −1 đến 1, −2 đến 2, −3 đến 3, phần còn lại bị hở',
                'Năm tấm thảm bắt đầu từ 1/2, 1/3, 1/4, 1/5, 1/6 và kết thúc ở 1. Đoạn sát điểm 0 bị hở. Oliver đứng trên thang',
                'Đầu bên trái phóng to: tấm thảm ở điểm 0 vươn tới 1/50, tấm số 50 bắt đầu từ 1/51, hai tấm chồng lên nhau',
                'Sợi dây xanh từ 0 đến c. Tấm thảm trùm lên c lấn sang cả hai bên. Alice cầm bút chì',
                'Tám ngôi nhà của con phố dài mãi. Ở trên, mỗi nhà một tấm thảm. Ở dưới, một tấm lớn bỏ sót các nhà 2, 5, 6, và ba tấm nhỏ phủ các nhà ấy',
                'Các đoạn lồng nhau từ đầu bị mất tới 1/2, 1/3, 1/4 và 1/5. Bên trái thiếu điểm 0, bên phải có điểm 0',
                'Sáu bước từ những tấm thảm đến một điểm nằm trong mọi tập đóng']),
}


def lay(s, a, b, y, colour=BLUE, h=22, opacity=.22, left=True, right=True):
    """A rug from a to b whose lower side is at y. An edge that is open is dashed; left or right = False leaves it out."""
    s.rect(a, y - h, b - a, h, colour, opacity=opacity)
    s.line(a, y - h, b, y - h, colour, 1.5)
    s.line(a, y, b, y, colour, 1.5)
    for x, there in ((a, left), (b, right)):
        if there:
            s.line(x, y - h, x, y, INK, 2, '4 4')


def string(s, a, b, y, ends=True, colour=INK):
    s.line(a, y, b, y, colour, 4)
    for x in (a, b):
        s.dot(x, y, colour, 6)
        if not ends:
            s.dot(x, y, '#fff', 3.5)


def frac(s, x, y, n):
    """The fraction 1/n under the place x."""
    s.text(x, y, '1', size=15)
    s.line(x - 8, y + 5, x + 8, y + 5, INK, 1.2)
    s.text(x, y + 20, n, size=15)


def seven(t, num):
    s = Sheet(700, 300)
    def at(v):
        return 60 + 400 * v
    rows = [0, 1, 1, 0, 2, 0, 2]
    for i, (a, b) in enumerate(SEVEN):
        kept = i in KEPT
        lay(s, at(a), at(b), 170 if kept else (0, 60, 98)[rows[i]], ORANGE if kept else GREY, opacity=.3 if kept else .15)
    string(s, at(0), at(1), 206)
    s.text(at(0), 232, '0', size=15)
    s.text(at(1), 232, '1', size=15)
    s.text(at(.5), 232, t['string'], size=15)
    s.text(498, 165, t['keep'], at='start', bold=True)
    s.text(518, 74, t['home'], at='start', bold=True)
    s.arrow(476, 69, 510, 69, GREY, 2)
    s.line(at(0), 262, at(0), 286, INK, 2, '4 4')
    s.text(at(0) + 14, 280, t['edge'], at='start', size=15)
    s.add(kit.person('bernard', 634, 286, 1.1, -1, 20))
    s.line(580, 288, 690, 288, GREY, 2)
    return s


def customers(t, num):
    s = Sheet(700, 372)
    def at(v):
        return 350 + 62 * v
    s.text(24, 28, t['first'], at='start', bold=True)
    lay(s, 24, 676, 72, ORANGE, 26, left=False, right=False)
    s.text(24, 146, t['next'], at='start', bold=True)
    for n in (1, 2, 3):
        lay(s, at(-n), at(n), 182 + 32 * (n - 1), BLUE)
        s.text(at(0), 177 + 32 * (n - 1), f'{num(-n)} … {num(n)}', size=15)
    for y in (100, 300):
        s.arrow(350, y, 684, y, INK, 3)
        s.arrow(350, y, 16, y, INK, 3)
        for k in range(-5, 6):
            s.line(at(k), y - 5, at(k), y + 5, INK, 1.5)
            if y == 300:
                s.text(at(k), y + 24, num(k), size=15)
    for a, b in ((-5.3, -3), (3, 5.3)):
        s.line(at(a), 344, at(b), 344, ORANGE, 5)
        s.text((at(a) + at(b)) / 2, 366, t['bare'], bold=True)
    return s


def thousand(t, num):
    s = Sheet(700, 330)
    def at(v):
        return 60 + 440 * float(v)
    for n in range(1, 6):
        y = 226 - 30 * (n - 1)
        lay(s, at(rug(n)[0]), at(1), y)
        s.text(at(.75), y - 6, f"{t['rug']} {n}", size=15)
        s.line(at(rug(n)[0]), y, at(rug(n)[0]), 256, PALE, 1.5)
        frac(s, at(rug(n)[0]) + (3 if n == 4 else -4 if n == 5 else 0), 282, n + 1)
    string(s, at(0), at(1), 256, ends=False)
    s.text(at(0), 282, '0', size=15)
    s.text(at(1), 282, '1', size=15)
    s.line(at(0) + 8, 243, at(rug(5)[0]) - 3, 243, ORANGE, 5)
    s.text(at(0) + 34, 230, t['bare'], bold=True, size=15)
    s.text(at(0) - 40, 322, f"○ {t['lost']}", at='start', size=15)
    for x in (560, 600):
        s.line(x, 310, x + 12, 60, '#9a7a4a', 5)
    for k in range(9):
        s.line(561 + k * 1.2, 290 - 26 * k, 601 + k * 1.2, 290 - 26 * k, '#9a7a4a', 4)
    s.add(kit.person('oliver', 594, 158, 1, -1, 30))
    s.line(530, 310, 680, 310, GREY, 2)
    return s


def back(t, num):
    s = Sheet(700, 296)
    def at(v):
        return 110 + 480 * 25 * v
    s.text(24, 28, t['short'], at='start', bold=True)
    lay(s, 50, at(1 / 50), 92, ORANGE, 30)
    s.text((50 + at(1 / 50)) / 2, 82, t['reach'], bold=True, size=15)
    lay(s, at(1 / 51), 676, 146, BLUE, 30, right=False)
    s.text((at(1 / 51) + 676) / 2, 136, f"{t['rug']} 50", bold=True)
    s.line(at(1 / 51), 146, at(1 / 51), 196, GREY, 1.5)
    s.line(at(1 / 50), 92, at(1 / 50), 196, GREY, 1.5)
    s.line(at(0), 196, 676, 196, INK, 4)
    s.dot(at(0), 196, INK, 6)
    s.text(at(0), 224, '0')
    frac(s, at(1 / 51) - 12, 222, 51)
    frac(s, at(1 / 50) + 12, 222, 50)
    s.text(676, 224, '→ 1', at='end')
    s.text(676, 284, f"+ {t['over1']}", at='end', size=15)
    return s


def walk(t, num):
    s = Sheet(700, 276)
    def at(v):
        return 60 + 580 * v
    c, y = .58, 150
    lay(s, at(c - .13), at(c + .13), y - 50, ORANGE, 30)
    s.text(at(c), y - 94, t['overc'], bold=True)
    string(s, at(0), at(1), y)
    s.line(at(0), y, at(c), y, GREEN, 9)
    s.line(at(c), y, at(c + .13) - 6, y, GREEN, 9, '2 14')
    s.dot(at(0), y, GREEN, 8)
    s.dot(at(c), y, ORANGE, 8)
    s.line(at(c), y - 50, at(c), y - 8, GREY, 1.5)
    s.text(at(0), y + 30, '0')
    s.text(at(1), y + 30, '1')
    s.text(at(c), y + 30, 'c', bold=True, italic=True)
    s.text(at(.22), y - 14, t['green'], size=15)
    s.arrow(at(c) + 40, y + 62, at(c) + 6, y + 14, INK, 2)
    s.text(at(c) + 46, y + 82, t['stop'], size=15)
    s.add(kit.person('alice', 180, y + 118, 1, 1, 40))
    s.line(at(0), y + 118, at(.45), y + 118, GREY, 2)
    return s


def street(t, num):
    s = Sheet(700, 396)
    def house(k, y, cold=False):
        x = 66 + 72 * (k - 1)
        s.poly([(x - 20, y), (x - 20, y - 24), (x, y - 42), (x + 20, y - 24), (x + 20, y)], SAND, INK, 1.8)
        s.text(x, y - 7, k, bold=True)
        return x
    s.text(24, 30, t['own'], at='start', bold=True)
    for k in range(1, 9):
        x = house(k, 140)
        lay(s, x - 28, x + 28, 78, BLUE, 20)
    s.text(24, 208, t['large'], at='start', bold=True)
    xs = [house(k, 358) for k in range(1, 9)]
    runs, start = [], 1
    for m in (*MISSED, 9):
        if m > start:
            runs.append((start, m - 1))
        start = m + 1
    for a, b in runs:
        lay(s, xs[a - 1] - 28, (xs[b - 1] + 28) if b < 8 else 640, 300, ORANGE, 20, right=b < 8)
    for a, b in ((1, 3), (4, 7)):  # the parts of the one large rug hang together
        s.path(f'M{xs[a - 1] + 28} 280 C{xs[a - 1] + 40} 262 {xs[b - 1] - 40} 262 {xs[b - 1] - 28} 280', stroke=ORANGE, width=1.5)
    for m in MISSED:
        lay(s, xs[m - 1] - 28, xs[m - 1] + 28, 252, BLUE, 20)
        s.line(xs[m - 1], 252, xs[m - 1], 312, BLUE, 1.2)
    for y in (140, 358):
        s.line(24, y, 640, y, INK, 2.5)
        s.text(664, y - 8, '…', size=22)
    s.text(664, 74, '…', size=22)
    s.text(664, 296, '…', size=22)
    return s


def nested(t, num):
    s = Sheet(700, 314)
    for x0, full, head, foot in ((50, False, t['without'], t['nothing']), (390, True, t['withit'], t['common'])):
        def at(v):
            return x0 + 480 * float(v)
        s.text(x0 - 20, 28, head, at='start', bold=True)
        s.line(at(0), 58, at(0), 214, ORANGE if full else PALE, 3)
        for i, n in enumerate((2, 3, 4, 5)):
            y = 72 + 36 * i
            s.rect(at(0), y - 9, at(1 / n) - at(0), 18, BLUE, opacity=.2)
            s.line(at(1 / n), y - 9, at(1 / n), y + 9, INK, 2.5)
            s.dot(at(0), y, ORANGE if full else INK, 6)
            if not full:
                s.dot(at(0), y, '#fff', 3.5)
            s.text(at(1 / n) + 10, y + 5, f'1/{n}', at='start', size=15)
        s.text(at(0), 236, '0')
        s.text(at(0) + 20, 236, '⋮', size=18)
        s.text(x0 - 20, 266, foot, at='start', size=16, bold=True)
    s.line(36, 290, 36, 306, INK, 2.5)
    s.text(46, 303, t['closed'], at='start', size=14)
    s.dot(382, 298, INK, 6)
    s.dot(382, 298, '#fff', 3.5)
    s.text(394, 303, t['hole'], at='start', size=14)
    return s


def way(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, (picture, title) in enumerate(zip((seven, customers, thousand, back, walk, street, nested, way), t['titles'], strict=True), 1):
        picture(t, num).save(f'{i:02d}', lang, title)


both(draw, TEXT)
