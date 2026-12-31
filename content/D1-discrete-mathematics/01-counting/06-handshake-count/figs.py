"""The eight pictures of D1 1.6: nine guests round a table, their handshakes, twenty-seven hands, four guests, and the old town."""
from math import cos, pi, sin

from kit import cat
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import BRIDGES, GUESTS, PARTS, SHAKES, SMALL, numbers

WATER, LAND, WOOD, SKIN = '#a9cfdd', '#dfe7c8', '#8a6a48', '#f0cba8'
TEXT = {
    'en': dict(
        guests=['Oliver', 'baker', 'Alice', 'Abel', 'tall clerk', 'broad clerk', 'Brennisk', 'ropemaker', 'night watch'], cat='Euclid', small=['Alice', 'Oliver', 'Brennisk'],
        shake='handshake', sum='sum', over='no partner', before='before', after='after', cases=['both even', 'both odd', 'one of each'], change=['two more', 'two fewer', 'as before'],
        parts=dict(north='north bank: 3', south='south bank: 3', island='market island: 5', east='east island: 3'),
        road=[('A table', 'guests and handshakes'), ('Two in each column', 'sum = 2 · handshakes'), ('Odd sum?', 'somebody is wrong'),
              ('One handshake', 'changes two guests'), ('Guests with odd score', 'always an even number')],
        titles=['A round table with nine plates. Beside each of the nine guests stands the score 3',
                'On the left three guests with two lines between them and the scores 1, 2, 1. On the right a table with three rows and two columns, with two marks in each column',
                'Twenty-seven hands. Thirteen pairs are joined, and the last hand is alone',
                'Nine guests in a ring with thirteen lines. Eight of them have the score 3 and Oliver has 2. A dashed line leads from Oliver to a cat',
                'Three pairs of guests before and after a handshake: 2 and 0 become 3 and 1, 3 and 1 become 4 and 2, 2 and 1 become 3 and 2',
                'Four guests A, B, C and D. A and B are joined to all others and have the score 3, C and D have 2. The lines of A are blue, the two others of B are orange',
                'A town with a north bank, a south bank and two islands. Seven bridges join them, and each end of a bridge has a dot. The numbers are 3, 3, 5 and 3',
                'Five steps: a table, two marks in each column, an odd sum shows a mistake, one handshake changes two guests, an even number of guests with odd scores']),
    'vi': dict(
        guests=['Oliver', 'thợ bánh mì', 'Alice', 'giáo sư Abel', 'thư ký cao', 'thư ký to ngang', 'bà Brennisk', 'thợ dây thừng', 'ông gác đêm'], cat='Euclid', small=['Alice', 'Oliver', 'bà Brennisk'],
        shake='cái bắt tay', sum='tổng', over='lẻ đôi', before='trước', after='sau', cases=['cùng chẵn', 'cùng lẻ', 'một chẵn, một lẻ'], change=['thêm hai', 'bớt hai', 'như cũ'],
        parts=dict(north='bờ bắc: 3', south='bờ nam: 3', island='cù lao Chợ: 5', east='cù lao Đông: 3'),
        road=[('Lập bảng', 'người và cái bắt tay'), ('Mỗi cột hai dấu', 'tổng = 2 · số cái bắt tay'), ('Tổng lẻ?', 'có người nói sai'),
              ('Một cái bắt tay', 'làm đổi hai người'), ('Người có điểm lẻ', 'số người luôn chẵn')],
        titles=['Bàn tròn với chín cái đĩa. Bên cạnh mỗi người trong chín người là điểm 3',
                'Bên trái là ba người, có hai đường nối và các điểm 1, 2, 1. Bên phải là bảng ba hàng hai cột, mỗi cột có hai dấu',
                'Hai mươi bảy bàn tay. Mười ba đôi được nối với nhau, bàn tay cuối cùng đứng một mình',
                'Chín người thành vòng tròn với mười ba đường nối. Tám người được 3 điểm, Oliver được 2 điểm. Một nét đứt đi từ Oliver đến con mèo',
                'Ba cặp người trước và sau một cái bắt tay: 2 và 0 thành 3 và 1, 3 và 1 thành 4 và 2, 2 và 1 thành 3 và 2',
                'Bốn người A, B, C và D. A và B được nối với tất cả và được 3 điểm, C và D được 2 điểm. Các đường của A màu xanh, hai đường còn lại của B màu cam',
                'Khu phố có bờ bắc, bờ nam và hai cù lao. Bảy cây cầu nối chúng, mỗi đầu cầu có một chấm. Các số là 3, 3, 5 và 3',
                'Năm bước: lập bảng, mỗi cột hai dấu, tổng lẻ cho biết có lỗi, một cái bắt tay làm đổi hai người, số người có điểm lẻ là số chẵn']),
}


