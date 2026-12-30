"""The seven pictures of G1 5.4: the lid, the halved string, the shoeboxes, the long shelf, the arrows, the coins and the road."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import COINS, REACH, RUGS, halve, under, wild

GREEN = '#3f8f5b'
TEXT = {
    'en': dict(
        notes=[('The crowd', 'presses round a point'), ('The numbered rugs', 'a few are enough'), ('The bookworm', 'some bites arrive')],
        point='here they arrive', left='left', right='right', box='box', rug='a rug over the right shoe', guest='the guest',
        bites='all bites', book='book b', few='a few rugs', bare='bare for ever', far='farther than any list', prod='an endless product',
        tests=['All rugs: compact', 'Numbered rugs', 'The worm', 'The crowd'], back='no way back: the long shelf', back2='no way back: the shoeboxes', key='An arrow means: whoever passes here passes there.',
        coins='coins of one size', rugs='rugs',
        road=[('Three notes', 'crowd, numbers, worm'), ('Halving', 'the worm arrives'), ('Shoeboxes', 'the crowd is weak'),
              ('The long shelf', 'the worm is fooled'), ('Coins', 'need a distance'), ('With a ruler', 'all four agree')],
        titles=['Three sheets of paper in the pocket of a suitcase lid: a crowd round a point, three numbered rugs, a worm with its bites',
                'A string with many bites, halved four times. The kept pieces lie one inside the other and close in on a point',
                'A row of shoeboxes with two shoes each. A dashed rug lies over the whole of box 5',
                'A long shelf. The books crowd towards a larger book, and after it the row starts again, many times. All bites of the worm lie in front of book b. Below it three rugs that end, and behind them the shelf is bare',
                'Arrows from all rugs to the numbered rugs, from the worm to the numbered rugs, and from the numbered rugs to the crowd',
                'A string under four rugs and twelve coins of the same size. Each coin has the colour of a rug that contains it',
                'Six steps from the three notes to the ruler']),
    'vi': dict(
        notes=[('Đám đông', 'chen quanh một điểm'), ('Thảm đánh số', 'vài tấm là đủ'), ('Con mọt sách', 'một số miếng đi tới')],
        point='các miếng cắn đi tới đây', left='trái', right='phải', box='hộp', rug='tấm thảm phủ chiếc phải', guest='vị khách',
        bites='mọi miếng cắn', book='cuốn b', few='vài tấm thảm', bare='hở mãi', far='xa hơn mọi danh sách', prod='tích có vô số thừa số',
        tests=['Mọi bộ thảm: compact', 'Thảm đánh số', 'Con mọt', 'Đám đông'], back='không đi ngược được: kệ dài', back2='không đi ngược được: hộp giày', key='Mũi tên nghĩa là: qua được bên này thì qua được bên kia.',
        coins='đồng xu cùng một cỡ', rugs='thảm',
        road=[('Ba mẩu giấy', 'đám đông, thảm, mọt'), ('Chia đôi', 'con mọt đi tới nơi'), ('Hộp giày', 'phép đám đông yếu'),
              ('Kệ dài', 'con mọt bị lừa'), ('Đồng xu', 'cần có khoảng cách'), ('Có thước', 'cả bốn cùng ý')],
        titles=['Ba mẩu giấy trong túi của nắp vali: đám đông quanh một điểm, ba tấm thảm đánh số, con mọt với các miếng cắn',
                'Sợi dây có nhiều miếng cắn, được chia đôi bốn lần. Các đoạn giữ lại lồng vào nhau và khép dần vào một điểm',
                'Dãy hộp giày, mỗi hộp hai chiếc. Một tấm thảm nét đứt phủ trọn hộp 5',
                'Một cái kệ dài. Sách dồn dần về một cuốn lớn, rồi sau cuốn ấy hàng sách lại bắt đầu, nhiều lần như thế. Mọi miếng cắn của con mọt nằm trước cuốn b. Bên dưới có ba tấm thảm hết giữa chừng, sau đó kệ bị hở',
                'Mũi tên từ mọi bộ thảm sang thảm đánh số, từ con mọt sang thảm đánh số, và từ thảm đánh số sang đám đông',
                'Sợi dây dưới bốn tấm thảm và mười hai đồng xu cùng cỡ. Mỗi đồng xu mang màu của một tấm thảm chứa trọn đồng ấy',
                'Sáu bước từ ba mẩu giấy đến cây thước']),
}


def worm(s, x, y, u=1.0):
    """The bookworm with its glasses; (x, y) is under its head."""
    for k in range(5, -1, -1):
        s.add(f'<circle cx="{x - 13 * u * k:.1f}" cy="{y - 9 * u - (5 * u if k % 2 else 0):.1f}" r="{9 * u:.1f}" fill="#8fb35c" stroke="{INK}" stroke-width="1.5"/>')
    for d in (-3, 5):
        s.add(f'<circle cx="{x + d * u:.1f}" cy="{y - 11 * u:.1f}" r="{3.6 * u:.1f}" fill="#fff" stroke="{INK}" stroke-width="1.4"/>')
        s.dot(x + (d + .8) * u, y - 11 * u, INK, 1.4 * u)


def bite(s, x, y, colour=INK):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="#fff" stroke="{colour}" stroke-width="2"/>')


def lay(s, a, b, y, colour=BLUE, h=22, opacity=.22, left=True, right=True):
    s.rect(a, y - h, b - a, h, colour, opacity=opacity)
    s.line(a, y - h, b, y - h, colour, 1.5)
    s.line(a, y, b, y, colour, 1.5)
    for x, there in ((a, left), (b, right)):
        if there:
            s.line(x, y - h, x, y, INK, 2, '4 4')


def lid(t, num):
    s = Sheet(700, 330)
    s.rect(20, 14, 660, 290, '#9a6b3f', INK, 2.5, r=26)
    s.rect(38, 32, 624, 254, '#e9d9b8', INK, 1.5, r=16)
    for i, (head, under_it) in enumerate(t['notes']):
        x = 58 + 200 * i
        s.rect(x, 48 + 6 * (i % 2), 184, 210, '#fffdf4', GREY, 1.5)
        s.text(x + 92, 78 + 6 * (i % 2), head, bold=True)
        s.text(x + 92, 210, under_it, size=15)
    for x, y in ((92, 116), (104, 152), (118, 128), (130, 158), (136, 134), (146, 146), (156, 138), (164, 150), (172, 134), (186, 156), (202, 122), (222, 160), (228, 112)):
        s.dot(x, y, BLUE, 5)
    s.ring(151, 144, 26, colour=ORANGE, width=2)
    for k in range(3):
        lay(s, 276 + 42 * k, 334 + 42 * k, 138 + 18 * (k % 2), (BLUE, ORANGE, GREEN)[k], 30)
        s.text(305 + 42 * k, 133 + 18 * (k % 2) - (2 if k % 2 else 0), str(k + 1), bold=True)
    s.line(478, 164, 624, 164, INK, 4)
    worm(s, 560, 162, .95)
    for x in (586, 598, 606, 612):
        bite(s, x, 164)
    s.path('M38 232H662V270Q662 286 646 286H54Q38 286 38 270Z', '#c9a26d', INK, 1.5, .96)
    s.line(50, 242, 650, 242, INK, 1.2, '7 5')
    return s


def halving(t, num):
    s = Sheet(700, 340)
    pieces, chosen = halve([wild(n) for n in range(20000)], 4)
    def at(x):
        return 100 + 500 * float(x)
    for k, (lo, hi) in enumerate(pieces):
        y = 46 + 54 * k
        s.line(at(0), y, at(1), y, PALE, 4)
        s.rect(at(lo), y - 13, at(hi) - at(lo), 26, ORANGE, INK, 1.5, opacity=.35)
        s.line(at(lo), y, at(hi), y, INK, 4)
        for n in range(60):
            if lo <= wild(n) <= hi:
                bite(s, at(wild(n)), y)
        s.text(618, y + 5, f"{num(100 / 2 ** k)} cm", at='start', size=15)
        if k:
            s.text(88, y + 5, f'{k}.', at='end', size=15)
    lo, hi = pieces[-1]
    x = (at(lo) + at(hi)) / 2
    s.arrow(x, 304, x, 278, ORANGE, 3)
    s.text(x, 322, t['point'], bold=True)
    return s


def shoe(s, x, y, side, colour):
    s.add(f'<path transform="translate({x} {y}) scale({side} 1)" d="M-22 0V-26Q-14 -30 -6 -26Q-2 -14 14 -12Q24 -10 24 0Z" fill="{colour}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>')


def shoes(t, num):
    s = Sheet(700, 286)
    y = 214
    for k in range(5):
        x = 18 + 120 * k + 14 * (k == 4)
        s.rect(x, y - 62, 112, 62, SAND, INK, 2)
        s.rect(x - 3, y - 70, 118, 10, '#d9c7a3', INK, 1.5)
        for d, name in ((30, 'left'), (84, 'right')):
            shoe(s, x + d, y - 16, 1 if name == 'left' else -1, BLUE if k != 4 else (ORANGE if name == 'left' else '#fff'))
        s.text(x + 56, y + 26, f"{t['box']} {k + 1}", bold=k == 4, size=15)
    s.text(664, y - 24, '. . .', size=22)
    s.path('M510 126H626Q636 126 636 136V214Q636 224 626 224H510Q500 224 500 214V136Q500 126 510 126Z', BLUE, INK, 2, .18, 'stroke-dasharray="6 5"')
    s.text(568, 28, t['rug'], bold=True)
    s.arrow(568, 38, 568, 118, GREY, 2)
    s.text(538, 262, t['left'], size=15)
    s.text(602, 262, t['right'], size=15)
    s.arrow(400, 62, 528, 166, ORANGE, 2)
    s.text(394, 60, t['guest'], at='end', bold=True)
    return s


def shelf(t, num):
    s = Sheet(700, 326)
    y = 104
    s.line(40, y, 640, y, INK, 5)
    s.arrow(600, y, 684, y, INK, 5, head=16)
    s.dot(40, y, INK, 7)
    for g in range(6):
        start = 52 + 92 * g
        for k in range(9):
            left, right = (start + 76 * (1 - .66 ** j) for j in (k, k + 1))
            s.rect(left, y - 34 - 5 * (k % 3), .62 * (right - left), 34 + 5 * (k % 3), ('#c9a26d', '#a9b7c9', '#d9c7a3')[k % 3], INK, 1)
        s.rect(start + 77, y - 56, 11, 56, ORANGE if g == 2 else '#8b7355', INK, 1.5)
    s.text(318, 38, t['book'], bold=True)
    s.text(690, 38, t['far'], at='end', size=15)
    for k in range(1, 15):
        bite(s, 298 - 236 / k ** .8, y)
    worm(s, 270, y + 34, .7)
    s.line(44, y + 44, 308, y + 44, BLUE, 2)
    for x in (44, 308):
        s.line(x, y + 38, x, y + 50, BLUE, 2)
    s.text(172, y + 64, t['bites'], bold=True)
    for k, end in enumerate((220, 380, 460)):
        lay(s, 40, end, y + 108 + 28 * k, (BLUE, GREEN, ORANGE)[k], 18, left=False)
    s.text(256, y + 196, t['few'], bold=True)
    s.arrow(476, y + 154, 676, y + 154, ORANGE, 3)
    s.text(574, y + 186, t['bare'], bold=True)
    return s


def map_(t, num):
    s = Sheet(700, 340)
    a, b, c, d = t['tests']
    s.cell(30, 24, 220, 56, a, ORANGE, .3, bold=True)
    s.cell(450, 24, 220, 56, c, BLUE, .2, bold=True)
    s.cell(240, 128, 220, 56, b, GREEN, .22, bold=True)
    s.cell(240, 232, 220, 56, d, GREY, .18, bold=True)
    s.arrow(170, 84, 262, 124, INK, 3)
    s.arrow(530, 84, 438, 124, INK, 3)
    s.arrow(350, 188, 350, 228, INK, 3)
    s.text(226, 158, t['back'].split(': ')[0] + ':', at='end', size=14)
    s.text(226, 176, t['back'].split(': ')[1], at='end', size=14)
    s.text(474, 158, t['back'].split(': ')[0] + ':', at='start', size=14)
    s.text(474, 176, t['prod'], at='start', size=14)
    s.text(366, 214, t['back2'], at='start', size=14)
    s.text(350, 326, t['key'], size=15)
    return s


def coins(t, num):
    s = Sheet(700, 250)
    colours = (BLUE, ORANGE, GREEN, '#8a5a9c')
    def at(x):
        return 50 + 6 * float(x)
    for i, ((a, b), colour) in enumerate(zip(RUGS, colours, strict=True)):
        lay(s, at(max(a, 0)), at(min(b, 100)), 62 + 34 * (i % 2), colour, 26, left=a > 0, right=b < 100)
        s.text((at(max(a, 0)) + at(min(b, 100))) / 2, 55 + 34 * (i % 2), str(i + 1), bold=True)
    s.text(350, 24, t['rugs'], bold=True)
    y = 160
    for c in COINS:
        colour = colours[under(c)[0] - 1]
        s.add(f'<circle cx="{at(c)}" cy="{y}" r="{6 * REACH}" fill="{colour}" fill-opacity=".22"/>')
        s.ring(at(c), y, 6 * REACH, colour=INK, width=1.5, dash='4 4')
    s.line(at(0), y, at(100), y, INK, 5)
    for x in (0, 100):
        s.dot(at(x), y, INK, 7)
    s.text(350, 226, t['coins'], bold=True)
    return s


def way(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, (picture, title) in enumerate(zip((lid, halving, shoes, shelf, map_, coins, way), t['titles'], strict=True), 1):
        picture(t, num).save(f'{i:02d}', lang, title)


both(draw, TEXT)
