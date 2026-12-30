"""The pictures of tale 2.2. Places and distances are in metres."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import crooked, day, jump, lamp

PALSEV = ('officer', dict(coat='#e2b714', hair='#5a4632'))
TEXT = {
    'en': dict(t1='Oliver and Palsev play the bet at a table', card=['Name how near,', 'and I name', 'the day.'], near='0.3 metres', said='day 67', plates='plates to wash',
               t2='A band of five metres around the mark 20', metres='metres', lamp='lamp', band='band', out='outside', from_='from day 5 on inside', mark='mark 20',
               t3='Three bands and three days', how='nearer than', day='day',
               t4='The days that are right answers', no='wrong', yes='right', first='first right day', lazy='lazy sum', lady='landlady', far='distance to 30',
               t5='The jumping row with two bands', band28='round 28, 1 metre to each side', band20='round 20, 8 metres to each side', edge='on the edge, not inside',
               t6='Oliver names half of the distance', hang='lamp', cm2='2 cm', cm1='Oliver: 1 cm', mm2='0.02 mm', mm1='Oliver: 0.01 mm',
               t7='The road of tale 2.2',
               road=[('name how near', 'the distance ε'), ('name the day', 'the index N'), ('always', 'all lamps from N on'),
                     ('a rule for N', 'that is a proof'), ('the limit', 'no last step'), ('two harbours?', 'the next tale')]),
    'vi': dict(t1='Oliver và bà Palsev chơi trò cược bên bàn', card=['Cứ nói gần', 'bao nhiêu, tôi', 'sẽ nói ngày.'], near='0,3 mét', said='ngày 67', plates='bát đĩa chờ rửa',
               t2='Dải năm mét quanh mốc 20', metres='mét', lamp='đèn số', band='dải', out='ngoài dải', from_='từ ngày 5 trở đi ở trong dải', mark='mốc 20',
               t3='Ba dải và ba ngày', how='gần hơn', day='ngày',
               t4='Những ngày là câu trả lời đúng', no='sai', yes='đúng', first='ngày đúng sớm nhất', lazy='tính kiểu lười', lady='bà chủ quán', far='cách mốc 30',
               t5='Dãy đèn nhảy cùng hai dải', band28='quanh 28, mỗi phía 1 mét', band20='quanh 20, mỗi phía 8 mét', edge='nằm ở mép, không ở trong',
               t6='Oliver nêu một nửa khoảng cách', hang='đèn', cm2='2 cm', cm1='Oliver: 1 cm', mm2='0,02 mm', mm1='Oliver: 0,01 mm',
               t7='Con đường của truyện 2.2',
               road=[('nói gần bao nhiêu', 'khoảng cách ε'), ('nói ngày', 'chỉ số N'), ('luôn', 'mọi đèn từ N trở đi'),
                     ('quy tắc tìm N', 'đó là chứng minh'), ('giới hạn', 'không có bước cuối'), ('về hai bến?', 'truyện tiếp theo')]),
}


def pipe(s, x, y, look=1):
    """The pipe of the pilot at the mouth of a person whose mouth is at (x, y)."""
    s.line(x, y, x + 13 * look, y + 5, '#4a2f1e', 3)
    s.rect(x + 13 * look - 4, y - 3, 9, 12, '#4a2f1e', r=2)


def band(s, p, low, high, a, b, colour=ORANGE):
    x, y = p(a, high)
    s.rect(x, y, p(b, 0)[0] - x, p(0, low)[1] - y, colour, opacity=.18)
    for v in (low, high):
        s.line(*p(a, v), *p(b, v), colour, 1.5, '6 5')


def spot(s, x, y, inside):
    if inside:
        s.dot(x, y, INK, 6)
    else:
        s.dot(x, y, '#fff', 6)
        s.ring(x, y, 6, colour=INK, width=2, dash='')


def draw(lang, t, num):
    # 1: the table
    s = Sheet(700, 320)
    s.rect(0, 0, 700, 270, '#fbf3e2')
    s.rect(0, 270, 700, 50, '#c9a27a')
    s.rect(268, 14, 164, 104, '#fff', '#8a5a2b', 7)
    for k, words in enumerate(t['card']):
        s.text(350, 48 + 24 * k, words, size=17, italic=True)
    s.line(212, 206, 488, 206, '#7a4a2b', 10)
    for x in (236, 464):
        s.line(x, 210, x, 284, '#7a4a2b', 8)
    s.path('M322 142 h26 v34 q22 4 30 14 q4 10 -4 11 h-52 z', '#5a4632', INK, 2)
    s.path('M318 201 h58', stroke=INK, width=4)
    s.size(322, 226, 376, 226, t['near'], 6)
    s.add(kit.person('oliver', 170, 296, 1.25, 1, 10), kit.person(PALSEV, 540, 296, 1.3, -1, 25))
    pipe(s, 527, 296 - 1.3 * 103, -1)
    s.rect(554, 48, 116, 36, '#fff', INK, 1.5, 10)
    s.text(612, 72, t['said'], bold=True)
    s.line(576, 86, 560, 112, INK, 1.5)
    for k in range(9):
        s.path(f'M{34 + k % 2 * 3} {262 - 9 * k} h70 l-10 8 h-50 z', '#fff', INK, 1.5)
    s.line(24, 272, 116, 272, '#7a4a2b', 7)
    s.text(70, 306, t['plates'], size=15)
    s.save('01', lang, t['t1'])

    # 2: the band
    s = Sheet(700, 360)
    p = s.plane(56, 316, 38, (0, 14), (0, 40), step=10, unit_y=6.6, names=('', t['metres']), numbers=False)
    band(s, p, 15, 25, 0, 14)
    for v in (0, 10, 20, 30, 40):
        s.text(46, p(0, v)[1] + 5, str(v), GREY, at='end', size=14)
    for v in (15, 25):
        s.text(p(14, v)[0] + 8, p(0, v)[1] + 5, str(v), at='start', size=15)
    s.line(*p(0, 20), *p(14, 20), ORANGE, 2.5)
    s.text(p(14, 20)[0] + 8, p(0, 20)[1] + 5, t['mark'], at='start', size=15)
    for n in range(1, 15):
        spot(s, *p(n, float(lamp(n))), n >= day(5))
        s.text(p(n, 0)[0], 338, str(n), size=14)
    s.text(p(14, 0)[0] + 20, 338, t['lamp'], at='start', size=14)
    s.line(*p(4.5, 0), *p(4.5, 34), INK, 1.5, '4 4')
    s.arrow(*p(4.5, 34), *p(11.5, 34), INK, 2)
    s.text(*p(4.8, 36), t['from_'], at='start', size=15, bold=True)
    s.save('02', lang, t['t2'])

    # 3: three bands
    s = Sheet(700, 330)
    for k, near in enumerate((5, 2, 1)):
        x0 = 44 + 226 * k
        s.text(x0 + 92, 24, f"{t['how']} {near} {t['metres'] if near > 1 or lang == 'vi' else 'metre'}", size=16)
        s.text(x0 + 6, 58, t['metres'], GREY, at='start', size=14)
        p = s.plane(x0, 508, 6.2, (0, 30), (12, 28), unit_y=16, grid=False, numbers=False)
        s.line(x0, 296, x0 + 190, 296, GREY, 1.5)
        s.rect(x0 - 40, 297, 226, 34, '#fff')
        band(s, p, 20 - near, 20 + near, 0, 30)
        s.line(*p(0, 20), *p(30, 20), ORANGE, 2.5)
        s.text(x0 - 6, p(0, 20)[1] + 5, '20', GREY, at='end', size=14)
        first = day(near)
        for n in range(1, 31):
            if lamp(n) <= 28:
                x, y = p(n, float(lamp(n)))
                s.dot(x, y, INK if n >= first else '#b5b5b5', 6 if n == first else 3.6)
        s.line(*p(first, 14), *p(first, 20 + near + 1.2), INK, 1.5, '4 4')
        s.text(p(first, 0)[0], 318, f"{t['day']} {first}", bold=True)
    s.save('03', lang, t['t3'])

    # 4: right and wrong days
    s = Sheet(700, 236)
    days = (47, 48, 49, 50, 51, 52, None, 1000000)
    x = 12
    for n in days:
        w = 112 if n and n > 99 else 40 if n is None else 74
        if n is None:
            s.text(x + 18, 122, '...', bold=True, size=20)
        else:
            right = n >= 49
            s.cell(x, 92, w - 6, 46, num(n) if n < 100 else ('1,000,000' if lang == 'en' else '1\u2009000\u2009000'), BLUE if right else GREY, .22 if right else .15, bold=right)
            s.text(x + w / 2 - 3, 160, t['yes'] if right else t['no'], size=15)
            if n < 100:
                s.text(x + w / 2 - 3, 184, num(float(50 / (n + 2)), 2), size=14)
        if n in (49, 51, 1000000):
            words = t['first'] if n == 49 else t['lazy'] if n == 51 else t['lady']
            top = 24 if n == 49 else 52
            s.text(x + w / 2 - 3, top, words, bold=True, size=15)
            s.arrow(x + w / 2 - 3, top + 8, x + w / 2 - 3, 88, INK, 2)
        x += w
    s.text(12, 214, t['far'] + (' (metres), it must be less than 1' if lang == 'en' else ' bao nhiêu mét, phải nhỏ hơn 1'), at='start', size=14)
    assert float(30 - crooked(49)) < 1 <= float(30 - crooked(48))
    s.save('04', lang, t['t4'])

    # 5: the jumping row
    s = Sheet(700, 320)
    for k, (place, near, words) in enumerate(((28, 1, t['band28']), (20, 8, t['band20']))):
        x0 = 44 + 350 * k
        s.text(x0 + 140, 24, words, bold=True)
        p = s.plane(x0, 280, 32, (0, 8), (0, 30), step=10, unit_y=7, names=('', ''), numbers=False)
        band(s, p, place - near, place + near, 0, 8)
        s.line(*p(0, place), *p(8, place), ORANGE, 2.5)
        for v in (12, 20, 28):
            s.text(x0 - 8, p(0, v)[1] + 5, str(v), GREY, at='end', size=14)
        for n in range(1, 9):
            spot(s, *p(n, jump(n)), abs(jump(n) - place) < near)
            s.text(p(n, 0)[0], 301, str(n), size=14)
        s.text(x0 + 140, 318, t['lamp'], size=14)
    s.text(394 + 140, 280 - 7 * 14.2, t['edge'], size=14)
    s.save('05', lang, t['t5'])

    # 6: the back of the card
    s = Sheet(700, 290)
    for k, (n, far, half) in enumerate((('1,000', t['cm2'], t['cm1']), ('1,000,000', t['mm2'], t['mm1']))):
        y = 84 + 140 * k
        n = n if lang == 'en' else n.replace('1,000,000', '1\u2009000\u2009000').replace('1,000', '1000')
        s.text(20, y + 5, f"{t['day']} {n}", at='start', bold=True)
        s.rect(200, y - 24, 210, 48, ORANGE, opacity=.18)
        s.line(200, y, 670, y, INK, 2)
        s.line(200, y - 30, 200, y + 30, ORANGE, 4)
        s.text(200, y - 40, t['mark'], size=15)
        s.dot(620, y, '#f6c945', 14)
        s.dot(620, y, ORANGE, 8)
        s.text(620, y - 24, t['hang'], size=15)
        s.size(202, y + 40, 409, y + 40, half, 4)
        s.text(515, y - 24, far, bold=True)
        s.arrow(490, y - 10, 206, y - 10, GREY, 1.5, head=8)
        s.arrow(490, y - 10, 604, y - 10, GREY, 1.5, head=8)
    s.save('06', lang, t['t6'])

    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('07', lang, t['t7'])


assert PALE and SAND
both(draw, TEXT)
