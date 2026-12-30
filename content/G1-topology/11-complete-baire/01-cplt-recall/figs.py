"""The seven pictures of G1 11.1: walks that come close together, and what two rulers say about them."""
from math import cos, radians, sin, tan

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import HALVES, WALK, harmonic, pole, turn

BAIRE = ('dealer', dict(coat='#4b6b62', hair='#4a3a2c'))
TEXT = {
    'en': dict(
        gap='no house here', part='ten times as large', ground='on the ground: Baire goes to the left', lamp='the lamps',
        hedge='hedge', end='open end: it does not belong', high='M = 10', keep='the walk stays here', road='endless road', dial='the dial', km='1 km',
        angle='along the road: 90°', short='short road (0, 1)', long='endless road', step='step', start='gate',
        boxes=[('Walk', 'stops come together'), ('Complete', 'each such walk arrives'), ('Completion', 'a house for each walk'),
               ('New ruler', 'same open sets'), ('Other answer', 'complete or not'), ('Shape', 'is there a good ruler?')],
        titles=['Four strips of the high road, each ten times as large as the one above. The stops come nearer to a dashed line where there is no house',
                'The stops of a walk with the steps 1, 1/2, 1/3 and so on, which goes past post 3 at step 11 and past post 4 at step 31',
                'Lamp poles between two hedges, low in the middle and high near the hedges, with the lamps of the places 1/2, 1/4, 1/8 and 1/16',
                'The curve of the poles is lower than M = 10 only in a middle part of the road, away from both hedges',
                'A telescope beside an endless road. The lines to the posts 1 to 5 come closer together below the direction of 90 degrees',
                'A half circle as a short road, and lines from its middle that send each of its places to one place of the endless road',
                'Six steps: walk, complete, completion, new ruler, other answer, shape']),
    'vi': dict(
        gap='chỗ này không có nhà', part='phóng to mười lần', ground='trên mặt đất: ông Baire đi về bên trái', lamp='các ngọn đèn',
        hedge='hàng rào', end='đầu mở: không thuộc con đường', high='M = 10', keep='chuyến đi ở trong đoạn này', road='con đường vô tận', dial='mặt số', km='1 km',
        angle='song song với đường: 90°', short='con đường ngắn (0; 1)', long='con đường vô tận', step='bước', start='cổng',
        boxes=[('Chuyến đi', 'các chặng xích lại nhau'), ('Đầy đủ', 'chuyến nào cũng tới nơi'), ('Đầy đủ hóa', 'mỗi chuyến một ngôi nhà'),
               ('Thước mới', 'vẫn các tập mở cũ'), ('Câu trả lời khác', 'đầy đủ hay không'), ('Hình dạng', 'có thước nào tốt không?')],
        titles=['Bốn dải của con đường cái, dải sau phóng to mười lần dải trước. Các chặng dừng tiến gần một vạch đứt, nơi không có nhà',
                'Các chặng của chuyến đi có các bước 1, 1/2, 1/3 và cứ thế, vượt cột số 3 ở bước 11 và cột số 4 ở bước 31',
                'Các cột đèn giữa hai hàng rào, thấp ở giữa và cao ở gần hàng rào, với đèn ở các chỗ 1/2, 1/4, 1/8 và 1/16',
                'Đường cong của các cột đèn chỉ thấp hơn M = 10 ở đoạn giữa con đường, cách xa cả hai hàng rào',
                'Chiếc kính ngắm bên con đường vô tận. Các tia ngắm tới cột 1 đến cột 5 sít lại dần dưới hướng 90 độ',
                'Nửa đường tròn là con đường ngắn, các tia từ tâm đưa mỗi chỗ trên đó tới một chỗ của con đường vô tận',
                'Sáu bước: chuyến đi, đầy đủ, đầy đủ hóa, thước mới, câu trả lời khác, hình dạng']),
}


