"""The pictures of the workshop of A2 Chapter 8: two boxes with one free hand, two rings of matches, and three plates with a fold."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import FIXED, ONE, P, Q, R, Z, corners

TEXT = {
    'en': dict(left='this box stays', right='this hand can turn', t1='Two boxes with two dials, and the last hand is free', fifth=('1/5 turn each', '2/5 turn each'), t2='Five matches make a ring, or a star with five points', t3='Three plates with a fold through the main diagonal'),
    'vi': dict(left='hộp này để yên', right='kim này quay được', t1='Hai chiếc hộp hai mặt số, kim cuối cùng quay được', fifth=('mỗi lần 1/5 vòng', 'mỗi lần 2/5 vòng'), t2='Năm que diêm làm thành một vòng, hoặc một ngôi sao năm cánh', t3='Ba tấm biển với nếp gấp chạy theo đường chéo chính'),
}


def dial(s, x, y, r, z, unit, colour=ORANGE):
    """A round dial with one hand. The hand is the complex number z, and unit is the length of 1 on the sheet."""
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    s.line(x - r, y, x + r, y, PALE, 1.5)
    s.line(x, y - r, x, y + r, PALE, 1.5)
    long = unit * float(z.re ** 2 + z.im ** 2) ** .5
    s.arrow(x, y, x + float(z.re) * unit, y - float(z.im) * unit, colour, 4 if long > 14 else 2.5, head=min(12, long * .6))
    s.dot(x, y, INK, 3.5 if long > 14 or not long else 2)


def box(s, x, y, hands, r=40, unit=28, colour=ORANGE):
    """The flat box with its dials. (x, y) is the left upper corner. It returns the width."""
    wide = len(hands) * (2 * r + 14) + 14
    s.rect(x, y, wide, 2 * r + 28, SAND, INK, 2, r=8)
    for k, z in enumerate(hands):
        dial(s, x + 14 + r + k * (2 * r + 14), y + 14 + r, r, z, unit, colour)
    return wide


def says(z):
    """2 - 6i as words with a real minus sign."""
    re, im = z.re, z.im
    part = {1: 'i', -1: '−i'}.get(im, f'{im}i'.replace('-', '−'))
    if not im:
        return str(re).replace('-', '−')
    if not re:
        return part
    return f'{re} {"+" if im > 0 else "−"} {part.lstrip("−")}'.replace('-', '−')




def draw(lang, t, num):
    # 1: the two boxes
    s = Sheet(700, 240)
    box(s, 50, 30, FIXED, 60, 48, BLUE)
    wide = box(s, 388, 30, (ONE, Z(0)), 60, 48)
    x, y = 388 + wide - 74, 104
    s.ring(x, y, 48, colour=ORANGE, width=2, dash='5 6')
    s.text(x + 22, y - 14, '?', ORANGE, size=30, bold=True)
    s.text(185, 212, t['left'], bold=True)
    s.text(388 + wide / 2, 212, t['right'], bold=True)
    s.save('01', lang, t['t1'])

    # 2: matches
    s = Sheet(700, 268)
    for j, (step, unit) in enumerate(((1, 110), (2, 170))):
        walk = corners(5, step)
        cx, cy = 190 + j * 320, 118
        mx, my = sum(z.real for z in walk[1:]) / 5, sum(z.imag for z in walk[1:]) / 5
        spots = [(cx + (z.real - mx) * unit, cy - (z.imag - my) * unit) for z in walk]
        for k in range(5):
            (a, b), (c, d) = spots[k:k + 2]
            s.line(a, b, a + .93 * (c - a), b + .93 * (d - b), '#c9a063', 6)
            s.dot(a + .93 * (c - a), b + .93 * (d - b), ORANGE, 6)
        # the first match goes on straight, and the turn is measured from there
        x, y = spots[1]
        s.line(x + 8, y, x + 62, y, GREY, 2, dash='5 5')
        s.arc(x, y, 34, 4, 72 * step - 6, BLUE, 2.5)
        s.text(x + (48, 30)[j], y - (22, 34)[j], f'{72 * step}°', BLUE, at='start', bold=True)
        s.text(cx, 254, t['fifth'][j], bold=True)
    s.save('02', lang, t['t2'])

    # 3: the plates and the fold
    s = Sheet(700, 246)
    for j, (name, plate) in enumerate((('P', P), ('Q', Q), ('R', R))):
        x, y, w, h = 40 + j * 226, 44, 56, 50
        s.text(x + 1.5 * w, 24, name, bold=True, size=20)
        s.matrix(x, y, [[says(z) for z in row] for row in plate], w, h, lambda i, k: (SAND, 1) if i == k else (BLUE, .12) if i < k else (ORANGE, .14))
        for k in range(4):
            # the fold, with a gap at each number
            (a, b), (c, d) = ((x + (w + 5) * m - 2.5, y + (h + 5) * m - 2.5) for m in (k - .24, k + .24))
            s.line(a, b, c, d, GREY, 2, dash='5 4')
        for k in (1, 2):
            a, b = x + k * (w + 5) - 2.5, y + k * (h + 5) - 2.5
            for side in (1, -1):
                s.arrow(a, b, a + side * 15, b - side * 15, INK, 2, head=8)
    s.save('03', lang, t['t3'])


both(draw, TEXT)
