"""The pictures of A2 7.7, drawn from the numbers of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import LEFT, PLAIN, RIGHT, WHOLE, WITH_I, det, mix, use

BRASS, IRON, GREEN = '#d9b36c', '#8d949c', '#2f8a57'
TEXT = {
    'en': dict(
        left='left plate', right='right plate', start='start', beat='beat', whole="Oliver's key", half=['half without i', 'half with i'], det='determinant',
        det_of='determinant of S₁ + t S₂', door='the pair on the door', broken='two broken halves', bad='bad key',
        home='at home: real numbers', abroad='abroad: complex numbers', label='label', pieces='pieces', lines='lines kept', none='none', same='the same',
        reached='reached', missed='only with halves', frame='both axes: dials of the right machine',
        road=[('The suitcase', 'a key with i'), ('Two halves', 'both of them turn'), ('Broken halves', 'some t repairs them'), ('The label', 'made at home'), ('The border', 'pieces change'), ('Whole numbers', 'here it can fail')],
        titles=['An iron door with two plates of four numbers, a black cat on the mat and a suitcase with the letter i',
                'Left, the arrows (1, 0), (0, 1), (−1, 0); right, the arrows (1, 0), (1, 1), (−1, 0)',
                'The key with the rows 1, 1−2i and i, 1−i is a real plate plus i times another real plate',
                'Two curves over t: the parabola 1 − 2t + 2t² stays above the axis, the line t crosses it at 0',
                'At home and abroad the label is x² + 1; the pieces are x² + 1 at home, x − i and x + i abroad',
                'Points with whole numbers; the key reaches every second one, like a chessboard',
                'The steps of the tale: the suitcase, two halves, broken halves, the label, the border, whole numbers']),
    'vi': dict(
        left='biển trái', right='biển phải', start='lúc đầu', beat='nhịp', whole='chìa của Oliver', half=['nửa không có i', 'nửa đi với i'], det='định thức',
        det_of='định thức của S₁ + t S₂', door='cặp biển trên cửa', broken='hai nửa hỏng', bad='chìa hỏng',
        home='ở nhà: số thực', abroad='ở nước ngoài: số phức', label='nhãn', pieces='các mảnh', lines='đường giữ nguyên', none='không có', same='như nhau',
        reached='tới được', missed='phải dùng một nửa', frame='hai trục: các mặt số của máy bên phải',
        road=[('Chiếc va li', 'chìa có số i'), ('Hai nửa chìa', 'nửa nào cũng xoay'), ('Hai nửa hỏng', 'có số t chữa được'), ('Tấm nhãn', 'làm ngay ở nhà'), ('Biên giới', 'các mảnh thì đổi'), ('Số nguyên', 'ở đây có thể hỏng')],
        titles=['Cánh cửa sắt có hai tấm biển bốn con số, một con mèo đen trên thảm và một chiếc va li ghi chữ i',
                'Bên trái là các mũi tên (1, 0), (0, 1), (−1, 0), bên phải là (1, 0), (1, 1), (−1, 0)',
                'Chìa có hai hàng 1, 1−2i và i, 1−i là tổng của một tấm thực và i lần một tấm thực khác',
                'Hai đường theo t: parabol 1 − 2t + 2t² nằm trên trục, đường thẳng t cắt trục tại 0',
                'Ở nhà và ở nước ngoài nhãn đều là x² + 1, các mảnh ở nhà là x² + 1, ở nước ngoài là x − i và x + i',
                'Các điểm có tọa độ nguyên, chìa tới được một nửa số điểm, xen kẽ như bàn cờ',
                'Các bước của truyện: chiếc va li, hai nửa chìa, hai nửa hỏng, tấm nhãn, biên giới, số nguyên']),
}


def cat(s, x, y):
    """A sitting cat, seen from behind."""
    s.path(f'M{x + 20} {y - 4}C{x + 60} {y + 4} {x + 58} {y - 34} {x + 42} {y - 30}', stroke=INK, width=7, extra='stroke-linecap="round"')
    s.add(f'<ellipse cx="{x}" cy="{y - 26}" rx="25" ry="28" fill="{INK}"/><circle cx="{x}" cy="{y - 62}" r="17" fill="{INK}"/>')
    s.poly([(x - 16, y - 68), (x - 13, y - 90), (x - 2, y - 76)], fill=INK)
    s.poly([(x + 16, y - 68), (x + 13, y - 90), (x + 2, y - 76)], fill=INK)


def door(t, num):
    s = Sheet(700, 360)
    s.rect(110, 14, 480, 310, IRON, INK, 3, r=10, opacity=.45)
    for x in (130, 570):
        for y in (34, 304):
            s.dot(x, y, INK, 5)
    for x, m, name, colour in ((156, LEFT, t['left'], BLUE), (414, RIGHT, t['right'], ORANGE)):
        s.arc(x + 65, 54, 12, 0, 180, INK, 4)
        s.rect(x, 68, 130, 110, BRASS, INK, 2, r=8)
        for i, row in enumerate(m):
            for j, a in enumerate(row):
                s.text(x + 38 + 54 * j, 114 + 42 * i, num(a), size=23, bold=True)
        s.text(x + 65, 206, name, colour, size=17, bold=True)
    s.dot(350, 120, INK, 11)
    s.poly([(344, 124), (356, 124), (361, 156), (339, 156)], fill=INK)
    s.rect(250, 326, 200, 14, ORANGE, INK, r=5, opacity=.6)
    cat(s, 350, 328)
    s.path('M502 258v-14h46v14', stroke=INK, width=5)
    s.rect(466, 258, 118, 80, ORANGE, INK, 2.5, r=9)
    s.line(486, 259, 486, 337, INK, 2)
    s.line(564, 259, 564, 337, INK, 2)
    s.rect(506, 280, 38, 36, SAND, INK, 1.5, r=4)
    s.text(525, 306, 'i', size=24, bold=True, italic=True)
    return s


def beats(t, num):
    s = Sheet(700, 305)
    for x0, m, name, colour in ((175, LEFT, t['left'], BLUE), (525, RIGHT, t['right'], ORANGE)):
        s.text(x0, 20, name, colour, size=18, bold=True)
        p = s.plane(x0, 215, 78, xs=(-2, 2), ys=(-1, 2), names=('', ''), num=num)
        v = (1, 0)
        for k in range(3):
            s.arrow(*p(0, 0), *p(*v), colour if k else INK, 4)
            x, y = p(*v)
            s.text(x + (8 if k == 1 and m == LEFT else 0), y + (-14 if k else 48), t['start'] if k == 0 else f"{t['beat']} {k}", colour if k else INK,
                   at='start' if k == 1 and m == LEFT else 'middle', size=15, bold=True)
            v = use(m, v)
    return s


def halves(t, num):
    s = Sheet(700, 214)
    s.text(118, 30, t['whole'], size=17, bold=True)
    s.matrix(38, 50, [['1', '1 − 2i'], ['i', '1 − i']], w=80, h=52, fill=lambda i, j: (SAND, 1))
    s.text(226, 112, '=', size=26, bold=True)
    for x, m, name, colour in ((258, PLAIN, t['half'][0], BLUE), (506, WITH_I, t['half'][1], ORANGE)):
        s.text(x + 70, 30, name, colour, size=17, bold=True)
        s.matrix(x, 50, [[num(a) for a in row] for row in m], w=70, h=52, fill=lambda i, j, c=colour: (c, .22))
        s.text(x + 70, 196, f"{t['det']} {num(det(m))}", colour, size=16, bold=True)
    s.text(436, 112, '+', size=26, bold=True)
    s.text(474, 112, 'i ·', size=24, bold=True)
    s.text(118, 196, f"{t['det']} −1 − 2i", size=16, bold=True)
    return s


def mixtures(t, num):
    s = Sheet(700, 350)
    p = s.plane(330, 262, 80, xs=(-2, 3), ys=(-1, 3), names=('t', ''), numbers=False, num=num)
    for k in (-2, -1, 1, 2, 3):
        s.text(p(k, 0)[0], p(k, 0)[1] + 20, num(k), GREY, size=14)
        if k > -2:
            s.text(p(0, k)[0] - 10, p(0, k)[1] + 5, num(k), GREY, at='end', size=14)
    curve = [k / 40 for k in range(-30, 73)]
    s.curve([p(v, det(mix(v, PLAIN, WITH_I))) for v in curve if det(mix(v, PLAIN, WITH_I)) <= 2.8], BLUE, 4)
    s.line(*p(-.75, -.75), *p(2.45, 2.45), ORANGE, 4, '10 6')
    s.dot(*p(0, 0), ORANGE, 8)
    s.text(18, 24, t['det_of'], at='start', size=16, bold=True)
    s.text(p(-.7, 2.3)[0] - 12, p(0, 2.3)[1], t['door'], BLUE, at='end', size=16, bold=True)
    s.text(p(2.1, 1.8)[0] + 8, p(0, 1.75)[1] + 10, t['broken'], ORANGE, at='start', size=16, bold=True)
    s.text(p(0, 0)[0] + 42, p(0, -.55)[1], f"t = 0: {t['bad']}", ORANGE, at='start', size=16, bold=True)
    return s


def border(t, num):
    s = Sheet(700, 300)
    s.rect(122, 12, 272, 276, BLUE, BLUE, 1.5, r=12, opacity=.1)
    s.rect(418, 12, 272, 276, ORANGE, ORANGE, 1.5, r=12, opacity=.1)
    s.line(406, 8, 406, 292, INK, 3, '9 7')
    s.text(258, 42, t['home'], BLUE, size=16, bold=True)
    s.text(554, 42, t['abroad'], ORANGE, size=16, bold=True)
    for y, name in ((92, t['label']), (172, t['pieces']), (252, t['lines'])):
        words = name.split(' ')
        if len(words) > 2:
            s.text(14, y - 4, ' '.join(words[:2]), at='start', size=15, bold=True)
            s.text(14, y + 15, ' '.join(words[2:]), at='start', size=15, bold=True)
        else:
            s.text(14, y + 6, name, at='start', size=15, bold=True)
    for x in (258, 554):
        s.rect(x - 90, 66, 180, 50, BRASS, INK, 2, r=7)
        s.text(x, 99, 'x² + 1', size=21, bold=True)
    s.rect(168, 146, 180, 50, BLUE, INK, 1.5, r=7, opacity=.3)
    s.text(258, 179, 'x² + 1', size=21, bold=True)
    for x, w in ((504, 'x − i'), (604, 'x + i')):
        s.rect(x - 43, 146, 86, 50, ORANGE, INK, 1.5, r=7, opacity=.35)
        s.text(x, 179, w, size=21, bold=True)
    s.text(258, 258, t['none'], BLUE, size=17, bold=True)
    s.text(554, 258, 'A: (1, −i)   B: (1 + i, 1)', ORANGE, size=17, bold=True)
    return s


def every_second(t, num):
    s = Sheet(700, 330)
    p = s.plane(210, 165, 46, xs=(-3, 3), ys=(-3, 3), names=('', ''), num=num)
    hit = {use(WHOLE, (a, b)) for a in range(-9, 10) for b in range(-9, 10)}
    for a in range(-3, 4):
        for b in range(-3, 4):
            if (a, b) in hit:
                s.dot(*p(a, b), BLUE, 7)
            else:
                x, y = p(a, b)
                s.rect(x - 5, y - 5, 10, 10, 'white', ORANGE, 2.5)
    s.dot(440, 84, BLUE, 8)
    s.text(460, 90, t['reached'], BLUE, at='start', size=17, bold=True)
    s.rect(434, 118, 12, 12, 'white', ORANGE, 2.5)
    s.text(460, 130, t['missed'], ORANGE, at='start', size=17, bold=True)
    s.matrix(462, 164, [[num(a) for a in row] for row in WHOLE], w=56, h=42, fill=lambda i, j: (SAND, 1))
    s.text(430, 212, 'S =', size=19, bold=True)
    s.text(430, 290, t['frame'], GREY, at='start', size=14)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


PICTURES = [door, beats, halves, mixtures, border, every_second, road]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
