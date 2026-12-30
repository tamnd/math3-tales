"""The pictures of the workshop of N1 Chapter 2: the bet, two jugs, the square cake, and the last metres before the door."""
import kit
from sheet import BLUE, INK, ORANGE, Sheet, both
from sums import card, jug, lamps, rash

GREEN, CAKE = '#2f6b5e', '#ead2a8'
TEXT = {
    'en': dict(t1='A row of lamps, a band around the place 20, and a cloth with a question mark over the later days', metres='metres', day='day', band='nearer than 1 m', place='20',
               t2='Two rules for a jug. With the first the amounts go to 200, with the second they run away from it', good='half away, then add 100', bad='double it, then take 200 out', ml='ml', round='round',
               t3='A cake of n by n + 1 is cut and laid again as a square with one small corner missing', strip='cut in two', missing='area ¼ is missing', area='both have the area n(n + 1)',
               t4='The door of the inn with the last distances of the postcards drawn in front of it', card='card', inn='the inn', far=['3.9 m', '1.95 m', '0.98 m'], last='3 cm', step='doorstep'),
    'vi': dict(t1='Một dãy đèn, một dải quanh mốc 20, và tấm vải có dấu hỏi che các ngày về sau', metres='mét', day='ngày', band='gần hơn 1 m', place='20',
               t2='Hai quy tắc cho một cái bình. Với quy tắc thứ nhất lượng nước đi về 200, với quy tắc thứ hai thì rời xa 200', good='đổ đi một nửa, rồi thêm 100', bad='tăng gấp đôi, rồi múc ra 200', ml='ml', round='lượt',
               t3='Cái bánh n nhân n + 1 được cắt ra rồi ghép lại thành hình vuông thiếu một góc nhỏ', strip='cắt làm đôi', missing='thiếu diện tích ¼', area='cả hai có diện tích n(n + 1)',
               t4='Cánh cửa quán trọ và những khoảng cách cuối cùng của các tấm bưu thiếp, vẽ ngay trước cửa', card='thiếp', inn='quán trọ', far=['3,9 m', '1,95 m', '0,98 m'], last='3 cm', step='bậc cửa'),
}


def bet(t, num):
    s = Sheet(700, 320)
    x0, y0, dx, dy = 70, 270, 18.5, 42                              # the bottom line is 19 metres

    def p(n, a):
        return x0 + dx * n, y0 - dy * (a - 19)
    s.rect(x0, p(0, 21)[1], 30 * dx, 2 * dy - 1, ORANGE, opacity=.18)
    for v in range(19, 25):
        s.line(*p(0, v), *p(30, v), INK if v == 19 else '#d5d5d5', 1.5 if v == 19 else 1)
        s.text(x0 - 10, p(0, v)[1] + 5, num(v), at='end', size=15, bold=v == 20)
    s.line(*p(0, 20), *p(30, 20), ORANGE, 2.5)
    s.text(p(0, 0)[0] + 10, p(0, 20.35)[1], t['band'], ORANGE, 'start', 15, True)
    for n in range(5, 13):
        s.dot(*p(n, float(lamps(n))), BLUE, 6)
    x, y = p(13, 24)
    s.rect(x - 8, y - 8, 17 * dx + 16, 5 * dy + 4, '#dfe6ea', INK, 1.5, 8)
    s.text(x + 8.5 * dx, y + 2.5 * dy + 14, '?', size=48, bold=True)
    for n in range(0, 31, 5):
        s.text(p(n, 0)[0], y0 + 22, str(n), size=15)
    s.text(p(30, 0)[0] + 16, y0 + 22, t['day'], at='start', size=15)
    s.text(x0 - 10, 28, t['metres'], at='start', size=15)
    return s


def jugs(t, num):
    s = Sheet(700, 330)
    for x0, words, rows in ((60, t['good'], (jug(360, 5), jug(0, 5))), (410, t['bad'], (rash(210, 4), rash(190, 4)))):
        def p(k, a):
            return x0 + 10 + 48 * k, 280 - .57 * a
        s.text(x0 + 130, 26, words, size=16, bold=True)
        for v in (0, 100, 200, 300, 400):
            s.line(x0, p(0, v)[1], x0 + 262, p(0, v)[1], INK if v == 0 else '#dcdcdc', 1.5 if v == 0 else 1)
            s.text(x0 - 8, p(0, v)[1] + 5, str(v), at='end', size=14, bold=v == 200)
        s.line(x0, p(0, 200)[1], x0 + 262, p(0, 200)[1], ORANGE, 2.5)
        for row, colour in zip(rows, (BLUE, GREEN), strict=True):
            spots = [p(k, float(a)) for k, a in enumerate(row)]
            for a, b in zip(spots, spots[1:], strict=False):
                s.line(*a, *b, colour, 1.8)
            for q in spots:
                s.dot(*q, colour, 5.5)
        for k in range(6):
            s.text(p(k, 0)[0], 301, str(k), size=14)
        s.text(x0 + 130, 322, t['round'], size=14)
        s.text(x0 - 8, 32, t['ml'], at='end', size=14)
    return s


