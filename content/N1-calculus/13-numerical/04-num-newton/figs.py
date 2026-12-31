"""The six pictures of N1 13.4. The curve, the tangents and the places come from sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ABOVE, BELOW, DEEP, FROM_HIGH, D, f, slide, steep

TEXT = {
    'en': dict(
        place='depth d (dm)', height='height', curve='the curve', tangent='tangent', start='start 1.5', land='lands at 1.0667', zero='zero, about 1.1341', much='height 0.975', back='go back by 0.4333',
        after=['after slide 1', 'after slide 2', 'after slide 3'], view=['window 0.2 wide', 'window 0.002 wide', 'window 0.0000001 wide'], miss=['0.067 away', '0.00041 away', '0.000000023 away'], goal='zero', glass=['100 times shorter', '20,000 times shorter'],
        gap=['gap 0.25', 'gap 0.078'], dist=['distance 0.5', 'distance 0.25'], touch='they touch here', careful='start 0.1', far='lands at 4.26', ball='the ball ends here', flat='nearly level', only='here is the ball', names=['about −0.795', 'about 1.134', 'about 2.661'], none='no ball here',
        road=[('One equation', 'a height and a slope'), ('Halve', 'slow, and it holds'), ('Slide at once', 'from any place'), ('A good start', 'near, and steep'), ('Slide', 'the error is squared'), ('A flat place', 'far away, or no zero')],
        luck='with luck',
        titles=['A rising curve and its tangent at 1.5. The tangent crosses the zero line at 1.0667, a little to the left of the curve',
                'Three number lines, each one a strong enlargement of the one before. A dot comes nearer to the zero mark in each',
                'A curve that leaves its tangent. At the distance 0.5 the gap is 0.25 high, and at the distance 0.25 it is 0.078 high',
                'The curve near 0 is almost level. Its tangent at 0.1 crosses the zero line far to the right, at 4.26',
                'A curve that crosses the zero line three times. The part from 0 to 2 is shaded',
                'From one equation two arrows. The upper way halves first, reaches a good start and slides to the zero. The lower way slides at once and may meet a flat place']),
    'vi': dict(
        place='độ sâu d (dm)', height='độ cao', curve='đường cong', tangent='tiếp tuyến', start='xuất phát 1,5', land='đến 1,0667', zero='nghiệm, khoảng 1,1341', much='cao 0,975', back='lùi lại 0,4333',
        after=['sau lần trượt 1', 'sau lần trượt 2', 'sau lần trượt 3'], view=['khung rộng 0,2', 'khung rộng 0,002', 'khung rộng 0,0000001'], miss=['còn cách 0,067', 'còn cách 0,00041', 'còn cách 0,000000023'], goal='nghiệm', glass=['ngắn hơn 100 lần', 'ngắn hơn 20\u202f000 lần'],
        gap=['khe hở 0,25', 'khe hở 0,078'], dist=['khoảng cách 0,5', 'khoảng cách 0,25'], touch='chạm nhau ở đây', careful='xuất phát 0,1', far='đến 4,26', ball='quả bóng hết ở đây', flat='gần như nằm ngang', only='chỗ của quả bóng', names=['khoảng −0,795', 'khoảng 1,134', 'khoảng 2,661'], none='không có bóng',
        road=[('Một phương trình', 'độ cao và độ dốc'), ('Chia đôi', 'chậm mà giữ chắc'), ('Trượt ngay', 'từ bất cứ đâu'), ('Xuất phát tốt', 'gần, và đủ dốc'), ('Trượt', 'bình phương sai số'), ('Chỗ nằm ngang', 'đi lạc, hoặc không có nghiệm')],
        luck='nếu may',
        titles=['Một đường cong đi lên và tiếp tuyến tại 1,5. Tiếp tuyến cắt vạch 0 tại 1,0667, hơi lệch về bên trái so với đường cong',
                'Ba trục số, trục sau phóng to rất nhiều một mẩu của trục trước. Trên mỗi trục, dấu chấm lại gần vạch nghiệm hơn',
                'Một đường cong rời khỏi tiếp tuyến. Ở khoảng cách 0,5 khe hở cao 0,25, còn ở khoảng cách 0,25 khe hở cao 0,078',
                'Gần 0 đường cong hầu như nằm ngang. Tiếp tuyến tại 0,1 cắt vạch 0 ở rất xa về bên phải, tại 4,26',
                'Một đường cong cắt vạch 0 ba lần. Phần từ 0 đến 2 được tô nền',
                'Từ một phương trình có hai mũi tên. Ngả trên chia đôi trước, tới chỗ xuất phát tốt rồi trượt đến nghiệm. Ngả dưới trượt ngay và có thể gặp chỗ nằm ngang']),
}


def g(x):
    return float(f(D(str(round(x, 9)))))


def tangent(a, x):
    a = D(str(a))
    return float(f(a) + steep(a) * (D(str(x)) - a))


def axes(s, at, xs, ys, ticks, num, digits):
    """The zero line and a line at the left, with numbers."""
    s.line(*at(xs[0], 0), *at(xs[1], 0), INK, 1.8)
    s.line(*at(xs[0], ys[0]), *at(xs[0], ys[1]), GREY, 1.4)
    for x in ticks[0]:
        s.line(at(x, 0)[0], at(x, 0)[1] - 4, at(x, 0)[0], at(x, 0)[1] + 4, INK, 1.5)
        s.text(at(x, 0)[0] - (13 if x == 1 else 0), at(x, 0)[1] + 21, num(x, digits), '#555', size=14)    # at 1 the curve passes below
    for y in ticks[1]:
        s.line(*at(xs[0], y), *at(xs[1], y), PALE, 1)
        s.text(at(xs[0], y)[0] - 9, at(0, y)[1] + 5, num(y, 0 if y == int(y) else 1), '#555', at='end', size=14)


def first(t, num):
    s = Sheet(700, 370)

    def at(x, y):
        return 90 + (x - .95) * 870, 250 - y * 190
    s.text(20, 24, t['height'], at='start', size=15)
    axes(s, at, (.95, 1.6), (-.45, 1.1), ((1.2, 1.3, 1.4, 1.5), (.5, 1)), num, 1)
    s.curve([at(.95 + .65 * k / 60, g(.95 + .65 * k / 60)) for k in range(59)], BLUE, 3.5)
    s.line(*at(.97, tangent(1.5, .97)), *at(1.54, tangent(1.5, 1.54)), ORANGE, 2.8)
    s.line(*at(1.5, 0), *at(1.5, .975), INK, 1.5, '5 4')
    s.dot(*at(1.5, .975), ORANGE, 7)
    land = float(FROM_HIGH[1])
    s.dot(*at(land, 0), ORANGE, 7)
    s.dot(*at(float(DEEP), 0), BLUE, 6)
    s.text(at(1.5, 0)[0] + 10, at(0, .45)[1], t['much'], at='start', size=15)
    s.text(at(1.5, 0)[0] + 14, at(0, .975)[1] + 22, t['start'], at='start', size=15, bold=True)
    s.text(97, 233, t['land'], at='start', size=15, bold=True)
    s.text(at(1.155, 0)[0], 299, t['zero'], at='start', size=15, bold=True)
    s.line(at(float(DEEP), 0)[0] + 4, 257, at(float(DEEP), 0)[0] + 22, 285, GREY, 1.2)
    s.text(at(1.29, 0)[0] - 8, at(0, tangent(1.5, 1.29))[1] - 14, t['curve'], BLUE, at='end', size=15, bold=True)
    s.text(at(1.29, 0)[0] + 14, at(0, tangent(1.5, 1.29))[1] + 34, t['tangent'], ORANGE, at='start', size=15, bold=True)
    s.arrow(at(1.5, 0)[0], 318, at(land, 0)[0], 318, INK, 1.8)
    s.text(at(1.28, 0)[0], 342, t['back'], size=15)
    s.text(690, 244, t['place'], at='end', size=14)
    return s


def zoom(t, num):
    s = Sheet(700, 316)
    x0, w = 230, 440
    for i, (wide, place) in enumerate(((.2, FROM_HIGH[1]), (.002, FROM_HIGH[2]), (1e-7, FROM_HIGH[3]))):
        y = 58 + 104 * i
        mid = x0 + w / 2 + 60
        x = mid + float(place - DEEP) / wide * w
        s.rect(x0, y - 34, w, 74, SAND, GREY, 1)
        s.line(x0, y, x0 + w, y, INK, 1.8)
        s.line(mid, y - 16, mid, y + 16, BLUE, 3)
        s.text(mid + 9, y - 14, t['goal'], BLUE, at='start', size=15, bold=True)
        s.dot(x, y, ORANGE, 7)
        s.text(mid - 14, y + 28, t['miss'][i], at='end', size=15)
        s.text(20, y - 4, t['after'][i], at='start', bold=True)
        s.text(20, y + 18, t['view'][i], at='start', size=14)
        if i < 2:
            for a, b in ((mid - 6, x0), (mid + 6, x0 + w)):
                s.line(a, y + 40, b, y + 70, GREY, 1.2, '4 4')
            s.text(20, y + 62, t['glass'][i], '#555', at='start', size=14)
    return s


def gap(t, num):
    s = Sheet(700, 400)

    def at(x, y):
        return 60 + (x - .9) * 850, 268 - y * 185
    s.line(*at(.9, 0), *at(1.6, 0), INK, 1.8)
    s.text(690, at(0, 0)[1] - 8, t['place'], at='end', size=14)
    s.curve([at(.92 + .62 * k / 60, g(.92 + .62 * k / 60)) for k in range(61)], BLUE, 3.5)
    s.line(*at(.96, tangent(1.5, .96)), *at(1.56, tangent(1.5, 1.56)), ORANGE, 2.8)
    s.dot(*at(1.5, .975), INK, 6)
    s.text(at(1.5, 0)[0] - 12, at(0, .975)[1] - 6, t['touch'], at='end', size=15)
    for x, words, dist, y in ((1, t['gap'][0], t['dist'][0], 390), (1.25, t['gap'][1], t['dist'][1], 346)):
        s.line(*at(x, g(x)), *at(x, tangent(1.5, x)), INK, 4)
        s.line(at(x, 0)[0], y - 20, at(1.5, 0)[0], y - 20, INK, 1.5)
        for e in (x, 1.5):
            s.line(at(e, 0)[0], y - 26, at(e, 0)[0], y - 14, INK, 1.5)
        s.text(at((x + 1.5) / 2, 0)[0], y, dist, size=15)
        s.text(at(x, 0)[0] - 10, at(0, tangent(1.5, x))[1] - 6, words, at='end', size=15, bold=True)
    s.text(at(1.4, 0)[0] + 8, at(0, g(1.4))[1] + 34, t['curve'], BLUE, at='start', size=15, bold=True)
    s.text(at(1.08, 0)[0], at(0, tangent(1.5, 1.08))[1] - 22, t['tangent'], ORANGE, at='end', size=15, bold=True)
    return s


def careless(t, num):
    s = Sheet(700, 366)

    def at(x, y):
        return 74 + x * 134, 146 - y * 66
    s.text(12, 24, t['height'], at='start', size=15)
    s.rect(at(0, 0)[0], 34, 134 * 2, 288, SAND)
    axes(s, at, (0, 4.5), (-2.6, 1.2), ((1, 3, 4), (-2, -1, 1)), num, 0)
    s.curve([at(k / 40, g(k / 40)) for k in range(114)], BLUE, 3.5)
    s.line(*at(0, tangent(.1, 0)), *at(4.45, tangent(.1, 4.45)), ORANGE, 2.8)
    s.dot(*at(.1, -2.371), ORANGE, 7)
    land = float(slide(D('0.1')))
    s.dot(*at(land, 0), ORANGE, 7)
    s.text(at(.1, 0)[0] + 6, at(0, -2.371)[1] + 27, t['careful'], at='start', size=15, bold=True)
    s.text(at(.5, 0)[0], at(0, -2.371)[1] + 48, t['flat'], at='start', size=15)
    s.text(at(land, 0)[0], at(0, 0)[1] - 16, t['far'], size=15, bold=True)
    s.line(at(2, 0)[0], 34, at(2, 0)[0], 322, INK, 1.6, '5 4')
    s.text(at(2, 0)[0] + 7, at(0, 0)[1] + 21, num(2), '#555', at='start', size=14)
    s.text(at(2, 0)[0] + 8, 316, t['ball'], at='start', size=15)
    s.text(at(2.95, 0)[0], at(0, -1.35)[1] + 32, t['tangent'], ORANGE, at='start', size=15, bold=True)
    s.text(at(.95, 0)[0], at(0, -1.2)[1], t['curve'], BLUE, at='start', size=15, bold=True)
    s.text(690, at(0, 0)[1] + 40, t['place'], at='end', size=14)
    return s


def three(t, num):
    s = Sheet(700, 370)

    def at(x, y):
        return 74 + (x + 1.2) * 134, 160 - y * 54
    s.text(12, 24, t['height'], at='start', size=15)
    s.rect(at(0, 0)[0], 40, 134 * 2, 290, SAND)
    axes(s, at, (-1.2, 3.3), (-3.1, 2.1), ((-1, 1, 2, 3), (-3, -2, -1, 1, 2)), num, 0)
    s.curve([at(-1.03 + 4.12 * k / 90, g(-1.03 + 4.12 * k / 90)) for k in range(91)], BLUE, 3.5)
    for z, words, where, up in ((BELOW, t['names'][0], 'start', -16), (DEEP, t['names'][1], 'end', -16), (ABOVE, t['names'][2], 'end', 42)):
        x, y = at(float(z), 0)
        s.dot(x, y, ORANGE, 7)
        s.text(x + (10 if where == 'start' else -8), y + up, words, at=where, size=15, bold=True)
    s.text(at(1, 0)[0], 60, t['only'], size=15)
    s.text(at(2.72, 0)[0], 60, t['none'], size=15)
    s.text(at(-.5, 0)[0], 60, t['none'], size=15)
    s.text(at(1, 0)[0], 356, t['place'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 246)
    spots = ((6, 88, 160), (212, 20, 142), (212, 156, 142), (386, 20, 122), (540, 20, 154), (420, 156, 216))
    for i, ((title, line), (x, y, w)) in enumerate(zip(t['road'], spots, strict=True)):
        s.rect(x, y, w, 68, SAND if i == 0 else '#fff', ORANGE if i == 5 else INK, 2.2 if i == 5 else 1.5, r=9)
        s.text(x + w / 2, y + 29, title, bold=True, size=15)
        s.text(x + w / 2, y + 51, line, size=14)
    s.arrow(169, 108, 209, 72, INK, 2)
    s.arrow(169, 136, 209, 172, INK, 2)
    s.arrow(357, 54, 383, 54, INK, 2)
    s.arrow(511, 54, 537, 54, INK, 2)
    s.arrow(357, 190, 417, 190, INK, 2)
    s.arrow(330, 153, 404, 91, INK, 2, '6 5')
    s.text(386, 130, t['luck'], at='start', size=14)
    return s


PICTURES = [first, zoom, gap, careless, three, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
