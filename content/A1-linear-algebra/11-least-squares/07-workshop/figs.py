"""The four pictures of the workshop of A1 Chapter 11: a covered Sunday, two strands of spaghetti, a ruler with coins, and the box of the next chapter."""
from math import cos, pi, radians, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import ANGLES, COINS, FAR, HEIGHTS, SEEN, B, at, way

GREEN, WOOD, PASTA = '#5b8a3c', '#ead9b5', '#d9b65a'
TEXT = {
    'en': dict(
        week='week', tall='height (cm)', hand=('the covered', 'Sunday'), curves=['flat', 'straight', 'one bend', 'two bends'],
        push='pushed by 3 mm', moves='moves by {} mm', lies='this strand lies still',
        before='before', after='after', mean='mean {}', middle='middle coin 15', pencil='pencil',
        diagonal=('the diagonal', 'is the mirror'), side='from the side', above='from above', bowl='the long bowl of B', egg='an egg', long='long', short='short',
        titles=['Four dots at the weeks 0 to 3 with four curves through or between them. A tall cover with a question mark hides the whole of week 4',
                'Two crossings of two strands. At 90 degrees a push of 3 mm moves the crossing by 3 mm, at 10 degrees by 17 mm',
                'Two rulers with five coins. Before, the pencil lies under 15. The last coin moves from 21 to 26 and the pencil goes to 16',
                'The matrix 5, 10, 10, 30 with its diagonal as a mirror, a long narrow bowl with a marble from the side and from above, and an egg with two axes at a right angle']),
    'vi': dict(
        week='tuần', tall='chiều cao (cm)', hand=('ngày chủ nhật', 'bị che'), curves=['nằm ngang', 'thẳng', 'cong một lần', 'cong hai lần'],
        push='đẩy 3 mm', moves='dời đi {} mm', lies='sợi này nằm yên',
        before='lúc trước', after='lúc sau', mean='trung bình {}', middle='đồng xu chính giữa 15', pencil='bút chì',
        diagonal=('đường chéo chính', 'là tấm gương'), side='nhìn từ bên hông', above='nhìn từ trên xuống', bowl='cái bát dài của B', egg='quả trứng', long='trục dài', short='trục ngắn',
        titles=['Bốn chấm ở các tuần 0 đến 3 với bốn đường đi qua hoặc đi giữa chúng. Cả tuần 4 bị che dưới một dải cao có dấu hỏi',
                'Hai chỗ gặp của hai sợi mì. Ở góc 90 độ, đẩy 3 mm thì chỗ gặp dời đi 3 mm, ở góc 10 độ thì dời đi 17 mm',
                'Hai cây thước với năm đồng xu. Lúc trước bút chì nằm dưới vạch 15. Đồng xu cuối đi từ 21 ra 26 và bút chì dời tới 16',
                'Ma trận 5, 10, 10, 30 với đường chéo chính là tấm gương, một cái bát dài và hẹp có viên bi, nhìn từ bên hông và từ trên xuống, và một quả trứng có hai trục vuông góc']),
}


def sunday(t, num):
    s = Sheet(700, 380)
    p = s.plane(90, 325, 92, (0, 4), (0, 8), step=1, unit_y=33, names=(t['week'], ''))
    s.text(52, 24, t['tall'], at='start', size=15)
    looks = [(GREY, '2 6'), (BLUE, ''), (ORANGE, '10 6'), (GREEN, '4 4')]
    for i, (c, (colour, dash)) in enumerate(zip(SEEN, looks, strict=True)):
        d = 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in (p(3 * k / 60, float(at(c, 3 * k / 60))) for k in range(61)))
        s.path(d, stroke=colour, width=3.2, extra=f'stroke-dasharray="{dash}"' if dash else '')
        y = 210 + i * 27
        s.path(f'M548 {y}h38', stroke=colour, width=3.2, extra=f'stroke-dasharray="{dash}"' if dash else '')
        s.text(596, y + 5, t['curves'][i], at='start', size=15)
    for w, h in enumerate(HEIGHTS[:4]):
        s.dot(*p(w, h), INK, 7)
    x, top = p(4, HEIGHTS[4])                                       # the cover goes from the ground to the top, so it gives no hint
    s.rect(x - 24, top - 14, 48, p(4, 0)[1] - top + 10, '#f0cba8', INK, 1.6, r=20)
    s.text(x, p(4, 4)[1] + 9, '?', size=26, bold=True)
    s.text(x + 36, top + 27, t['hand'][0], at='start', size=15)
    s.text(x + 36, top + 46, t['hand'][1], at='start', size=15)
    return s


def strand(s, x, y, angle, long, colour, dash=''):
    c, q = cos(radians(angle)) * long, sin(radians(angle)) * long
    s.line(x - c, y + q, x + c, y - q, colour, 5, dash)


