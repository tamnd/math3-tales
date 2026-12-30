"""The four pictures of the workshop of G1 Chapter 6: a town with three houses, the card on the beans, two strips in one gap, and the map of Victor."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BEANS, CARD, HOUSES, under

DASH = 'stroke-dasharray="7 6"'
TEXT = {
    'en': dict(
        everybody='everybody', nobody='nobody', lines=['falling', 'rising', 'falling, turned card'], road='the road', canal='the canal', mile='mile 20', gap=('the gap', '0.05'), strip='0.04', both='here the strips meet',
        smiths='the blacksmiths', stars='the astronomers', paper='bare paper',
        titles=['Three houses a, b and c. Five rows of circles show the open districts: everybody, a, b, a with b, and nobody',
                'Nine beans on a falling line with a card on bean 5, which covers only this bean. On a rising line it covers 5, 6 and 7. With the lower right corner on the bean it covers 3, 4 and 5',
                'A gap with the road below and the canal above. Each strip fills four fifths of the gap, so the two strips overlap in the middle',
                'Victor with a brush stands beside a map with a black part and a white part and bare paper between them']),
    'vi': dict(
        everybody='tất cả', nobody='không ai', lines=['dốc xuống', 'dốc lên', 'dốc xuống, xoay thẻ'], road='con đường', canal='con kênh', mile='dặm 20', gap=('khoảng trống', '0,05'), strip='0,04', both='ở đây hai dải gặp nhau',
        smiths='các ông thợ rèn', stars='các nhà thiên văn', paper='giấy chưa vẽ',
        titles=['Ba ngôi nhà a, b, c. Năm hàng vòng tròn cho thấy các khu mở: tất cả, a, b, a cùng b, và không ai',
                'Chín hạt đậu trên đường dốc xuống, tấm thẻ đặt ở hạt 5 chỉ phủ hạt này. Trên đường dốc lên nó phủ 5, 6, 7. Đặt góc dưới bên phải vào hạt đậu thì nó phủ 3, 4, 5',
                'Khoảng trống có con đường ở dưới, con kênh ở trên. Mỗi dải chiếm bốn phần năm khoảng trống, nên hai dải chồng lên nhau ở giữa',
                'Victor cầm cọ đứng cạnh tấm bản đồ có một phần đen, một phần trắng, ở giữa là giấy chưa vẽ']),
}


def town(t, num):
    s = Sheet(700, 300)
    for i, h in enumerate(HOUSES):
        x = 270 + 120 * i
        s.rect(x - 24, 42, 48, 34, SAND, INK, 2)
        s.poly([(x - 32, 44), (x, 14), (x + 32, 44)], INK)
        s.text(x, 66, h, bold=True, size=18)
    for k, group in enumerate(('abc', 'a', 'b', 'ab', '')):
        y = 112 + 38 * k
        s.text(206, y + 6, t['everybody'] if group == 'abc' else t['nobody'] if not group else '{' + ', '.join(group) + '}', at='end', size=17)
        for i, h in enumerate(HOUSES):
            s.add(f'<circle cx="{270 + 120 * i}" cy="{y}" r="11" fill="{BLUE if h in group else "#fff"}" stroke="{BLUE if h in group else GREY}" stroke-width="1.6"/>')
    return s


def beans(t, num):
    s = Sheet(700, 290)
    u = 20
    for k, (sign, turned) in enumerate(((-1, False), (1, False), (-1, True))):
        x0, y0 = 14 + 232 * k, 46 if sign < 0 else 46 + 10 * u
        s.text(x0 + 5 * u, 24, t['lines'][k], bold=True)
        for j in range(11):
            s.line(x0 + u * j, 46, x0 + u * j, 46 + 10 * u, '#dddddd', 1)
            s.line(x0, 46 + u * j, x0 + 10 * u, 46 + u * j, '#dddddd', 1)
        x, y, a = x0 + 5 * u, y0 - sign * 5 * u, CARD * u
        left = x - a if turned else x
        s.rect(left, y - a, a, a, ORANGE, opacity=.25)
        s.path(f'M{left} {y - a}h{a}', stroke=ORANGE, width=2.2, extra=DASH)
        s.path(f'M{x + (-a if turned else a)} {y - a}v{a}', stroke=ORANGE, width=2.2, extra=DASH)
        s.path(f'M{x} {y - a}v{a}M{left} {y}h{a}', stroke=ORANGE, width=4)
        on = under(5, sign, turned)
        for b in BEANS:
            s.add(f'<circle cx="{x0 + u * b}" cy="{y0 - sign * u * b}" r="6.5" fill="{INK if b in on else "#fff"}" stroke="{INK}" stroke-width="1.8"/>')
        s.text(x0 + 5 * u, 274, ', '.join(map(str, on)), bold=True)
    return s


def gap(t, num):
    s = Sheet(700, 270)
    top, bottom, h = 44, 224, 180 * .8
    s.rect(170, bottom - h, 360, h, ORANGE, opacity=.3)
    s.rect(170, top, 360, h, BLUE, opacity=.25)
    s.line(170, bottom - h, 530, bottom - h, ORANGE, 2.5, '8 6')
    s.line(170, top + h, 530, top + h, BLUE, 2.5, '8 6')
    s.line(160, bottom, 540, bottom, ORANGE, 6)
    s.line(160, top, 540, top, BLUE, 6)
    s.text(350, 28, t['canal'], bold=True)
    s.text(350, 254, t['road'], bold=True)
    s.text(350, 139, t['both'], bold=True)
    s.text(150, 139, t['mile'], at='end')
    for k, line in enumerate(t['gap']):
        s.text(690, 129 + 22 * k, line, at='end')
    for x, a, b, colour in ((552, bottom, bottom - h, ORANGE), (570, top, top + h, BLUE)):
        s.arrow(x, a, x, b, colour, 2)
    s.text(562, 212, t['strip'], ORANGE, at='start')
    s.text(582, 66, t['strip'], BLUE, at='start')
    return s


def studio(t, num):
    s = Sheet(700, 300)
    s.rect(24, 24, 500, 232, '#e9dfc6', INK, 3)
    s.path('M26 26h96c40 40 10 80 44 118c22 30 -6 70 6 110h-146z', INK, INK, 3)
    s.path('M522 26h-136c-20 50 24 70 6 120c-26 40 0 70 -6 108h136z', '#fff', INK, 3)
    s.text(90, 146, t['smiths'], '#fff', size=14)
    s.text(456, 100, t['stars'], size=14)
    s.text(284, 146, t['paper'], INK, italic=True, size=15)
    s.line(12, 280, 690, 280, INK, 2)
    s.line(60, 256, 50, 280, INK, 4)
    s.line(488, 256, 498, 280, INK, 4)
    s.add(kit.person(('magnus', dict(coat='#8a8a8a', hair='#4a3a30')), 620, 280, 1.2, look=-1, arm=24))
    # The brush goes through the hand of Victor, at (566, 115), and ends in a tuft of grey paint.
    s.line(584, 127, 546, 101, '#8a5a2b', 4)
    s.poly([(549, 98), (544, 105), (530, 91)], GREY)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((town, beans, gap, studio), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
