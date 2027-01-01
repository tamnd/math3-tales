"""The eight pictures of N2 2.5: the slope with its sheep and the goat on top, the meadows without a winner, the crowd below the ceiling, and one table for all places, from sums.py."""
from math import cos, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, Plane, Sheet, both
from sums import SHEEP, WIDEST, endless, place, slope

GRASS, WOOD, PALE = '#dcebd0', '#8a6237', '#f6e3c8'
TEXT = {
    'en': dict(height='height', far='steps from the middle post', fence='fence', goat='goat', north='north', high='10, the highest', low='-10, the lowest', lost=['the fence is missing', 'no end to the east', 'a hole at the top'], meadow='the meadow K', late='sheep', circle='arrows of length 1', cloth='after the cloth',
               round='round meadow: always 1/2 step', endless='no end: the circle shrinks', at='at', number='number k', one='the heights of the pair',
               road=[('The prize', 'who stands highest?'), ('The fence', 'closed and bounded'), ('No jumps', 'a continuous height'), ('A highest place', 'extreme value theorem'), ('One table', 'one radius for all'), ('Heine and Cantor', 'sure on compact sets')],
               titles=['A slope with five sheep, each higher than the one before, and the goat on the fence post at the height 10', 'The round meadow with its contour lines, the highest place in the north-east and the lowest in the south-west', 'Three cuts: a slope with a missing end, a curve that stays below 1, and a hill with a hole at its top',
                       'A ground with a ceiling and sheep in thinner and thinner strips below it that crowd towards q', 'The circle of arrows of length 1 and the ellipse that the cloth makes of it, with the longest arrow', 'Equal circles in the round meadow, and three circles that shrink on the way to the east', 'Pairs of sheep that crowd towards a, and their heights with one limit', 'Six steps from the prize to the theorem of Heine and Cantor']),
    'vi': dict(height='độ cao', far='số bước tính từ cọc giữa', fence='hàng rào', goat='con dê', north='bắc', high='10, cao nhất', low='-10, thấp nhất', lost=['thiếu hàng rào', 'dài vô tận về phía đông', 'cái hố ở đỉnh'], meadow='đồng cỏ K', late='cừu', circle='các vector độ dài 1', cloth='sau khi kéo vải',
               round='đồng cỏ tròn: luôn là 1/2 bước', endless='dài vô tận: vòng tròn nhỏ dần', at='tại', number='số k', one='độ cao của mỗi cặp',
               road=[('Phần thưởng', 'ai đứng cao nhất?'), ('Hàng rào', 'đóng và bị chặn'), ('Không nhảy bậc', 'độ cao liên tục'), ('Có chỗ cao nhất', 'lớn nhất, nhỏ nhất'), ('Một cái bàn', 'một bán kính cho tất cả'), ('Heine-Cantor', 'đúng trên tập compact')],
               titles=['Một sườn dốc với năm con cừu, con sau cao hơn con trước, và con dê trên cọc rào ở độ cao 10', 'Đồng cỏ tròn với các đường mức, chỗ cao nhất ở phía đông bắc, chỗ thấp nhất ở phía tây nam', 'Ba nhát cắt: sườn dốc thiếu đầu mút, đường cong luôn dưới 1, và quả đồi có hố ở đỉnh',
                       'Mặt đất với mức trần, đàn cừu trong những dải ngày càng mỏng dưới trần và dồn về q', 'Đường tròn các vector độ dài 1 và hình elip mà tấm vải tạo ra, có vector dài nhất', 'Những vòng tròn bằng nhau trong đồng cỏ tròn, và ba vòng tròn nhỏ dần trên đường về phía đông', 'Các cặp cừu dồn về a, và độ cao của chúng có chung một giới hạn', 'Sáu bước từ phần thưởng đến định lý Heine-Cantor']),
}


def sheep(s, x, y, k=1.0, dark='#4b423b'):
    """A small sheep that looks to the right; (x, y) is her middle."""
    legs = ''.join(f'<path d="M{a} 5V13" stroke="{dark}" stroke-width="2.6" stroke-linecap="round"/>' for a in (-6, -2, 4, 8))
    wool = ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#fffdf6" stroke="#8f8672" stroke-width="1.1"/>' for a, b, r in ((-8, 0, 6), (-3, -5, 6), (4, -5, 6), (8, 1, 6), (0, 3, 7)))
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k})">{legs}{wool}<ellipse cx="1" cy="-1" rx="9" ry="5" fill="#fffdf6"/><ellipse cx="15" cy="-5" rx="5" ry="6.5" fill="{dark}"/><circle cx="16.5" cy="-7" r="1.1" fill="#fff"/></g>')


