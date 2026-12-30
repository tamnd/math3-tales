"""The nine pictures of A1 10.1, drawn from the numbers in sums.py."""
from math import cos, pi, radians, sin

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import HIGH, LOW, S, T, U, V, dot, high, low

GREEN, RED = '#398d76', '#a65d5d'
TEXT = {
    'en': dict(
        one='for a low voice', two='for a high voice', sheets='35°: the angle of the paper', wind='after a breath of wind: 52°',
        side='third side squared: ', short='shorter than for a right angle', exact='as Pythagoras wants',
        low='low fork', high='high fork', time='time', dev='distance from rest', prod='product of the two readings', plus='+', minus='−',
        beat='beat', rest='rest', oliver='the rule of Oliver: 0 × 0 = 0', all='a proper rule: 0 + 25 + 25 + 25 = 75', strength='reading',
        shadow='shadow of v', left='rest, square to u', self='low fork, with itself', both='both forks together', anti='low fork, struck the other way', sep=', ',
        s1='s = 3 low + 5 high', s2='s = 1 low + 1 (low + high)', asklow='ask low', askhigh='ask high', right='orthogonal: right', wrong='leaning: wrong, it was 1',
        road=[('Two lists', 'arrows or tones'), ('Multiply, add', 'one number'), ('Three promises', 'a rule to trust'),
              ('Length, angle', 'without a corner'), ('The number is 0', 'orthogonal'), ('One question', 'gives one part')],
        titles=['Oliver holds a protractor over two sheets of music that lie across each other',
                'Two triangles: for the first pair of arrows the third side squared is 5, for the second pair it is 10',
                'Two waves with eight marked readings each: one swing of the low fork, two swings of the high fork',
                'The curve of the products of the two waves, with two equal areas above the line and two below it',
                'Four bars for the four beats of a march: 0, 5, 5, 5. The rule of Oliver frames only the first beat',
                'An arrow v, its shadow on the line of u, and the rest at a right angle',
                'Four directions for four tones: 0, 45, 90 and 180 degrees from the low fork',
                'Two chords and their questions: the orthogonal chord answers 3 and 5, the leaning one answers 2 instead of 1',
                'Six steps: two lists, multiply and add, three promises, length and angle, the number 0, one question']),
    'vi': dict(
        one='cho giọng trầm', two='cho giọng cao', sheets='35°: góc của tờ giấy', wind='sau một làn gió: 52°',
        side='bình phương cạnh thứ ba: ', short='ngắn hơn so với khi góc vuông', exact='đúng theo Pythagoras',
        low='âm trầm', high='âm bổng', time='thời gian', dev='độ lệch khỏi chỗ đứng yên', prod='tích của hai độ lệch', plus='+', minus='−',
        beat='nhịp', rest='nghỉ', oliver='quy tắc của Oliver: 0 × 0 = 0', all='quy tắc đúng: 0 + 25 + 25 + 25 = 75', strength='số ghi được',
        shadow='bóng của v', left='phần còn lại, vuông góc với u', self='âm trầm, với chính mình', both='cả hai cùng kêu', anti='âm trầm, gõ về phía ngược lại', sep='; ',
        s1='s = 3 trầm + 5 bổng', s2='s = 1 trầm + 1 (trầm + bổng)', asklow='hỏi trầm', askhigh='hỏi bổng', right='trực giao: đúng', wrong='ngả vào nhau: sai, đúng ra là 1',
        road=[('Hai bộ số', 'mũi tên hay âm'), ('Nhân rồi cộng', 'được một số'), ('Ba lời hứa', 'quy tắc tin được'),
              ('Độ dài, góc', 'không cần thấy góc'), ('Số ấy bằng 0', 'trực giao'), ('Hỏi một câu', 'được một phần')],
        titles=['Oliver giơ thước đo góc trên hai tờ nhạc nằm chéo nhau',
                'Hai tam giác: cặp mũi tên thứ nhất có bình phương cạnh thứ ba bằng 5, cặp thứ hai bằng 10',
                'Hai làn sóng, mỗi làn tám điểm ghi: một vòng rung của âm trầm, hai vòng rung của âm bổng',
                'Đường cong của các tích, với hai phần diện tích phía trên bằng hai phần phía dưới đường kẻ',
                'Bốn cột cho bốn nhịp của bài hành khúc: 0, 5, 5, 5. Quy tắc của Oliver chỉ khoanh nhịp đầu',
                'Mũi tên v, bóng của v trên đường thẳng của u, và phần còn lại vuông góc',
                'Bốn hướng cho bốn âm: 0, 45, 90 và 180 độ tính từ âm trầm',
                'Hai hợp âm và các câu hỏi: hợp âm trực giao đáp 3 và 5, hợp âm nằm nghiêng đáp 2 thay vì 1',
                'Sáu bước: hai bộ số, nhân rồi cộng, ba lời hứa, độ dài và góc, số 0, hỏi một câu']),
}