def zoom(t, num):
    s = Sheet(700, 400)
    left, wide = 60, 580
    for row in range(4):
        y, start = 60 + row * 92, float(WALK[row])
        unit = 10.0**-row
        lo = start if row else 1.0
        x = lambda v: left + (v - lo) / unit * wide
        s.rect(left, y, wide, 26, SAND)
        for k in range(11):
            s.line(x(lo + k * unit / 10), y, x(lo + k * unit / 10), y + 26, GREY, 1)
        s.text(left, y + 46, num(lo, row), size=15)
        s.text(left + wide, y + 46, num(lo + unit, row), size=15)
        root = x(2**.5)
        s.line(root, y - 8, root, y + 34, INK, 2, '4 4')
        stop = float(WALK[row + 1])
        s.dot(x(stop), y + 13, ORANGE, 7)
        s.text(x(stop) - 4, y - 8, num(stop, row + 1), at='end', bold=True, size=15)
        if row < 3:
            a, b = x(stop), x(stop + unit / 10)
            s.poly([(a, y + 27), (b, y + 27), (left + wide, y + 91), (left, y + 91)], ORANGE, opacity=.10)
            s.rect(a, y, b - a, 26, ORANGE, opacity=.25)
            s.dot(x(stop), y + 13, ORANGE, 7)
        if not row:
            s.text(root + 10, y - 8, t['gap'], at='start', size=15)
        else:
            s.text(left + wide, y - 8, t['part'], at='end', size=14)
    return s


def harmonic_walk(t, num):
    s, unit, x0, y = Sheet(700, 190), 156, 40, 120
    s.line(x0, y, 690, y, INK, 2)
    for k in range(5):
        s.line(x0 + k * unit, y - 8, x0 + k * unit, y + 44, INK, 2)
        s.text(x0 + k * unit, y + 62, num(k) if k else t['start'], bold=True, size=15)
    before = 0.0
    for n in range(1, 32):
        at = float(harmonic(n))
        a, b = x0 + before * unit, x0 + at * unit
        h = 8 + 52 * (at - before)
        s.path(f'M{a:.1f} {y}Q{(a + b) / 2:.1f} {y - 2 * h:.1f} {b:.1f} {y}', stroke=ORANGE, width=2)
        if n <= 5:
            s.text((a + b) / 2, y - h - 8, num(1) if n == 1 else f'1/{n}', size=15 if n < 5 else 14)
        s.dot(b, y, ORANGE, 4 if n > 6 else 5)
        before = at
    for n in (4, 16):
        x = x0 + float(harmonic(n)) * unit
        s.text(x - 5, y + 28, f"{t['step']} {n}", at='start', size=14)
        s.line(x, y + 6, x, y + 12, GREY, 1.5)
    return s


def poles(t, num):
    s, x0, wide, y0, v = Sheet(700, 430), 90, 520, 370, 18
    X, Y = lambda x: x0 + float(x) * wide, lambda h: y0 - float(h) * v
    for k in range(1, 40):
        x = k / 40
        if pole(x) < 18.6:
            s.line(X(x), y0, X(x), Y(pole(x)), PALE, 3)
    pts = [(X(k / 400), Y(pole(k / 400))) for k in range(1, 400) if pole(k / 400) < 19]
    s.curve(pts, BLUE, 2.5)
    s.line(X(0) + 7, y0, X(1) - 7, y0, INK, 3)
    for x in (0, 1):
        s.line(X(x), y0 + 12, X(x), 24, INK, 2, '6 5')
        s.text(X(x) + (-12 if x == 0 else 12), 200, t['hedge'], at='end' if x == 0 else 'start', size=15)
        s.text(X(x), y0 + 32, str(x), size=15)
    for k, x in enumerate(HALVES[:4]):
        h = pole(x)
        s.line(X(x), y0, X(x), Y(h), ORANGE, 2.5)
        s.dot(X(x), y0, ORANGE, 6)
        s.dot(X(x), Y(h), BLUE, 7)
        s.text(X(x) + 12, Y(h) - (12 if k == 0 else 4), num(float(h)), at='start', bold=True)
        s.text(X(x), y0 + 32, f'1/{x.denominator}', size=15 if k < 3 else 14)
    s.text(X(.5), y0 + 54, t['ground'], size=15)
    s.text(X(.5), 90, t['lamp'], size=15)
    s.dot(X(.5) - (62 if len(t['lamp']) > 9 else 52), 85, BLUE, 7)
    s.add(kit.person(BAIRE, X(.5) + 24, y0, .55, -1))
    return s


