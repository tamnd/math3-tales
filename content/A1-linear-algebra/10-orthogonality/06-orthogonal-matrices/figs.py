"""The nine pictures of A1 10.6: a gingerbread man, his tin and four machines."""
from math import cos, pi, sin

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import FLIP, LARGE, LEAN, SHELF, TURN, crumb, put

GREEN, RED, DOUGH, TIN = '#398d76', '#a65d5d', '#c98f56', '#5a6a7a'
ONE = ((1, 0), (0, 1))
TEXT = {
    'en': dict(
        first='pointer 1', second='pointer 2', before='before', tin='the tin', m1='machine 1', m2='machine 2', m3='machine 3', m4='machine 4', turnedtin='the tin, turned over', line='stays', turn='turn', flip='flip',
        plate='the plate', shelf='the shelf', fly='fly', runs='runs', error='error',
        road=[('The tin', 'every distance as before'), ('Determinant 1?', 'counts only the dough'), ('Perfect rulers', 'square, length 1'), ('QᵀQ = I', 'one table for all'), ('Qᵀ', 'the way back'), ('Turn or flip', 'determinant 1 or −1')],
        titles=['A plate with squares, two brass pointers and a gingerbread man, with Alice and Oliver beside it',
                'The first machine makes the man lean, and the tin does not fit',
                'The second machine turns the man and makes him larger than the tin',
                'The third machine turns the man, and the tin fits',
                'A machine with two pointers in the room lays the man on a slanted shelf, and a fly in the room lands on the same shelf',
                'The second pointer is square to the first, so there are two places for it on the circle',
                'The fourth machine flips the man along the line of (2, 1), and he raises the other hand',
                'An error of a thousandth grows in the first and second machine and stays the same in the third',
                'Six steps: the tin, the determinant, perfect rulers, one table, the way back, turn or flip']),
    'vi': dict(
        first='kim 1', second='kim 2', before='lúc đầu', tin='cái khuôn', m1='máy thứ nhất', m2='máy thứ hai', m3='máy thứ ba', m4='máy thứ tư', turnedtin='cái khuôn đã lật', line='ở yên', turn='quay', flip='lật',
        plate='mặt gỗ', shelf='giá nghiêng', fly='con ruồi', runs='số lần chạy', error='sai số',
        road=[('Cái khuôn', 'mọi khoảng cách như cũ'), ('Định thức bằng 1?', 'chỉ đếm bột bánh'), ('Thước hoàn hảo', 'vuông góc, dài 1'), ('QᵀQ = I', 'một bảng là đủ'), ('Qᵀ', 'đường về'), ('Quay hay lật', 'định thức 1 hoặc −1')],
        titles=['Mặt gỗ kẻ ô, hai cây kim đồng và người bánh gừng, Alice và Oliver đứng bên cạnh',
                'Máy thứ nhất làm người bánh xiêu vẹo, khuôn không vừa',
                'Máy thứ hai xoay người bánh và làm cậu ta to hơn khuôn',
                'Máy thứ ba xoay người bánh, và khuôn vừa khít',
                'Cỗ máy có hai cây kim trong không gian đặt người bánh lên giá nghiêng, và con ruồi cũng đậu xuống mặt giá ấy',
                'Kim thứ hai vuông góc với kim thứ nhất, nên trên đường tròn chỉ có hai vị trí để chọn',
                'Máy thứ tư lật người bánh qua đường thẳng của (2; 1), và cậu ta giơ tay bên kia',
                'Sai số một phần nghìn lớn lên trong máy thứ nhất và máy thứ hai, còn trong máy thứ ba thì đứng yên',
                'Sáu bước: cái khuôn, định thức, thước hoàn hảo, một bảng, đường về, quay hay lật']),
}