def corner(s, x, y, a, b, r=14):
    """A small square at (x, y) between the directions a and b, in degrees."""
    p, q = (r * cos(radians(a)), -r * sin(radians(a))), (r * cos(radians(b)), -r * sin(radians(b)))
    s.poly([(x + p[0], y + p[1]), (x + p[0] + q[0], y + p[1] + q[1]), (x + q[0], y + q[1])], stroke=INK, width=1.5, closed=False)


def music(s, x, y, turn, words, notes, colour, up=0):
    out = [f'<g transform="translate({x} {y}) rotate({turn}) translate(0 {-up})"><rect x="0" y="0" width="230" height="120" fill="#fffdf7" stroke="{INK}" stroke-width="1.8"/>']
    out += [f'<line x1="14" x2="216" y1="{38 + 11 * i}" y2="{38 + 11 * i}" stroke="{GREY}" stroke-width="1"/>' for i in range(5)]
    for i, n in enumerate(notes):
        nx, ny = 36 + i * 27, 82 - 5.5 * n
        out.append(f'<ellipse cx="{nx}" cy="{ny}" rx="7" ry="5" transform="rotate(-20 {nx} {ny})" fill="{colour}"/>'
                   f'<line x1="{nx + 6.5}" x2="{nx + 6.5}" y1="{ny}" y2="{ny - 30}" stroke="{colour}" stroke-width="1.8"/>')
    s.add(*out, f'<text x="{155 if turn else 115}" y="110" text-anchor="middle" font-size="15" fill="{INK}">{words}</text></g>')


def protractor(t, num):
    s = Sheet(700, 365)
    music(s, 235, 232, 0, t['one'], (0, 1, 0, 2, 1, 0, 1), BLUE)
    music(s, 235, 232, -35, t['two'], (3, 5, 4, 6, 5, 4, 6), ORANGE, 120)
    x, y, r = 235, 232, 86
    s.path(f'M{x - r} {y}A{r} {r} 0 0 1 {x + r} {y}Z', GREEN, GREEN, 2, .22)
    for k in range(0, 181, 15):
        c, d = cos(radians(k)), sin(radians(k))
        s.line(x + r * c, y - r * d, x + (r - (12 if k % 45 == 0 else 7)) * c, y - (r - (12 if k % 45 == 0 else 7)) * d, GREEN, 1.5)
    s.arc(x, y, 50, 0, 35, ORANGE, 3)
    s.add(person('oliver', 90, 345, 1.35, 1, 12))
    s.text(480, 215, t['sheets'], at='start', size=15, bold=True)
    s.text(480, 260, t['wind'], at='start', size=15)
    return s


def triangles(t, num):
    s = Sheet(700, 315)
    for x0, y0, u, v, words in ((80, 230, U, V, t['short']), (490, 230, S, T, t['exact'])):
        k = 68
        gap = (u[0] - v[0]) ** 2 + (u[1] - v[1]) ** 2
        a, b = (x0 + u[0] * k, y0 - u[1] * k), (x0 + v[0] * k, y0 - v[1] * k)
        s.line(*b, *a, GREY, 2.5, '7 5')
        s.arrow(x0, y0, *a, BLUE)
        s.arrow(x0, y0, *b, ORANGE)
        s.text(a[0] + 4, a[1] + 26, f'u = ({u[0]}{t["sep"]}{u[1]})', BLUE, size=16)
        s.text(b[0], b[1] - 12, f'v = ({num(v[0])}{t["sep"]}{v[1]})', ORANGE, size=16)
        s.text((a[0] + b[0]) / 2 + 12, (a[1] + b[1]) / 2 - 8, 'u − v', '#666', at='start', size=16, italic=True)
        c = x0 + (90 if u == U else 20)
        s.text(c, 272, f"{t['side']}{gap}", size=16, bold=True)
        s.text(c, 297, f"{dot(u, u)} + {dot(v, v)} − 2 × {dot(u, v)}: {words}", size=15)
    corner(s, 490, 230, 26.565, 116.565)
    s.arc(80, 230, 34, 18.43, 63.43, INK, 1.8)
    s.text(124, 198, '45°', size=15)
    return s