def bounded(t, num):
    s, x0, wide, y0, v = Sheet(700, 330), 90, 520, 270, 13
    X, Y = lambda x: x0 + float(x) * wide, lambda h: y0 - float(h) * v
    ok = [k / 1000 for k in range(1, 1000) if pole(k / 1000) <= 10]
    a, b = ok[0], ok[-1]
    s.rect(X(a), Y(10), X(b) - X(a), y0 - Y(10), BLUE, opacity=.10)
    s.curve([(X(k / 400), Y(pole(k / 400))) for k in range(1, 400) if pole(k / 400) < 18], BLUE, 2.5)
    s.line(X(0) - 20, Y(10), X(1) + 20, Y(10), INK, 1.8)
    s.text(X(1) + 26, Y(10) + 5, t['high'], at='start', size=15)
    s.line(X(0) + 7, y0, X(1) - 7, y0, INK, 3)
    s.line(X(a), y0, X(b), y0, ORANGE, 6)
    for x in (0, 1):
        s.line(X(x), y0 + 12, X(x), 24, INK, 2, '6 5')
        s.text(X(x), y0 + 32, str(x), size=15)
    s.text(X(0) - 12, 60, t['hedge'], at='end', size=15)
    s.text(X(1) + 12, 60, t['hedge'], at='start', size=15)
    s.text(X(.5), y0 + 32, t['keep'], bold=True, size=15)
    return s


def telescope(t, num):
    s, x0, far, unit = Sheet(700, 440), 60, 60, 110  # one kilometre is 110 on the sheet, along the road and across
    y0 = far + unit
    s.line(20, far, 690, far, INK, 3)
    s.text(690, far + 26, t['road'], at='end', size=15)
    s.size(x0 - 22, far + 6, x0 - 22, y0 - 4)
    s.text(x0 - 28, (far + y0) / 2 + 5, t['km'], at='end', size=14)
    for n in range(6):
        s.line(x0, y0, x0 + n * unit, far, GREY, 1)
        s.dot(x0 + n * unit, far, ORANGE, 7)
        s.text(x0 + n * unit, far - 16, str(n), bold=True, size=15)
    s.add(kit.line(x0 - 14, y0 + 30, x0, y0, w=3), kit.line(x0 + 14, y0 + 30, x0, y0, w=3))
    s.dot(x0, y0, INK, 8)
    # below: the dial of the same telescope, large, with the same angles
    cx, cy, r = 250, 420, 210
    s.arc(cx, cy, r, 0, 90, INK, 2.5)
    s.line(cx, cy, cx + r + 6, cy, INK, 2, '6 5')
    for n in range(6):
        a = radians(90 - turn(n))
        s.line(cx, cy, cx + r * cos(a), cy - r * sin(a), GREY, 1)
        s.dot(cx + r * cos(a), cy - r * sin(a), ORANGE, 6)
        s.text(cx + (r + 14) * cos(a), cy - (r + 14) * sin(a) + (8 if n == 4 else 5 if n else 0), {4: '4, 5', 5: ''}.get(n, f'{n}: {num(turn(n), 1 if n > 1 else 0)}°'), at='start' if n else 'middle', bold=True, size=14)
    s.text(cx + r + 14, cy + 9, t['angle'], at='start', size=15)
    s.text(cx - 14, cy - 90, t['dial'], at='end', size=15)
    return s


def same_shape(t, num):
    s, cx, cy, r, road = Sheet(700, 300), 350, 60, 110, 250
    s.line(20, road, 680, road, INK, 3)
    s.arc(cx, cy, r, 180, 360, BLUE, 4)
    for x in (.25, .32, .4, .5, .6, .68, .75):
        a = radians(180 * x - 90)
        px, py = cx + r * sin(a), cy + r * cos(a)
        qx = cx + (road - cy) * tan(a)
        s.line(cx, cy, qx, road, GREY, 1.2)
        s.dot(px, py, BLUE, 6)
        s.dot(qx, road, ORANGE, 6)
        if x in (.25, .5, .75):
            s.text(px + (-12 if x < .5 else 12), py + (22 if x == .5 else 4), num(x), at='end' if x < .5 else 'start', size=15, bold=True)
            s.text(qx, road + 26, num(tan(a), 0), size=15, bold=True)
    for sx in (-1, 1):
        s.add(f'<circle cx="{cx + sx * r}" cy="{cy}" r="6" fill="#fff" stroke="{BLUE}" stroke-width="2" stroke-dasharray="3 2"/>')
    s.text(cx - r, cy - 14, '0', size=15)
    s.text(cx + r, cy - 14, '1', size=15)
    s.dot(cx, cy, INK, 5)
    s.text(cx + r + 24, cy + 6, t['short'], at='start', size=15)
    s.text(680, road + 26, t['long'], at='end', size=15)
    return s


def way(t, num):
    s = Sheet(700, 204)
    s.road(t['boxes'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((zoom, harmonic_walk, poles, bounded, telescope, same_shape, way)):
        make(t, num).save(f'0{i + 1}', lang, t['titles'][i])


both(draw, TEXT)