def spaghetti(t, num):
    s, u, y = Sheet(700, 330), 8, 200
    for x, angle, long in ((150, ANGLES[0], 118), (490, ANGLES[2], 118)):
        far = way(angle) * u
        s.line(x - (110 if angle == 90 else 172), y, x + (118 if angle == 90 else 172), y, PASTA, 6)
        a, b = x - far / 2, x + far / 2
        strand(s, a, y, angle, long, '#e8d5a0')
        strand(s, b, y, angle, long, PASTA)
        s.dot(a, y, GREY, 6)
        s.dot(b, y, ORANGE, 7)
        s.size(a, y + 30 if angle == 90 else y + 46, b, y + 30 if angle == 90 else y + 46, '')
        s.text(x + (22 if angle == 90 else 0), y + (35 if angle == 90 else 70), t['moves'].format(num(round(way(angle)))), at='start' if angle == 90 else 'middle', size=15, bold=True)
        s.text(x, 36, f'{angle}°', size=22, bold=True)
        n = (sin(radians(angle)) * 24, cos(radians(angle)) * 24)
        k = 100 if angle == 90 else 94
        q = (a + cos(radians(angle)) * k, y - sin(radians(angle)) * k)
        s.arrow(q[0], q[1], q[0] + n[0], q[1] + n[1], INK, 2.2, head=8)
    s.text(172, 105, t['push'], at='start', size=15)
    s.text(518, 138, t['push'], size=15)
    s.text(170, y - 14, t['lies'], at='start', size=14)
    return s


def ruler(t, num):
    s, u, x0 = Sheet(700, 370), 20, 50
    for row, (coins, word) in enumerate(((COINS, t['before']), ([*COINS[:4], FAR], t['after']))):
        y, mean = 90 + row * 175, sum(coins) / 5
        s.text(x0, y - 58, word, at='start', bold=True)
        s.rect(x0 - 8, y, 30 * u + 16, 30, WOOD, INK, 1.3)
        for k in range(31):
            s.line(x0 + k * u, y, x0 + k * u, y + (10 if k % 5 == 0 else 5), INK, 1.1)
            if k % 5 == 0 and k not in (0, 30):
                s.text(x0 + k * u, y + 25, k, size=14)
        for i, c in enumerate(coins):
            colour = BLUE if i == 2 else ORANGE
            s.rect(x0 + c * u - 21, y - 11, 42, 10, colour, INK, 1.2, r=3)
            s.text(x0 + c * u, y - 18, c, size=15, bold=i in (2, 4))
        px = x0 + mean * u
        s.add(f'<circle cx="{px}" cy="{y + 43}" r="12" fill="{GREEN}" stroke="{INK}" stroke-width="1.5"/>')
        s.text(px + 24, y + 58, t['mean'].format(num(mean)), at='start', bold=True)
        s.text(px - 24, y + 58, t['pencil'], at='end', size=15)
        s.text(x0 + 15 * u, y - 44, t['middle'], size=15)
        if row:
            s.ring(x0 + 21 * u, y - 6, 21, 6, GREY, 1.4, '4 4')
            s.arrow(x0 + 21 * u + 26, y - 8, x0 + 26 * u - 26, y - 8, INK, 2, head=8)
    return s


def door(t, num):
    s = Sheet(700, 300)
    x, y, w, h = 42, 84, 62, 50
    s.matrix(x, y, B, w, h, lambda i, j: (GREY, .12) if i == j else (ORANGE, .28))
    slope = (h + 5) / (w + 5)
    for a, b in ((-48, -14), (15, 52), (82, 118)):                  # the mirror leaves the two numbers on it free
        s.line(x + w / 2 + a, y + h / 2 + a * slope, x + w / 2 + b, y + h / 2 + b * slope, BLUE, 2.8)
    s.text(x + w + 2, 246, t['diagonal'][0], size=15)
    s.text(x + w + 2, 266, t['diagonal'][1], size=15)
    # the level lines of x'Bx = height, seen from above and from the side; the two factors are the eigenvalues of B
    mid, turn = (B[0][0] + B[1][1]) / 2, sqrt(((B[0][0] - B[1][1]) / 2) ** 2 + B[0][1] ** 2)
    small, large, cx, low = mid - turn, mid + turn, 338, 208
    levels = (.06, .3, .62, 1)
    side = [(cx + 112 * k / 30, 138 - 84 * (k / 30) ** 2) for k in range(-30, 31)]
    s.poly(side, BLUE, 'none', opacity=.12)
    s.curve(side, BLUE, 2.4)
    for q in levels:
        s.line(cx - 112 * sqrt(q), 138 - 84 * q, cx + 112 * sqrt(q), 138 - 84 * q, BLUE, 2.4 if q == 1 else 1.2)
        rx, ry = 112 * sqrt(q), 112 * sqrt(q * small / large)
        s.add(f'<ellipse cx="{cx}" cy="{low}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{BLUE}" fill-opacity=".12" stroke="{BLUE}" stroke-width="{2.4 if q == 1 else 1.2}"/>')
    s.dot(cx, 129, ORANGE, 7)
    s.dot(cx, low, ORANGE, 4)
    s.text(cx, 40, t['side'], size=14)
    s.text(cx, 172, t['above'], size=14)
    s.text(cx, 256, t['bowl'], size=15)
    ex, ey, a, b = 578, 142, 92, 58
    s.poly([(ex + a * cos(v), ey - b * sin(v) * (1 - .14 * cos(v))) for v in (2 * pi * k / 90 for k in range(90))], '#f7efe0', INK, 2)
    s.line(ex - a, ey, ex + a, ey, ORANGE, 2.5)
    s.line(ex, ey - b, ex, ey + b, BLUE, 2.5)
    s.path(f'M{ex + 11} {ey}v-11h-11', stroke=INK, width=1.6)
    s.text(ex + 48, ey + 20, t['long'], size=14)
    s.text(ex - 6, ey - 26, t['short'], at='end', size=14)
    s.text(ex, 256, t['egg'], size=15)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((sunday, spaghetti, ruler, door), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
