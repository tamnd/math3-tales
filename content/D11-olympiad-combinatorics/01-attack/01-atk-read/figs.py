"""The seven pictures of D11 1.1, drawn from the suppers in sums.py."""
from math import atan2, cos, degrees, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CLINKS, GUESTS, PARTY, PEOPLE, SAME, count

SEA, WOOD = '#dcebf2', '#ecdcc0'
TEXT = {
    'en': dict(
        land='land', sea='the sea', tickets='ticket hall', street='the street', left='six halls on the left', right='six halls on the right', round_=('round', 'room'),
        host='ticket seller', wife='wife', couple='a guest couple',
        everybody='clinks with these eight', partner='the partner', nothing='no clink at all',
        start='at the supper', gone='go home', others='she', he='he', lost='the wife has', rows=['after 1 couple', 'after 2 couples', 'after 3 couples', 'after 4 couples'],
        both_=['the wife clinked once', 'the wife clinked three times'],
        road=[('Read', 'and read again'), ('Three lines', 'given, asked, possible'), ('The full list', 'each number once'),
              ('The two ends', '8 and 0 are a couple'), ('One couple less', 'the same puzzle'), ('Look back', 'is there such a supper?')],
        titles=['The arcade from above. The ticket hall stands on the land side, then a street with six halls on each side runs into the sea and ends in a round room',
                'An oval table with five couples. Four couples are guests. At the fifth one person is the ticket seller, and his wife has a question mark',
                'From the person with the number 8 a line goes to each of eight people. One person, the partner, has no line and the number 0',
                'Five rows. In each row one couple less is in the house, and the numbers of all others are smaller by one. In the end the host and his wife have 0',
                'Ten people in a ring with twenty lines. The numbers of the people are 8, 0, 7, 1, 6, 2, 5, 3, 4 and 4',
                'Two small suppers with six people each. In both the five answers are 1, 2, 2, 3 and 4, but the wife has 1 on the left and 3 on the right',
                'Six boxes: read, three lines, the full list, the two ends, one couple less, look back']),
    'vi': dict(
        land='đất liền', sea='biển', tickets='phòng vé', street='con phố', left='sáu gian bên trái', right='sáu gian bên phải', round_=('phòng', 'tròn'),
        host='ông bán vé', wife='vợ', couple='một cặp khách',
        everybody='cụng với tám người này', partner='vợ hoặc chồng', nothing='chưa cụng lần nào',
        start='trong bữa tối', gone='ra về', others='vợ', he='chồng', lost='người vợ có', rows=['sau 1 cặp', 'sau 2 cặp', 'sau 3 cặp', 'sau 4 cặp'],
        both_=['người vợ cụng 1 lần', 'người vợ cụng 3 lần'],
        road=[('Đọc', 'rồi đọc lại'), ('Ba dòng chữ', 'đã cho, phải tìm, có thể'), ('Danh sách đầy', 'mỗi số đúng một lần'),
              ('Hai đầu dãy số', '8 và 0 là một cặp'), ('Bớt một cặp', 'vẫn câu đố cũ'), ('Nhìn lại', 'có bữa tối ấy không?')],
        titles=['Phố Thách Đố nhìn từ trên cao. Phòng vé ở phía đất liền, rồi con phố có sáu gian mỗi bên chạy ra biển, cuối phố là căn phòng tròn',
                'Bàn hình bầu dục với năm cặp. Bốn cặp là khách. Ở cặp thứ năm, một người là ông bán vé, vợ ông mang dấu hỏi',
                'Từ người mang số 8 có nét nối đến tám người. Một người, là vợ hoặc chồng, không có nét nào và mang số 0',
                'Năm hàng. Mỗi hàng trong nhà bớt một cặp, con số của mọi người còn lại giảm một. Cuối cùng hai vợ chồng chủ nhà đều có 0',
                'Mười người xếp thành vòng với hai mươi nét nối. Các con số là 8, 0, 7, 1, 6, 2, 5, 3, 4 và 4',
                'Hai bữa tối nhỏ, mỗi bữa sáu người. Cả hai đều có năm câu trả lời 1, 2, 2, 3, 4, nhưng người vợ bên trái có 1, bên phải có 3',
                'Sáu ô: đọc, ba dòng chữ, danh sách đầy, hai đầu dãy số, bớt một cặp, nhìn lại']),
}


def waves(s, places):
    for x, y in places:
        s.path(f'M{x} {y}q7 -6 14 0t14 0', stroke='#8fb6c8', width=2)


def arcade(t, num):
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, SEA)
    s.path('M0 0H64C86 60 52 110 74 165C96 220 56 270 70 330H0Z', fill='#d3dfbf')
    s.text(32, 60, t['land'], size=14)
    waves(s, ((110, 40), (300, 34), (520, 46), (640, 60), (120, 300), (330, 306), (560, 296), (650, 250)))
    for k in range(14):  # the legs in the water
        for y in (64, 264):
            s.dot(182 + 29 * k, y, '#9b7c52', 3.5)
    s.rect(52, 122, 112, 86, WOOD, INK, r=4)
    s.text(108, 171, t['tickets'], bold=True)
    s.rect(164, 140, 412, 50, '#fbf5e8', INK)
    s.text(370, 171, t['street'])
    for k in range(6):
        for y in (72, 190):
            s.rect(176 + 66 * k, y, 62, 68, WOOD, INK, r=3)
            s.rect(198 + 66 * k, 137 if y == 72 else 187, 18, 6, '#fbf5e8')
    s.text(370, 52, t['left'], size=15)
    s.text(370, 290, t['right'], size=15)
    s.add(f'<circle cx="612" cy="165" r="44" fill="{WOOD}" stroke="{INK}" stroke-width="1.5"/>')
    s.text(612, 161, t['round_'][0], bold=True)
    s.text(612, 180, t['round_'][1], bold=True)
    s.text(630, 106, t['sea'], italic=True)
    return s