def waves(t, num):
    s, x0, w = Sheet(700, 330), 120, 540
    for y, f, points, colour, name in ((85, low, LOW, BLUE, t['low']), (230, high, HIGH, ORANGE, t['high'])):
        s.line(x0, y, x0 + w + 8, y, GREY, 1.5)
        for v in (1, 0, -1):
            s.text(x0 - 12, y - 48 * v + 5, num(v), at='end', size=14)
        s.curve([(x0 + w * i / 200, y - 48 * f(2 * pi * i / 200)) for i in range(201)], colour)
        for i, p in enumerate(points):
            s.dot(x0 + w * i / 8, y - 48 * p, colour, 6)
        s.text(20, y + 5, name, colour, at='start', size=16, bold=True)
    for i in range(8):
        s.line(x0 + w * i / 8, 30, x0 + w * i / 8, 285, PALE, 1.2, '4 5')
        s.text(x0 + w * i / 8, 303, i + 1, size=15)
    s.text(x0 + w, 322, t['time'], at='end', size=14)
    s.text(20, 22, t['dev'], '#666', at='start', size=14)
    return s


def areas(t, num):
    s, x0, w, y = Sheet(700, 270), 90, 570, 140
    f = [(x0 + w * i / 400, y - 105 * low(2 * pi * i / 400) * high(2 * pi * i / 400)) for i in range(401)]
    for q in range(4):
        part = f[q * 100:q * 100 + 101]
        up = q in (0, 3)
        s.poly([(part[0][0], y), *part, (part[-1][0], y)], fill=BLUE if up else ORANGE, opacity=.3)
        s.text(part[52][0], y + (-30 if up else 42), t['plus' if up else 'minus'], BLUE if up else ORANGE, size=26, bold=True)
    s.curve(f, INK, 2)
    s.line(x0, y, x0 + w + 10, y, GREY, 1.8)
    for q in range(5):
        s.line(x0 + w * q / 4, 40, x0 + w * q / 4, 238, PALE, 1.2, '4 5')
        s.text(x0 + w * q / 4, 258, ('0', 'π/2', 'π', '3π/2', '2π')[q], size=15)
    s.text(x0 + w * .6, 238, t['time'], size=14)
    s.text(20, 24, t['prod'], '#666', at='start', size=15)
    s.text(x0 - 12, y + 5, '0', at='end', size=15)
    return s


def band(t, num):
    s, x0, y = Sheet(700, 290), 70, 190
    s.line(x0 - 20, y, 390, y, GREY, 1.8)
    s.text(x0 - 34, 60, t['strength'], '#666', at='start', size=14)
    for i, v in enumerate((0, 5, 5, 5)):
        x = x0 + i * 82
        if v:
            s.rect(x, y - 26 * v, 54, 26 * v, BLUE, r=3, opacity=.55)
        s.text(x + 27, y - 26 * v - 10, v, size=18, bold=True)
        s.text(x + 27, y + 24, f"{t['beat']} {i + 1}", size=15)
    s.text(x0 + 27, y + 44, t['rest'], size=15, italic=True)
    s.rect(x0 - 12, y - 40, 78, 92, stroke=ORANGE, width=3, r=10)
    s.path(f'M{x0 + 27} {y + 54}V{y + 74}H{x0 + 64}', stroke=ORANGE, width=2)
    s.text(x0 + 72, y + 80, t['oliver'], ORANGE, at='start', size=16, bold=True)
    s.path('M58 26V18H376V26', stroke=GREEN, width=3)
    s.text(388, 24, t['all'], GREEN, at='start', size=15, bold=True)
    s.add(person(('dealer', dict(h=118, coat='#8f3b3b', legs='#333')), 470, 235, 1.1, -1, 0),
          person(('dealer', dict(h=112, coat='#8f3b3b', legs='#333')), 560, 235, 1.1, -1, 40),
          person(('dealer', dict(h=124, coat='#8f3b3b', legs='#333')), 650, 235, 1.1, -1, 25))
    s.add(f'<ellipse cx="428" cy="170" rx="13" ry="28" fill="{SAND}" stroke="{INK}" stroke-width="2"/>',
          '<path d="M520 140L488 124L486 152Z" fill="#c79a2b" stroke="#7a5b12"/>', '<path d="M612 150L580 134L578 162Z" fill="#c79a2b" stroke="#7a5b12"/>')
    return s


