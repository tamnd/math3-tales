"""The eight pictures of G1 3.2: six ice creams, a dot in a square, two strips, a pond of bricks, a small product, a shadow, and the tubs."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import ANT, LADYBIRD, bricks

WAFER, RED = '#d9a55c', '#b5383a'
SCOOPS = ('#f3e3b3', '#e58a94', '#7a4a2b')
TEXT = {
    'en': dict(
        flavours=['vanilla', 'strawberry', 'chocolate'], cones=['pointed cone', 'cup'], ant='ant', bird='ladybird', dot='(0.35, 0.65)', far=['0.35', '0.65'],
        up='ant in U, ladybird anywhere', across='ladybird in V, ant anywhere', both='U × V', square='X × Y',
        first='first, one square', then='then smaller and smaller', empty='empty', corner='one corner', strip='one strip', other='the other strip', union='two strips', all='everything', yes='a rectangle', no='not a rectangle',
        shadow='the shadow', gone='0 is missing', curve='xy = 1', tub='tub', lever='the lever is at 0.3', wish='wish: less than', ok='content', bad='refuses', more='and so on', zero='0 degrees',
        road=[('Pairs', '3 × 2 = 6'), ('Two shadows', 'both continuous'), ('Bricks', 'where strips cross'), ('Each eye', 'one coordinate'),
              ('Endless tubs', 'a few wishes only'), ('Next', 'east joins west')],
        titles=['A table with three flavours above and two kinds of cone at the side, with an ice cream in each of the six places',
                'A square with one dot, and two dashed lines from the dot to the place of the ant below and of the ladybird at the side',
                'An upright strip and a level strip in a square, which cross in a blue rectangle with dashed edges',
                'A round pond with one large square brick, and the same pond with many smaller bricks in the gaps',
                'Six little squares of four pairs each, with the open set of each in blue',
                'The two branches of the curve xy = 1, and below them their shadow, a line with a hole at 0',
                'A row of tubs with the band of temperatures that Oliver allows in each, and a line at 0.3 that leaves the bands at tub 4',
                'Six steps: pairs, two shadows, bricks, each eye, endless tubs, and the question of the next tale']),
    'vi': dict(
        flavours=['va ni', 'dâu', 'sô cô la'], cones=['ốc quế nhọn', 'ốc quế hình cốc'], ant='kiến', bird='bọ rùa', dot='(0,35; 0,65)', far=['0,35', '0,65'],
        up='kiến ở trong U, bọ rùa ở đâu cũng được', across='bọ rùa ở trong V, kiến ở đâu cũng được', both='U × V', square='X × Y',
        first='đầu tiên, một viên vuông', then='rồi nhỏ dần, nhỏ dần', empty='tập rỗng', corner='một góc', strip='một dải', other='dải kia', union='gộp hai dải', all='cả thế giới', yes='hình chữ nhật', no='không phải hình chữ nhật',
        shadow='cái bóng', gone='thiếu điểm 0', curve='xy = 1', tub='thùng', lever='cần gạt ở 0,3', wish='ước: chưa đến', ok='vừa ý', bad='phản đối', more='cứ thế mãi', zero='0 độ',
        road=[('Từng cặp', '3 × 2 = 6'), ('Hai cái bóng', 'đều liên tục'), ('Viên gạch', 'chỗ hai dải gặp nhau'), ('Mỗi mắt một con', 'xét từng tọa độ'),
              ('Vô số thùng', 'chỉ vài điều ước'), ('Tiếp theo', 'đông liền với tây')],
        titles=['Một bảng có ba vị kem ở trên, hai kiểu ốc quế ở bên cạnh, và một phần kem ở mỗi ô trong sáu ô',
                'Hình vuông có một điểm, hai đường nét đứt từ điểm ấy xuống chỗ của kiến ở dưới và sang chỗ của bọ rùa ở bên cạnh',
                'Một dải đứng và một dải ngang trong hình vuông, gặp nhau ở một hình chữ nhật màu xanh có cạnh nét đứt',
                'Một cái ao tròn với một viên gạch vuông lớn, và cũng cái ao ấy với nhiều viên gạch nhỏ hơn trong các khe',
                'Sáu hình vuông nhỏ, mỗi hình có bốn cặp, tập mở được tô màu xanh',
                'Hai nhánh của đường cong xy = 1, ở dưới là cái bóng của chúng, một trục số bị thủng ở 0',
                'Một dãy thùng, mỗi thùng có khoảng nhiệt độ mà Oliver cho phép, và một đường ở 0,3 ra khỏi các khoảng ấy ở thùng 4',
                'Sáu bước: từng cặp, hai cái bóng, viên gạch, mỗi mắt một con, vô số thùng, và câu hỏi của truyện sau']),
}


def cream(s, x, y, colour, pointed, scoop=True):
    if scoop:
        s.dot(x, y - 14, colour, 17)
        s.ring(x, y - 14, 17, colour=INK, width=1.4, dash='')
        s.arc(x, y - 14, 11, 100, 160, '#fff', 2)
    if pointed:
        s.poly([(x - 18, y - 4), (x + 18, y - 4), (x, y + 38)], WAFER, INK, 1.4)
        s.line(x - 9, y - 4, x + 5, y + 26, '#9c6b2c', 1)
        s.line(x + 9, y - 4, x - 5, y + 26, '#9c6b2c', 1)
    else:
        s.poly([(x - 19, y - 4), (x + 19, y - 4), (x + 13, y + 32), (x - 13, y + 32)], WAFER, INK, 1.4)
        s.line(x - 17, y + 9, x + 17, y + 9, '#9c6b2c', 1)


def ant(s, x, y, colour=INK):
    for dx in (-7, 0, 7):
        s.add(f'<ellipse cx="{x+dx}" cy="{y}" rx="4.6" ry="3.8" fill="{colour}"/>')
        s.line(x + dx, y + 2, x + dx - 2, y + 8, colour, 1.2)
    s.line(x + 10, y - 3, x + 15, y - 9, colour, 1.2)


def ladybird(s, x, y):
    s.dot(x, y - 9, INK, 5)
    s.dot(x, y, RED, 9)
    s.line(x, y - 9, x, y + 9, INK, 1.2)
    for dx, dy in ((-4, -2), (4, -2), (-4, 4), (4, 4)):
        s.dot(x + dx, y + dy, INK, 1.7)


def dashed(s, x, y, w, h, colour=BLUE, opacity=.2):
    s.rect(x, y, w, h, colour, None, opacity=opacity)
    s.path(f'M{x} {y}h{w}v{h}h{-w}z', stroke=colour, width=2, extra='stroke-dasharray="7 5"')


def draw(lang, t, num):
    # 1 six ice creams
    s = Sheet(700, 300)
    xs, ys = (280, 420, 560), (118, 220)
    for x, name, colour in zip(xs, t['flavours'], SCOOPS, strict=True):
        s.dot(x, 38, colour, 13)
        s.ring(x, 38, 13, colour=INK, width=1.2, dash='')
        s.text(x, 72, name)
    for y, name, pointed in zip(ys, t['cones'], (True, False), strict=True):
        cream(s, 62, y + 4, None, pointed, scoop=False)
        s.text(92, y + 22, name, at='start')
        for x, colour in zip(xs, SCOOPS, strict=True):
            s.rect(x - 62, y - 32, 124, 90, SAND, GREY, 1, 6)
            cream(s, x, y + 4, colour, pointed)
    s.save('01', lang, t['titles'][0])

    # 2 the ant and the ladybird
    s = Sheet(700, 356)
    x0, y0, w = 240, 300, 260
    s.rect(x0, y0 - w, w, w, SAND, GREY, 1.2)
    x, y = x0 + w * ANT, y0 - w * LADYBIRD
    s.line(x0, y0, x0 + w, y0, INK, 4)
    s.line(x0, y0, x0, y0 - w, INK, 4)
    s.line(x, y, x, y0, BLUE, 2, '6 5')
    s.line(x, y, x0, y, BLUE, 2, '6 5')
    s.dot(x, y, BLUE, 9)
    s.text(x + 16, y - 10, t['dot'], at='start', bold=True)
    ant(s, x, y0 - 12)
    ladybird(s, x0, y)
    s.text(x, y0 + 24, t['far'][0])
    s.text(x, y0 + 46, t['ant'], bold=True)
    s.text(x0 - 18, y - 6, t['far'][1], at='end')
    s.text(x0 - 18, y + 16, t['bird'], at='end', bold=True)
    s.text(x0 - 8, y0 + 24, '0')
    s.text(x0 + w, y0 + 24, '1')
    s.text(x0 - 18, y0 - w + 6, '1', at='end')
    s.save('02', lang, t['titles'][1])

    # 3 two strips
    s = Sheet(700, 380)
    x0, y0, w = 250, 318, 250
    s.rect(x0, y0 - w, w, w, '#fff', GREY, 1.5)
    ux, uw, vy, vh = x0 + 95, 90, y0 - 170, 70
    s.rect(ux, y0 - w, uw, w, ORANGE, None, opacity=.16)
    s.rect(x0, vy, w, vh, '#3f7a4d', None, opacity=.16)
    dashed(s, ux, vy, uw, vh, opacity=.35)
    for x in (ux, ux + uw):
        s.line(x, y0 - w, x, vy, ORANGE, 1.6, '7 5')
        s.line(x, vy + vh, x, y0, ORANGE, 1.6, '7 5')
    for y in (vy, vy + vh):
        s.line(x0, y, ux, y, '#3f7a4d', 1.6, '7 5')
        s.line(ux + uw, y, x0 + w, y, '#3f7a4d', 1.6, '7 5')
    s.line(ux, y0, ux + uw, y0, ORANGE, 6)
    s.line(x0, vy, x0, vy + vh, '#3f7a4d', 6)
    s.text(ux + uw / 2, vy + vh / 2 + 6, t['both'], bold=True, size=18)
    s.text(ux + uw / 2, y0 + 26, 'U', bold=True)
    s.text(x0 - 18, vy + vh / 2 + 6, 'V', bold=True)
    s.text(x0 + w - 8, y0 + 26, 'X')
    s.text(x0 - 18, y0 - w + 12, 'Y')
    s.text(ux + uw / 2, 50, t['up'], size=15)
    words = t['across'].split(', ')
    for i, part in enumerate(words):
        s.text(x0 + w + 14, vy + vh / 2 - 4 + 21 * i, part + (',' if i == 0 else ''), at='start', size=15)
    s.save('03', lang, t['titles'][2])

    # 4 the pond
    s = Sheet(700, 340)
    r = 138
    for cx, levels, words in ((180, 1, t['first']), (520, 7, t['then'])):
        s.dot(cx, 160, '#dcebf5', r)
        for x, y, side in bricks(levels):
            s.rect(cx + r * x, 160 + r * y, r * side, r * side, '#e8c9a0', '#9c6b2c', .4 if side < .1 else 1)
        s.ring(cx, 160, r, colour=BLUE, width=2.2, dash='7 5')
        s.text(cx, 330, words, bold=True)
    s.save('04', lang, t['titles'][3])

    # 5 the small product
    s = Sheet(700, 208)
    sets = [set(), {(0, 0)}, {(0, 0), (0, 1)}, {(0, 0), (1, 0)}, {(0, 0), (0, 1), (1, 0)}, {(0, 0), (0, 1), (1, 0), (1, 1)}]
    for k, u in enumerate(sets):
        x0 = 30 + k * 113
        for i in (0, 1):
            for j in (0, 1):
                on = (i, j) in u
                s.rect(x0 + 40 * i, 72 - 40 * j, 36, 36, BLUE if on else '#fff', BLUE if on else GREY, 1.5, 5, .3 if on else 1)
                s.text(x0 + 40 * i + 18, 95 - 40 * j, 'ab'[i] + 'ab'[j], size=14, bold=on)
        words = t[('empty', 'corner', 'strip', 'other', 'union', 'all')[k]]
        s.text(x0 + 38, 136, words, size=15)
        if k == 4:
            for i, part in enumerate(split(t['no'])):
                s.text(x0 + 38, 160 + 20 * i, part, size=15, bold=True, colour=RED)
    s.save('05', lang, t['titles'][4])

    # 6 the hyperbola and its shadow
    s = Sheet(700, 392)
    cx, cy, u = 330, 168, 42

    def px(x):
        return cx + u * x
    s.arrow(px(-6.5), cy, px(6.8), cy, GREY, 1.6, head=9)
    s.arrow(cx, cy + 158, cx, 8, GREY, 1.6, head=9)
    s.text(px(6.8), cy + 24, 'x')
    s.text(cx - 14, 22, 'y')
    for sign in (1, -1):
        s.curve([(px(sign * x / 100), cy - sign * u * 100 / x) for x in [*range(28, 100, 2), *range(100, 620, 10)]], ORANGE, 3)
    s.text(px(1.6), cy - 58, t['curve'], at='start', bold=True)
    for x in (.5, 1, 2, 4, -.5, -1, -2, -4):
        s.line(px(x), cy - u / x, px(x), 352, BLUE, 1.2, '3 5')
    s.line(px(-6.3), 352, px(6.3), 352, BLUE, 6)
    s.add(f'<circle cx="{cx}" cy="352" r="8" fill="#fff" stroke="{BLUE}" stroke-width="3"/>')
    s.text(px(6.5), 357, t['shadow'], at='start', bold=True, size=15)
    s.text(cx, 384, t['gone'], bold=True)
    s.save('06', lang, t['titles'][5])

    # 7 the endless order
    s = Sheet(700, 446)
    y0, unit = 210, 155

    def py(v):
        return y0 - unit * v
    s.line(60, y0, 664, y0, GREY, 1.5)
    s.text(52, y0 + 5, '0', at='end')
    s.text(52, py(1) + 5, '1', at='end')
    s.text(52, py(-1) + 5, '−1', at='end')
    for n in range(1, 8):
        x = 100 + (n - 1) * 76
        good = .3 < 1 / n
        colour = '#3f7a4d' if good else RED
        dashed(s, x - 25, py(1 / n), 50, 2 * unit / n, colour, .16)
        s.dot(x, py(.3), colour, 3.5)
        s.text(x, 398, f"{t['tub']} {n}", size=15 if lang == 'en' else 14, bold=True)
        s.text(x, 418, '< 1' if n == 1 else f'< 1/{n}', size=15)
        s.text(x, 440, t['ok'] if good else t['bad'], size=14, colour=colour)
    s.text(636, 398, '· · ·')
    s.line(60, py(.3), 664, py(.3), INK, 1.6, '10 4')
    s.text(664, py(.3) - 10, t['lever'], at='end', bold=True)
    s.save('07', lang, t['titles'][6])

    s = Sheet(700, 220)
    s.road(t['road'])
    s.save('08', lang, t['titles'][7])


def split(words):
    """Two lines of nearly the same length."""
    parts = words.split(' ')
    k = min(range(1, len(parts)), key=lambda i: abs(len(' '.join(parts[:i])) - len(' '.join(parts[i:]))))
    return [' '.join(parts[:k]), ' '.join(parts[k:])]


both(draw, TEXT)
