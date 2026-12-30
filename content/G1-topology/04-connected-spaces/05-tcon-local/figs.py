"""The eight pictures of the flea on the comb. The teeth, the ruler and the cut come from sums.py."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import FLEA, RULER, THRESHOLD, cut, jump, ribbon, smallest, walk

DASH = '7 5'
SEA = '#dfeaf3'
RED = '#9b2f3f'
KING = ('bernard', dict(coat=RED, hair='#e9e6de'))

TEXT = {
    'en': dict(flea='the flea', near='the neighbour', air='through the air', foot='on foot', board='board', ruler='ruler: 1/4', cut='cut', own='her own tooth', big='the room, enlarged',
               yes='locally connected', no='not locally connected', one='in one piece', many='not in one piece', disc='disc', islands='two islands', comb='comb', dust='dust',
               part='one open part: both blue pieces', component='component', x='x', her='her component', others='other teeth', walked='way of the King', red='all red', blue='all blue', start='start', goal='goal', isle='island', a='A', b='B', t='T', clock='clock', half='1/2',
               titles=['A comb with teeth at 1, 1/2, 1/3 and so on and at 0, with the way through the air and the way on foot', 'The room round the flea with bits of infinitely many teeth and a cut between two of them', 'Four spaces in a table: a disc, two islands, a comb and dust',
                       'An open part with two components, and the component of the flea in her room', 'A room with only red flags and a room with only blue flags', 'A chain of discs from the start to the goal round an island in a lake',
                       'Two rooms with a threshold between them, and a clock that shows when the King is where', 'The steps of the tale'],
               road=[('Tea', 'near and far'), ('Small room', 'cut between teeth'), ('Four cases', 'whole and small'), ('Open parts', 'open components'), ('Flags', 'the King walks'), ('Threshold', 'finite spaces')]),
    'vi': dict(flea='bọ chét', near='hàng xóm', air='bay thẳng', foot='đi bộ', board='tấm ván', ruler='thước: 1/4', cut='đường cắt', own='răng của cô', big='vùng nhỏ, phóng to',
               yes='liên thông địa phương', no='không liên thông địa phương', one='liền một mảnh', many='không liền một mảnh', disc='hình tròn', islands='hai hòn đảo', comb='chiếc lược', dust='đám bụi',
               part='một phần mở: cả hai mảnh xanh', component='thành phần', x='x', her='thành phần của cô', others='các răng khác', walked='đường nhà vua đi', red='đỏ cả', blue='xanh cả', start='chỗ đầu', goal='chỗ cuối', isle='đảo', a='A', b='B', t='T', clock='đồng hồ', half='1/2',
               titles=['Chiếc lược có răng ở 1, 1/2, 1/3 và cứ thế mãi, thêm răng ở 0, cùng đường bay thẳng và đường đi bộ', 'Vùng nhỏ quanh cô bọ chét có mẩu của vô số răng và một đường cắt giữa hai răng', 'Bốn không gian trong một bảng: hình tròn, hai hòn đảo, chiếc lược và đám bụi',
                       'Một phần mở có hai thành phần liên thông, và thành phần của cô bọ chét trong vùng nhỏ của cô', 'Một vùng chỉ có cờ đỏ và một vùng chỉ có cờ xanh', 'Chuỗi hình tròn từ chỗ đầu đến chỗ cuối, đi vòng qua đảo trong hồ',
                       'Hai căn phòng, giữa là ngưỡng cửa, và đồng hồ cho biết lúc nào nhà vua ở đâu', 'Các bước của câu chuyện'],
               road=[('Tiệc trà', 'gần mà xa'), ('Vùng nhỏ', 'cắt giữa hai răng'), ('Bốn kiểu xứ', 'cả xứ và chỗ nhỏ'), ('Phần mở', 'thành phần cũng mở'), ('Cắm cờ', 'nhà vua đi bộ'), ('Ngưỡng cửa', 'không gian hữu hạn')]),
}


def king(s, x, y, k=1.0, look=1, arm=None):
    s.add(kit.person(KING, x, y, k, look, arm))
    s.poly([(x + k * a, y - 131 * k + k * b) for a, b in [(-15, 0), (-17, -17), (-8, -8), (0, -20), (8, -8), (17, -17), (15, 0)]], '#e3b23c', INK, 1.3)


def flea(s, x, y, k=1.0):
    s.add(f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="1.4" fill="none"><path d="M-5 5l-6 7M0 6l-2 7M5 5l7 -5l3 11"/>'
          f'<ellipse cx="0" cy="0" rx="10" ry="7" fill="{RED}"/><circle cx="-8" cy="-5" r="4.5" fill="{RED}"/><path d="M-10 -9l-4 -6M-7 -9l0 -7"/></g>')


def flag(s, x, y, colour, k=1.0):
    s.line(x, y, x, y - 30 * k, INK, 1.8)
    s.poly([(x, y - 30 * k), (x + 18 * k, y - 24 * k), (x, y - 18 * k)], colour)
    s.dot(x, y, INK, 3)


def ellipse(s, cx, cy, rx, ry, fill='none', opacity=1.0, width=2.0, dash=DASH):
    s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" fill-opacity="{opacity}" stroke="{INK}" stroke-width="{width}"' + (f' stroke-dasharray="{dash}"/>' if dash else '/>'))


def comb(s, x0, w, top, foot, thick=1.0, count=45):
    for n in range(1, count):
        s.line(x0 + w / n, top, x0 + w / n, foot, BLUE, thick * (3.5 if n < 6 else 1.8 if n < 14 else 1))
    s.line(x0, foot, x0 + w, foot, BLUE, 6 * thick)
    s.line(x0, top, x0, foot, ORANGE, 4 * thick)


def tea(t, num):
    s = Sheet(700, 350)
    x0, w, top, foot = 150, 480, 40, 290
    comb(s, x0, w, top, foot)
    mid = (top + foot) / 2
    x = x0 + w * float(jump(4))
    assert walk(4) == 1 + jump(4) and FLEA[1] * 2 == 1
    s.line(x0 + 8, mid, x - 8, mid, INK, 2.5, '5 4')
    s.arrow(x + 7, mid + 8, x + 7, foot - 10, INK, 2.5, head=9)
    s.arrow(x + 7, foot - 9, x0 + 3, foot - 9, INK, 2.5, head=9)
    s.arrow(x0 - 8, foot - 6, x0 - 8, mid + 20, INK, 2.5, head=9)
    flea(s, x0 - 6, mid)
    flea(s, x + 8, mid - 4)
    s.text(x0 - 24, mid + 5, t['flea'], at='end', bold=True)
    s.line(x + 24, mid - 6, x0 + w * .57, mid - 34, INK, 1.2)
    s.text(x0 + w * .75, mid - 32, t['near'], bold=True)
    s.text(x0 + w * 5 / 12, foot - 39, t['foot'], size=16)
    s.line(x + 52, foot - 42, x + 20, foot - 36, INK, 1.2)
    s.text((x0 + x) / 2, 24, t['air'])
    s.line((x0 + x) / 2 + 10, 30, (x0 + x) / 2 + 10, mid - 4, INK, 1.2)
    s.text(x0 + w * .75, foot + 26, t['board'])
    for n, name in ((1, '1'), (2, '1/2'), (3, '1/3'), (4, '1/4')):
        s.text(x0 + w / n, foot + 26, name, size=16)
    s.text(x0, foot + 26, '0', size=16)
    return s


def room(t, num):
    s = Sheet(700, 370)
    cx, cy, r = 300, 180, 150
    s.add(f'<clipPath id="flea"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>')
    scale = r / float(RULER)
    teeth = ''.join(f'<path d="M{cx + scale / n:.1f} {cy - r}V{cy + r}" stroke="{BLUE}" stroke-width="{4 if n < 9 else 2.4 if n < 16 else 1.2}"/>' for n in range(5, 70))
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff"/>', f'<g clip-path="url(#flea)">{teeth}<path d="M{cx} {cy - r}V{cy + r}" stroke="{ORANGE}" stroke-width="6"/></g>')
    ellipse(s, cx, cy, r, r)
    c = cx + scale * float(cut(6))
    s.line(c, 14, c, 332, INK, 2.6, '9 5')
    s.text(c + 10, 26, t['cut'], at='start', bold=True)
    for n, x in ((5, 436), (6, 404), (7, 370)):
        s.line(cx + scale / n, 318, x, 337, INK, 1.2)
        s.text(x, 352, f'1/{n}', size=15)
    s.text(cx, 352, '0', size=15)
    flea(s, cx - 8, cy)
    s.text(cx - 24, cy - 14, t['flea'], at='end', bold=True)
    s.arrow(cx - 4, cy + 40, cx - r + 14, cy + 40, INK, 2, head=9)
    s.text(cx - 70, cy + 62, t['ruler'], size=15)
    s.text(cx - r - 10, 60, t['own'], at='end')
    s.line(cx - r - 4, 58, cx - 5, 74, INK, 1.2)
    s.text(cx + r + 60, 180, t['big'], at='start', size=15)
    return s


def four(t, num):
    s = Sheet(700, 390)
    s.text(320, 26, t['one'], bold=True)
    s.text(560, 26, t['many'], bold=True)
    for y, name in ((125, t['yes']), (295, t['no'])):
        words = name.split()
        cutat = 1 if words[0] == 'không' else 2 if len(words) > 2 else 1
        lines = [' '.join(words[:cutat]), ' '.join(words[cutat:])]
        for i, line in enumerate(lines):
            s.text(190, y + 20 * i, line, at='end', bold=True)
    s.rect(205, 40, 235, 165, 'none', INK, 1.5)
    s.rect(440, 40, 235, 165, 'none', INK, 1.5)
    s.rect(205, 205, 235, 165, 'none', INK, 1.5)
    s.rect(440, 205, 235, 165, 'none', INK, 1.5)
    ellipse(s, 322, 112, 55, 55, SAND, 1, 2.2, None)
    s.text(322, 194, t['disc'], size=15)
    ellipse(s, 505, 112, 42, 34, SAND, 1, 2.2, None)
    ellipse(s, 610, 112, 42, 34, SAND, 1, 2.2, None)
    s.text(557, 194, t['islands'], size=15)
    comb(s, 250, 145, 225, 335, .7, 30)
    s.text(322, 360, t['comb'], size=15)
    for a, b in ribbon(5):
        x = 460 + 195 * float(a)
        s.rect(round(x, 2), 268, max(1.4, 195 * float(b - a)), 26, BLUE, 'none', 0)
    s.text(557, 360, t['dust'], size=15)
    return s


def parts(t, num):
    s = Sheet(700, 330)
    ellipse(s, 175, 160, 160, 130, '#fff', 1, 2.2, None)
    for cx, cy, rx, ry in ((110, 165, 52, 66), (240, 150, 58, 48)):
        ellipse(s, cx, cy, rx, ry, BLUE, .22)
    s.dot(222, 146, INK, 5)
    s.text(214, 151, t['x'], at='end', bold=True)
    ellipse(s, 222, 146, 26, 26, ORANGE, .3, 1.8, '5 4')
    s.text(110, 170, t['component'], size=14)
    s.text(240, 222, t['component'], size=14)
    s.text(175, 316, t['part'], bold=True, size=15)
    cx, cy, r = 520, 160, 130
    scale = r / float(RULER)
    s.add(f'<clipPath id="own"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>')
    teeth = ''.join(f'<path d="M{cx + scale / n:.1f} {cy - r}V{cy + r}" stroke="{BLUE}" stroke-width="{3.5 if n < 9 else 2 if n < 16 else 1.1}"/>' for n in range(5, 60))
    s.add(f'<g clip-path="url(#own)">{teeth}<path d="M{cx} {cy - r}V{cy + r}" stroke="{ORANGE}" stroke-width="7"/></g>')
    ellipse(s, cx, cy, r, r)
    ellipse(s, cx, cy, 30, 30, ORANGE, .2, 1.8, '5 4')
    flea(s, cx - 8, cy)
    s.text(cx - 12, 316, t['her'], at='end', bold=True, size=15)
    s.line(cx - 40, 301, cx - 3, 262, INK, 1.2)
    s.text(cx + 40, 316, t['others'], at='start', bold=True, size=15)
    s.line(cx + 80, 301, cx + 64, 256, INK, 1.2)
    return s


def flags(t, num):
    s = Sheet(700, 300)
    places = [(-55, -22), (-10, -48), (42, -20), (-38, 34), (14, 20), (62, 34)]
    for cx, colour, name in ((250, RED, t['red']), (545, BLUE, t['blue'])):
        ellipse(s, cx, 135, 112, 100, colour, .1)
        for x, y in places:
            flag(s, cx + x, 142 + y, colour)
        s.text(cx, 266, name, bold=True)
    king(s, 60, 205, .62)
    s.curve([(84, 200), (130, 190), (165, 172), (212, 176)], INK, 2.5)
    s.arrow(212, 176, 258, 164, INK, 2.5, head=9)
    s.text(16, 232, t['walked'], at='start', size=15)
    return s


def lake(t, num):
    s = Sheet(700, 330)
    s.rect(6, 6, 688, 318, SAND, 'none', 0, 8)
    edge = [(350 + (300 + 18 * sin(5 * a)) * cos(a), 165 + (138 + 9 * cos(4 * a)) * sin(a)) for a in (2 * pi * i / 120 for i in range(120))]
    d = 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in edge) + 'Z'
    s.path(d, SEA, 'none', 0)
    s.path(d, stroke=INK, width=2, extra=f'stroke-dasharray="{DASH}"')
    ellipse(s, 350, 150, 95, 48, SAND, 1)
    s.text(350, 156, t['isle'], bold=True)
    way = [(112, 160), (165, 192), (222, 224), (286, 243), (352, 250), (418, 243), (478, 220), (530, 188), (574, 156)]
    for i in range(0, len(way), 1):
        ellipse(s, *way[i], 40, 40, BLUE, .14, 1.4, '4 4')
    s.poly(way, stroke=ORANGE, width=4, closed=False)
    for x, y in way:
        s.dot(x, y, INK, 3.5)
    for (x, y), name, far in ((way[0], t['start'], 62), (way[-1], t['goal'], 638)):
        s.line(far, 58, x, y, INK, 1.2)
        s.dot(x, y, ORANGE, 8)
        s.text(far, 48, name, bold=True)
    return s


def threshold(t, num):
    s = Sheet(700, 370)
    assert len(smallest('T', THRESHOLD)) == 3 and len(smallest('A', THRESHOLD)) == 1
    s.rect(110, 26, 480, 150, 'none', INK, 2.2, 12)
    s.body[-1] = f'<rect x="110" y="26" width="480" height="150" rx="16" fill="{SAND}" fill-opacity=".6" stroke="{INK}" stroke-width="2.2" stroke-dasharray="{DASH}"/>'
    for cx, name in ((210, t['a']), (490, t['b'])):
        ellipse(s, cx, 101, 62, 52, BLUE, .18)
        s.dot(cx, 112, INK, 6)
        s.text(cx, 94, name, bold=True, size=18)
    s.dot(350, 112, ORANGE, 7)
    s.text(350, 94, t['t'], bold=True, size=18)
    rows = {'B': 220, 'T': 258, 'A': 296}
    x0, w = 160, 380
    for key, y in rows.items():
        s.line(x0, y, x0 + w, y, PALE, 1.8)
        s.text(x0 - 22, y + 6, t[key.lower()], bold=True)
    s.line(x0, rows['A'], x0 + w / 2 - 6, rows['A'], BLUE, 5)
    s.line(x0 + w / 2 + 6, rows['B'], x0 + w, rows['B'], BLUE, 5)
    for y in (rows['A'], rows['B']):
        s.add(f'<circle cx="{x0 + w / 2}" cy="{y}" r="6.5" fill="#fff" stroke="{BLUE}" stroke-width="2.4"/>')
    s.dot(x0, rows['A'], BLUE, 6)
    s.dot(x0 + w, rows['B'], BLUE, 6)
    s.dot(x0 + w / 2, rows['T'], ORANGE, 7)
    s.arrow(x0 - 10, 326, x0 + w + 40, 326, GREY, 1.5, head=8)
    for x, name in ((x0, num(0)), (x0 + w / 2, t['half']), (x0 + w, num(1))):
        s.line(x, 321, x, 331, INK, 1.4)
        s.text(x, 352, name, size=16)
    s.text(x0 + w + 48, 331, t['clock'], at='start', size=15)
    return s


def steps(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((tea, room, four, parts, flags, lake, threshold, steps), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
