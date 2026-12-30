import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import GATE

ROPE, TAR, GREEN = '#8a5a2b', '#2b2622', '#6c8a4a'

TEXT = {
    'en': dict(
        gate='the gate', print='print', metres='metres', nobody='first place not passed?', step='one step a', beyond='beyond s',
        half='half of what is left', equal='equal helpings of 1/10', more='and so on', whole='one pancake',
        time='time t', place='place', walker='t', still=['stands at 1', 'stands at 2', 'stands at 3'], ahead='ahead',
        says='Oliver: 0.15', below='from n = 7 on', left='⌊x⌋', tar='tar', going='going, from the start', back='coming back, from the gate',
        steps=[('The cat', '25 cm each time'), ('One step more', 'no place is out of reach'), ('Equal steps', 'halving is not enough'),
               ('The bet', '1/n below each number'), ('Whole part', 'the neighbour on the left'), ('The tar', 'a fraction in each gap')],
        titles=['A cat on a rope with prints 25 centimetres apart and the gate between print 565 and print 566',
                'A place s, the place one step before it, a print between the two and the next print beyond s',
                'Two rows of arcs from 0. The halved ones stay before 1 and the equal ones pass it',
                'The line of a walker who is at t at the time t, and three level lines at 1, 2 and 3 that it crosses',
                'The points 1/n that sink towards 0, with a line at 0.15',
                'A number line from -4 to 4 with 2.7 and -2.7 and their neighbours on the left',
                'A patch of tar from 71.10 to 71.40 metres with one print in it going and one print in it coming back',
                'The steps of the tale in six boxes']),
    'vi': dict(
        gate='cánh cổng', print='dấu', metres='mét', nobody='chỗ đầu tiên không ai qua?', step='một bước a', beyond='đã quá s',
        half='nửa chỗ còn lại', equal='những miếng đều 1/10', more='và tiếp nữa', whole='một chiếc bánh',
        time='thời gian t', place='vị trí', walker='t', still=['đứng ở 1', 'đứng ở 2', 'đứng ở 3'], ahead='dẫn trước',
        says='Oliver: 0,15', below='từ n = 7 trở đi', left='⌊x⌋', tar='hắc ín', going='lúc đi, từ chỗ xuất phát', back='lúc về, từ cánh cổng',
        steps=[('Chú mèo', 'mỗi bước 25 cm'), ('Thêm một bước', 'chỗ nào cũng tới'), ('Bước đều', 'giảm một nửa thì không đủ'),
               ('Đánh cuộc', 'mỗi số đều có 1/n bé hơn'), ('Phần nguyên', 'số nguyên ở bên trái'), ('Hắc ín', 'khe nào cũng có phân số')],
        titles=['Chú mèo trên dây, các dấu chân cách nhau 25 xentimét, cánh cổng nằm giữa dấu 565 và dấu 566',
                'Chỗ s, chỗ trước đó một bước, một dấu chân nằm giữa hai chỗ và dấu tiếp theo đã quá s',
                'Hai hàng cung đi từ 0, hàng giảm dần một nửa ở trước 1, hàng đều nhau vượt qua 1',
                'Đường của người ở vị trí t vào thời điểm t, cắt ba đường nằm ngang ở 1, 2 và 3',
                'Các điểm 1/n chìm dần về 0, cùng một vạch kẻ ở 0,15',
                'Trục số từ -4 đến 4 với 2,7 và -2,7 cùng các số nguyên ở bên trái chúng',
                'Vệt hắc ín từ mét 71,10 đến mét 71,40, có một dấu chân lúc đi và một dấu chân lúc về',
                'Sáu ô ghi lại các bước của câu chuyện']),
}


def paw(s, x, y, c=INK, k=1.0):
    """A print; (x, y) is its middle."""
    s.add(f'<g transform="translate({x:.1f} {y}) scale({k})" fill="{c}"><ellipse cx="0" cy="3" rx="6" ry="5"/><circle cx="-7" cy="-4" r="2.6"/><circle cx="-2.6" cy="-7" r="2.6"/><circle cx="2.6" cy="-7" r="2.6"/><circle cx="7" cy="-4" r="2.6"/></g>')


