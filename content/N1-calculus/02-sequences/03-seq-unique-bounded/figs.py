"""The pictures of tale 2.3. Places are in metres along the quay from the door of the inn."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import EAST, GOAT, WEST, boat, raft

TEXT = {
    'en': dict(t1='Two harbours with carpets and a goat between them', inn='inn', west='west harbour', east='east harbour', mast='the mast', west_sign='She comes to us.', east_sign='She comes to us.', metres='metres',
               t2='The place of the mast on eight evenings', evening='evening', odd='seen from the west harbour', even='seen from the east harbour',
               t3='Two promises on the calendar', d1='from day 100: below 15', d2='from day 130: above 15', both='both promises hold', day='day',
               t4='Two bands that do not meet', near='nearer than 3 metres', half='3', way='6 metres',
               t5='The carpet from 2 to 20', first='evenings 1 to 12, one by one', rest='from evening 13 on in the band', carpet='carpet from 2 to 20',
               t6='Three sequences and their carpets', boat='mail boat', jump='jumping lamps', raft='raft', yes='limit 14', no='no limit', none='no carpet, no limit',
               t7='The road of tale 2.3',
               road=[('two promises', '12 and 18'), ('the later day', 'both must hold'), ('one limit at most', 'so it is "the" limit'),
                     ('nearer than 1', 'finitely many are not'), ('bounded', 'one carpet for all'), ('two boats, one rope', 'the next tale')]),
    'vi': dict(t1='Hai bến có thảm đỏ và một chú dê ở giữa', inn='quán', west='bến tây', east='bến đông', mast='cột buồm', west_sign='Thuyền sẽ về bến này.', east_sign='Thuyền sẽ về bến này.', metres='mét',
               t2='Chỗ của cột buồm trong tám buổi tối', evening='tối thứ', odd='bến tây nhìn thấy', even='bến đông nhìn thấy',
               t3='Hai lời hứa trên lịch', d1='từ ngày 100: trước mét 15', d2='từ ngày 130: sau mét 15', both='cả hai đều phải giữ', day='ngày',
               t4='Hai dải không chạm nhau', near='gần hơn 3 mét', half='3', way='6 mét',
               t5='Tấm thảm từ mét 2 đến mét 20', first='tối 1 đến tối 12, xét từng tối', rest='từ tối 13 trở đi ở trong dải', carpet='thảm từ 2 đến 20',
               t6='Ba dãy số và thảm của chúng', boat='thuyền thư', jump='dãy đèn nhảy', raft='chiếc bè', yes='giới hạn 14', no='không có giới hạn', none='không thảm, không giới hạn',
               t7='Con đường của truyện 2.3',
               road=[('hai lời hứa', 'mét 12 và mét 18'), ('ngày muộn hơn', 'cả hai phải giữ'), ('một giới hạn', 'nhiều nhất là một'),
                     ('gần hơn 1', 'trừ hữu hạn số hạng'), ('bị chặn', 'một thảm cho tất cả'), ('hai thuyền, một dây', 'truyện tiếp theo')]),
}
RED = '#b8342a'


def goat(s, x, y, k=1.0):
    """A goat that stands at (x, y) and looks to the left."""
    p = [(-30, -34), (22, -36), (26, -18), (-26, -16)]
    s.poly([(x + a * k, y + b * k) for a, b in p], '#efe9dc', INK, 2)
    for a in (-22, -13, 13, 21):
        s.line(x + a * k, y - 17 * k, x + a * k, y, INK, 3)
    s.poly([(x + a * k, y + b * k) for a, b in ((-28, -30), (-32, -52), (-52, -44), (-50, -36), (-36, -34))], '#efe9dc', INK, 2)
    s.path(f'M{x - 36 * k} {y - 51 * k} q4 -14 16 -14', stroke=INK, width=3)
    s.line(x - 47 * k, y - 36 * k, x - 46 * k, y - 25 * k, INK, 2.5)
    s.dot(x - 40 * k, y - 45 * k, INK, 2.2)
    s.line(x + 22 * k, y - 36 * k, x + 29 * k, y - 44 * k, INK, 3)


def trombone(s, x, y, look=1):
    k = -look
    s.path(f'M{x} {y} h{30 * k} q{7 * k} 0 {7 * k} 6 q0 6 {-7 * k} 6 h{-16 * k}', stroke='#c08a1e', width=3)
    s.poly([(x + 12 * k, y + 12), (x + 30 * k, y + 19), (x + 30 * k, y + 5)], '#c08a1e')


def draw(lang, t, num):
    # 1: the quay from the front
    s = Sheet(700, 350)
    def at(m):
        return 40 + 31 * m
    s.rect(0, 0, 700, 250, '#eef3f6')
    s.rect(0, 218, 700, 34, '#b9a98c')
    s.rect(0, 252, 700, 98, '#7fa3bf')
    s.rect(at(0) - 40, 108, 68, 110, '#c9a27a')
    s.poly([(0, 108), (at(0) - 6, 70), (at(0) + 36, 108)], fill='#8a4b32')
    s.text(at(0) - 6, 160, t['inn'], bold=True)
    for m, name, sign, size, look in ((WEST, t['west'], t['west_sign'], 14, 1), (EAST, t['east'], t['east_sign'], 17, -1)):
        x = at(m)
        s.poly([(x - 22, 218), (x + 22, 218), (x + 27, 251), (x - 27, 251)], fill=RED)
        s.line(x - 30, 218, x - 30, 104, INK, 3)
        s.poly([(x - 30, 104), (x + 8, 113), (x - 30, 124)], fill=RED)
        s.text(x, 90, name, bold=True)
        wide = 9.2 * size * (1.0 if lang == 'en' else 1.24)
        top = 22 if m == EAST else 40
        left = x - wide / 2 - (40 if m == WEST else 0)
        left = min(left, 682 - wide)
        s.rect(left, top - 16, wide, size + 12, '#fff', INK, 1.5, 3)
        s.text(left + wide / 2, top + size * .62 - 8, sign, size=size, italic=True)
        post = left + 14 if m == WEST else left + wide - 14
        s.line(post, top + size - 4, post, 218, INK, 3)
        s.add(kit.person('bernard' if m == WEST else 'sorrel', x + 8, 219, .62, look, 20))
        trombone(s, x + 8 + 10 * look, 219 - .62 * (110 if m == WEST else 97), -look)
    x = at(GOAT + 1)
    s.poly([(x - 34, 218), (x - 34, 172), (x, 148), (x + 34, 172), (x + 34, 218)], '#a9785a')
    goat(s, x + 6, 218, .86)
    for m in (2, 12, 15, 18, 20):
        s.line(at(m), 244, at(m), 254, INK, 2)
        s.text(at(m), 270, str(m), bold=True)
    x = at(2)
    s.path(f'M{x - 44} 306 h88 l-14 26 h-60 z', '#fff', INK, 2)
    s.line(x, 306, x, 276, INK, 4)
    s.poly([(x + 4, 280), (x + 4, 302), (x + 26, 302)], fill='#fff', stroke=INK, width=1.5)
    s.text(x + 54, 302, t['mast'], at='start')
    s.arrow(x + 50, 294, x + 4, 279, INK, 1.5, head=8)
    s.path(f'M{x + 40} 326 Q{at(9)} 348 {at(15)} 336', stroke=INK, width=2)
    s.dot(at(15), 336, INK, 5)
    s.save('01', lang, t['t1'])

    # 2: eight evenings
    s = Sheet(700, 340)
    p = s.plane(56, 284, 56, (0, 8), (0, 20), step=5, unit_y=11.6, names=('', t['metres']), numbers=False)
    for v in (0, 5, 10, 15, 20):
        s.text(46, p(0, v)[1] + 5, str(v), GREY, at='end', size=14)
    for m, name, colour in ((WEST, t['west'], BLUE), (EAST, t['east'], ORANGE)):
        s.line(*p(0, m), *p(8.2, m), colour, 2.5, '' if m == WEST else '9 6')
        s.text(p(8.2, m)[0] + 8, p(0, m)[1] + 5, f'{name}, {m}', at='start', size=15)
    for n in range(1, 9):
        x, y = p(n, float(boat(n)))
        if n % 2:
            s.dot(x, y, BLUE, 7)
        else:
            s.rect(x - 6.5, y - 6.5, 13, 13, ORANGE)
        s.text(p(n, 0)[0], 305, str(n), size=14)
    s.text(p(8, 0)[0] + 24, 305, t['evening'], at='start', size=14)
    s.dot(66, 326, BLUE, 7)
    s.text(80, 331, t['odd'], at='start', size=15)
    s.rect(334, 319, 13, 13, ORANGE)
    s.text(356, 331, t['even'], at='start', size=15)
    s.save('02', lang, t['t2'])

    # 3: the calendar
    s = Sheet(700, 210)
    def day(d):
        return 40 + (d - 80) * 7.2
    s.rect(day(130), 18, 680 - day(130), 126, SAND)
    for y, d, words, colour in ((44, 100, t['d1'], BLUE), (92, 130, t['d2'], ORANGE)):
        s.arrow(day(d), y + 16, 684, y + 16, colour, 7, head=18)
        s.text(day(d), y + 2, words, at='start', bold=True)
    s.arrow(40, 150, 684, 150, GREY, 1.5, head=8)
    for d in (80, 90, 100, 110, 120, 130, 140, 150, 160):
        s.line(day(d), 146, day(d), 154, GREY, 1.5)
        s.text(day(d), 172, str(d), size=14, bold=d in (100, 130))
    s.text(40, 198, t['day'], at='start', size=14)
    s.text((day(130) + 680) / 2, 198, t['both'], bold=True)
    s.save('03', lang, t['t3'])

    # 4: the two bands
    s = Sheet(700, 210)
    def m(v):
        return 40 + (v - 8) * 44
    y = 100
    for place, name, colour in ((WEST, t['west'], BLUE), (EAST, t['east'], ORANGE)):
        s.rect(m(place - 3) + 1, y - 34, 264 - 2, 68, colour, opacity=.2)
        s.text(m(place), y - 44, name, bold=True)
        s.text(m(place), y + 58 - 2, t['near'], size=15)
        s.dot(m(place), y, colour, 8)
        for side in (-3, 3):
            s.dot(m(place + side), y, '#fff', 5)
    s.line(40, y, 680, y, INK, 2)
    for v in range(8, 23):
        s.line(m(v), y - 5, m(v), y + 5, INK, 1.5)
        s.text(m(v), y + 25, str(v), size=14, bold=v in (12, 15, 18))
    for place, colour in ((WEST, BLUE), (EAST, ORANGE)):
        s.dot(m(place), y, colour, 8)
    s.line(m(15), y - 40, m(15), y + 6, INK, 2, '4 4')
    s.size(m(WEST), 180, m(EAST), 180, t['way'], 2)
    s.save('04', lang, t['t4'])

    # 5: the carpet
    s = Sheet(700, 370)
    p = s.plane(56, 320, 26, (0, 22), (0, 22), step=30, unit_y=12, grid=False, names=('', t['metres']), numbers=False)
    s.rect(p(0, 0)[0], p(0, 20)[1], 22 * 26, 18 * 12, RED, opacity=.09)
    for v in (2, 20):
        s.line(*p(0, v), *p(22, v), RED, 2)
    x0, y0 = p(12.5, 15)
    s.rect(x0, y0, p(22, 0)[0] - x0, 24, ORANGE, opacity=.28)
    s.line(x0, p(0, 0)[1], x0, p(0, 20)[1], INK, 1.5, '4 4')
    for v in (2, 13, 15, 20):
        s.text(46, p(0, v)[1] + 5, str(v), at='end', size=14, bold=v in (2, 20))
    s.line(*p(12.5, 14), *p(22, 14), ORANGE, 2)
    for n in range(1, 23):
        s.dot(*p(n, float(boat(n))), INK if n < 13 else ORANGE, 5.5)
        if n < 13 or n % 3 == 1:
            s.text(p(n, 0)[0], 341, str(n), size=14)
    s.text(690, 341, t['evening'], at='end', size=14)
    s.text(p(6.6, 0)[0], p(0, 4)[1], t['first'], size=15)
    s.text(p(17.4, 0)[0], p(0, 10.6)[1], t['rest'], size=15)
    s.text(p(17.4, 0)[0], p(0, 18)[1], t['carpet'], size=15, bold=True)
    s.save('05', lang, t['t5'])

    # 6: three sequences
    s = Sheet(700, 270)
    rows = (('boat', lambda n: float(boat(n)), (2, 20), t['yes']), ('jump', lambda n: 20 + 8 * (-1) ** n, (12, 28), t['no']), ('raft', raft, None, t['none']))
    for k, (name, row, carpet, words) in enumerate(rows):
        x0 = 36 + 228 * k
        s.text(x0 + 94, 24, t[name], bold=True)
        s.text(x0 + 94, 260, words, size=15)
        p = s.plane(x0, 224, 11.4, (0, 16), (0, 32), step=50, unit_y=5.4, grid=False, numbers=False)
        if carpet:
            s.rect(x0, p(0, carpet[1])[1], 16 * 11.4, (carpet[1] - carpet[0]) * 5.4, RED, opacity=.1)
            for v in carpet:
                s.line(*p(0, v), *p(16, v), RED, 2)
                s.text(x0 - 6, p(0, v)[1] + 5, str(v), at='end', size=14)
        if name == 'boat':
            s.line(*p(0, 14), *p(16, 14), ORANGE, 2)
        for n in range(1, 17):
            s.dot(*p(n, row(n)), INK, 4.5)
    s.save('06', lang, t['t6'])

    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('07', lang, t['t7'])


both(draw, TEXT)
