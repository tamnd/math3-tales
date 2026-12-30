"""The eight pictures of G1 8.2, drawn from the journal, the committee, the box, the copy and the bags in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BILLS, MIXED, POINTERS, START, WALK, error, extra, groups, later

RED = '#b3261e'
TEXT = {
    'en': dict(
        compass='compass readings m', stars='stars n',
        chairs3='three chairs', chairs2='two chairs', nobody='no group', pea='pea', bean='bean', empty='nobody', nomeet='no common later group',
        less='error smaller than 1/10', more='error 1/10 or more', row='the first row', corner='from page (21, 21) on',
        page='page:', card='entry:', later='later', rows=['1, 1/2, 1/4, . . .', '5, 7, 9, . . .', '1, 5, 1/2, 7, 1/4, 9, . . .'],
        of3='neighbourhood of 3', of8='neighbourhood of 8', shared='shared cards', net='a net of shared cards',
        new='new page', old='old page', dist='distance', beyond='beyond old page 10',
        bag1='only bills', bag2='bills and refunds', heaps=['first two', 'first four', 'one more', 'two more'], band='from 15/16 to 1', ten='first ten', plus='with 1/11, . . . , 1/75', up='more than 1',
        road=[('Two clocks', 'pages without one order'), ('Three rules', 'a common later page'), ('The lake', 'from some page on'),
              ('The red card', 'lists as page numbers'), ('A copied journal', 'subnet, cluster point'), ('A bag of bills', 'sums without an order')],
        titles=['Two grids of pages. On the left all pages from (2, 3) up and to the right are grey. On the right the areas of (2, 5) and (5, 2) overlap from (5, 5) on',
                'Left: the eight groups of three people, with arrows up to the group of all three. Right: the same without the top group, with pea at 1, 2 and bean at 3',
                'A grid of 40 by 40 squares. The orange region lies up and to the right. A frame begins at (21, 21). The first row has no orange square',
                'Three journal pages. Two pages above with short lists, and one page below whose list contains both',
                'Two overlapping boxes, one with card 3 and one with card 8. The cards 12, 60 and 4/7 lie in both',
                'New pages 1 to 8 above, old pages 0 to 15 below, and arrows from each new page to an old one',
                'Two scales. On the left sums that stay between 15/16 and 1. On the right a sum of 0.646 that goes up to 1.659',
                'Six steps: two clocks, three rules, the lake, the red card, a copied journal, a bag of bills']),
    'vi': dict(
        compass='số lần xem la bàn m', stars='số sao n',
        chairs3='ba ghế', chairs2='hai ghế', nobody='không ai', pea='đậu', bean='bí', empty='không ai', nomeet='không có nhóm chung đứng sau',
        less='sai số nhỏ hơn 1/10', more='sai số từ 1/10 trở lên', row='hàng thứ nhất', corner='kể từ trang (21, 21)',
        page='số trang:', card='trên trang:', later='đứng sau', rows=['1, 1/2, 1/4, . . .', '5, 7, 9, . . .', '1, 5, 1/2, 7, 1/4, 9, . . .'],
        of3='lân cận của 3', of8='lân cận của 8', shared='thẻ chung', net='lưới gồm các thẻ chung',
        new='trang mới', old='trang cũ', dist='khoảng cách', beyond='vượt quá trang cũ 10',
        bag1='toàn tiền phải trả', bag2='có cả tiền được trả lại', heaps=['hai tờ đầu', 'bốn tờ đầu', 'thêm một tờ', 'thêm hai tờ'], band='từ 15/16 đến 1', ten='mười tờ đầu', plus='thêm 1/11, . . . , 1/75', up='hơn 1',
        road=[('Hai chiếc đồng hồ', 'trang không xếp hàng'), ('Ba luật', 'trang chung đứng sau'), ('Cái hồ', 'kể từ một trang nào đó'),
              ('Tấm thẻ đỏ', 'danh sách làm số trang'), ('Bản chép lại', 'lưới con, điểm tụ'), ('Túi hóa đơn', 'tổng không cần thứ tự')],
        titles=['Hai lưới ô các trang. Bên trái, các trang phía trên và bên phải (2, 3) tô xám. Bên phải, miền của (2, 5) và (5, 2) chồng lên nhau từ (5, 5)',
                'Bên trái: tám nhóm của ba người, mũi tên đi lên nhóm cả ba. Bên phải: bỏ nhóm trên cùng, chữ đậu ở 1, 2 và chữ bí ở 3',
                'Lưới 40 nhân 40 ô. Miền cam ở phía trên bên phải. Khung bắt đầu từ (21, 21). Hàng thứ nhất không có ô cam nào',
                'Ba trang nhật ký. Hai trang trên có danh sách ngắn, trang dưới có danh sách chứa cả hai',
                'Hai khung chồng lên nhau, một khung có thẻ 3, một khung có thẻ 8. Các thẻ 12, 60 và 4/7 nằm trong cả hai',
                'Trang mới 1 đến 8 ở trên, trang cũ 0 đến 15 ở dưới, và mũi tên từ mỗi trang mới đến một trang cũ',
                'Hai thang số. Bên trái các tổng ở giữa 15/16 và 1. Bên phải tổng 0,646 tăng lên 1,659',
                'Sáu bước: hai chiếc đồng hồ, ba luật, cái hồ, tấm thẻ đỏ, bản chép lại, túi hóa đơn']),
}


def grid(s, x0, y0, t, marks, areas):
    u = 34
    for m in range(1, 8):
        for n in range(1, 8):
            x, y = x0 + n * u, y0 - m * u
            hit = sum(later((m, n), a) for a in areas)
            s.rect(x - 15, y - 15, 30, 30, (SAND, '#c9c9c9', '#8d8d8d')[hit], r=4)
    for m, n in marks:
        x, y = x0 + n * u, y0 - m * u
        s.rect(x - 15, y - 15, 30, 30, BLUE if (m, n) in areas else ORANGE, r=4)
        s.text(x, y + 5, f'{m},{n}', '#fff', size=14, bold=True)
    for k in range(1, 8):
        s.text(x0 + k * u, y0 + 4, k, GREY, size=14)
        s.text(x0 + 8, y0 - k * u + 5, k, GREY, size=14)
    s.text(x0 + 4 * u, y0 + 26, t['stars'], size=15)
    s.text(x0 + 6, y0 - 7 * u - 24, t['compass'], at='start', size=15)


def pages(t, num):
    s = Sheet(700, 318)
    grid(s, 30, 282, t, ((2, 3), (3, 3), (2, 4), (5, 7)), ((2, 3),))
    grid(s, 380, 282, t, ((2, 5), (5, 2), (5, 5)), ((2, 5), (5, 2)))
    return s


def committee(t, num):
    s = Sheet(700, 372)
    for k, most in enumerate((3, 2)):
        x0 = 170 + k * 360
        at = {}
        for g in groups(most):
            line = sorted(sorted(h) for h in groups(3) if len(h) == len(g))
            at[g] = (x0 + (line.index(sorted(g)) - (len(line) - 1) / 2) * 108, 322 - len(g) * 84)
        for a, (x1, y1) in at.items():
            for b, (x2, y2) in at.items():
                if b > a and len(b) == len(a) + 1:
                    d = (x2 - x1) / 84
                    s.arrow(x1 + 18 * d, y1 - 18, x2 - 20 * d, y2 + 20, GREY, 1.8, head=9)
        for g, (x, y) in at.items():
            hot = most == 2 and g in (frozenset((1, 2)), frozenset((3,)))
            s.rect(x - 40, y - 17, 80, 34, ORANGE if hot else SAND, INK, 1.5, 7)
            s.text(x, y + 5, '{' + ', '.join(map(str, sorted(g))) + '}' if g else t['empty'], '#fff' if hot else INK, bold=hot)
        s.text(x0, 26, t['chairs2' if k else 'chairs3'], size=17, bold=True)
        if k:
            s.text(x0, 74, t['nomeet'], size=15)
            x, y = at[frozenset((1, 2))]
            s.text(x, y - 26, t['pea'], size=15, bold=True)
            x, y = at[frozenset((3,))]
            s.text(x, y + 36, t['bean'], size=15, bold=True)
    return s


def errors(t, num):
    s, u, x0, y0 = Sheet(700, 400), 8, 56, 356
    for m in range(1, 41):
        for n in range(1, 41):
            s.rect(x0 + (m - 1) * u, y0 - n * u, u - 1, u - 1, ORANGE if error((m, n)) * 10 < 1 else PALE)
    a, b = START
    s.path(f'M{x0 + (a - 1) * u} {y0 - 40 * u - 4}V{y0 - (b - 1) * u}H{x0 + 40 * u + 4}', stroke=INK, width=3)
    s.rect(x0 - 2, y0 - u - 2, 40 * u + 3, u + 3, 'none', BLUE, 2.5)
    for k in (1, 10, 21, 30, 40):
        s.text(x0 + (k - .5) * u, y0 + 18, k, size=14)
        s.text(x0 - 10, y0 - (k - .5) * u + 5, k, at='end', size=14)
    s.text(x0 + 20 * u, y0 + 38, t['stars'], size=15)
    s.text(14, 22, t['compass'], at='start', size=15)
    x = 420
    for y, fill, stroke, words in ((92, ORANGE, None, t['less']), (136, PALE, None, t['more']), (180, 'none', INK, t['corner']), (224, 'none', BLUE, t['row'])):
        s.rect(x, y, 24, 24, fill, stroke, 3)
        s.text(x + 38, y + 18, words, at='start', size=16)
    return s


def journal(t, num):
    s = Sheet(700, 330)
    for x, y, w, words, card in ((30, 16, 290, t['rows'][0], '9'), (380, 16, 290, t['rows'][1], '1/2'), (170, 206, 360, t['rows'][2], '√2')):
        s.rect(x, y, w, 106, '#fffdf6', INK, 2, 6)
        s.line(x + 14, y + 44, x + w - 14, y + 44, PALE, 2)
        s.text(x + 16, y + 30, t['page'], GREY, 'start', 15)
        s.text(x + 104, y + 30, words, at='start', bold=True)
        s.text(x + 16, y + 80, t['card'], GREY, 'start', 15)
        s.rect(x + 104, y + 55, 52, 40, '#fff', ORANGE, 2.5, 4)
        s.text(x + 130, y + 81, card, size=17, bold=True)
    s.arrow(200, 126, 262, 200, BLUE, 3)
    s.arrow(500, 126, 438, 200, BLUE, 3)
    s.text(350, 168, t['later'], size=16)
    return s


def card(s, x, y, w, fill='#fff'):
    s.rect(x - 22, y - 18, 44, 36, fill, INK, 1.3, 4)
    s.text(x, y + 6, w, '#fff' if fill != '#fff' else INK, bold=fill != '#fff')


def overlap(t, num):
    s = Sheet(700, 300)
    s.rect(20, 44, 430, 190, BLUE, opacity=.13)
    s.rect(250, 62, 430, 190, ORANGE, opacity=.13)
    s.path('M20 44h430v190h-430z', stroke=BLUE, width=2.5, extra='stroke-dasharray="7 6"')
    s.path('M250 62h430v190h-430z', stroke=ORANGE, width=2.5, extra='stroke-dasharray="7 6"')
    s.text(130, 32, t['of3'], bold=True)
    s.text(570, 50, t['of8'], bold=True)
    for x, y, w in ((60, 90, '7'), (190, 90, '−1'), (60, 190, '1/2'), (190, 190, 'π'), (500, 110, '9'), (640, 110, '√2'), (500, 210, '−3'), (640, 210, '1/3')):
        card(s, x, y, w)
    card(s, 125, 140, '3', BLUE)
    card(s, 570, 160, '8', ORANGE)
    for x, y, w in ((290, 125, '12'), (350, 125, '60'), (410, 125, '4/7')):
        card(s, x, y, w)
    s.text(350, 98, t['shared'], size=15)
    s.text(350, 188, '. . .', bold=True)
    s.arrow(262, 140, 152, 140, INK, 2, '5 4')
    s.arrow(438, 140, 543, 156, INK, 2, '5 4')
    s.text(350, 284, t['net'] + ' → 3,  → 8', size=16)
    return s


def pointers(t, num):
    s = Sheet(700, 288)
    ux, uy, y1, y2 = 36, 68, 66, 190

    def frac(d):
        return '1' if d == 1 else f'1/{d.denominator}'
    s.rect(112 + 9.5 * ux, y2 - 24, 6 * ux, 48, ORANGE, opacity=.2, r=5)
    for k, p in enumerate(POINTERS):
        a, b = 134 + k * uy, 112 + p * ux
        s.arrow(a, y1 + 20, b, y2 - 18, BLUE if p >= 10 else GREY, 2.2, head=9)
        s.rect(a - 19, y1 - 19, 38, 38, BLUE if k >= 6 else SAND, INK, 1.4, 5)
        s.text(a, y1 + 6, k + 1, '#fff' if k >= 6 else INK, bold=True)
        s.text(a, y1 - 30, frac(WALK[p]), size=14)
    for p in range(16):
        x = 112 + p * ux
        s.rect(x - 16, y2 - 16, 32, 32, '#fff', INK, 1.3, 4)
        s.text(x, y2 + 6, p, size=15)
        s.text(x, y2 + 40, frac(WALK[p]) if WALK[p].denominator < 100 else '…', size=14)
    s.text(12, y1 + 5, t['new'], at='start', size=15)
    s.text(12, y1 - 30, t['dist'], GREY, 'start', 14)
    s.text(12, y2 + 5, t['old'], at='start', size=15)
    s.text(12, y2 + 40, t['dist'], GREY, 'start', 14)
    s.text(112 + 12.5 * ux, y2 + 74, t['beyond'], size=15, bold=True)
    return s


def bags(t, num):
    s = Sheet(700, 330)
    base, v = 268, 122
    for x0, name in ((62, t['bag1']), (430, t['bag2'])):
        s.text(x0 + 120, 24, name, size=17, bold=True)
        for d in (0, .5, 1, 1.5):
            s.line(x0, base - d * v, x0 + 256, base - d * v, GREY if d == 0 else PALE, 1.5)
            s.text(x0 - 10, base - d * v + 5, num(d), at='end', size=14)
    s.rect(62, base - v, 256, v / 16, ORANGE, opacity=.45)
    s.text(190, base - v - 12, t['band'], size=15)
    four = sum(BILLS[:4])
    for k, (total, words) in enumerate(zip((sum(BILLS[:2]), four, four + BILLS[5], four + BILLS[4] + BILLS[7]), t['heaps'], strict=True)):
        x = 78 + k * 60
        s.rect(x, base - float(total) * v, 40, float(total) * v, BLUE, opacity=.85)
        first, last = words.split(' ', 1) if ' ' in words else (words, '')
        s.text(x + 20, base + 20, first, size=14)
        s.text(x + 20, base + 38, last, size=14)
    low, more = float(sum(MIXED)), float(extra()[0])
    for x, total in ((458, low), (590, low + more)):
        s.rect(x, base - low * v, 56, low * v, BLUE, opacity=.85)
        if total > low:
            s.rect(x, base - total * v, 56, (total - low) * v, ORANGE, opacity=.85)
        s.text(x + 28, base - total * v - 8, num(total, 3), size=15, bold=True)
    s.size(660, base - low * v, 660, base - (low + more) * v)
    s.text(582, base - (low + .55 * more) * v, t['up'], at='end', size=15)
    s.text(486, base + 22, t['ten'], size=14)
    s.text(605, base + 22, t['plus'], size=14)
    return s


def draw(lang, t, num):
    road = Sheet(700, 215)
    road.road(t['road'], w=206)
    pictures = (pages, committee, errors, journal, overlap, pointers, bags, lambda t, num: road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