def goat(s, x, y, k=1.0, look=1):
    """The goat sits on her post; (x, y) is the top of the post."""
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({k * look} {k})"><rect x="-3" y="0" width="6" height="17" rx="1.5" fill="{WOOD}"/>'
          '<path d="M-10 0C-12 -12 -4 -17 4 -16L9 -25C12 -28 18 -25 20 -20L13 -16C12 -8 11 -3 9 0Z" fill="#cfc4ae" stroke="#5a5147" stroke-width="1.3"/>'
          '<path d="M10 -26C8 -32 4 -34 1 -33M13 -27C12 -33 9 -36 6 -37" fill="none" stroke="#5a5147" stroke-width="1.8" stroke-linecap="round"/>'
          '<path d="M17 -18l-1 6" stroke="#5a5147" stroke-width="1.6"/><circle cx="14" cy="-22" r="1.2" fill="#3b3a36"/><path d="M7 -11l6 1-1 6h-6z" fill="#d6a531" stroke="#5a5147" stroke-width=".8"/></g>')


def procession(t, num):
    s = Sheet(700, 330)
    u = 530 / 65
    p = Plane(75 - 35 * u, 270, u, 20)
    s.poly([p(35, 0), p(35, 3.5), p(100, 10), p(100, 0)], GRASS)
    for h in (0, 5, 10):
        y = p(0, h)[1]
        s.line(70, y, 75, y, GREY, 1.3)
        s.text(64, y + 5, num(h), at='end', size=14)
        if h:
            s.line(75, y, p(10 * h, 0)[0], y, '#e6e6e6', 1)
    s.arrow(75, 270, 75, 44, GREY, 1.3, head=8)
    s.text(60, 32, t['height'], at='start', size=15)
    s.line(*p(35, 3.5), *p(100, 10), WOOD, 3.5)
    for d in (40, 60, 80, 100):
        s.line(p(d, 0)[0], 270, p(d, 0)[0], 275, GREY, 1.3)
        s.text(p(d, 0)[0], 292, num(d), size=14)
    s.line(75, 270, 605, 270, GREY, 1.3)
    s.text(340, 318, t['far'], size=15)
    for k in SHEEP[:-1]:
        d = hypot(*map(float, place(k)))
        x, y = p(d, float(slope(*place(k))))
        s.dot(x, y, INK, 3.5)
        sheep(s, x - 2, y - 15, .8)
        s.text(x - 10, y - 32, k, BLUE, bold=True, size=15)
    x, y = p(100, 10)
    s.line(x, y, x, 270, WOOD, 2.5, '7 6')
    s.text(x + 10, 250, t['fence'], WOOD, at='start', size=15, bold=True)
    goat(s, x + 4, y - 15, .95)
    s.text(x + 34, y + 2, t['goat'], ORANGE, at='start', size=15, bold=True)
    return s


