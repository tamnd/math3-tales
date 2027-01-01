"""The pictures of A2 8.7: the four turning arrows, three rings, the noise with its parts, the noise without one part, the saw and its sines, the squares, and the road."""
from math import pi

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import NOISE, TURNS, built, ring, saw, squares

TEXT = {
    'en': dict(
        t1='Four boxes with four dials: the hand turns by 0, 1, 2 or 3 quarters for each stroke', rings=('4 strokes', '8 strokes', '8 strokes'), turn=('1/4 turn each', '1/8 turn each', '3/8 turn each'), t2='Three walks with equal steps and equal turns, each of them closed',
        parts=('the noise', 'k = 0', 'k = 1 and 3', 'k = 2'), t3='The noise 1, 2, 3, 4 as the sum of three rows of bars', old='the noise', new='without k = 2', t4='The noise and the noise without the part of k = 2',
        waves=('1 wave', '3 waves', '10 waves'), t5='The saw and the sums of its first 1, 3 and 10 sines', whole='the average of g(t)²', upto='added up to k', t6='Steps that come closer to the height 0.8225',
        road=[('Four strokes', '1, 2, 3, 4'), ('Rods that turn', '0 to 3 quarters'), ('Equal steps', 'the ring closes'), ('Four parts', '25 + 2 + 1 + 2 = 30'), ('One part less', 'the squares say the cost'), ('The hum', 'infinitely many waves')], t7='The steps of the tale'),
    'vi': dict(
        t1='Bốn chiếc hộp bốn mặt số: sau mỗi tiếng gõ kim quay 0, 1, 2 hoặc 3 góc vuông', rings=('4 tiếng gõ', '8 tiếng gõ', '8 tiếng gõ'), turn=('mỗi lần 1/4 vòng', 'mỗi lần 1/8 vòng', 'mỗi lần 3/8 vòng'), t2='Ba đường đi bước đều, rẽ đều, đường nào cũng khép lại',
        parts=('tiếng ồn', 'k = 0', 'k = 1 và 3', 'k = 2'), t3='Tiếng ồn 1, 2, 3, 4 là tổng của ba hàng cột', old='tiếng ồn', new='đã bỏ k = 2', t4='Tiếng ồn, và tiếng ồn đã bỏ phần k = 2',
        waves=('1 sóng', '3 sóng', '10 sóng'), t5='Răng cưa và tổng của 1, 3 và 10 hàm sin đầu tiên', whole='trung bình của g(t)²', upto='cộng đến k', t6='Những bậc thang đến gần độ cao 0,8225',
        road=[('Bốn tiếng gõ', '1, 2, 3, 4'), ('Thanh đo biết quay', '0 đến 3 góc vuông'), ('Bước đều', 'vòng khép lại'), ('Bốn phần', '25 + 2 + 1 + 2 = 30'), ('Bỏ bớt một phần', 'biết trước mất bao nhiêu'), ('Tiếng ù', 'vô số sóng')], t7='Các bước của câu chuyện'),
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




def strokes(s, x, y, values, unit, colour, num, wide=34, gap=12):
    """Bars for four strokes. y is the height of 0."""
    s.line(x - 8, y, x + 4 * wide + 3 * gap + 8, y, INK, 2)
    for k, v in enumerate(values):
        v, left = float(v), x + k * (wide + gap)
        s.rect(left, y - max(v, 0) * unit, wide, abs(v) * unit, colour, INK, 1.5)
        s.text(left + wide / 2, y - v * unit - 7 if v > 0 else y - v * unit + 17, num(v).replace('-', '−'), size=14)


def draw(lang, t, num):
    # 1: the four arrows that turn
    s = Sheet(700, 300)
    for k, w in enumerate(TURNS):
        x, y = (28, 378)[k % 2], (30, 178)[k // 2]
        s.text(x, y - 10, f'k = {k}', at='start', bold=True)
        box(s, x, y, w, 29, 23, BLUE if k in (1, 3) else ORANGE)
        s.text(x + 153, y + 104, '(' + ', '.join(says(z) for z in w) + ')')
    s.save('01', lang, t['t1'])

    # 2: three rings
    s = Sheet(700, 268)
    for j, (n, step, unit) in enumerate(((4, 1, 88), (8, 1, 62), (8, 3, 118))):
        walk = ring(n, step)
        cx, cy = 125 + j * 225, 106
        mx, my = sum(z.real for z in walk[1:]) / n, sum(z.imag for z in walk[1:]) / n
        spots = [(cx + (z.real - mx) * unit, cy - (z.imag - my) * unit) for z in walk]
        for a, b in zip(spots, spots[1:], strict=False):
            s.arrow(*a, *b, BLUE, 3, head=12)
        s.dot(*spots[0], ORANGE, 7)
        s.text(cx, 222, t['rings'][j], bold=True)
        s.text(cx, 244, t['turn'][j], GREY)
    s.save('02', lang, t['t2'])

    # 3: the noise and its parts
    s = Sheet(700, 250)
    rows = (NOISE, built((0,)), built((1, 3)), built((2,)))
    for j, row in enumerate(rows):
        x = 22 + j * 176
        strokes(s, x, 166, [z.re for z in row], 30, ORANGE if not j else BLUE, num, 25, 8)
        s.text(x + 62, 236, t['parts'][j], bold=True)
        if j:
            s.text(x - 27, 132, '=' if j == 1 else '+', size=24, bold=True)
    s.save('03', lang, t['t3'])

    # 4: one part less
    s = Sheet(700, 214)
    for x, row, colour, words in ((60, NOISE, ORANGE, t['old']), (420, built((0, 1, 3)), BLUE, t['new'])):
        strokes(s, x, 168, [z.re for z in row], 34, colour, num, 42, 12)
        s.text(x + 102, 198, words, bold=True)
    s.arrow(304, 110, 388, 110, INK, 3)
    s.save('04', lang, t['t4'])

    # 5: the saw and its waves
    s = Sheet(700, 250)
    for j, n in enumerate((1, 3, 10)):
        x0, wide, y0, unit = 56 + j * 218, 196, 100, 42
        for high in (pi / 2, 0, -pi / 2):
            s.line(x0, y0 - high * unit, x0 + wide, y0 - high * unit, PALE, 1.5)
            if not j:
                s.text(x0 - 7, y0 - high * unit + 5, num(high, 2) if high else '0', at='end', size=14)
        for turn in (0, 1):
            left = x0 + turn * wide / 2
            s.line(left, y0 - pi / 2 * unit, left + wide / 2, y0 + pi / 2 * unit, ORANGE, 3)
        s.line(x0 + wide / 2, y0 - pi / 2 * unit, x0 + wide / 2, y0 + pi / 2 * unit, ORANGE, 1.5, dash='4 4')
        s.curve([(x0 + wide * k / 400, y0 - saw(4 * pi * k / 400, n) * unit) for k in range(401)], BLUE, 2.5)
        if n == 10:
            peak = max(saw(x * pi / 2000, n) for x in range(1, 2000))
            s.line(x0, y0 - peak * unit, x0 + wide, y0 - peak * unit, INK, 1.5, dash='3 4')
            s.text(x0 + wide * .75, y0 - peak * unit - 6, num(peak, 2), size=14, bold=True)
        for part, words in ((0, '0'), (.5, '2π'), (1, '4π')):
            s.text(x0 + wide * part, 186, words, at=('start', 'middle', 'end')[int(2 * part)], size=14)
        s.text(x0 + wide / 2, 216, t['waves'][j], bold=True)
    s.save('05', lang, t['t5'])

    # 6: the squares
    s = Sheet(700, 268)
    x0, y0, unit = 70, 214, 205
    top = y0 - pi ** 2 / 12 * unit
    s.line(x0, y0, 668, y0, INK, 2)
    for k in range(1, 11):
        v = squares(k)
        x = x0 + 14 + (k - 1) * 58
        s.rect(x, y0 - v * unit, 42, v * unit, BLUE, INK, 1.5, opacity=.75)
        s.text(x + 21, y0 + 20, str(k), size=14)
        if k in (1, 2, 3, 10):
            s.text(x + 21, y0 - v * unit + 18, num(v, 3), '#fff', size=14, bold=True)
    s.line(x0, top, 668, top, ORANGE, 2.5, dash='7 5')
    s.text(x0 - 6, top + 5, num(pi ** 2 / 12, 4), ORANGE, at='end', size=14, bold=True)
    s.text(x0 + 4, top - 10, t['whole'], ORANGE, at='start')
    s.text(370, y0 + 44, t['upto'], GREY)
    s.save('06', lang, t['t6'])

    # 7: the road
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('07', lang, t['t7'])


both(draw, TEXT)