def cake(t, num):
    s = Sheet(700, 344)
    a, w, y = 200, 44, 74
    x = 60
    s.rect(x, y, a, a, CAKE, INK, 2)
    s.rect(x + a, y, w, a, '#d99a5b', INK, 2)
    s.line(x + a + w / 2, y - 10, x + a + w / 2, y + a + 10, INK, 2, '6 5')
    s.text(x + a / 2, y + a + 24, 'n')
    s.text(x + a + w / 2, y + a + 30, '1')
    s.text(x - 14, y + a / 2 + 6, 'n', at='end')
    s.text(x + a + w / 2, y - 18, t['strip'], size=15)
    s.text(350, y + a + 52, t['area'], size=16)
    s.arrow(340, y + a / 2, 404, y + a / 2, INK, 3)
    x = 440
    s.rect(x, y, a, a, CAKE, INK, 2)
    s.rect(x + a, y, w / 2, a, '#d99a5b', INK, 2)
    s.rect(x, y - w / 2, a, w / 2, '#d99a5b', INK, 2)
    s.path(f'M{x + a} {y - w / 2}h{w / 2}v{w / 2}', stroke=INK, width=2, extra='stroke-dasharray="4 4"')
    s.text(x + a + w / 2, y - w / 2 - 14, t['missing'], ORANGE, 'end', 15, True)
    s.text(x + a / 2, y + a + 24, 'n')
    s.text(x + a + w / 4, y + a + 24, '½')
    s.text(x - 14, y + a / 2 + 6, 'n', at='end')
    s.text(x - 14, y - w / 4 + 5, '½', at='end')
    return s


def door(t, num):
    s = Sheet(700, 370)
    s.rect(0, 0, 700, 370, '#e4e9ec')
    wall, ground, metre = 520, 270, 125
    s.rect(0, ground, 700, 100, '#d8e3c4')
    s.rect(wall, 38, 180, ground - 38, '#c9a27a')
    s.poly([(wall - 22, 40), (700, 4), (700, 40)], '#8a4b32')
    s.rect(wall, 100, 9, ground - 100, '#6d4326')
    s.text(612, 76, t['inn'], size=17, bold=True)
    s.rect(wall - 70, ground - 8, 70, 9, '#a9a39a', INK, 1.2)
    s.poly([(wall - 52, ground - 10), (wall - 22, ground - 10), (wall - 18, ground - 27), (wall - 48, ground - 27)], '#fff', INK, 1.5)
    s.dot(wall - 25, ground - 21, ORANGE, 2.5)
    s.add(kit.person('nell', 640, ground, 1, -1, 40), kit.person('oliver', 565, ground, 1, -1, 45))
    for x, y, w in ((60, 90, 230), (190, 130, 260), (40, 180, 200), (270, 215, 150)):
        s.line(x, y, x + w, y, '#fff', 9)
    s.line(wall, ground, wall, 352, INK, 1.5, '4 4')
    for k in range(15, 23):
        far = float(card(k)) * metre
        s.line(wall - far, ground + 14, wall - far, ground + 34, BLUE, 2)
        if k < 18:
            s.text(max(wall - far, 34), ground + 52, f"{t['card']} {k}", BLUE, size=14)
            s.text(max(wall - far, 34), ground + 70, t['far'][k - 15], size=14)
    s.line(wall - float(card(15)) * metre, ground + 24, wall, ground + 24, BLUE, 1.5)
    s.text(wall + 12, ground + 52, f"{t['card']} 22", BLUE, 'start', 14)
    s.text(wall + 12, ground + 70, t['last'], at='start', size=14)
    s.line(wall + 8, ground + 46, wall - float(card(22)) * metre, ground + 34, BLUE, 1.2)
    return s


def draw(lang, t, num):
    for k, make in enumerate((bet, jugs, cake, door), 1):
        make(t, num).save(f'0{k}', lang, t[f't{k}'])


both(draw, TEXT)
