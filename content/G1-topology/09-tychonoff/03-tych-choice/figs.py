"""The seven pictures of G1 9.3: shoes and socks, a choice as a path, strips on the floor, Kelley's card and the bill."""
from sheet import BLUE, INK, ORANGE, SAND, Sheet, both
from sums import HIGH, LOW

WOOD = '#c9a57a'
WOOL = '#7d9cb5'
TEXT = {
    'en': dict(
        door='door', shoes='rule: the left one', socks='no rule', card='sold out', bare='bare feet', ok='allowed at door 1', two='allowed at door 2',
        choice='one address, one choice', only='the card alone', all='leaves out the card and three presents', open='open', closed='closed',
        dash='doors 1, 3, 7 by hand, then the card', solid='a present at every door', axis=['door 1', 'door 2'],
        bill=[('The axiom of choice', 'all compact rooms'), ('The ultrafilter lemma', 'compact Hausdorff rooms'), ('Nothing', 'finitely many compact rooms')], price='price', goods='what one can pack',
        weaker='costs less',
        road=[('Shoes', 'one rule for all doors'), ('Socks', 'nobody has a rule'), ('The axiom', 'somebody is at home'),
              ('Slip of paper', 'one door for each rug'), ('Sold out', 'a card in every parcel'), ('The bill', 'the axiom and the theorem')],
        titles=['A row of parcels with shoes, in each the left shoe marked. Below it a row of parcels with two equal socks and question marks',
                'Six parcels with different numbers of presents. A line goes through one present of each parcel',
                'A square. Two upright strips and one level strip cover it except for a small part, and a point stands there',
                'A parcel with the card and a row of presents. One dashed patch holds only the card, the other holds all presents but three',
                'Eight parcels with two socks and a card each. A dashed line takes socks at doors 1, 3 and 7 and cards elsewhere, a solid line takes a sock everywhere',
                'Three prices on the left and what one can pack for them on the right, with arrows in both directions',
                'Six steps from the shoes to the bill']),
    'vi': dict(
        door='cửa', shoes='quy tắc: chiếc bên trái', socks='không có quy tắc', card='hết hàng', bare='chân trần', ok='cửa 1 cho phép', two='cửa 2 cho phép',
        choice='một địa chỉ, một lần chọn', only='riêng tấm thẻ', all='bỏ ra ngoài tấm thẻ và ba món quà', open='mở', closed='đóng',
        dash='cửa 1, 3, 7 chọn bằng tay, còn lại lấy thẻ', solid='cửa nào cũng có quà', axis=['cửa 1', 'cửa 2'],
        bill=[('Tiên đề chọn', 'mọi phòng compact'), ('Bổ đề siêu lọc', 'phòng compact Hausdorff'), ('Không mất gì', 'hữu hạn phòng compact')], price='giá', goods='xếp được những gì',
        weaker='rẻ hơn',
        road=[('Giày', 'một quy tắc cho mọi cửa'), ('Tất', 'không ai có quy tắc'), ('Tiên đề', 'có người ở nhà'),
              ('Mảnh giấy', 'mỗi tấm thảm một cửa'), ('Hết hàng', 'gói nào cũng thêm thẻ'), ('Hóa đơn', 'tiên đề ngang giá định lý')],
        titles=['Một dãy gói đựng giày, gói nào chiếc bên trái cũng được đánh dấu. Bên dưới là một dãy gói đựng hai chiếc tất giống hệt nhau với dấu hỏi',
                'Sáu gói có số món quà khác nhau. Một đường đi qua mỗi gói đúng một món',
                'Một hình vuông. Hai dải đứng và một dải ngang phủ gần hết, còn hở một phần nhỏ, ở đó có một điểm',
                'Một gói có tấm thẻ và một dãy quà. Một mảnh nét đứt chỉ chứa tấm thẻ, mảnh kia chứa mọi món quà trừ ba món',
                'Tám gói, mỗi gói hai chiếc tất và một tấm thẻ. Đường nét đứt lấy tất ở cửa 1, 3, 7 và lấy thẻ ở các cửa khác, đường liền lấy tất ở mọi cửa',
                'Ba mức giá ở bên trái và những gì xếp được với giá ấy ở bên phải, nối bằng mũi tên hai chiều',
                'Sáu bước từ đôi giày đến tờ hóa đơn']),
}


def dashed(s, x, y, w, h, colour=ORANGE, opacity=.3):
    s.path(f'M{x} {y}h{w}v{h}h{-w}z', colour, colour, 2, opacity, 'stroke-dasharray="6 5"')