def outline():
    """The edge of the man, with the raisin at (0, 0), the nose at (0, 1) and the raised hand at (1, 1)."""
    head = [(.46 * cos(a), 1 + .46 * sin(a)) for a in (k * pi / 12 for k in range(-3, 16))]
    left = [(-.42, .52), (-.8, .28), (-1.08, -.02), (-1.2, -.22), (-1.05, -.4), (-.82, -.3), (-.42, .02), (-.4, -.5), (-.66, -1.2), (-.76, -1.5), (-.5, -1.68), (-.26, -1.5), (-.08, -.9)]
    right = [(.08, -.9), (.26, -1.5), (.5, -1.68), (.76, -1.5), (.66, -1.2), (.4, -.5), (.42, .1), (.72, .5), (.86, .8), (.92, 1.08), (1.1, 1.14), (1.2, .96), (1.1, .68), (.8, .3)]
    right = right[:7] + [(.84, .74), (.88, 1.06), (1.08, 1.16), (1.2, .98), (1.12, .66), (.86, .42)][::-1] + [(.42, .56)]
    return smooth(head + left + right)


def smooth(points):
    """A closed curve through the points."""
    n, out = len(points), []
    for i in range(n):
        a, b, c, d = (points[(i + k) % n] for k in (-1, 0, 1, 2))
        for s in (0, .25, .5, .75):
            out.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * s + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * s * s + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * s ** 3) for j in (0, 1)))
    return out


MAN = outline()


def man(s, at, m=ONE, faint=False):
    """The man after the machine m. The function at sends a place to the sheet."""
    see = lambda p: at(put(m, p))  # noqa: E731
    s.poly([see(p) for p in MAN], fill=DOUGH, stroke='#7a4f25', width=2, opacity=.3 if faint else 1)
    if faint:
        return
    round_ = lambda c, r: [see((c[0] + r * cos(k * pi / 8), c[1] + r * sin(k * pi / 8))) for k in range(16)]  # noqa: E731
    for x in (-.16, .16):
        s.poly(round_((x, 1.12), .055), fill=INK)
    s.poly([see((.24 * cos(a), .96 + .2 * sin(a))) for a in (k * pi / 10 for k in range(12, 19))], stroke='#ffffff', width=2.5, closed=False)
    s.poly(round_((0, 1), .04), fill='#7a4f25')
    for y in (.35, -.35):
        s.poly(round_((0, y), .07), fill='#ffffff')
    s.poly(round_((0, 0), .1), fill='#4b2f3f')


def tin(s, at, m=ONE, colour=TIN):
    ring = [at(put(m, p)) for p in MAN]
    s.poly(ring, stroke=colour, width=3)


def squares(s, at, a, b, c, d, colour=PALE):
    for x in range(a, b + 1):
        s.line(*at((x, c)), *at((x, d)), colour, 1.2)
    for y in range(c, d + 1):
        s.line(*at((a, y)), *at((b, y)), colour, 1.2)


def flat(x0, y0, u):
    return lambda p: (x0 + u * float(p[0]), y0 - u * float(p[1]))


def hands(s, at, m, t, d1, d2, names=True):
    o = at(put(m, (0, 0)))
    for v, colour, name, d in (((1, 0), BLUE, t['first'], d1), ((0, 1), GREEN, t['second'], d2)):
        e = at(put(m, v))
        s.arrow(*o, *e, colour, 5)
        if names:
            s.text(e[0] + d[0], e[1] + d[1], name, colour, size=16, bold=True)


def kitchen(t, num):
    s = Sheet(700, 400)
    s.rect(150, 14, 400, 372, fill='#efe0c4', stroke='#8d6a3c', width=3, r=10)
    at = flat(350, 214, 92)
    squares(s, at, -2, 2, -1, 2, '#b99f70')
    man(s, at)
    hands(s, at, ONE, t, (32, 30), (-84, 0))
    s.text(at((1, 0))[0] + 22, at((1, 0))[1] + 6, '(1, 0)' if t['first'] == 'pointer 1' else '(1; 0)', BLUE, at='start', size=15)
    s.add(person('alice', 76, 380, 1.2), person('oliver', 628, 380, 1.2, look=-1))
    return s