def on_the_rope(t, num):
    s = Sheet(700, 236)
    y = 130
    s.rect(0, y + 46, 700, 60, '#dcebf0')

    def at(m):
        return 70 + (m - 140.75) * 560
    s.line(0, y, 700, y, ROPE, 6)
    for n in range(563, 568):
        x = at(n * .25)
        if 0 < x < 700:
            paw(s, x, y - 14)
            s.text(x, y + 26, num(n * .25, 2), size=16, bold=True)
            if n in (565, 566):
                s.text(x, y - 34, f'{t["print"]} {n}', '#1f4f7a', bold=True)
    s.add(kit.cat(at(563 * .25), y - 24, 1.05))
    g = at(100 * GATE)
    s.line(g, y - 78, g, y + 46, ORANGE, 4)
    s.text(g, y - 88, t['gate'], '#a8492e', bold=True)
    s.text(684, y + 82, t['metres'], '#3c7488', at='end')
    a, b = at(563 * .25), at(564 * .25)
    s.arrow(a + 34, y - 50, b, y - 50, INK, 2)
    s.text((a + b) / 2 + 18, y - 60, '25 cm')
    return s


def one_more(t, num):
    s = Sheet(700, 250)
    y, a, sx = 132, 210, 430
    s.line(20, y, 680, y, ROPE, 6)
    s.rect(sx - a, y - 12, a, 24, ORANGE, opacity=.2)
    for x, w in ((sx - a, 's − a'), (sx, 's')):
        s.line(x, y - 26, x, y + 26, ORANGE if w == 's' else GREY, 4)
        s.text(x, y + 50, w, '#a8492e' if w == 's' else INK, size=20, bold=True)
    s.text(sx, y - 82, t['nobody'], '#a8492e', bold=True)
    s.line(sx, y - 74, sx, y - 30, ORANGE, 1.5, '4 4')
    for k, w in ((0, 'na'), (1, '(n + 1)a')):
        x = sx - 80 + k * a
        paw(s, x, y - 16, k=1.1)
        s.text(x, y + 82, w, '#1f4f7a', size=18, bold=True)
        s.line(x, y + 8, x, y + 64, BLUE, 1.5, '4 4')
    s.arrow(sx - 76, y + 100, sx - 84 + a, y + 100, INK, 2)
    s.text(sx - 80 + a / 2, y + 94, t['step'], size=15)
    s.text(sx - 80 + a, y - 40, t['beyond'], '#1f4f7a', bold=True)
    return s


def hop(s, a, b, y, high, c):
    s.path(f'M{a:.1f} {y}Q{(a + b) / 2:.1f} {y - 2 * high:.1f} {b:.1f} {y}', stroke=c, width=2.5)


def helpings(t, num):
    s = Sheet(700, 270)

    def at(v):
        return 40 + v * 520
    y = 92
    s.line(20, y, 680, y, GREY, 3)
    v, piece = 0, 1
    for n in range(8):
        piece /= 2
        hop(s, at(v), at(v + piece), y, max(4, 56 * piece / .5), ORANGE)
        v += piece
        s.dot(at(v), y, ORANGE, 5 if n < 5 else 3)
        if n < 3:
            s.text(at(v), y + 26, ('1/2', '3/4', '7/8')[n], bold=True)
    s.text(at(.02), 24, t['half'], '#a8492e', at='start', bold=True)
    z = 214
    s.line(20, z, 680, z, GREY, 3)
    for n in range(12):
        hop(s, at(n / 10), at((n + 1) / 10), z, 22, BLUE)
        s.dot(at((n + 1) / 10), z, BLUE, 5)
    s.text(at(.02), z - 40, t['equal'], '#1f4f7a', at='start', bold=True)
    for y0 in (y, z):
        s.line(at(1), y0 - 48, at(1), y0 + 18, INK, 3)
        s.text(at(1), y0 + 38, '1', size=18, bold=True)
        s.text(at(0), y0 + 26, '0', bold=True)
    s.text(at(1), 34, t['whole'], size=15)
    return s


def walkers(t, num):
    s = Sheet(700, 336)
    x0, y0, u, v = 90, 290, 104, 58
    s.arrow(x0, y0, 640, y0, INK, 2)
    s.arrow(x0, y0, x0, 24, INK, 2)
    s.text(640, y0 + 34, t['time'], at='end')
    s.text(x0 + 12, 30, t['place'], at='start')
    for k in (1, 2, 3, 4):
        s.text(x0 + k * u, y0 + 22, k, size=15)
        s.line(x0 + k * u, y0 - 4, x0 + k * u, y0 + 4, INK, 2)
        if k < 4:
            s.text(x0 - 12, y0 - k * v + 5, k, at='end', size=15)
    for k, c in ((1, GREEN), (2, BLUE), (3, '#7a5aa0')):
        s.line(x0, y0 - k * v, 540, y0 - k * v, c, 3)
        s.text(550, y0 - k * v + 5, t['still'][k - 1], c, at='start', bold=True)
    s.line(x0, y0, x0 + 4.35 * u, y0 - 4.35 * v, ORANGE, 4)
    s.text(x0 + 4.35 * u + 12, y0 - 4.35 * v + 6, t['walker'], '#a8492e', at='start', size=20, bold=True)
    for k in (1, 2, 3):
        s.dot(x0 + k * u, y0 - k * v, INK, 6)
    return s


