"""The pictures of N2 3.6: the hut between two ropes, both lengths for each number of corners, the rope in steps, an angle as a length, and the road."""
from math import acos, cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import CORNERS, inside, outside, stair

TEXT = {
    'en': dict(floor=['the floor', '¼ of the wall'], ground=['the ground inside the rope', '¼ of the rope'], nails=['6 nails, 6 posts', 'one sixth, enlarged'], lengths=['3 and 3.4641', '30° = 180° : 6'], nail='nail', post='post', high='16 times as high', inner='string inside', outer='rope outside', corners='corners',
               pushes=['a square', 'pushed once', 'pushed three times'], length='length 4', arc='arc 0.927', angle='angle 0.927',
               steps=[('two ropes', 'too short and too long'), ('speed', 'the length of a round: π'), ('angles', 'lengths on a circle')],
               titles=['The hut between a string inside and a rope outside with 6 corners, and one sixth of it enlarged', 'The floor of the hut and the ground inside the rope, both cut from the middle',
                       'The two lengths for 6, 12, 24, 48 and 96 corners',
                       'A rope in steps comes close to the wall and stays 4 long', 'The angle between two arrows is the length of an arc', 'The road of the section']),
    'vi': dict(floor=['nền nhà', '¼ độ dài tường'], ground=['phần đất trong sợi dây', '¼ độ dài dây'], nails=['6 đinh, 6 cọc', 'một phần sáu, phóng to'], lengths=['3 và 3,4641', '30° = 180° : 6'], nail='đinh', post='cọc', high='kéo cao gấp 16 lần', inner='dây trong', outer='dây ngoài', corners='góc',
               pushes=['hình vuông', 'ấn một lượt', 'ấn ba lượt'], length='dài 4', arc='cung 0,927', angle='góc 0,927',
               steps=[('hai sợi dây', 'quá ngắn và quá dài'), ('tốc độ', 'độ dài một vòng: π'), ('góc', 'độ dài trên đường tròn')],
               titles=['Ngôi nhà giữa sợi dây trong và sợi dây ngoài có 6 góc, và một phần sáu của nó phóng to', 'Nền nhà và phần đất trong sợi dây, cùng cắt từ tâm',
                       'Hai độ dài với 6, 12, 24, 48 và 96 góc',
                       'Sợi dây bậc thang sát dần vào tường mà vẫn dài 4', 'Góc giữa hai mũi tên là độ dài một cung', 'Con đường của bài']),
}


def wall(s, p, width=5):
    s.poly([p(cos(k * pi / 90) / 2, sin(k * pi / 90) / 2) for k in range(180)], SAND, GREY, width, closed=True)


def ropes(t, num):
    s = Sheet(700, 395)
    u = 265
    n, far = 6, .5 / cos(pi / 6)
    p = Plane(175, 165, u)
    wall(s, p)
    nails = [p(cos(2 * pi * k / n) / 2, sin(2 * pi * k / n) / 2) for k in range(n)]
    posts = [p(far * cos((2 * k + 1) * pi / n), far * sin((2 * k + 1) * pi / n)) for k in range(n)]
    for dots, colour, r, dash in ((nails, BLUE, 5, '7 4'), (posts, ORANGE, 6, '')):
        for a, b in zip(dots, dots[1:] + dots[:1], strict=True):
            s.line(*a, *b, colour, 3, dash)
        for a in dots:
            s.dot(*a, colour, r)
    s.dot(*p(0, 0), GREY, 4)
    for a in nails[:2]:
        s.line(*p(0, 0), *a, GREY, 1.3, '4 4')
    s.text(p(0, 0)[0] + 24, p(0, 0)[1] - 10, '60°', at='start', size=15)
    # one of the six parts, turned upright: the post stands above the middle, the nails 30 degrees to both sides
    q = Plane(525, 315, 470)
    middle, post, half = q(0, 0), q(0, far), q(0, cos(pi / 6) / 2)
    left, right = (q(side * .25, cos(pi / 6) / 2) for side in (-1, 1))
    s.poly([middle, half, right], SAND, 'none', 0, closed=True)
    for a in (left, right, post):
        s.line(*middle, *a, GREY, 1.3, '4 4')
    s.curve([q(sin(k * pi / 180) / 2, cos(k * pi / 180) / 2) for k in range(-30, 31)], GREY, 5)
    s.line(*left, *right, BLUE, 3, '7 4')
    s.line(*left, *post, ORANGE, 3)
    s.line(*right, *post, ORANGE, 3)
    s.curve([(half[0], half[1] + 13), (half[0] + 13, half[1] + 13), (half[0] + 13, half[1])], GREY, 1.3)
    s.curve([q(.13 * sin(k * pi / 60), .13 * cos(k * pi / 60)) for k in range(11)], INK, 1.5)
    s.text(middle[0] + 21, middle[1] - 72, '30°', size=15)
    s.text((middle[0] + left[0]) / 2 - 10, (middle[1] + left[1]) / 2, '½', at='end', size=18)
    s.text((half[0] + right[0]) / 2, half[1] + 32, '½ sin 30°', BLUE, size=15, bold=True)
    s.text((post[0] + right[0]) / 2 + 12, (post[1] + right[1]) / 2 - 6, '½ tan 30°', ORANGE, 'start', 15, True)
    s.text(left[0] - 10, left[1] + 5, t['nail'], at='end', size=15)
    s.text(post[0] - 12, post[1] - 4, t['post'], at='end', size=15)
    for a in (left, right):
        s.dot(*a, BLUE, 6)
    s.dot(*post, ORANGE, 7)
    s.dot(*middle, GREY, 4)
    for x0, name, both_lengths in zip((175, 525), t['nails'], t['lengths'], strict=True):
        s.text(x0, 350, name, bold=True)
        s.text(x0, 376, both_lengths, size=15)
    return s