def disc(s, x, y, n, dark=False, r=19, colour=None):
    fill = colour or (INK if dark else '#fff')
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="2"/>')
    s.text(x, y + 7, str(n), colour='#fff' if fill != '#fff' else INK, bold=True, size=20)


def seat(i, rx, ry, cx=350, cy=205):
    a = 2 * pi * (i + .5) / GUESTS
    return cx + rx * sin(a), cy + ry * cos(a)


def name(s, i, words, rx, ry, dy=6):
    x, y = seat(i, rx, ry)
    s.text(x, y + dy, words, bold=True, size=16, at='middle' if abs(x - 350) < 90 else 'start' if x > 350 else 'end')


def supper(t):
    s = Sheet(700, 420)
    s.add('<ellipse cx="350" cy="205" rx="190" ry="140" fill="#c79a63" stroke="#6d4f30" stroke-width="3"/><ellipse cx="350" cy="205" rx="34" ry="24" fill="#7b828a" stroke="#3b3a36" stroke-width="2"/><ellipse cx="350" cy="203" rx="26" ry="17" fill="#d9a441"/>')
    for i in range(GUESTS):
        x, y = seat(i, 145, 102)
        s.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="25" ry="18" fill="#fff" stroke="{GREY}" stroke-width="2"/><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="15" ry="10" fill="#d9a441"/>')
        disc(s, *seat(i, 212, 160), 3, colour=BLUE, r=17)
        name(s, i, t['guests'][i], 240, 190)
    return s


def mark(s, x, y, r=9):
    s.line(x - r, y - r, x + r, y + r, INK, 4)
    s.line(x + r, y - r, x - r, y + r, INK, 4)


def three(t):
    s, at = Sheet(700, 230), [(60, 150), (160, 60), (260, 150)]
    for k, (i, j) in enumerate(SMALL):
        s.line(*at[i], *at[j], BLUE, 5)
        s.text((at[i][0] + at[j][0]) / 2 + (-20 if k == 0 else 20), (at[i][1] + at[j][1]) / 2 - 8, str(k + 1), colour=BLUE, bold=True)
    for (x, y), n, w in zip(at, numbers(3, SMALL), t['small'], strict=True):
        disc(s, x, y, n)
        s.text(x, y - 30 if y < 100 else y + 42, w, bold=True)
    x0, y0, w, h = 440, 50, 80, 40
    s.text(x0 + w, 20, t['shake'], bold=True, colour=BLUE)
    for j in range(2):
        s.text(x0 + (j + .5) * w, 42, str(j + 1), bold=True, colour=BLUE)
        s.text(x0 + (j + .5) * w, y0 + 3 * h + 27, '2', bold=True, size=18, colour=ORANGE)
    for i, words in enumerate(t['small']):
        s.text(x0 - 12, y0 + (i + .5) * h + 6, words, at='end', bold=True)
        for j in range(2):
            s.rect(x0 + j * w, y0 + i * h, w, h, SAND, GREY, 1.3)
            if i in SMALL[j]:
                mark(s, x0 + (j + .5) * w, y0 + (i + .5) * h)
        s.text(x0 + 2 * w + 22, y0 + (i + .5) * h + 7, str(numbers(3, SMALL)[i]), bold=True, size=18)
    s.text(x0 + 2 * w + 10, y0 + 3 * h + 27, '= 4', at='start', bold=True, size=18)
    return s


def hand(s, x, y, flip=1, colour=SKIN):
    """A hand that is held out to the right, or to the left with flip = -1."""
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({flip} 1)" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"><rect x="-26" y="-8" width="11" height="16" rx="2" fill="{BLUE}"/>'
          f'<path d="M-15 -6 H-4 L2 -13 C6 -14 7 -10 4 -6 H16 C20 -6 20 -1 16 -1 H17 C21 0 20 5 16 5 H10 C10 8 8 9 4 9 H-15 Z" fill="{colour}"/></g>')