def contours(t, num):
    s, u = Sheet(700, 380), 1.65
    cx, cy = 300, 190
    s.add(f'<clipPath id="round"><circle cx="{cx}" cy="{cy}" r="{100 * u}"/></clipPath>')
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{100 * u}" fill="{GRASS}"/><g clip-path="url(#round)">')
    for h in range(-8, 9, 2):
        x, y = 6 * h, 8 * h
        s.line(cx + (x - 80) * u, cy - (y + 60) * u, cx + (x + 80) * u, cy - (y - 60) * u, INK if h == 0 else '#8c9a7a', 2 if h == 0 else 1.4)
    s.add('</g>')
    s.ring(cx, cy, 100 * u, colour=WOOD, width=3.5, dash='')
    for h in range(-8, 9, 4):
        x, y = 6 * h, 8 * h
        half = (10000 - 100 * h * h) ** .5
        s.text(cx + (x + .8 * half) * u + 8, cy - (y - .6 * half) * u + 12, num(h), at='start', size=14)
    s.arrow(cx, cy, cx + 30 * u, cy - 40 * u, ORANGE, 3)
    s.rect(cx - 3, cy - 7, 6, 14, WOOD, r=1)
    x, y = cx + 60 * u, cy - 80 * u
    s.dot(x, y, ORANGE, 6)
    goat(s, x + 2, y - 14, .95)
    s.text(x + 36, y - 8, t['high'], ORANGE, at='start', bold=True)
    x, y = cx - 60 * u, cy + 80 * u
    s.dot(x, y, BLUE, 6)
    s.text(x - 12, y + 18, t['low'].replace('-', '\u2212'), BLUE, at='end', bold=True)
    s.arrow(40, 90, 40, 44, INK, 2)
    s.text(40, 34, t['north'], size=15)
    return s


def losers(t, num):
    s = Sheet(700, 250)

    def open_end(x, y):
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="#fff" stroke="{ORANGE}" stroke-width="2.5"/>')
    for j, name in enumerate(t['lost']):
        x0 = 50 + 226 * j
        top, zero = 46, 186
        s.line(x0, zero, x0 + 172, zero, GREY, 1.3)
        s.line(x0, top, x0 + 172, top, ORANGE, 1.5, '6 5')
        s.text(x0 - 6, top + 5, num(1 if j == 1 else 10), at='end', size=14)
        s.text(x0 - 6, zero + 5, num(0), at='end', size=14)
        if j == 0:
            s.poly([(x0, zero), (x0 + 150, top), (x0 + 150, zero)], GRASS)
            s.line(x0, zero, x0 + 150, top, WOOD, 3.5)
            open_end(x0 + 150, top)
            for d, n in ((0, 0), (75, 50), (150, 100)):
                s.text(x0 + d, 206, num(n), size=14)
        if j == 1:
            pts = [(x0 + 22 * q, zero - 140 * q / (1 + q)) for q in (k / 10 for k in range(79))]
            s.poly([*pts, (pts[-1][0], zero), (x0, zero)], GRASS)
            s.curve(pts, WOOD, 3.5)
            for k in (1, 2, 3, 4):
                s.dot(x0 + 22 * k, zero - 140 * float(endless(k)), INK, 4.5)
                s.text(x0 + 22 * k, 206, num(k), size=14)
            s.arrow(x0 + 120, 201, x0 + 168, 201, GREY, 1.8)
        if j == 2:
            m = x0 + 86
            s.poly([(x0 + 6, zero), (m, top), (m + 80, zero)], GRASS)
            s.curve([(x0 + 6, zero), (m, top), (m + 80, zero)], WOOD, 3.5)
            s.line(m, top, m, zero, WOOD, 1.6, '4 4')
            open_end(m, top)
            s.dot(m, zero, ORANGE, 5.5)
            for d, n in ((-80, 100), (0, 0), (80, 100)):
                s.text(m + d, 206, num(n), size=14)
        s.text(x0 + 80, 238, name, bold=True, size=15)
    return s


def ceiling(t, num):
    s = Sheet(700, 350)
    top, q = 50, 430

    def ground(x):
        return top + 190 * (1 - 1 / (1 + ((x - q) / 120) ** 2)) + 7 * sin((x - q) / 22) ** 2 * (1 - 1 / (1 + ((x - q) / 60) ** 2))
    xs = range(60, 661, 2)
    for k, colour in ((1, '#eef4fb'), (2, '#dbe7f5'), (3, '#c0d6ee')):
        s.rect(60, top, 600, 150 / k, colour, r=0)
        s.line(60, top + 150 / k, 660, top + 150 / k, BLUE, 1)
    for k, words in ((1, 'M \u2212 1'), (2, 'M \u2212 1/2'), (3, 'M \u2212 1/3')):
        s.text(66, top + 150 / k - 5, words, BLUE, at='start', size=14)
    s.poly([*[(x, ground(x)) for x in xs], (660, 290), (60, 290)], GRASS)
    s.curve([(x, ground(x)) for x in xs], WOOD, 3.5)
    s.line(60, top, 660, top, ORANGE, 2.5)
    s.text(66, top - 10, 'M', ORANGE, at='start', bold=True, size=18)
    for k in range(1, 7):
        side = -1 if k % 2 else 1
        x = next(x for x in range(0, 300) if ground(q + side * x) > top + 150 / k * .86) * side + q
        s.dot(x, ground(x), INK, 4)
        if k <= 4:
            s.text(x + 14 * side, ground(x) - 6, k, bold=True, size=15)
        s.dot(x, 308, INK, 4)
    s.dot(q, top, ORANGE, 6)
    s.line(q, top, q, 308, ORANGE, 1.8, '6 5')
    s.line(60, 308, 660, 308, WOOD, 2.5)
    s.dot(q, 308, ORANGE, 6)
    s.text(q, 336, 'q', ORANGE, bold=True, italic=True, size=18)
    s.text(66, 336, t['meadow'], at='start', size=15)
    return s


def greatest(t, num):
    s = Sheet(700, 290)
    u = 88
    for cx, move, name in ((150, lambda c, d: (c, d), t['circle']), (490, lambda c, d: (c + d, d), t['cloth'])):
        cy = 130
        s.line(cx - 165 if cx > 200 else cx - 115, cy, cx + (165 if cx > 200 else 115), cy, '#d8d8d8', 1.2)
        s.line(cx, cy - 110, cx, cy + 110, '#d8d8d8', 1.2)
        for k in range(16):
            x, y = move(cos(k * pi / 8), sin(k * pi / 8))
            s.arrow(cx, cy, cx + u * x, cy - u * y, '#9bb8d8', 1.6, head=8)
        s.curve([(cx + u * x, cy - u * y) for x, y in (move(cos(k * pi / 90), sin(k * pi / 90)) for k in range(181))], BLUE, 2.5)
        x, y = move(cos(WIDEST), sin(WIDEST))
        s.arrow(cx, cy, cx + u * x, cy - u * y, ORANGE, 4)
        s.text(cx + u * x + 8, cy - u * y - 6, num(1 if cx < 200 else 1.618, 0 if cx < 200 else 3), ORANGE, at='start', bold=True)
        s.text(cx, 274, name, size=15)
    s.arrow(280, 130, 318, 130, INK, 2.5)
    return s


def tables(t, num):
    s = Sheet(700, 310)
    cx, cy, r = 160, 140, 124
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{GRASS}"/>')
    s.ring(cx, cy, r, colour=WOOD, width=3, dash='')
    for x, y in ((0, 0), (70, 45), (-60, 60), (-75, -35), (30, -80), (92, -10), (-10, 88)):
        s.add(f'<circle cx="{cx + x}" cy="{cy - y}" r="14" fill="{PALE}" stroke="{ORANGE}" stroke-width="2.2"/>')
        s.dot(cx + x, cy - y, INK, 2.2)
    s.text(cx, 300, t['round'], size=15, bold=True)
    s.rect(340, 60, 346, 150, GRASS, r=0)
    s.line(340, 60, 676, 60, WOOD, 3)
    s.line(340, 210, 676, 210, WOOD, 3)
    s.arrow(400, 262, 680, 262, GREY, 2)
    for x, far, r, step in ((400, '100', 46, '1'), (520, '1000', 4.6, '1/10'), (630, '10\u2009000', .9, '1/100')):
        s.add(f'<circle cx="{x}" cy="135" r="{r}" fill="{PALE}" stroke="{ORANGE}" stroke-width="{2.2 if r > 1 else 1}"/>')
        s.text(x, 238, far, size=15)
        s.text(x, 82 if r > 40 else 118, step, ORANGE, bold=True, size=15)
    s.text(513, 300, t['endless'], size=15, bold=True)
    return s


def pairs(t, num):
    s = Sheet(700, 300)
    a = (190, 150)
    s.add(f'<ellipse cx="180" cy="145" rx="165" ry="125" fill="{GRASS}"/>')
    s.ring(180, 145, 165, 125, colour=WOOD, width=3, dash='')
    for k in range(1, 7):
        angle, d = 2.3 * k + .4, 24 + 126 / k
        x, y = a[0] + d * cos(angle) * .9, a[1] - d * sin(angle) * .7
        g, turn = 60 / k, angle + 1.9
        u, v = x + g * cos(turn), y - g * sin(turn)
        s.line(x, y, u, v, INK, 1.8)
        s.dot(x, y, BLUE, 5)
        s.dot(u, v, INK, 5)
        if k < 4:
            s.text((x + u) / 2 + 12 * sin(turn), (y + v) / 2 + 12 * cos(turn) + 5, k, bold=True, size=15)
    s.dot(*a, ORANGE, 6)
    s.text(a[0] - 3, a[1] + 26, 'a', ORANGE, bold=True, italic=True, size=18)
    p = Plane(430, 250, 28)
    s.line(430, 250, 680, 250, GREY, 1.3)
    s.line(430, 40, 430, 250, GREY, 1.3)
    s.line(430, 140, 680, 140, ORANGE, 2, '6 5')
    s.text(422, 145, 'f(a)', ORANGE, at='end', bold=True, size=15)
    for k in range(1, 9):
        x = p(k, 0)[0]
        one, two = 140 - 90 * (-1) ** k / k, 140 + 75 * (-1) ** k / (k + .4)
        s.line(x, one, x, two, GREY, 1.3)
        s.dot(x, one, BLUE, 5)
        s.dot(x, two, INK, 5)
        s.text(x, 270, k, size=14)
    s.text(555, 292, t['number'], size=14)
    s.text(555, 26, t['one'], size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    pictures = (procession, contours, losers, ceiling, greatest, tables, pairs, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