def cake(t, num):
    s = Sheet(700, 345)
    for n, x0, name, below in ((24, 175, *t['floor']), (6, 525, *t['ground'])):
        p = Plane(x0, 150, 230)
        far = .5 if n == 24 else .5 / cos(pi / n)
        edge = [p(far * cos((2 * k + 1) * pi / n), far * sin((2 * k + 1) * pi / n)) for k in range(n)]
        for k in range(n):
            a, b = edge[k - 1], edge[k]
            middle = [p(cos((2 * k - 1 + j / 5) * pi / n) / 2, sin((2 * k - 1 + j / 5) * pi / n) / 2) for j in range(11)] if n == 24 else [a, b]
            s.poly([p(0, 0), *middle], SAND if k % 2 else '#ffffff', GREY, 1.3, closed=True)
            if n == 24:
                s.curve(middle, INK, 4)
            else:
                s.line(*a, *b, ORANGE, 4)
        s.line(*p(0, 0), *p(.5, 0), BLUE, 3, '7 4')
        s.dot(*p(.5, 0), BLUE, 5)
        s.text(p(.5, 0)[0] + 12, 155, '½', at='start', size=20, bold=True)
        s.text(x0, 308, name, bold=True)
        s.text(x0, 333, below, size=15)
    return s


def closing(t, num):
    s = Sheet(700, 365)
    for x0, low, size, ticks, digits, many in ((65, 2.95, .55, (3, 3.1, 3.2, 3.3, 3.4, 3.5), 1, CORNERS[:3]), (420, 3.13, .55 / 16, (3.13, 3.14, 3.15, 3.16), 2, CORNERS[2:])):
        y = lambda v, low=low, size=size: 285 - (v - low) / size * 250
        for v in ticks:
            s.line(x0, y(v), x0 + 235, y(v), PALE, 1)
            s.text(x0 - 9, y(v) + 5, num(v, digits), at='end', size=15)
        s.line(x0, y(pi), x0 + 235, y(pi), INK, 1.8, '7 5')
        s.text(x0 + 243, y(pi) + 6, 'π', at='start', size=20, bold=True)
        places = [x0 + 30 + 85 * k for k in range(3)]
        for f, colour in ((outside, ORANGE), (inside, BLUE)):
            s.curve([(x, y(f(n))) for x, n in zip(places, many, strict=True)], colour, 2)
            for x, n in zip(places, many, strict=True):
                s.dot(x, y(f(n)), colour, 6)
        for x, n in zip(places, many, strict=True):
            s.text(x, 314, n, size=15)
        s.text(x0 + 117, 341, t['corners'], size=15)
        if low < 3:
            s.text(places[0] + 16, y(outside(6)) + 2, t['outer'], at='start', bold=True)
            s.text(places[0] + 14, y(inside(6)) + 18, t['inner'], at='start', bold=True)
    s.text(537, 22, t['high'], size=15, bold=True)
    return s


def steps(t, num):
    s = Sheet(700, 275)
    for level, x0, name in zip((0, 1, 3), (120, 350, 580), t['pushes'], strict=True):
        p = Plane(x0, 110, 185)
        wall(s, p, 4)
        quarter = stair(level)
        points = []
        for turn in range(4):
            c, d = ((1, 0), (0, 1), (-1, 0), (0, -1))[turn]
            points += [(c * x - d * y, d * x + c * y) for x, y in quarter]
        s.poly([p(*q) for q in points], 'none', ORANGE, 3, closed=True)
        s.text(x0, 238, name, bold=True)
        s.text(x0, 261, t['length'], size=15)
    return s


def angle(t, num):
    s = Sheet(700, 290)
    p = Plane(300, 245, 200)
    s.curve([p(cos(k * pi / 90), sin(k * pi / 90)) for k in range(91)], GREY, 2)
    s.line(*p(-1.1, 0), *p(1.15, 0), GREY, 1.2)
    a = acos(.6)
    s.curve([p(cos(k * a / 40), sin(k * a / 40)) for k in range(41)], ORANGE, 7)
    s.curve([p(.25 * cos(k * a / 40), .25 * sin(k * a / 40)) for k in range(41)], INK, 2)
    s.arrow(*p(0, 0), *p(1, 0), BLUE, 4)
    s.arrow(*p(0, 0), *p(.6, .8), BLUE, 4)
    s.dot(*p(0, 0), INK, 5)
    s.text(p(.3, 0)[0], p(0, .11)[1], t['angle'], at='start', size=15)
    s.text(p(cos(a / 2), 0)[0] + 18, p(0, sin(a / 2))[1], t['arc'], at='start', bold=True)
    s.text(p(.6, 0)[0] + 12, p(0, .8)[1] - 8, f'({num(.6)}{"," if num(.5) == "0.5" else ";"} {num(.8)})', at='start', size=15)
    s.text(p(1, 0)[0] + 2, p(0, 0)[1] + 25, '(1, 0)' if num(.5) == '0.5' else '(1; 0)', size=15)
    return s


def road(t, num):
    s = Sheet(700, 96)
    s.road(t['steps'])
    return s


PICTURES = [ropes, cake, closing, steps, angle, road]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
