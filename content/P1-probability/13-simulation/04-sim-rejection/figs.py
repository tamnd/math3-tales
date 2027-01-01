"""The pictures of P1 13.4: the curve of the hot-water bottles, peas in the drawer, three strips, 600 peas, two mistakes, the road."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import LID, PEAS, QUARTERS, f, upto

TEXT = {
    'en': dict(
        shares=['367', '445', '172', '16'], of='of 1000 bottles', wall='wall 2.109', napkins='wall 1.5', out='out', stays='stays',
        rows=['27 of 27', '16 of 27', '3 of 27'], kept='296 stay', gone='304 go back', alice='Alice: the peas under the curve', oliver='Oliver: all peas pushed forward',
        demand='the curve demands', quarter=['1st', '2nd', '3rd', '4th'], cut='cut off',
        titles=['The curve of the bottles between nine and ten. It rises to 2.109 at 9:15 and falls to 0 at ten o\'clock. Four coloured areas with the shares 367, 445, 172 and 16 of 1000',
                'A drawer from above with the curve in it. Nine numbered peas: 6, 8 and 9 lie under the curve, the six others lie behind it',
                'The curve in the drawer with three narrow strips at 9:15, 9:30 and 9:45. The parts under the curve are 27, 16 and 3 of 27',
                'The drawer with 600 peas. The 296 peas under the curve are blue, the others are grey rings',
                'Two groups of four bars. For Alice 107, 140, 45 and 4, near the demanded values. For Oliver 161, 166, 142 and 131, all nearly alike',
                'The curve is cut off at the height 1.5. The part above the wall is missing',
                'The road of the tale in six steps'],
        road=[('The curve', 'cannot be read backwards'), ('Two numbers', 'one pea in the drawer'), ('Under the curve', 'the pea stays'),
              ('Behind it', 'both numbers go'), ('The wall', 'high enough everywhere'), ('The cost', '2.11 peas for a bottle')]),
    'vi': dict(
        shares=['367', '445', '172', '16'], of='trong 1000 túi', wall='vách 2,109', napkins='vách 1,5', out='bỏ', stays='ở lại',
        rows=['27 trên 27', '16 trên 27', '3 trên 27'], kept='296 hạt ở lại', gone='304 hạt bị bỏ', alice='Alice: đậu dưới đường cong', oliver='Oliver: đẩy về mép trước',
        demand='đường cong đòi hỏi', quarter=['1', '2', '3', '4'], cut='bị cắt',
        titles=['Đường cong của các túi nước nóng từ chín đến mười giờ. Đường lên tới 2,109 lúc 9:15 rồi xuống 0 lúc mười giờ. Bốn phần diện tích ứng với 367, 445, 172 và 16 túi trong 1000',
                'Ngăn kéo nhìn từ trên xuống, bên trong có đường cong. Chín hạt đậu đánh số: hạt 6, 8 và 9 nằm dưới đường cong, sáu hạt kia nằm phía sau',
                'Đường cong trong ngăn kéo với ba dải hẹp lúc 9:15, 9:30 và 9:45. Phần nằm dưới đường cong là 27, 16 và 3 trên 27',
                'Ngăn kéo với 600 hạt đậu. 296 hạt dưới đường cong màu xanh, các hạt khác là vòng xám',
                'Hai nhóm, mỗi nhóm bốn cột. Của Alice là 107, 140, 45 và 4, gần với số đòi hỏi. Của Oliver là 161, 166, 142 và 131, gần như bằng nhau',
                'Đường cong bị cắt ở độ cao 1,5. Phần phía trên vách bị mất',
                'Con đường của truyện qua sáu bước'],
        road=[('Đường cong', 'không đọc ngược được'), ('Hai con số', 'một hạt đậu'), ('Dưới đường cong', 'hạt đậu ở lại'),
              ('Phía sau', 'bỏ cả hai số'), ('Cái vách', 'chỗ nào cũng đủ cao'), ('Chi phí', '2,11 hạt cho một túi')]),
}
X0, Y0, W, UY = 80, 330, 560, 130
CLOCK = ['9:00', '9:15', '9:30', '9:45', '10:00']


def at(x, h):
    return X0 + x * W, Y0 - h * UY


def floor(s, t, num, top=2):
    for h in range(top + 1):
        if h:
            s.line(X0, Y0 - h * UY, X0 + W, Y0 - h * UY, PALE, 1)
        s.text(X0 - 12, Y0 - h * UY + 5, h, GREY, at='end', size=14)
    s.line(X0, Y0, X0 + W, Y0, GREY, 1.5)
    for k, name in enumerate(CLOCK):
        s.line(X0 + k * W / 4, Y0, X0 + k * W / 4, Y0 + 5, GREY, 1.5)
        s.text(X0 + k * W / 4, Y0 + 24, name, size=15)


def curve(s, colour=ORANGE, width=3):
    s.curve([at(k / 200, f(k / 200)) for k in range(201)], colour, width)


def area(s, a, b, colour, opacity, cap=9.0):
    pts = [at(a, 0)] + [at(a + (b - a) * k / 60, min(cap, f(a + (b - a) * k / 60))) for k in range(61)] + [at(b, 0)]
    s.path('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + ' Z', fill=colour, stroke='none', opacity=opacity)


def drawer(s, t, wall=float(LID), label='wall'):
    x, y = at(0, wall)
    s.rect(X0, y, W, Y0 - y, SAND, INK, 2, opacity=.9)
    s.line(X0, y, X0 + W, y, INK, 5)
    s.text(X0 + W, y - 12, t[label], at='end', bold=True, size=15)


def bottles(t, num):
    s = Sheet(700, 372)
    floor(s, t, num)
    for k, (colour, o) in enumerate(((BLUE, .22), (BLUE, .42), (BLUE, .22), (BLUE, .42))):
        area(s, k / 4, (k + 1) / 4, colour, o)
    curve(s)
    for k, (x, h) in enumerate(((.16, .8), (.375, .8), (.6, .22), (.9, .3))):
        s.text(*at(x, h), t['shares'][k], bold=True, size=18)
    s.text(*at(.62, 1.5), t['of'], at='start', size=15)
    return s


def nine(t, num):
    s = Sheet(700, 372)
    drawer(s, t)
    floor(s, t, num)
    area(s, 0, 1, BLUE, .12)
    curve(s)
    for n, (x, y) in enumerate(PEAS[:9], 1):
        px, py = at(x, y)
        inside = y < f(x)
        s.add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="8" fill="{BLUE if inside else "#fff"}" stroke="{BLUE if inside else GREY}" stroke-width="2.5"/>')
        s.text(px + 13, py + 5, n, at='start', bold=True, size=15)
    return s


def strips(t, num):
    s = Sheet(700, 372)
    drawer(s, t)
    floor(s, t, num)
    for k, name in enumerate(t['rows'], 1):
        x, w = k / 4, .05
        px, py = at(x - w / 2, float(LID))
        s.rect(px, py, w * W, Y0 - py, '#fff', GREY, 1.5)
        area(s, x - w / 2, x + w / 2, BLUE, .6)
        s.text(px + w * W + 10, at(0, (1, 1.6, .7)[k - 1])[1], name, at='start', bold=True, size=16)
    curve(s)
    return s


def cloud(t, num):
    s = Sheet(700, 400)
    drawer(s, t)
    floor(s, t, num)
    for x, y in PEAS:
        px, py = at(x, y)
        if y < f(x):
            s.add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.2" fill="{BLUE}"/>')
        else:
            s.add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.8" fill="none" stroke="{GREY}" stroke-width="1.2"/>')
    curve(s)
    s.dot(220, 382, BLUE, 5)
    s.text(232, 387, t['kept'], at='start', size=15)
    s.add(f'<circle cx="400" cy="382" r="4.5" fill="none" stroke="{GREY}" stroke-width="1.5"/>')
    s.text(412, 387, t['gone'], at='start', size=15)
    return s


def bars(t, num):
    s = Sheet(700, 350)
    y0, u = 270, .8
    pushed = [sum(k / 4 <= x < (k + 1) / 4 for x, _ in PEAS) for k in range(4)]
    for left, counts, head in ((40, QUARTERS, 'alice'), (375, pushed, 'oliver')):
        n = sum(counts)
        s.text(left + 142, 28, t[head], bold=True, size=16)
        s.line(left, y0, left + 285, y0, GREY, 1.5)
        for k, c in enumerate(counts):
            x = left + 12 + 68 * k
            s.rect(x, y0 - c * u, 56, c * u, BLUE, opacity=.5)
            want = n * float(upto((k + 1) / 4) - upto(k / 4))
            s.line(x - 4, y0 - want * u, x + 60, y0 - want * u, ORANGE, 4)
            s.text(x + 28, y0 - 15, c, bold=True, size=16)
            s.text(x + 28, y0 + 22, t['quarter'][k], size=15)
    s.line(260, 326, 296, 326, ORANGE, 4)
    s.text(306, 331, t['demand'], at='start', size=15)
    return s


def napkins(t, num):
    s = Sheet(700, 372)
    drawer(s, t, 1.5, 'napkins')
    floor(s, t, num)
    area(s, 0, 1, BLUE, .4, 1.5)
    s.curve([at(k / 200, f(k / 200)) for k in range(201)], ORANGE, 2.5)
    s.curve([at(k / 200, min(1.5, f(k / 200))) for k in range(201)], BLUE, 4)
    s.text(*at(.45, 1.95), t['cut'], at='start', bold=True, size=16)
    s.arrow(at(.44, 1.99)[0], at(0, 1.99)[1], at(.33, 1.8)[0], at(0, 1.8)[1], INK, 1.8, head=9)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((bottles, nine, strips, cloud, bars, napkins, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