def shoe(s, x, y, side, fill):
    """A shoe seen from above. side is -1 for the left one and 1 for the right one: the toe turns inwards."""
    k = -side
    s.path(f'M{x - 9 * k} {y + 26}C{x - 14 * k} {y + 4} {x - 14 * k} {y - 20} {x + 1 * k} {y - 28}C{x + 14 * k} {y - 30} {x + 14 * k} {y - 8} {x + 9 * k} {y + 26}Q{x} {y + 33} {x - 9 * k} {y + 26}z',
           fill, INK, 2)
    s.path(f'M{x - 5 * k} {y + 20}q{5 * k} 6 {10 * k} 0v-14q{-5 * k} -5 {-10 * k} 0z', '#fff', INK, 1.5, .8)


def sock(s, x, y, size=1.0, fill=WOOL):
    q = size
    s.path(f'M{x - 9 * q:.1f} {y - 28 * q:.1f}h{16 * q:.1f}v{30 * q:.1f}l{12 * q:.1f} {10 * q:.1f}q{5 * q:.1f} {12 * q:.1f} {-8 * q:.1f} {12 * q:.1f}q{-20 * q:.1f} {-6 * q:.1f} {-20 * q:.1f} {-22 * q:.1f}z', fill, INK, 1.8)
    s.path(f'M{x - 9 * q:.1f} {y - 20 * q:.1f}h{16 * q:.1f}', stroke=INK, width=1.5)


def more(s, x, y):
    for k in range(3):
        s.dot(x + 12 * k, y, INK, 3.5)


def pairs(t):
    s = Sheet(700, 306)
    for row, y in enumerate((24, 162)):
        for i in range(5):
            x = 12 + i * 98
            s.rect(x, y, 86, 88, SAND, WOOD, 3, r=6)
            if row:
                sock(s, x + 24, y + 44)
                sock(s, x + 60, y + 44)
            else:
                shoe(s, x + 25, y + 45, -1, ORANGE)
                shoe(s, x + 61, y + 45, 1, '#ffffff')
            s.text(x + 43, y + 110, f"{t['door']} {i + 1}", size=15)
        more(s, 506, y + 44)
        s.text(620, y + 50, t['socks'] if row else t['shoes'], size=16, bold=True) if row else None
        if not row:
            s.text(620, y + 50, t['shoes'].split(': ')[0] + ':', size=16, bold=True)
            s.text(620, y + 72, t['shoes'].split(': ')[1], size=16, bold=True)
    return s


def path(t):
    s, counts, takes = Sheet(700, 280), (2, 4, 1, 3, 5, 2), (0, 2, 0, 1, 3, 1)
    spot = lambda i, j: (62 + i * 100, 42 + 36 * j + 18 * (5 - counts[i]))
    for i, n in enumerate(counts):
        s.rect(24 + i * 100, 18, 76, 192, SAND, WOOD, 3, r=8)
        s.text(62 + i * 100, 234, f"{t['door']} {i + 1}", size=15)
        for j in range(n):
            s.rect(spot(i, j)[0] - 11, spot(i, j)[1] - 11, 22, 22, '#fff', INK, 2, r=3)
    s.curve([spot(i, j) for i, j in enumerate(takes)], ORANGE, 4)
    for i, j in enumerate(takes):
        x, y = spot(i, j)
        s.rect(x - 11, y - 11, 22, 22, ORANGE, INK, 2, r=3)
    more(s, 628, 114)
    s.text(350, 266, t['choice'], bold=True)
    return s


def strips(t):
    s, x0, y0, a = Sheet(700, 342), 110, 24, 260
    at = lambda v: x0 + a * float(v)
    s.rect(x0, y0, a, a, '#fff')
    dashed(s, x0, y0, a * float(LOW), a, BLUE, .22)
    dashed(s, at(HIGH), y0, a * (1 - float(HIGH)), a, BLUE, .22)
    dashed(s, x0, y0 + a * .45, a, a * .55, ORANGE, .22)
    s.rect(x0, y0, a, a, 'none', INK, 3)
    s.dot(at(.5), y0 + 52, INK, 8)
    s.arrow(430, y0 + 52, at(.5) + 14, y0 + 52, INK, 2)
    s.text(440, y0 + 58, f"{t['bare']}: (½, ⅘)", at='start', bold=True)
    s.rect(440, 132, 26, 20, BLUE, opacity=.22)
    s.text(476, 148, t['ok'], at='start', size=15)
    s.rect(440, 168, 26, 20, ORANGE, opacity=.22)
    s.text(476, 184, t['two'], at='start', size=15)
    s.text(at(.5), y0 + a + 44, t['axis'][0], bold=True)
    for v, words in ((0, '0'), (float(LOW), None), (float(HIGH), None), (1, '1')):
        s.text(at(v), y0 + a + 21, words or (f'{v:.1f}' if t['door'] == 'door' else f'{v:.1f}'.replace('.', ',')), size=15)
    for v, words in ((0, '0'), (.55, None), (1, '1')):
        s.text(x0 - 10, y0 + a * (1 - v) + 5, words or (f'{v}' if t['door'] == 'door' else f'{v}'.replace('.', ',')), at='end', size=15)
    s.text(x0 - 14, y0 + a * .76, t['axis'][1], at='end', bold=True)
    return s