def shadow(t, num):
    s, k, x0, y0 = Sheet(700, 270), 130, 160, 210
    a, b = (x0 + 3.4 * k, y0), (x0 + 1.9 * k, y0 - 1.25 * k)
    s.line(x0 - 30, y0, a[0] + 40, y0, PALE, 2)
    s.arrow(x0, y0, *a, BLUE)
    s.line(x0, y0, b[0], y0, GREEN, 7)
    s.line(b[0], y0, *b, GREY, 3, '7 5')
    s.arrow(x0, y0, *b, ORANGE)
    corner(s, b[0], y0, 90, 180)
    s.text(a[0] + 12, y0 + 24, 'u', BLUE, size=20, bold=True)
    s.text(x0 + 100, y0 - 92, 'v', ORANGE, size=20, bold=True)
    s.text(x0 + .95 * k, y0 + 28, t['shadow'], GREEN, size=16, bold=True)
    s.text(b[0] + 14, y0 - 75, t['left'], '#666', at='start', size=16)
    return s


def fan(t, num):
    s, x, y, r = Sheet(700, 300), 350, 240, 165
    for deg, name, colour, at, dx, dy in ((0, t['self'], BLUE, 'start', -60, 28), (45, t['both'], GREEN, 'start', 12, 0),
                                          (90, t['high'], ORANGE, 'middle', 0, -14), (180, t['anti'], '#9670b5', 'end', 80, 28)):
        c, d = cos(radians(deg)), sin(radians(deg))
        long = r * (2 ** .5 if deg == 45 else 1)
        px, py = x + long * c, y - long * d
        s.arrow(x, y, px, py, colour, 3)
        s.text(px + dx, py + dy, name, colour, at=at, size=16, bold=True)
        q = 60 if deg else 0
        if q:
            s.text(x + (q + 28) * cos(radians(deg if deg < 180 else 166)) + (20 if deg == 90 else 16 if deg == 45 else 0), y - (q + 28) * sin(radians(deg if deg < 180 else 166)) + (-10 if deg == 90 else 16 if deg == 45 else 0), f'{deg}°', size=16)
    s.arc(x, y, 60, 0, 180, GREY, 1.8)
    s.line(x + r * .5 ** .5 * 2 ** .5, y, x + r, y - r, PALE, 2, '5 5')
    s.line(x, y - r, x + r, y - r, PALE, 2, '5 5')
    corner(s, x, y, 0, 90)
    return s


def questions(t, num):
    s = Sheet(700, 330)
    for y, (a, b), words, answers, verdict, colour in (
            (20, ((3, 0), (0, 5)), t['s1'], ((t['asklow'], 3), (t['askhigh'], 5)), t['right'], GREEN),
            (180, ((1, 0), (1, 1)), t['s2'], ((t['asklow'], 2),), t['wrong'], RED)):
        k = 24 if y == 20 else 74
        x0, y0 = 60, y + 128
        s.arrow(x0, y0, x0 + a[0] * k, y0 - a[1] * k, BLUE, 3)
        s.arrow(x0, y0, x0 + b[0] * k, y0 - b[1] * k, ORANGE, 3)
        s.rect(192, y + 40, 246, 56, SAND, r=8, opacity=.5)
        s.text(315, y + 74, words, size=16, bold=True)
        for i, (ask, n) in enumerate(answers):
            yy = y + 68 + (i * 2 - 1) * 30 * (len(answers) > 1)
            s.arrow(446, yy, 555, yy, INK, 2)
            s.text(498, yy - 8, ask, size=15)
            s.rect(566, yy - 20, 44, 38, colour, r=6, opacity=.22)
            s.text(588, yy + 6, n, size=20, bold=True)
        s.text(488, y + 136, verdict, colour, size=16, bold=True)
    s.line(30, 168, 670, 168, PALE, 1.5)
    s.text(144, 152, '3 ' + t['low'], BLUE, at='start', size=14)
    s.text(72, 34, '5 ' + t['high'], ORANGE, at='start', size=14)
    s.text(142, 313, t['low'], BLUE, at='start', size=14)
    s.text(40, 224, t['low'] + ' + ' + t['high'], ORANGE, at='start', size=14)
    return s


def way(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((protractor, triangles, waves, areas, band, shadow, fan, questions, way), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