def machine(name, m, tinned, u, high, middle, d1, d2, note):
    """Before on the left, after on the right, with the tin on both."""
    def picture(t, num):
        s = Sheet(700, high)
        y = middle
        left, right = flat(150, y, u), flat(480, y, u)
        squares(s, left, -1, 1, -1, 1)
        man(s, left)
        tin(s, left)
        s.text(150, high - 14, t['before'], size=16, bold=True)
        s.arrow(275, y, 325, y, GREY, 3)
        man(s, right, m)
        tin(s, right, tinned, RED if note else TIN)
        hands(s, right, m, t, d1, d2)
        s.text(480, high - 14, t[name], size=16, bold=True)
        s.line(590, high - 19, 616, high - 19, RED if note else TIN, 3)
        s.text(624, high - 14, t['tin'], RED if note else TIN, at='start', size=15)
        return s
    return picture


def shelf(t, num):
    s = Sheet(700, 390)
    left = flat(150, 200, 70)
    squares(s, left, -2, 2, -2, 2)
    man(s, left)
    s.text(150, 374, t['plate'], size=16, bold=True)
    s.arrow(300, 200, 350, 200, GREY, 3)

    def room(v):
        x, y, z = (float(c) for c in v)
        return 525 + 82 * (.832 * x - .555 * y), 205 - 82 * (.239 * x + .358 * y + .902 * z)

    def at(p):
        return room(put(SHELF, p))
    s.poly([at(p) for p in ((-1.6, -1.9), (1.6, -1.9), (1.6, 1.7), (-1.6, 1.7))], fill='#efe0c4', stroke='#8d6a3c', width=2)
    for k in (-1, 0, 1):
        s.line(*at((k, -1.9)), *at((k, 1.7)), '#d9c49c', 1.2)
        s.line(*at((-1.6, k)), *at((1.6, k)), '#d9c49c', 1.2)
    man(s, room, tuple(tuple(r) for r in SHELF))
    hands(s, room, SHELF, t, (4, 34), (-74, 22))
    fly = (-2, 1, 2)
    down = put(SHELF, put(tuple(zip(*SHELF, strict=True)), fly))
    f, d = room(fly), room(down)
    s.line(*f, *d, RED, 2.5, '6 5')
    s.dot(*d, RED, 5)
    for k in (-1, 1):
        s.add(f'<ellipse cx="{f[0] + 7 * k:.1f}" cy="{f[1] - 5:.1f}" rx="8" ry="4" transform="rotate({-28 * k} {f[0] + 7 * k:.1f} {f[1] - 5:.1f})" fill="#dfe6ea" stroke="{INK}" stroke-width="1.200"/>')
    s.dot(*f, INK, 5)
    s.text(f[0], f[1] - 18, t['fly'], size=16, bold=True)
    s.text(525, 374, t['shelf'], size=16, bold=True)
    return s


def places(t, num):
    s = Sheet(700, 360)
    at = flat(350, 180, 135)
    q, a, b = (.6, .8), (-.8, .6), (.8, -.6)
    s.ring(*at((0, 0)), 135, colour=GREY, width=1.5)
    o = at((0, 0))
    s.arrow(*o, *at(q), BLUE, 5)
    s.arrow(*o, *at(a), GREEN, 5)
    s.arrow(*o, *at(b), GREEN, 5)
    m = .13
    s.poly([at((m * q[0], m * q[1])), at((m * (q[0] + a[0]), m * (q[1] + a[1]))), at((m * a[0], m * a[1]))], stroke=INK, width=1.8, closed=False)
    s.poly([at((m * q[0], m * q[1])), at((m * (q[0] + b[0]), m * (q[1] + b[1]))), at((m * b[0], m * b[1]))], stroke=INK, width=1.8, closed=False)
    s.dot(*o, INK, 5)
    semi = '; ' if t['first'] == 'kim 1' else ', '

    def pair(x, y):
        return f'({num(x)}{semi}{num(y)})'
    s.text(at(q)[0] + 12, at(q)[1] - 12, f"{t['first']}  {pair(.6, .8)}", BLUE, at='start', size=17, bold=True)
    s.text(at(a)[0] - 28, at(a)[1] - 20, f"{t['second']}  {pair(-.8, .6)}", GREEN, at='end', size=17, bold=True)
    s.text(at(a)[0] - 28, at(a)[1] + 4, t['turn'], '#555', at='end', size=16)
    s.text(at(b)[0] + 32, at(b)[1] + 10, f"{t['second']}  {pair(.8, -.6)}", GREEN, at='start', size=17, bold=True)
    s.text(at(b)[0] + 32, at(b)[1] + 34, t['flip'], '#555', at='start', size=16)
    return s


