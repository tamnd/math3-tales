"""The six pictures of N1 17.5: the height over time, two starts, the circle, three heights, two masses, and the road."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import pole, speed

TEXT = {
    'en': dict(
        pull='pull', sec='time (seconds)', y='height (dm)', v='speed (dm per second)', down='above: bends down', up='below: bends up', top='highest after 0.93 s',
        push='3 cos t + 4 sin t: speed 4', none='3 cos t: speed 0', start='start', fast='fastest', high='highest', low='lowest',
        one='one round: 6.28 s', sizes=('8 dm', '5 dm', '2 dm'), stretch='above or below the middle (cm)', light='0.5 kg: 0.63 s', heavy='2 kg: 1.26 s',
        rule=("The rule y'' = −y", 'a pull to the middle'), sol=('Sine and cosine', 'each start has a solution'), energy=("y² + y'² does not change", 'the difference stays 0'),
        only=('Just one tomorrow', 'for height and speed at the start'), time=('One round takes 2π', 'whatever the height'),
        titles=['A small pole with a walker on it, and a wave over 12.6 seconds between 5 and minus 5 decimetres that starts at 3 and goes up',
                'Two waves over 6.28 seconds that start at height 3. One goes up to 5, the other goes down at once',
                'A circle of radius 5 with four points: 3 and 4, 4 and minus 3, minus 3 and minus 4, minus 4 and 3. Arrows show the direction of the clock',
                'Three waves with the heights 8, 5 and 2 that pass the middle at the same moments',
                'Two waves over 2.5 seconds. The one for 0.5 kilograms does four rounds, the one for 2 kilograms does two',
                'Boxes: from the rule one way leads to sine and cosine, a second one to the energy. Both lead to just one tomorrow. From sine and cosine an arrow leads to the time of one round']),
    'vi': dict(
        pull='sức kéo', sec='thời gian (giây)', y='độ cao (dm)', v='vận tốc (dm trên giây)', down='phía trên: uốn xuống', up='phía dưới: uốn lên', top='cao nhất sau 0,93 giây',
        push='3 cos t + 4 sin t: vận tốc 4', none='3 cos t: vận tốc 0', start='xuất phát', fast='nhanh nhất', high='cao nhất', low='thấp nhất',
        one='một vòng: 6,28 giây', sizes=('8 dm', '5 dm', '2 dm'), stretch='độ lệch khỏi chỗ giữa (cm)', light='0,5 kg: 0,63 giây', heavy='2 kg: 1,26 giây',
        rule=("Chỉ dẫn y'' = −y", 'sức kéo về giữa'), sol=('Sin và cosin', 'xuất phát nào cũng có nghiệm'), energy=("y² + y'² không đổi", 'hiệu mãi bằng 0'),
        only=('Chỉ có một ngày mai', 'khi biết độ cao và vận tốc đầu'), time=('Một vòng mất 2π', 'dù lên cao bao nhiêu'),
        titles=['Một chiếc cọc nhỏ có người đứng trên, và một đường sóng trong 12,6 giây giữa 5 và âm 5 đêximét, xuất phát từ 3 rồi đi lên',
                'Hai đường sóng trong 6,28 giây cùng xuất phát từ độ cao 3. Một đường lên đến 5, đường kia đi xuống ngay',
                'Đường tròn bán kính 5 với bốn điểm: 3 và 4, 4 và âm 3, âm 3 và âm 4, âm 4 và 3. Mũi tên chỉ chiều kim đồng hồ',
                'Ba đường sóng cao 8, 5 và 2, cùng qua chỗ giữa vào những thời điểm như nhau',
                'Hai đường sóng trong 2,5 giây. Đường của 0,5 kilôgam đi bốn vòng, đường của 2 kilôgam đi hai vòng',
                'Các ô: từ chỉ dẫn, một con đường dẫn đến sin và cosin, con đường thứ hai dẫn đến năng lượng. Cả hai dẫn đến một ngày mai duy nhất. Từ sin và cosin có mũi tên đến thời gian một vòng']),
}


def frame(s, num, box, xs, ys, xname, yname, comma=',', every=1):
    """A small graph in the box (left, top, width, height). It returns the function from values to places."""
    (x0, y0, w, h), (a, b), (c, d) = box, (xs[0], xs[-1]), (ys[0], ys[-1])

    def at(x, y):
        return x0 + (x - a) / (b - a) * w, y0 + h - (y - c) / (d - c) * h
    for v in ys:
        s.line(*at(a, v), *at(b, v), PALE, 1)
        s.text(x0 - 8, at(a, v)[1] + 5, f'{v:,}'.replace(',', comma) if v >= 1000 else num(v, 3) if 0 < v < .01 else num(v), '#666', at='end', size=14)
    for v in xs[::every]:
        s.line(at(v, c)[0], y0 + h, at(v, c)[0], y0 + h + 5, GREY, 1.2)
        s.text(at(v, c)[0], y0 + h + 21, f'{v:,}'.replace(',', comma) if v >= 1000 else num(v), '#666', size=14)
    s.line(x0, y0 + h, x0 + w, y0 + h, GREY, 1.5)
    s.line(x0, y0 + h, x0, y0 - 8, GREY, 1.5)
    s.text(x0 + w / 2, y0 + h + 44, xname, size=15)
    s.text(x0 - 8, y0 - 18, yname, at='start', size=15)
    return at


def graph(at, f, a, b, n=90):
    return [at(a + (b - a) * k / n, f(a + (b - a) * k / n)) for k in range(n + 1)]


def middle(s, at, a, b):
    s.line(*at(a, 0), *at(b, 0), GREY, 1.8, '7 5')


def bob(t, num):
    s = Sheet(700, 370)
    at = frame(s, num, (200, 46, 460, 260), (0, 1.57, 3.14, 4.71, 6.28, 9.42, 12.57), (-6, -4, -2, 0, 2, 4, 6), t['sec'], t['y'])
    middle(s, at, 0, 12.57)
    s.curve(graph(at, pole, 0, 4 * pi, 160), BLUE, 4)
    for k in range(5):
        s.dot(*at(k * pi / 2, pole(k * pi / 2)), BLUE, 6)
    s.text(at(1.2, 0)[0], at(0, 5.35)[1], t['down'], at='start', size=15)
    s.text(at(4.3, 0)[0], at(0, -5.7)[1], t['up'], at='start', size=15)
    y = at(0, 3)[1]
    s.rect(20, 176, 120, 156, '#dcebf5', None, 0)
    s.line(20, 176, 140, 176, BLUE, 2)
    s.rect(72, y, 16, 332 - y, '#c9a66b', INK, 1.5)
    s.add(kit.person(('clara', dict(h=146, coat='#8b8d8f', hair='#5a4632')), 80, y, .62))
    s.arrow(118, 126, 118, 166, ORANGE, 3)
    s.arrow(118, 226, 118, 186, ORANGE, 3)
    s.text(115, 246, t['pull'], ORANGE, bold=True, size=14)
    return s


def starts(t, num):
    s = Sheet(700, 370)
    at = frame(s, num, (80, 46, 560, 260), (0, 1.57, 3.14, 4.71, 6.28), (-6, -4, -2, 0, 2, 4, 6), t['sec'], t['y'])
    middle(s, at, 0, 6.28)
    s.curve(graph(at, lambda u: pole(u, 3, 0), 0, 2 * pi), ORANGE, 4)
    s.curve(graph(at, pole, 0, 2 * pi), BLUE, 4)
    s.dot(*at(0, 3), INK, 7)
    s.text(at(1.55, 0)[0], at(0, 4.7)[1], t['push'], BLUE, at='start', bold=True, size=15)
    s.text(at(.14, 0)[0], at(0, -3.4)[1], t['none'], ORANGE, at='start', bold=True, size=15)
    s.text(at(.08, 0)[0], at(0, 1.05)[1] + 6, t['start'], at='start', size=15)
    return s


def circle(t, num):
    s = Sheet(700, 430)
    cx, cy, u = 350, 212, 33

    def at(y, v):
        return cx + u * y, cy - u * v
    s.arrow(cx - 220, cy, cx + 224, cy, GREY, 1.5)
    s.arrow(cx, cy + 200, cx, cy - 196, GREY, 1.5)
    s.text(cx + 230, cy + 5, t['y'], at='start', size=15)
    s.text(cx + 10, 18, t['v'], at='start', size=15)
    s.ring(cx, cy, 5 * u, colour=BLUE, width=4, dash='')
    s.line(cx, cy, *at(3, 4), GREY, 1.6)
    s.text(*at(1.9, 1.9), '5', bold=True, at='start')
    for q in range(4):
        y, v = round(pole(q * pi / 2)), round(speed(q * pi / 2))
        s.dot(*at(y, v), ORANGE, 8)
        x, h = at(y * 1.13, v * 1.13)
        s.text(x, h + 6, f'({y}; {v})'.replace('-', '−'), at='start' if y > 0 else 'end', bold=True, size=16)
    for q in range(4):
        w = -q * pi / 2 + .12
        x, y = at(5 * cos(w), 5 * sin(w))
        s.poly([(x + 13 * cos(w + g), y + 13 * -sin(w + g)) for g in (-pi / 2, 0, pi)], BLUE)
    s.text(*(at(5, 0)[0] + 12, at(5, 0)[1] - 10), t['high'], at='start', size=14)
    s.text(*(at(-5, 0)[0] - 12, at(-5, 0)[1] - 10), t['low'], at='end', size=14)
    s.text(*(at(0, 5)[0] - 26, at(0, 5)[1] - 13), t['fast'], at='end', size=14)
    s.text(*(at(0, -5)[0] + 14, at(0, -5)[1] + 24), t['fast'], at='start', size=14)
    return s


def three(t, num):
    s = Sheet(700, 380)
    at = frame(s, num, (80, 46, 540, 270), (0, 1.57, 3.14, 4.71, 6.28), (-8, -4, 0, 4, 8), t['sec'], t['y'])
    middle(s, at, 0, 6.28)
    for high, colour, name in zip((8, 5, 2), (ORANGE, BLUE, INK), t['sizes'], strict=True):
        s.curve(graph(at, lambda u, high=high: high * cos(u), 0, 2 * pi), colour, 3.6)
        s.text(at(6.28, 0)[0] + 10, at(0, high)[1] + 5, name, colour, at='start', bold=True, size=15)
    s.dot(*at(pi / 2, 0), INK, 6)
    s.dot(*at(3 * pi / 2, 0), INK, 6)
    s.text(at(3.14, 0)[0], at(0, 6.6)[1], t['one'], bold=True, size=15)
    return s


def masses(t, num):
    s = Sheet(700, 360)
    at = frame(s, num, (80, 66, 560, 230), (0, .5, 1, 1.5, 2, 2.5), (-4, -2, 0, 2, 4), t['sec'], t['stretch'])
    middle(s, at, 0, 2.5)
    s.curve(graph(at, lambda u: 3 * cos(10 * u), 0, 2.5, 200), ORANGE, 3)
    s.curve(graph(at, lambda u: 3 * cos(5 * u), 0, 2.5, 120), BLUE, 4)
    s.text(at(.63, 0)[0], at(0, 3.3)[1], t['light'], ORANGE, bold=True, size=15)
    s.text(at(1.257, 0)[0] + 80, at(0, 3.3)[1], t['heavy'], BLUE, bold=True, size=15)
    return s


def box(s, x, y, w, words, fill=SAND, stroke=INK):
    s.rect(x, y, w, 64, fill, stroke, r=9)
    s.text(x + w / 2, y + 27, words[0], bold=True, size=15)
    s.text(x + w / 2, y + 49, words[1], size=14)


def road(t, num):
    s = Sheet(700, 300)
    box(s, 6, 80, 186, t['rule'])
    box(s, 226, 14, 216, t['energy'])
    box(s, 226, 156, 216, t['sol'])
    box(s, 464, 60, 232, t['only'])
    s.arrow(194, 100, 224, 60, INK, 2)
    s.arrow(194, 124, 224, 172, INK, 2)
    s.arrow(444, 54, 462, 72, INK, 2, head=8)
    s.arrow(444, 170, 492, 128, INK, 2)
    s.arrow(444, 204, 492, 220, ORANGE, 2)
    box(s, 464, 224, 232, t['time'], '#fbeee2', ORANGE)
    return s


def draw(lang, t, num):
    for n, picture in enumerate((bob, starts, circle, three, masses, road)):
        picture(t, num).save(f'{n + 1:02d}', lang, t['titles'][n])


both(draw, TEXT)
