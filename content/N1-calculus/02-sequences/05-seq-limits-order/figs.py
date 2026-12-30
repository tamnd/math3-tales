"""The pictures of tale 2.5. Places are in metres from the bank of the inn."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import geese, horns, lane, mail

PALSEV = ('officer', dict(coat='#e2b714', hair='#5a4632'))
GREEN = '#2f6b5e'
TEXT = {
    'en': dict(t1='A mail boat in the fog between a boat with geese and a boat with a trombone', g='geese', m='mail boat', h='trombone', bank='metres from the bank of the inn',
               t2='Two limits in the wrong order', goal='goes to', mid='the middle', from_='from some minute on', here='mail boat here', there='geese here',
               t3='The geese stay below 20 and their limit is 20', metres='metres', minute='minute', limit='limit 20',
               t4='The band of half a metre from minute 13 on', inside='from minute 13 on',
               t5='The log of the mail boat between its neighbours',
               t6='A boat that jumps between two boats at rest', free='12 metres free', left='left boat', right='right boat',
               t7='Minute 40: the mail boat is on a short piece', gap='25 centimetres', some='somewhere here', gate='bridge gap',
               t8='The road of tale 2.5',
               road=[('order stays', 'in the limit'), ('< becomes ≤', 'a gap can go to 0'), ('squeeze', 'same place, both sides'),
                     ('error bound', 'the space tonight'), ('rough neighbours', 'for a formula'), ('a little book', 'the next tale')]),
    'vi': dict(t1='Thuyền thư trong sương, giữa thuyền chở ngỗng và thuyền có kèn trombone', g='đàn ngỗng', m='thuyền thư', h='trombone', bank='số mét tính từ bờ có quán',
               t2='Hai giới hạn nằm ngược thứ tự', goal='đi về', mid='chính giữa', from_='từ một phút nào đó trở đi', here='thuyền thư ở đây', there='đàn ngỗng ở đây',
               t3='Đàn ngỗng nhỏ hơn 20 mà giới hạn bằng 20', metres='mét', minute='phút', limit='giới hạn 20',
               t4='Dải nửa mét từ phút 13 trở đi', inside='từ phút 13 trở đi',
               t5='Nhật ký của thuyền thư giữa hai láng giềng',
               t6='Con thuyền nhảy giữa hai thuyền nằm yên', free='trống 12 mét', left='thuyền trái', right='thuyền phải',
               t7='Phút 40: thuyền thư nằm trên một đoạn ngắn', gap='25 xentimét', some='đâu đó ở đây', gate='khoang thông thuyền',
               t8='Con đường của truyện 2.5',
               road=[('thứ tự giữ nguyên', 'khi qua giới hạn'), ('< thành ≤', 'khe hở có thể về 0'), ('định lý kẹp', 'hai bên cùng một chỗ'),
                     ('cận của sai số', 'khoảng trống tối nay'), ('ước lượng thô', 'cho một công thức'), ('cuốn sổ nhỏ', 'truyện tiếp theo')]),
}


def hull(s, x, y, colour, w=70):
    s.path(f'M{x - w} {y} h{2 * w} l-20 34 h{40 - 2 * w} z', '#fff', INK, 2.5)
    s.path(f'M{x - w} {y} h{2 * w} l-7 11 h{14 - 2 * w} z', colour)


def goose(s, x, y, look=1):
    s.path(f'M{x} {y} q{2 * look} -14 {14 * look} -13 q{2 * look} -14 {3 * look} -24 q{8 * look} -7 {11 * look} 1 l{10 * look} 2 l{-9 * look} 3'
           f' q{-4 * look} 8 {-3 * look} 24 q{-4 * look} 10 {-14 * look} 8 z', '#fff', INK, 1.6)
    s.path(f'M{x + 28 * look} {y - 36} l{11 * look} 1 l{-10 * look} 4 z', ORANGE, INK, 1)
    s.dot(x + 22 * look, y - 36, INK, 1.4)


def pipe(s, x, y, look=1):
    s.line(x, y, x + 13 * look, y + 5, '#4a2f1e', 3)
    s.rect(x + 13 * look - 4, y - 3, 9, 12, '#4a2f1e', r=2)


def sides(s, p, ns, link=False):
    """The points of the geese and of the trombone."""
    for n in ns:
        a, c = float(geese(n)), float(horns(n))
        if link:
            s.line(*p(n, a), *p(n, c), '#d5d5d5', 5)
        s.dot(*p(n, a), GREEN, 5.5)
        x, y = p(n, c)
        s.rect(x - 5, y - 5, 10, 10, ORANGE)


def minutes(s, p, ns, t):
    for n in ns:
        s.text(p(n, 0)[0], p.bottom + 20, str(n), size=14)
    s.text(p(ns[-1], 0)[0] + 20, p.bottom + 20, t['minute'], at='start', size=14)


class Chart:
    """A plane whose vertical axis runs from low to high and not from 0."""

    def __init__(self, s, x0, bottom, unit, low, high, unit_y, last, name, marks, right=None):
        self.x0, self.bottom, self.unit, self.low, self.unit_y = x0, bottom, unit, low, unit_y
        self.end = x0 + unit * last
        s.arrow(x0, bottom, right or self.end + 18, bottom, GREY, 1.5, head=8)
        s.arrow(x0, bottom, x0, bottom - (high - low) * unit_y - 14, GREY, 1.5, head=8)
        s.text(x0 - 6, bottom - (high - low) * unit_y - 22, name, at='middle', size=15)
        for v in marks:
            s.line(x0, self(0, v)[1], self.end, self(0, v)[1], '#e0e0e0', 1)

    def __call__(self, x, y):
        return self.x0 + self.unit * x, self.bottom - (y - self.low) * self.unit_y


def draw(lang, t, num):
    # 1: the fog
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#c9d3d9')
    s.rect(0, 228, 700, 102, '#8fa9b8')
    for x, y, c in ((120, 214, GREEN), (350, 222, BLUE), (580, 214, ORANGE)):
        hull(s, x, y, c, 84 if x != 350 else 72)
    for x, look in ((60, -1), (88, 1), (128, -1), (150, 1)):
        goose(s, x, 214, look)
    s.add(kit.person(PALSEV, 350, 222, .9, 1, 20))
    pipe(s, 358, 129)
    s.add(kit.person('bernard', 600, 214, .85, -1, 20))
    s.path('M590 121 h-86 M590 130 h-52 a4.5 4.5 0 0 1 0 -9', stroke='#b98d1c', width=4)
    s.path('M506 116 l-26 -14 v38 l26 -14 z', '#e2b714', INK, 1.6)
    for x, y, w in ((40, 96, 210), (250, 150, 200), (420, 84, 250), (190, 60, 240), (240, 196, 220), (20, 190, 130), (560, 196, 130)):
        s.rect(x, y, w, 24, '#fff', r=12, opacity=.5)
    for x, words in ((120, t['g']), (350, t['m']), (580, t['h'])):
        s.text(x, 278, words, bold=True)
    s.arrow(120, 312, 580, 312, INK, 1.6, head=9)
    s.text(350, 304, t['bank'], size=15)
    s.save('01', lang, t['t1'])

    # 2: the wrong order
    s = Sheet(700, 220)
    u, x0 = 300, 200

    def at(v):
        return x0 + (v - 20) * u
    y = 130
    s.rect(at(19.5), y - 26, u, 52, BLUE, opacity=.18)
    s.rect(at(20.5), y - 26, u, 52, GREEN, opacity=.2)
    s.line(20, y, 690, y, INK, 2)
    for v in (19.5, 20, 20.5, 21, 21.5):
        s.line(at(v), y - 6, at(v), y + 6, INK, 2)
        s.text(at(v), y + 48, num(v), size=15, bold=v in (20, 21))
    s.dot(at(20), y, BLUE, 7)
    s.dot(at(21), y, GREEN, 7)
    s.line(at(20.5), 70, at(20.5), y + 26, INK, 2, '6 4')
    s.text(at(20.5), 60, t['mid'], size=15)
    s.text(at(20), 26, f"{t['m']}: {t['goal']} 20", BLUE, bold=True)
    s.text(at(21), 26, f"{t['g']}: {t['goal']} 21", GREEN, bold=True)
    s.text(at(20), 92, t['here'], size=15)
    s.text(at(21), 92, t['there'], size=15)
    s.text(at(20.5), 208, t['from_'], size=15, italic=True)
    s.save('02', lang, t['t2'])

    # 3: the geese and their limit
    s = Sheet(700, 270)
    p = Chart(s, 56, 226, 35, 13, 20, 24, 15, t['metres'], (14, 16, 18))
    for v in (14, 16, 18, 20):
        s.text(46, p(0, v)[1] + 5, str(v), at='end', size=14, bold=v == 20)
    s.line(*p(0, 20), *p(15, 20), ORANGE, 2.5)
    s.text(p.end + 10, p(0, 20)[1] + 5, t['limit'], ORANGE, 'start', 16, True)
    for n in range(1, 16):
        s.dot(*p(n, float(geese(n))), GREEN, 5.5)
    s.text(p(2, 0)[0] + 16, p(0, 16.4)[1], t['g'], GREEN, 'start', 16, True)
    minutes(s, p, range(1, 16), t)
    s.save('03', lang, t['t3'])

    # 4: the band from minute 13 on
    s = Sheet(700, 330)
    p = Chart(s, 56, 286, 27, 18, 22, 60, 20, t['metres'], (19, 21))
    x, y = p(0, 20.5)
    s.rect(x, y, 27 * 20, 60, BLUE, opacity=.13)
    for v in (19.5, 20.5):
        s.line(*p(0, v), *p(20, v), BLUE, 1.5, '6 5')
    s.line(*p(0, 20), *p(20, 20), GREY, 1.5)
    for v in (18, 19, 19.5, 20, 20.5, 21, 22):
        s.text(46, p(0, v)[1] + 5, num(v), at='end', size=14, bold=v in (19.5, 20.5))
    sides(s, p, range(3, 21), True)
    s.line(p(12.5, 0)[0], 60, p(12.5, 0)[0], 286, INK, 2, '6 4')
    s.arrow(p(12.5, 0)[0], 66, p(20, 0)[0], 66, INK, 2)
    s.text(p(12.5, 0)[0] + 8, 54, t['inside'], at='start', bold=True)
    s.text(p(20, 0)[0] + 10, p(0, 20.3)[1], t['h'], ORANGE, 'start', 15, True)
    s.text(p(20, 0)[0] + 10, p(0, 19.55)[1], t['g'], GREEN, 'start', 15, True)
    minutes(s, p, range(1, 21), t)
    s.save('04', lang, t['t4'])

    # 5: the log
    s = Sheet(700, 340)
    p = Chart(s, 56, 296, 26, 14, 24, 25, 20, t['metres'], (14, 16, 18, 22, 24))
    s.line(*p(0, 20), *p(20, 20), GREY, 1.5)
    for v in (14, 16, 18, 20, 22, 24):
        s.text(46, p(0, v)[1] + 5, str(v), at='end', size=14, bold=v == 20)
    sides(s, p, range(1, 21), True)
    for a, b in zip(range(1, 20), range(2, 21), strict=True):
        s.line(*p(a, mail(a)), *p(b, mail(b)), BLUE, 1.6)
    for n in range(1, 21):
        s.dot(*p(n, mail(n)), BLUE, 5)
    s.text(p(3, 0)[0] + 10, p(0, 21.8)[1], t['h'], ORANGE, 'start', 15, True)
    s.text(p(3, 0)[0] + 10, p(0, 17.4)[1], t['g'], GREEN, 'start', 15, True)
    s.text(p(20, 0)[0] + 14, p(0, 20)[1] + 5, t['m'], BLUE, 'start', 15, True)
    minutes(s, p, range(1, 21), t)
    s.save('05', lang, t['t5'])

    # 6: a free lane
    s = Sheet(700, 300)
    p = Chart(s, 56, 256, 44, 13, 26, 15, 12, t['metres'], (15, 25))
    for v, c in ((14, GREEN), (26, ORANGE)):
        s.line(*p(0, v), *p(12, v), c, 3)
    for v in (14, 15, 25, 26):
        s.text(46, p(0, v)[1] + (9 if v in (14, 25) else 1), str(v), at='end', size=14, bold=v in (14, 26))
    for a in range(1, 12):
        s.line(*p(a, lane(a)), *p(a + 1, lane(a + 1)), BLUE, 1.6)
    for n in range(1, 13):
        s.dot(*p(n, lane(n)), BLUE, 6)
    s.text(p.end + 12, p(0, 26)[1] + 5, t['right'], ORANGE, 'start', 15, True)
    s.text(p.end + 12, p(0, 14)[1] - 6, t['left'], GREEN, 'start', 15, True)
    s.line(p.end + 24, p(0, 25.2)[1], p.end + 24, p(0, 21)[1], INK, 1.5)
    s.line(p.end + 24, p(0, 18.8)[1], p.end + 24, p(0, 15.6)[1], INK, 1.5)
    s.text(p.end + 12, p(0, 20)[1] + 5, t['free'], at='start', size=15)
    minutes(s, p, range(1, 13), t)
    s.save('06', lang, t['t6'])

    # 7: minute 40
    s = Sheet(700, 200)

    def spot(v):
        return 350 + (v - 20) * 1400
    y = 110
    s.line(40, y, 660, y, GREY, 2)
    s.line(spot(19.85), y, spot(20.1), y, BLUE, 12)
    s.dot(spot(19.85), y, GREEN, 10)
    s.rect(spot(20.1) - 9, y - 9, 18, 18, ORANGE)
    s.line(spot(20), y - 14, spot(20), y + 14, INK, 2.5)
    for v in (19.8, 19.85, 20, 20.1, 20.2):
        s.line(spot(v), y - 6, spot(v), y + 6, GREY, 1.5) if v in (19.8, 20.2) else None
        s.text(spot(v), y + 36, num(v), bold=v in (19.85, 20, 20.1), size=15)
    s.size(spot(19.85), 44, spot(20.1), 44, t['gap'])
    s.text((spot(19.85) + spot(20)) / 2, 88, t['some'], BLUE, size=15)
    s.text(spot(19.85) - 18, 88, t['g'], GREEN, 'end', 16, True)
    s.text(spot(20.1) + 18, 88, t['h'], ORANGE, 'start', 16, True)
    s.text(spot(20), y + 60, t['gate'], size=15)
    s.text(350, 192, t['bank'], GREY, size=14)
    s.save('07', lang, t['t7'])

    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('08', lang, t['t8'])


both(draw, TEXT)
