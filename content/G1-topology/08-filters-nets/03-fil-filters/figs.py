"""The seven pictures of G1 8.3, drawn from the ant, the three stones, the house and the machine in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ANT, JUMPER, ROOMS, SHEETS, STONES, built, limits

RED = '#b3261e'
TEXT = {
    'en': dict(
        ant='the ant', sugar='sugar', rows=['from 0 to 1', 'ring round 0', 'without the ends', 'only 0', 'even seconds'], yes='kept', no='not kept',
        left='all sets that contain a and b', right='two stones or more', kept='kept', lost='missing', empty='empty',
        shapes=['a square', 'a disc with a cut', 'p on the edge'],
        house=['all sets that contain a', 'all sets that contain b', 'only the whole house'], goal='a limit', nogoal='no limit',
        steps=['a kept sheet', 'ring round 0', 'the overlap'], x='input x', y='result 1/x', beyond='inputs beyond 10', small='from 0 to 1/10',
        road=[('A frame', 'inside in the end?'), ('Three rules', 'without the empty sheet'), ('A few sheets', 'a filter base'),
              ('A place p', 'each neighbourhood kept'), ('A finer filter', 'cluster point'), ('A stencil', 'one rule for all limits')],
        titles=['A line from below 0 to 1 with the places of the ant. Below it five sets: the first three are kept, the last two are not',
                'The eight sets of three stones, twice. Left: the sets a, b and a, b, c are kept. Right: four sets are kept, and the sets a, b and c are missing',
                'Three shapes with a dashed ring round p: a square, a disc with a cut, and a shape with p on its edge',
                'Three times the house with the rooms a, b, c, one inside the other. Orange rooms: all three, then b and c, then only c',
                'Three lines from 0 to 1: a sheet with two parts, a ring round 0, and their overlap near 0',
                'The curve 1/x. The inputs beyond 10 are marked, and their results lie in the strip between 0 and 1/10',
                'Six steps: a frame, three rules, a few sheets, a place p, a finer filter, a stencil']),
    'vi': dict(
        ant='con kiến', sugar='đường', rows=['từ 0 đến 1', 'vòng quanh 0', 'bỏ hai đầu', 'chỉ có 0', 'giây chẵn'], yes='giữ', no='không giữ',
        left='mọi tập chứa a và b', right='từ hai viên trở lên', kept='giữ', lost='bị thiếu', empty='trống',
        shapes=['hình vuông', 'hình tròn có vết cắt', 'p nằm trên mép'],
        house=['mọi tập chứa a', 'mọi tập chứa b', 'chỉ cả ngôi nhà'], goal='giới hạn', nogoal='không phải giới hạn',
        steps=['tờ được giữ', 'vòng quanh 0', 'phần chung'], x='đầu vào x', y='kết quả 1/x', beyond='đầu vào lớn hơn 10', small='từ 0 đến 1/10',
        road=[('Một cái khung', 'có ở hẳn bên trong?'), ('Ba luật', 'không giữ tờ trống'), ('Vài tờ giấy', 'cơ sở bộ lọc'),
              ('Một điểm p', 'giữ mọi lân cận'), ('Mịn hơn', 'điểm tụ'), ('Khuôn tô', 'một luật cho mọi giới hạn')],
        titles=['Một đường thẳng từ dưới 0 đến 1 với các chỗ của con kiến. Bên dưới là năm tập: ba tập đầu được giữ, hai tập cuối thì không',
                'Tám tập hợp của ba viên đá, vẽ hai lần. Bên trái giữ a, b và a, b, c. Bên phải giữ bốn tập, và thiếu các tập a, b, c',
                'Ba hình có vòng nét đứt quanh p: hình vuông, hình tròn có vết cắt, và một hình có p nằm trên mép',
                'Ba lần ngôi nhà có các phòng a, b, c lồng nhau. Phòng tô cam: cả ba, rồi b và c, rồi chỉ c',
                'Ba đường thẳng từ 0 đến 1: một tờ gồm hai phần, một vòng quanh 0, và phần chung của chúng gần 0',
                'Đường cong 1/x. Các đầu vào lớn hơn 10 được đánh dấu, và kết quả của chúng nằm trong dải giữa 0 và 1/10',
                'Sáu bước: một cái khung, ba luật, vài tờ giấy, một điểm p, mịn hơn, khuôn tô']),
}
DASH = 'stroke-dasharray="6 5"'


def band(s, x1, x2, y, colour, solid):
    """A set on a line: its ends are dashed when they do not belong to it, solid when they do."""
    s.rect(x1, y - 13, x2 - x1, 26, colour, opacity=.25)
    for x in (x1, x2):
        s.line(x, y - 15, x, y + 15, colour, 3, dash='' if solid else '5 4')


def axis(s, x0, u, y, marks, low=-.13):
    s.line(x0 + low * u, y, x0 + 1.05 * u, y, INK, 2)
    for x, words in marks:
        s.line(x0 + x * u, y - 6, x0 + x * u, y + 6, INK, 2)
        s.text(x0 + x * u, y - 20, words, size=14)


def frames(t, num):
    s, x0, u = Sheet(700, 372), 200, 376
    axis(s, x0, u, 62, ((-.1, '−1/10'), (0, '0'), (.1, '1/10'), (.25, '1/4'), (.5, '1/2'), (1, '1')))
    for x in ANT[:9]:
        s.dot(x0 + float(x) * u, 62, ORANGE, 5)
    s.text(14, 67, t['ant'], at='start', size=15, bold=True)
    s.text(x0, 20, t['sugar'], size=14)
    for k, words in enumerate(t['rows']):
        y, good = 116 + k * 54, k < 3
        colour = BLUE if good else RED
        s.text(14, y + 5, words, at='start', size=15)
        s.line(x0 - .13 * u, y, x0 + 1.05 * u, y, PALE, 2)
        if k < 3:
            a, b = ((0, 1), (-.1, .1), (0, .1))[k]
            band(s, x0 + a * u, x0 + b * u, y, colour, k == 0)
        elif k == 3:
            s.line(x0, y - 15, x0, y + 15, colour, 4)
        else:
            for x in ANT[:9:2]:
                s.line(x0 + float(x) * u, y - 15, x0 + float(x) * u, y + 15, colour, 4)
        s.text(686, y + 5, t['yes' if good else 'no'], colour, 'end', 14, True)
    return s


def stones(t, num):
    s = Sheet(700, 372)
    for k, kept in enumerate((built(frozenset('ab')), {a for a in SHEETS if len(a) >= 2})):
        x0, at = 175 + k * 350, {}
        for a in SHEETS:
            line = [b for b in SHEETS if len(b) == len(a)]
            at[a] = (x0 + (line.index(a) - (len(line) - 1) / 2) * 106, 336 - len(a) * 84)
        for a, (x1, y1) in at.items():
            for b, (x2, y2) in at.items():
                if b > a and len(b) == len(a) + 1:
                    s.line(x1, y1 - 17, x2, y2 + 17, PALE, 2)
        for a, (x, y) in at.items():
            hot, gone = a in kept, k == 1 and len(a) == 1
            s.rect(x - 42, y - 17, 84, 34, BLUE if hot else SAND, RED if gone else INK, 3.5 if gone else 1.5, 7)
            s.text(x, y + 5, '{' + ', '.join(sorted(a)) + '}' if a else t['empty'], '#fff' if hot else INK, bold=hot)
        s.text(x0, 28, t['right' if k else 'left'], size=17, bold=True)
        s.rect(x0 - 30, 44, 18, 18, BLUE, INK, 1.2, 4)
        s.text(x0 - 6, 58, t['kept'], at='start', size=15)
        if k:
            s.text(x0 + 58, at[frozenset('b')][1] + 40, t['lost'], RED, 'start', 15, True)
    return s


def shapes(t, num):
    s = Sheet(700, 270)
    for k, words in enumerate(t['shapes']):
        x, y, good = 125 + k * 225, 122, k < 2
        colour = BLUE if good else RED
        if k == 0:
            s.rect(x - 78, y - 78, 156, 156, colour, opacity=.18)
            s.rect(x - 78, y - 78, 156, 156, 'none', colour, 3)
        elif k == 1:
            s.path(f'M{x + 84} {y}A84 84 0 1 0 {x + 83.8} {y + 5}L{x + 46} {y + 5}L{x + 46} {y}Z', colour, opacity=.18)
            s.path(f'M{x + 84} {y}A84 84 0 1 0 {x + 83.6} {y + 7}L{x + 46} {y + 7}L{x + 46} {y}Z', stroke=colour, width=3)
        else:
            s.rect(x, y - 78, 90, 156, colour, opacity=.18)
            s.rect(x, y - 78, 90, 156, 'none', colour, 3)
        s.ring(x, y, 34, 34, ORANGE, 3, '6 5')
        s.dot(x, y, INK, 5)
        s.text(x - 12, y + 6, 'p', at='end', size=17, bold=True, italic=True)
        s.text(x + (45 if k == 2 else 0), 230, words, size=15)
        s.text(x + (45 if k == 2 else 0), 252, t['yes' if good else 'no'], colour, size=15, bold=True)
    return s


def house(t, num):
    s = Sheet(700, 306)
    base = (frozenset('a'), frozenset('b'), frozenset('abc'))
    for k, words in enumerate(t['house']):
        x, goal = 122 + k * 228, limits(built(base[k]))
        s.text(x, 26, words, size=15, bold=True)
        # the outer room first, then the room inside it, then the innermost room
        for p, w, h in (('c', 200, 204), ('b', 146, 140), ('a', 86, 70)):
            s.rect(x - w / 2, 246 - h, w, h, '#fff')
            s.rect(x - w / 2, 246 - h, w, h, ORANGE if p in goal else SAND, opacity=.75)
            s.path(f'M{x - w / 2} {246 - h}h{w}v{h}h{-w}z', stroke=INK, width=2.2, extra=DASH if p != 'c' else '')
            s.text(x, 246 - h + 24, p, size=18, bold=True, italic=True)
    assert len(ROOMS) == 4 and len(STONES) == 3
    for x, colour, words in ((210, ORANGE, t['goal']), (380, SAND, t['nogoal'])):
        s.rect(x, 270, 20, 20, '#fff')
        s.rect(x, 270, 20, 20, colour, INK, 1.2, 3, .75)
        s.text(x + 30, 285, words, at='start', size=15)
    return s


def finer(t, num):
    s, x0, u = Sheet(700, 268), 230, 400
    for k, words in enumerate(t['steps']):
        y = 62 + k * 80
        axis(s, x0, u, y, ((0, '0'), (.25, '1/4'), (.5, '1/2'), (1, '1')) if k == 0 else ())
        s.text(14, y + 5, words, at='start', size=15, bold=k == 2)
        if k == 0:
            band(s, x0, x0 + .2 * u, y, BLUE, False)
            band(s, x0 + .95 * u, x0 + 1.04 * u, y, BLUE, False)
        elif k == 1:
            band(s, x0 - .1 * u, x0 + .1 * u, y, ORANGE, False)
        else:
            band(s, x0, x0 + .1 * u, y, BLUE, False)
            s.rect(x0, y - 13, .1 * u, 26, ORANGE, opacity=.3)
        for x in sorted(set(JUMPER))[-9:]:
            s.dot(x0 + float(x) * u, y, INK, 4)
    return s


def machine(t, num):
    s, x0, y0, ux, uy = Sheet(700, 330), 92, 280, 14, 620
    s.rect(x0 + 10 * ux, y0 - 9, 30 * ux, 18, BLUE, opacity=.35)
    s.rect(x0, y0 - .1 * uy, 40 * ux, .1 * uy, ORANGE, opacity=.2)
    s.line(x0, y0 - .1 * uy, x0 + 40 * ux, y0 - .1 * uy, ORANGE, 2.5, '7 6')
    s.arrow(x0, y0, x0 + 41.5 * ux, y0, INK, 2)
    s.arrow(x0, y0, x0, 24, INK, 2)
    s.curve([(x0 + x / 4 * ux, y0 - 4 / x * uy) for x in range(10, 161)], INK, 3)
    s.line(x0 + 10 * ux, y0, x0 + 10 * ux, y0 - .1 * uy, GREY, 2, '4 4')
    s.dot(x0 + 10 * ux, y0 - .1 * uy, INK, 5)
    for x in (10, 20, 30, 40):
        s.text(x0 + x * ux, y0 + 26, x, size=14)
    for y, words in ((0, '0'), (.1, '1/10'), (.2, '1/5'), (.4, '2/5')):
        s.text(x0 - 10, y0 - y * uy + 5, words, at='end', size=14)
    s.text(x0 + 25 * ux, y0 - .1 * uy - 12, t['small'], size=15, bold=True)
    s.text(x0 + 25 * ux, y0 + 44, t['beyond'], BLUE, size=15, bold=True)
    s.text(x0 + 58, 34, t['y'], at='start', size=15)
    s.text(x0 + 42 * ux, y0 + 44, t['x'], at='end', size=15)
    return s


def draw(lang, t, num):
    road = Sheet(700, 215)
    road.road(t['road'], w=206)
    pictures = (frames, stones, shapes, house, finer, machine, lambda t, num: road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