def card(s, x, y, words, w=70, h=30, bold=True):
    s.rect(x - w / 2, y - h / 2, w, h, '#fff', INK, 1.8, r=3)
    s.text(x, y + 5, words, size=14, bold=bold)


def parcel(t):
    s, y = Sheet(700, 250), 126
    s.rect(14, 44, 672, 164, SAND, WOOD, 4, r=10)
    dashed(s, 30, 88, 106, 76, ORANGE, .28)
    card(s, 83, y, t['card'], 78, 34)
    # the second patch takes all but the presents 2, 4 and 5
    out = (2, 4, 5)
    xs = {k: 186 + 58 * (k - 1) for k in range(1, 8)}
    s.path('M160 88H216V148H272V88H332V148H448V88H664V178H160z', BLUE, BLUE, 2, .2, 'stroke-dasharray="6 5"')
    for k, x in xs.items():
        gone = k in out
        yy = 112 if gone else y
        s.rect(x - 14, yy - 14, 28, 28, '#fff' if gone else '#e8b04b', INK, 2, r=3)
        s.line(x, yy - 14, x, yy + 14, INK, 1.5)
    more(s, 606, y)
    s.text(83, 72, t['only'], size=15, bold=True)
    s.text(412, 72, t['all'], size=15, bold=True)
    s.text(83, 234, t['open'], size=16)
    s.text(412, 234, t['open'], size=16)
    return s


def kelley(t):
    s = Sheet(700, 372)
    y = {0: 66, 1: 128, 2: 190}
    xs = [56 + 80 * i for i in range(7)]
    for i, x in enumerate(xs):
        s.rect(x - 35, 30, 70, 194, SAND, WOOD, 3, r=8)
        sock(s, x - 8, y[0] + 4, .72)
        sock(s, x - 8, y[1] + 4, .72)
        s.text(x, 248, f"{t['door']} {i + 1}", size=15)
    dash = [0, 2, 1, 2, 2, 2, 0]
    solid = [1, 0, 0, 1, 0, 1, 1]
    s.path('M' + 'L'.join(f'{x} {y[j]}' for x, j in zip(xs, dash, strict=True)) + f'L{xs[-1] + 66} {y[2]}', stroke=BLUE, width=3, extra='stroke-dasharray="7 6"')
    s.path('M' + 'L'.join(f'{x + 12} {y[j]}' for x, j in zip(xs, solid, strict=True)) + f'L{xs[-1] + 66} {y[0]}', stroke=ORANGE, width=3.5)
    for x, j in zip(xs, dash, strict=True):
        if j < 2:
            s.dot(x, y[j], BLUE, 6)
    for x, j in zip(xs, solid, strict=True):
        s.dot(x + 12, y[j], ORANGE, 7)
    for x, j in zip(xs, dash, strict=True):
        card(s, x, y[2], t['card'], 66, 28, j == 2)
        if j == 2:
            s.rect(x - 34, y[2] - 15, 68, 30, 'none', BLUE, 4, r=4)
    more(s, 628, 128)
    s.line(60, 288, 112, 288, BLUE, 3, '7 6')
    s.text(126, 294, t['dash'], at='start', size=16)
    s.line(60, 326, 112, 326, ORANGE, 4)
    s.text(126, 332, t['solid'], at='start', size=16)
    return s


def bill(t):
    s = Sheet(700, 306)
    s.text(150, 28, t['price'], bold=True)
    s.text(550, 28, t['goods'], bold=True)
    for i, (price, goods) in enumerate(t['bill']):
        y = 44 + 90 * i
        s.rect(20, y, 260, 58, SAND, INK, 2, r=9)
        s.rect(420, y, 260, 58, (ORANGE, BLUE, '#ffffff')[i], INK, 2, r=9, opacity=.2)
        s.text(150, y + 35, price, bold=True)
        s.text(550, y + 35, goods)
        if i < 2:
            s.arrow(350, y + 29, 408, y + 29, INK, 2.5)
            s.arrow(350, y + 29, 292, y + 29, INK, 2.5)
            s.arrow(150, y + 62, 150, y + 86, INK, 2.5)
            s.text(168, y + 80, t['weaker'], at='start', size=14)
        else:
            s.arrow(292, y + 29, 408, y + 29, INK, 2.5)
    return s


def draw(lang, t, num):
    road = Sheet(700, 214)
    road.road(t['road'], w=204)
    for i, s in enumerate([pairs(t), path(t), strips(t), parcel(t), kelley(t), bill(t), road], 1):
        s.save(f'{i:02}', lang, t['titles'][i - 1])


both(draw, TEXT)