def sinking(t, num):
    s = Sheet(700, 300)
    x0, y0, u, v = 80, 250, 28, 205
    s.rect(x0, y0 - .15 * v, 590, .15 * v, ORANGE, opacity=.16)
    s.arrow(x0, y0, 680, y0, INK, 2)
    s.line(x0, y0, x0, 28, INK, 2)
    s.line(x0, y0 - .15 * v, 670, y0 - .15 * v, ORANGE, 2.5)
    s.text(668, y0 - .15 * v - 12, t['says'], '#a8492e', at='end', bold=True)
    for n in range(1, 21):
        good = 1 / n < .15
        s.dot(x0 + n * u, y0 - v / n, BLUE if good else GREY, 6)
        if n in (1, 5, 10, 15, 20) or n == 7:
            s.text(x0 + n * u, y0 + 24, n, '#1f4f7a' if n == 7 else INK, size=16, bold=n == 7)
    for q, w in ((1, '1'), (.5, '1/2')):
        s.line(x0 - 5, y0 - q * v, x0 + 5, y0 - q * v, INK, 2)
        s.text(x0 - 12, y0 - q * v + 5, w, at='end')
    s.text(x0 - 12, y0 + 6, '0', at='end')
    s.text(x0 + 2 * u + 12, y0 - v / 2 - 4, '1/n', at='start', bold=True, size=18)
    s.text(690, y0 + 24, 'n', bold=True)
    s.arrow(x0 + 7 * u, y0 - 92, x0 + 7 * u, y0 - 42, BLUE, 2)
    s.text(x0 + 7 * u, y0 - 102, t['below'], '#1f4f7a', bold=True)
    return s


def whole_part(t, num):
    s = Sheet(700, 170)
    y = 98

    def at(v):
        return 350 + v * 78
    s.line(16, y, 684, y, INK, 2.5)
    for k in range(-4, 5):
        s.line(at(k), y - 8, at(k), y + 8, INK, 2.5)
        s.text(at(k), y + 32, str(k).replace('-', '−'), size=17, bold=k in (2, -3))
    for v, k in ((2.7, 2), (-2.7, -3)):
        s.dot(at(v), y, ORANGE, 7)
        s.text(at(v) + (10 if v > 0 else 22), y - 20, num(v, 1).replace('-', '−'), '#a8492e', bold=True, size=17)
        s.path(f'M{at(v):.1f} {y - 10}Q{at((v + k) / 2):.1f} {y - 58} {at(k):.1f} {y - 12}', stroke=BLUE, width=2.5)
        s.poly([(at(k), y - 9), (at(k) - 3, y - 21), (at(k) + 8, y - 17)], BLUE, BLUE, 1, closed=True)
        s.text(at((v + k) / 2) - 6, y - 50, t['left'], '#1f4f7a', bold=True, size=18)
    s.dot(at(0), y, INK, 4)
    return s


def tar(t, num):
    s = Sheet(700, 300)

    def at(m):
        return 60 + (m - 70.85) * 880
    for i, prints in enumerate(((71, 71.25, 71.5), tuple(100 * GATE - n * .25 for n in (280, 281, 282)))):
        y = 92 + i * 140
        s.line(0, y, 700, y, ROPE, 8)
        s.rect(at(71.1), y - 7, at(71.4) - at(71.1), 14, TAR, r=6)
        s.text(14, y - 66, t[('going', 'back')[i]], at='start', bold=True)
        for m in prints:
            hit = 71.1 < m < 71.4
            paw(s, at(m), y - 18, ORANGE if hit else INK, 1.15)
            s.text(at(m), y - 40, num(m, 2), '#a8492e' if hit else INK, bold=True)
        a, b = sorted(prints[:2])
        if i:
            s.arrow(at(b) - 24, y - 16, at(a) + 24, y - 16, BLUE, 2)
            s.arrow(at(a) - 24, y - 16, at(prints[2]) + 24, y - 16, BLUE, 2)
        else:
            s.arrow(at(a) + 24, y - 16, at(b) - 24, y - 16, BLUE, 2)
            s.arrow(at(b) + 24, y - 16, at(prints[2]) - 24, y - 16, BLUE, 2)
    s.text(at(71.25), 128, t['tar'], bold=True)
    for m in (71.1, 71.4):
        s.line(at(m), 102, at(m), 176, GREY, 1.5, '4 4')
        s.text(at(m), 270, num(m, 2), size=16, bold=True)
    s.text(690, 292, t['metres'], GREY, at='end', size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['steps'], w=206)
    return s


PICTURES = [on_the_rope, one_more, helpings, walkers, sinking, whole_part, tar, road]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
