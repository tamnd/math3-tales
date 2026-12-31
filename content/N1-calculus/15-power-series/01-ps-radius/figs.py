"""The pictures of N1 15.1: the lamp above the line, running heights, shares at two marks, the edge, two curves, and the fork."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import AT_ONE, AT_TWO, CEILING, gentle, ones, total

TEXT = {
    'en': dict(lamp='the lamp', spans='height, spans', mark='mark', wicks='wicks that burn', ceiling='ceiling', rest='2 spans', at='mark {}',
               two='at mark 2', one='at mark 1', share='size of the share', wick='wick', bound='6, 3, 3/2, ...', left='at mark −1', right='at mark 1',
               first='1/(1 − x)', second='1/(1 + x²)', nine='9 wicks', pair='11 and 9 wicks', eleven='11 wicks',
               road=[('Mark x', 'how far from the lamp?'), ('Compare |x| with R', 'ratio or roots give R'), ('Nearer than R', 'one can read, always'),
                     ('Exactly at R', 'test each end by itself'), ('Farther than R', 'dark, always')],
               titles=['The wall behind mark 0.5 with the shares of the wicks', 'Running heights at the marks 0.5, 0.9, 1.1 and −1',
                       'The shares of one lamp at mark 2 and at mark 1', 'Four lamps and the two ends of their light',
                       'Two curves and the heights after 9 and 11 wicks', 'Three cases for the distance from the lamp']),
    'vi': dict(lamp='ngọn đèn', spans='độ cao, gang', mark='vạch', wicks='số sợi bấc đang cháy', ceiling='trần', rest='2 gang', at='vạch {}',
               two='ở vạch 2', one='ở vạch 1', share='độ lớn phần góp', wick='sợi bấc', bound='6, 3, 3/2, ...', left='ở vạch −1', right='ở vạch 1',
               first='1/(1 − x)', second='1/(1 + x²)', nine='9 sợi bấc', pair='11 và 9 sợi', eleven='11 sợi bấc',
               road=[('Vạch x', 'cách đèn bao xa?'), ('So |x| với R', 'tỉ số hoặc căn cho R'), ('Gần hơn R', 'luôn đọc được'),
                     ('Đúng bằng R', 'thử riêng từng đầu'), ('Xa hơn R', 'luôn tối')],
               titles=['Bức tường ở vạch 0,5 và phần góp của các sợi bấc', 'Độ cao sau từng sợi bấc ở các vạch 0,5, 0,9, 1,1 và −1',
                       'Phần góp của cùng một ngọn đèn ở vạch 2 và ở vạch 1', 'Bốn ngọn đèn và hai đầu vòng sáng',
                       'Hai đường cong và độ cao sau 9 và 11 sợi bấc', 'Ba trường hợp của khoảng cách tới đèn']),
}


def lamp(s, x, y):
    """The lamp: a rope, a roof, and wicks that get smaller."""
    s.line(x, y - 44, x, y - 14, INK, 2)
    s.poly([(x - 26, y), (x + 26, y), (x + 12, y - 16), (x - 12, y - 16)], INK)
    for k in range(6):
        s.line(x - 20 + 8 * k, y, x - 20 + 8 * k, y + 5, INK, 1.5)
        s.dot(x - 20 + 8 * k, y + 9, ORANGE, 3)


def hall(t, num):
    s = Sheet(700, 340)
    x0, y0, u, h = 250, 280, 200, 90
    s.rect(20, 20, 660, 260, SAND, opacity=.5)
    s.line(20, y0, 680, y0, INK, 2)
    for k in range(-1, 3):
        s.line(x0 + k * u, y0 - 6, x0 + k * u, y0 + 6, INK, 2)
        s.text(x0 + k * u, y0 + 26, num(k), size=15)
    s.text(x0 + u / 2, y0 + 26, num(.5), ORANGE, size=15, bold=True)
    s.line(x0 + u / 2, y0 - 6, x0 + u / 2, y0 + 6, ORANGE, 2)
    s.text(x0 + 1.5 * u, y0 + 46, t['mark'], size=14)
    lamp(s, x0, 64)
    s.text(x0 - 36, 66, t['lamp'], at='end', size=15)
    x = x0 + u / 2 - 34
    for k in range(6):
        a, b = float(total(ones, .5, k)), float(total(ones, .5, k + 1))
        s.rect(x, y0 - b * h, 68, (b - a) * h, BLUE if k % 2 == 0 else ORANGE, INK, 1, opacity=.75)
        if k < 4:
            s.text(x + 80, y0 - (a + b) / 2 * h + 5, ('1', '1/2', '1/4', '1/8')[k], at='start', size=14)
    s.line(x - 12, y0 - 2 * h, x + 250, y0 - 2 * h, INK, 1.5, '7 5')
    s.dot(x + 34, y0 - 2 * h, INK, 6)
    s.text(x + 255, y0 - 2 * h - 8, t['rest'], at='end', size=15, bold=True)
    return s


def heights(t, num):
    s = Sheet(700, 370)
    x0, y0, w, h = 80, 300, 34, 12
    for v in (0, 5, 10, 15):
        s.line(x0, y0 - v * h, x0 + 515, y0 - v * h, INK if v == 0 else PALE, 1.5 if v == 0 else 1)
        s.text(x0 - 10, y0 - v * h + 5, v, at='end', size=14)
    s.line(x0, y0 - CEILING * h, x0 + 515, y0 - CEILING * h, INK, 4)
    s.text(x0 - 10, y0 - CEILING * h + 5, CEILING, at='end', size=14)
    s.text(x0 + 6, y0 - CEILING * h - 10, t['ceiling'], at='start', size=15, bold=True)
    s.text(20, 22, t['spans'], at='start', size=15)
    for x, colour, last in ((.5, BLUE, 15), (.9, BLUE, 15), (1.1, ORANGE, 12), (-1, ORANGE, 15)):
        points = [(x0 + k * w, y0 - float(total(ones, x, k)) * h) for k in range(1, last + 1)]
        s.curve(points, colour, 1.5)
        for p in points:
            s.dot(*p, colour, 4)
        s.text(points[-1][0] + 12, points[-1][1] + (17 if x == -1 else 0 if x == .5 else 5), t['at'].format(num(x)), colour, 'start', 15, True)
    for k in (1, 5, 10, 15):
        s.text(x0 + k * w, y0 + 22, k, size=14)
    s.text(x0 + 8 * w, y0 + 48, t['wicks'], size=15)
    return s


def shares(t, num):
    s = Sheet(700, 310)
    y0, w, h = 240, 33, 28
    s.text(20, 24, t['share'], at='start', size=15)
    for x0, values, name in ((50, AT_TWO, t['two']), (390, AT_ONE, t['one'])):
        for v in range(1, 7):
            s.line(x0, y0 - v * h, x0 + 9 * w, y0 - v * h, PALE, 1)
            s.text(x0 - 8, y0 - v * h + 5, v, at='end', size=14)
        s.line(x0, y0, x0 + 9 * w, y0, INK, 1.5)
        for k, v in enumerate(values):
            s.rect(x0 + 5 + k * w, y0 - abs(float(v)) * h, w - 10, abs(float(v)) * h, BLUE, INK, 1, opacity=.8)
            s.text(x0 + (k + .5) * w, y0 + 20, k, size=14)
            s.line(x0 + k * w, y0 - 6 * h / (1 if values is AT_TWO else 2 ** k), x0 + (k + 1) * w, y0 - 6 * h / (1 if values is AT_TWO else 2 ** k), ORANGE, 2.5)
        s.text(x0 + 4.5 * w, y0 + 50, name, size=16, bold=True)
    s.text(50 + 4.5 * w, y0 - 6 * h - 10, 6, ORANGE, size=15, bold=True)
    s.text(390 + 2.3 * w, y0 - 3 * h + 5, t['bound'], ORANGE, 'start', 15, True)
    s.text(680, y0 + 50, t['wick'], at='end', size=14)
    return s


def edge(t, num):
    s = Sheet(700, 290)
    a, b = 330, 580
    s.text(a, 30, t['left'], size=15, bold=True)
    s.text(b, 30, t['right'], size=15, bold=True)
    for k, (name, left, right) in enumerate((('xⁿ', 0, 0), ('xⁿ / n', 1, 0), ('(−1)ⁿ⁺¹ xⁿ / n', 0, 1), ('xⁿ / n²', 1, 1))):
        y = 70 + 58 * k
        s.text(40, y + 6, name, at='start', size=20)
        s.line(230, y, 680, y, PALE, 3)
        s.line(a, y, b, y, BLUE, 8)
        for x, lit in ((a, left), (b, right)):
            s.dot(x, y, BLUE, 10)
            if not lit:
                s.dot(x, y, '#ffffff', 6)
    return s


def hills(t, num):
    s = Sheet(700, 340)
    for x0, u, y0, h, top, label, f, name in ((170, 100, 290, 45, 5.2, ones, lambda x: 1 / (1 - x), t['first']),
                                              (525, 82, 290, 160, 1.45, gentle, lambda x: 1 / (1 + x * x), t['second'])):
        wide = 145
        s.line(x0 - wide, y0, x0 + wide, y0, INK, 1.5)
        for k in (-1, 0, 1):
            s.text(x0 + k * u, y0 + 22, num(k), size=14)
            if k:
                s.line(x0 + k * u, y0, x0 + k * u, 60, GREY, 1.2, '6 5')
        for v in ((1, 2, 3, 4, 5) if label is ones else (.5, 1)):
            s.line(x0 - wide, y0 - v * h, x0 + wide, y0 - v * h, PALE, 1)
            s.text(x0 - wide - 4, y0 - v * h + 5, num(v), at='end', size=14)
        xs = [k / 200 for k in range(-400, 401)]
        for wicks in (9, 11):
            points = [(x, float(total(label, x, wicks))) for x in xs if abs(x) < 1.35]
            s.curve([(x0 + x * u, y0 - v * h) for x, v in points if 0 <= v <= top], ORANGE, 1.6)
        points = [(x, f(x)) for x in xs if (label is gentle or x < .95) and abs(x) * u <= wide]
        s.curve([(x0 + x * u, y0 - v * h) for x, v in points if v <= top], BLUE, 3.5)
        s.text(x0 - 20, 34, name, BLUE, size=17, bold=True)
    s.text(684, 66, t['nine'], ORANGE, 'end', 14)
    s.text(585, 280, t['eleven'], ORANGE, 'end', 14)
    s.text(76, 84, t['pair'], ORANGE, 'start', 14)
    return s


def fork(s, boxes, links, w=208, h=68, down=118, y=14):
    """Boxes at (column, row) and arrows between them. A box with several arrows below it is a question, and each arrow is one answer."""
    at = [(350 + c * 234, y + r * down) for c, r, *_ in boxes]
    for (x, top), (_, _, title, line, *fill) in zip(at, boxes, strict=True):
        s.rect(x - w / 2, top, w, h, fill[0] if fill else SAND, INK, r=9, opacity=.18 if fill else 1)
        s.text(x, top + 29, title, bold=True)
        s.text(x, top + 51, line, size=14)
    for a, ends in links:
        x, top = at[a]
        for b in ends:
            bx, below = at[b]
            if below == top:
                side = 1 if bx > x else -1
                s.arrow(x + side * (w / 2 + 3), top + h / 2, bx - side * (w / 2 + 3), top + h / 2, INK, 2)
                continue
            s.line(x, top + h + 3, x, top + h + 22, INK, 2)
            s.line(x, top + h + 22, bx, top + h + 22, INK, 2)
            s.arrow(bx, top + h + 22, bx, below - 3, INK, 2)
    return s


def road(t, num):
    a, b, c, d, e = t['road']
    return fork(Sheet(700, 214), [(-1, 0, *a), (0, 0, *b), (-1, 1, *c, BLUE), (0, 1, *d), (1, 1, *e, ORANGE)], [(0, [1]), (1, [2, 3, 4])])


def draw(lang, t, num):
    for i, picture in enumerate((hall, heights, shares, edge, hills, road), 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
