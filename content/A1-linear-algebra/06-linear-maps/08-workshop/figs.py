"""The pictures of the workshop of A1 Chapter 6 and the still picture of the play, drawn from the numbers of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BOWL, FIELD, LEAN, STILL, forgets, times, use

GOLD = '#c79a2b'
TEXT = {
    'en': dict(
        flour='flour in grams', sugar='sugar in grams', weigh='all bags of 200 grams', price='all bags for 28 pence', bag='120 and 80',
        pushes=['at rest', 'one push', 'two pushes', 'with a cup'], enter='goes in', out='comes out', lost='forgotten',
        before='before the gate', after='after the gate', step='steps',
        titles=['The lines x + y = 200 and x + 2y = 280 meet at 120 grams of flour and 80 grams of sugar',
                'The side of a pack of cards at rest, leaning by one push and by two pushes, and pushed round with a cup',
                'A square field and the slanted field with the corners (0, 0), (2, 1), (3, 3) and (1, 2)',
                'The gate with the columns (2, 1) and (-4, -2): the direction that it forgets is the line on which everything comes out']),
    'vi': dict(
        flour='bột (gam)', sugar='đường (gam)', weigh='mọi túi nặng 200 gam', price='mọi túi giá 28 xu', bag='120 và 80',
        pushes=['để yên', 'đẩy một lần', 'đẩy hai lần', 'đẩy bằng cốc'], enter='đi vào', out='đi ra', lost='bị quên',
        before='trước khi qua cổng', after='sau khi qua cổng', step='bước',
        titles=['Hai đường thẳng x + y = 200 và x + 2y = 280 gặp nhau ở 120 gam bột và 80 gam đường',
                'Cạnh của cỗ bài lúc để yên, sau một lần đẩy, sau hai lần đẩy, và khi đẩy bằng cái cốc tròn',
                'Bãi cỏ vuông và bãi cỏ xiên có bốn góc (0, 0), (2, 1), (3, 3) và (1, 2)',
                'Cánh cổng có hai cột (2, 1) và (-4, -2): hướng bị quên cũng là đường thẳng mà mọi thứ đi ra']),
}


def bags(t, num):
    s = Sheet(700, 330)
    p = s.plane(90, 280, 56, (0, 6), (0, 4), num=lambda x: num(50 * x))
    s.text(300, 322, t['flour'], GREY, size=15)
    s.text(102, 30, t['sugar'], GREY, at='start', size=15)
    f, g = (x / 50 for x in BOWL)
    s.line(*p(0, 4), *p(4, 0), BLUE, 4)
    s.line(*p(0, 2.8), *p(5.6, 0), ORANGE, 4)
    s.line(*p(f, 0), *p(f, g), GREY, 1.5, dash='4 5')
    s.line(*p(0, g), *p(f, g), GREY, 1.5, dash='4 5')
    s.dot(*p(f, g), INK, 8)
    s.text(p(f, g)[0] + 14, p(f, g)[1] - 8, t['bag'], at='start', size=17, bold=True)
    s.line(470, 70, 500, 70, BLUE, 4)
    s.text(510, 75, t['weigh'], at='start', size=16)
    s.line(470, 100, 500, 100, ORANGE, 4)
    s.text(510, 105, t['price'], at='start', size=16)
    return s


def cards(t, num):
    s = Sheet(700, 200)
    n, u = 16, 8
    two = times(LEAN, LEAN)
    shapes = [lambda h: 0, lambda h: use(LEAN, (0, h))[0], lambda h: use(two, (0, h))[0],
              lambda h: 5 * (1 - ((h - 7.5) / 7.5) ** 2)]
    for shift, name, x0 in zip(shapes, t['pushes'], (30, 166, 332, 546), strict=True):
        for k in range(n):
            s.rect(x0 + u * shift(k), 146 - u * k, 72, u, SAND, GREY, width=1)
        s.curve([(x0 + 36 + u * shift(k), 150 - u * k) for k in range(n)], BLUE, 3.5)
        s.text(x0 + 36 + u * max(shift(k) for k in range(n)) / 2, 182, name, size=16, bold=True)
    s.line(20, 154, 680, 154, INK, 2)
    return s


def field(t, num):
    s = Sheet(700, 270)
    square = [(0, 0), (1, 0), (1, 1), (0, 1)]
    for x0, corners, colour, name in ((110, square, BLUE, t['before']), (400, [use(FIELD, c) for c in square], ORANGE, t['after'])):
        p = s.plane(x0, 210, 56, (0, 3), (0, 3), num=num)
        s.poly([p(*c) for c in corners], fill=colour, stroke=colour, width=2.5, opacity=.35)
        s.text(p(3, 0)[0] + 24, p(3, 0)[1] + 5, t['step'], GREY, at='start', size=14)
        s.text(p(0, 3)[0] + 10, p(0, 3)[1] - 14, t['step'], GREY, at='start', size=14)
        for c in corners:
            s.dot(*p(*c), INK, 4.5)
        s.text(p(1.5, 0)[0], 258, name, size=16, bold=True)
    s.arrow(306, 126, 368, 126, INK, 3)
    for c, dx, dy, at in (((2, 1), 10, 6, 'start'), ((3, 3), 10, 0, 'start'), ((1, 2), -9, -7, 'end')):
        s.text(p(*c)[0] + dx, p(*c)[1] + dy, f'({c[0]}, {c[1]})', at=at, size=16, bold=True)
    return s


def still(t, num):
    s = Sheet(700, 330)
    lost, line = forgets(STILL)[1:]
    for x0, u, direction, colour, name in ((170, 52, lost, GOLD, t['enter']), (530, 10, line, BLUE, t['out'])):
        r = 125
        s.rect(x0 - r, 180 - r, 2 * r, 2 * r, SAND)
        s.line(x0 - r, 180, x0 + r, 180, GREY, 1.5)
        s.line(x0, 180 - r, x0, 180 + r, GREY, 1.5)
        k = r / max(map(abs, direction))
        s.poly([(x0 - k * direction[0], 180 + k * direction[1] + d) for d in (-7, 7)] + [(x0 + k * direction[0], 180 - k * direction[1] + d) for d in (7, -7)], fill=colour, opacity=.45)
        for v in ((x, y) for x in range(-2, 3) for y in range(-2, 3)):
            a, b = v if u == 52 else use(STILL, v)
            s.dot(x0 + u * a, 180 - u * b, GREY, 4)
        for v, tone, dx, dy, at in (((1, 0), BLUE, 6, 22, 'start'), ((0, 1), ORANGE, 8, -6, 'start')):
            a, b = v if u == 52 else use(STILL, v)
            s.arrow(x0, 180, x0 + u * a, 180 - u * b, tone, 4, head=10)
            if u != 52:
                dx, dy, at = (4, 26, 'start') if tone == BLUE else (-6, -14, 'end')
            s.text(x0 + u * a + dx, 180 - u * b + dy, f'({num(a)}, {num(b)})'.replace('-', '−'), tone, at=at, size=16, bold=True)
        s.text(x0, 36, name, size=18, bold=True)
    s.text(48, 322, t['lost'], GOLD, at='start', size=15, bold=True)
    s.matrix(308, 142, [[str(x).replace('-', '−') for x in row] for row in STILL], w=42, h=36)
    return s


def draw(lang, t, num):
    for name, picture, title in zip(('01', '02', '03', 'play'), (bags, cards, field, still), t['titles'], strict=True):
        picture(t, num).save(name, lang, title)


both(draw, TEXT)