def hands(t):
    s = Sheet(700, 250)
    for k in range(14):
        x, y = 70 + 140 * (k % 5), 40 + 78 * (k // 5)
        if k < 13:
            s.rect(x - 54, y - 24, 108, 48, SAND, GREY, 1.3, r=22)
            hand(s, x - 20, y)
            hand(s, x + 20, y, -1)
            s.text(x, y + 21, str(k + 1), size=14, colour=BLUE, bold=True)
        else:
            hand(s, x - 20, y)
            s.ring(x - 22, y, 34, 24, ORANGE, 2.5)
            s.text(x + 20, y + 6, t['over'], at='start', colour=ORANGE, bold=True)
    return s


def ring(t):
    s, ns = Sheet(700, 450), numbers(GUESTS, SHAKES)
    for i, j in SHAKES:
        s.line(*seat(i, 190, 140), *seat(j, 190, 140), BLUE, 4)
    x, y = seat(0, 190, 140)
    s.line(x, y, 560, 398, ORANGE, 4, '9 7')
    s.add(cat(590, 432, .95))
    s.text(648, 424, t['cat'], bold=True)
    for i, n in enumerate(ns):
        disc(s, *seat(i, 190, 140), n, colour=ORANGE if n == 2 else '#fff')
        if i:
            name(s, i, t['guests'][i], 218, 176)
    s.text(x - 4, y + 42, t['guests'][0], bold=True)
    return s


def step(t):
    s = Sheet(700, 250)
    for k, (a, b) in enumerate(((2, 0), (3, 1), (2, 1))):
        x = 200 + 200 * k
        s.text(x, 24, t['cases'][k], bold=True)
        for y, p, q in ((66, a, b), (166, a + 1, b + 1)):
            if y > 100:
                s.line(x - 45, y, x + 45, y, ORANGE, 6)
            disc(s, x - 45, y, p, p % 2, r=22)
            disc(s, x + 45, y, q, q % 2, r=22)
        s.arrow(x, 88, x, 142, GREY, 2.5)
        s.text(x, 228, t['change'][k], colour=ORANGE, bold=True)
    s.text(20, 72, t['before'], at='start', bold=True)
    s.text(20, 172, t['after'], at='start', bold=True)
    return s


def four():
    s, at = Sheet(700, 250), dict(A=(250, 60), B=(450, 60), C=(250, 190), D=(450, 190))
    for p, c in (('AB', BLUE), ('AC', BLUE), ('AD', BLUE), ('BC', ORANGE), ('BD', ORANGE)):
        s.line(*at[p[0]], *at[p[1]], c, 5)
    for k, (x, y) in at.items():
        disc(s, x, y, 3 if k in 'AB' else 2, r=22)
        s.text(x + (-42 if x < 350 else 42), y + 7, k, bold=True, size=20)
    return s


def town(t):
    s, w, h = Sheet(700, 370), 700, 370
    s.rect(0, 0, w, h, WATER, r=8)
    s.add(f'<path d="M0 0 H{w} V72 C600 88 430 70 330 80 C220 90 90 70 0 84 Z" fill="{LAND}"/><path d="M0 {h} H{w} V292 C560 276 420 296 320 284 C210 274 100 296 0 284 Z" fill="{LAND}"/>')
    s.add(f'<ellipse cx="210" cy="184" rx="160" ry="52" fill="{LAND}"/><ellipse cx="560" cy="184" rx="110" ry="52" fill="{LAND}"/>')
    ends = [(140, 74, 140, 146), (280, 74, 280, 146), (140, 220, 140, 292), (280, 220, 280, 292), (360, 184, 460, 184), (580, 70, 580, 142), (580, 226, 580, 294)]
    assert len(ends) == len(BRIDGES)
    for x1, y1, x2, y2 in ends:
        s.line(x1, y1, x2, y2, WOOD, 20)
        for k in range(1, 9):
            u, v = x1 + (x2 - x1) * k / 9, y1 + (y2 - y1) * k / 9
            a, b = (10, 0) if x1 == x2 else (0, 10)
            s.line(u - a, v - b, u + a, v + b, '#6d4f30', 1.3)
        for p in ((x1, y1), (x2, y2)):
            s.add(f'<circle cx="{p[0]}" cy="{p[1]}" r="8" fill="{ORANGE}" stroke="#fff" stroke-width="2"/>')
    for (x, y), k in zip(((420, 40), (210, 190), (420, 346), (566, 190)), PARTS, strict=True):
        s.text(x, y, t['parts'][k], bold=True, size=18)
    return s


def draw(lang, t, num):
    pictures = [supper(t), three(t), hands(t), ring(t), step(t), four(), town(t)]
    road = Sheet(700, 220)
    road.road(t['road'])
    for i, s in enumerate([*pictures, road]):
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