def over(t, num):
    s = Sheet(700, 400)
    left, right = flat(150, 190, 78), flat(480, 190, 78)
    for at in (left, right):
        s.line(*at((-1.8, -.9)), *at((1.8, .9)), ORANGE, 2.5, '9 6')
    man(s, left)
    tin(s, left)
    man(s, right, FLIP)
    tin(s, right, FLIP)
    hands(s, right, FLIP, t, (22, -10), (82, 16))
    s.arrow(295, 190, 335, 190, GREY, 3)
    e = right((1.8, .9))
    s.text(e[0] + 8, e[1] - 6, t['line'], ORANGE, at='start', size=16, bold=True)
    s.text(150, 382, t['before'], size=16, bold=True)
    s.text(480, 382, f"{t['m4']}: {t['turnedtin']}", size=16, bold=True)
    return s


def growing(t, num):
    s = Sheet(700, 360)
    x0, y0, ux, uy = 90, 300, 26, 11
    s.arrow(x0, y0, x0 + 20 * ux + 40, y0, GREY, 1.5)
    s.arrow(x0, y0, x0, 34, GREY, 1.5)
    for n in (0, 5, 10, 15, 20):
        s.line(x0 + n * ux, y0, x0 + n * ux, y0 + 5, GREY)
        s.text(x0 + n * ux, y0 + 22, str(n), size=15)
    for k in (.005, .01, .015, .02):
        s.line(x0, y0 - 1000 * k * uy, x0 + 20 * ux, y0 - 1000 * k * uy, PALE, 1)
        s.text(x0 - 10, y0 - 1000 * k * uy + 5, num(k, 3), at='end', size=15)
    s.text(x0 + 20 * ux + 40, y0 + 42, t['runs'], at='end', size=16, bold=True)
    s.text(x0 + 10, 28, t['error'], at='start', size=16, bold=True)
    for m, colour, last in ((LEAN, RED, 20), (LARGE, ORANGE, 9), (TURN, GREEN, 20)):
        s.curve([(x0 + n * ux, y0 - 1000 * crumb(m, n) * uy) for n in range(last + 1)], colour, 3)
        for n in range(last + 1):
            s.dot(x0 + n * ux, y0 - 1000 * crumb(m, n) * uy, colour, 4)
    s.text(x0 + 9 * ux + 14, 62, t['m2'], ORANGE, at='start', size=16, bold=True)
    s.text(x0 + 15 * ux + 6, y0 - 14.5 * uy + 34, t['m1'], RED, at='start', size=16, bold=True)
    s.text(x0 + 15 * ux + 6, y0 - 28, t['m3'], GREEN, at='start', size=16, bold=True)
    return s


def way(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


PICTURES = (kitchen, machine('m1', LEAN, ONE, 74, 330, 150, (24, 24), (84, 46), True), machine('m2', LARGE, ((.7071, -.7071), (.7071, .7071)), 74, 420, 205, (30, -8), (-98, -6), True),
            machine('m3', TURN, TURN, 74, 340, 160, (30, -8), (-80, -4), False), shelf, places, over, growing, way)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