def glass(s, x, y):
    s.path(f'M{x - 6} {y - 16}H{x + 6}C{x + 6} {y - 7} {x + 3} {y - 5} {x} {y - 5}C{x - 3} {y - 5} {x - 6} {y - 7} {x - 6} {y - 16}ZM{x} {y - 5}V{y + 3}M{x - 5} {y + 3}H{x + 5}', stroke=GREY, width=1.5)


def table(t, num):
    s = Sheet(700, 340)
    s.ring(350, 175, 180, 78, INK, 2, dash='')
    s.add(f'<ellipse cx="350" cy="175" rx="180" ry="78" fill="{SAND}" stroke="{INK}" stroke-width="2"/>')
    spots = [(216, 66, 'a'), (350, 46, 'a'), (484, 66, 'a'), (580, 175, 'b')]
    for x, y, way in spots:
        for d in (-22, 22):
            px, py = (x + d, y) if way == 'a' else (x, y + d)
            s.dot(px, py, BLUE, 17)
        s.ring(x, y, 50, 27, turn=0 if way == 'a' else 90)
    for x, y in ((240, 140), (290, 126), (330, 120), (372, 120), (412, 126), (460, 140), (492, 162), (492, 196), (322, 236), (378, 236)):
        glass(s, x, y)
    s.dot(322, 288, INK, 17)
    s.dot(378, 288, ORANGE, 17, '?')
    s.ring(350, 288, 58, 28, INK, 1.5)
    s.text(278, 294, t['host'], at='end')
    s.text(422, 294, t['wife'], at='start')
    s.text(214, 24, t['couple'], size=15, at='middle')
    return s


def star(t, num):
    s = Sheet(700, 320)
    for k in range(8):
        y = 34 + 33 * k
        s.line(184, 150, 420, y, BLUE, 2)
        s.dot(420, y, GREY, 11)
    s.dot(170, 150, INK, 22, '8')
    s.dot(170, 262, ORANGE, 22, '0')
    s.ring(170, 206, 46, 96)
    s.text(446, 155, t['everybody'], at='start')
    s.text(112, 268, t['partner'], at='end', size=15)
    s.text(228, 295, t['nothing'], at='start', size=15)
    return s


def leaving(t, num):
    s = Sheet(700, 400)
    people = [pair for pair in GUESTS] + [(4, 4)]
    left = 178
    for row in range(5):
        y = 62 + 74 * row
        s.text(12, y + 5, t['start'] if row == 0 else t['rows'][row - 1], at='start', size=15)
        for k, pair in enumerate(people):
            x = left + 104 * k
            if k < row - 1:
                continue
            if k == row - 1:
                for d in (-20, 20):
                    s.ring(x + d, y, 15, colour=PALE, width=2)
                s.text(x, y + 34, t['gone'], GREY, size=14)
                continue
            for d, n, who in zip((-20, 20), pair, (('wife', 'host') if k == 4 else ('', '')), strict=True):
                s.dot(x + d, y, {'wife': ORANGE, 'host': INK, '': BLUE}[who], 17, num(n - row))
            s.ring(x, y, 46, 25)
    s.text(left + 416 - 20, 24, t['others'], size=15)
    s.text(left + 416 + 20, 24, t['he'], size=15)
    return s


def ring_places(n, x, y, r, start=90):
    return [(x + r * cos(radians(start - 360 * k / n)), y - r * sin(radians(start - 360 * k / n))) for k in range(n)]


def oval(s, a, b, long=46, short=25):
    """A dashed line round the couple at the places a and b."""
    s.ring((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, long, short, turn=degrees(atan2(a[1] - b[1], b[0] - a[0])))


def supper(t, num):
    s = Sheet(700, 460)
    at = dict(zip(PEOPLE, ring_places(10, 350, 230, 178, 108), strict=True))
    for a, b in PARTY:
        s.line(*at[a], *at[b], BLUE, 1.8)
    for a, b in zip(PEOPLE[::2], PEOPLE[1::2], strict=True):
        oval(s, at[a], at[b], 86, 29)
    for p, (x, y) in at.items():
        s.dot(x, y, {'wife': ORANGE, 'host': INK}.get(p, BLUE), 18, num(CLINKS[p]))
    (x, y), (u, v) = at['wife'], at['host']
    s.text(x - 34, y + 22, t['wife'], at='end')
    s.text(u - 40, v - 2, t['host'], at='end')
    return s


def same(t, num):
    s = Sheet(700, 336)
    for side, party in enumerate(SAME.values()):
        at = ring_places(6, 190 + 340 * side, 164, 108, 120)
        have = count(party, range(6))
        for a, b in party:
            s.line(*at[a], *at[b], BLUE, 2)
        for k in (0, 2, 4):
            oval(s, at[k], at[k + 1], 84, 27)
        for p, (x, y) in enumerate(at):
            s.dot(x, y, INK if p == 0 else ORANGE if p == 1 else BLUE, 18, num(have[p]))
        s.text(at[0][0] - 10, at[0][1] - 36, t['host'], size=14)
        s.text(at[1][0] + 10, at[1][1] - 36, t['wife'], size=14)
        s.text(190 + 340 * side, 322, t['both_'][side], bold=True)
    return s


def road(t, num):
    s = Sheet(700, 222)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (arcade, table, star, leaving, supper, same, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
