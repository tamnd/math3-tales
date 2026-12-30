from math import cos, exp, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import ASK, HOUSES, LADY, OPEN, H, W, coast, curve, line, shore

TEXT = {
    'en': dict(black='black', white='white', solid=['solid edge: closed,', 'the edge belongs to the set'], rim='edge of O', away='outside', dash=['dashed edge: open,', 'the edge does not belong', 'to the set'], out='open, round everything outside W', rounds=['before the first round: the gap', 'after round 1', 'after round 2', 'after round 3'],
               paints=['round 1: 2 greys', 'round 2: 4 greys', 'round 3: 8 greys', 'round 5: 32 greys'], round='round {}', yes='yes', no='no', lady='the ladybird', room='room',
               shared='the three outlines meet at the arrow', shade='shade', leap='leap', along='along the arrow', houses=HOUSES, everyone='all',
               road_=[('One outline', 'only inside and outside'), ('Normal', 'the promise of room'), ('Halve the gaps', '1/2, then 1/4 and 3/4'), ('The shade', 'the ladybird has 1/3'), ('No edge', 'closures lie inside'), ('Three houses', 'no room, one grey')],
               titles=['A black island in a sea with white land round it, and one dashed outline with the number one half', 'A closed set in an open set, with a new outline between them', 'Four maps with one, two, four and eight outlines',
                       'Four maps with two, four, eight and thirty-two greys', 'Six intervals, each half as long as the one before, round the number one third', 'A ladybird in a small circle between the outlines 1/4 and 3/8',
                       'Three outlines that share a piece of edge, and a graph with a leap', 'Three houses with four loops, and the house of Ben is in each loop', 'Six steps of the tale']),
    'vi': dict(black='đen', white='trắng', solid=['mép liền nét: tập đóng,', 'mép thuộc về tập'], rim='mép của O', away='ở ngoài', dash=['mép nét đứt: tập mở,', 'mép không thuộc về tập'], out='tập mở, bao quanh phần ngoài W', rounds=['trước lượt 1: một khe', 'sau lượt 1', 'sau lượt 2', 'sau lượt 3'],
               paints=['lượt 1: 2 màu', 'lượt 2: 4 màu', 'lượt 3: 8 màu', 'lượt 5: 32 màu'], round='lượt {}', yes='có', no='không', lady='con bọ rùa', room='khoảng trống',
               shared='ba đường viền nhập làm một ở chỗ mũi tên', shade='sắc độ', leap='nhảy', along='dọc theo mũi tên', houses=('Ann', 'Ben', 'Cora'), everyone='cả ba nhà',
               road_=[('Một đường viền', 'chỉ có trong và ngoài'), ('Chuẩn tắc', 'lời hứa còn chỗ'), ('Chia đôi các khe', '1/2, rồi 1/4 và 3/4'), ('Sắc độ', 'bọ rùa có 1/3'), ('Không gợn', 'bao đóng nằm bên trong'), ('Ba ngôi nhà', 'hết chỗ, một màu')],
               titles=['Đảo đen giữa biển, đất trắng bao quanh, và một đường viền nét đứt mang số một phần hai', 'Một tập đóng nằm trong một tập mở, có đường viền mới ở giữa', 'Bốn bản đồ có một, hai, bốn và tám đường viền',
                       'Bốn bản đồ có hai, bốn, tám và ba mươi hai màu xám', 'Sáu đoạn quanh số một phần ba, đoạn sau dài bằng nửa đoạn trước', 'Con bọ rùa trong một vòng tròn nhỏ giữa hai đường viền 1/4 và 3/8',
                       'Ba đường viền dùng chung một đoạn nét, và đồ thị có bước nhảy', 'Ba ngôi nhà với bốn vòng, vòng nào cũng có nhà Ben', 'Sáu bước của câu chuyện']),
}
WET, PAPER = '#dfe9f2', '#fff'


def grey(v):
    k = round(28 + 222 * v)
    return f'#{k:02x}{k:02x}{k:02x}'


class Map:
    """The map with its left top corner at x0, y0 and u units for each centimetre."""

    def __init__(self, s, x0, y0, u):
        self.s, self.x0, self.y0, self.u = s, x0, y0, u

    def at(self, x, y):
        return self.x0 + self.u * x, self.y0 + self.u * (H - y)

    def ring(self, r, fill='none', stroke='none', width=0, dash=''):
        pts = ' '.join(f'{x:.1f},{y:.1f}' for x, y in (self.at(*p) for p in curve(r)))
        self.s.add(f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')

    def base(self, sea=WET):
        self.s.rect(self.x0, self.y0, W * self.u, H * self.u, PAPER)
        self.ring(1, sea, INK, 2.5)

    def island(self):
        self.ring(0, grey(0), grey(0), 1)

    def frame(self):
        self.s.rect(self.x0, self.y0, W * self.u, H * self.u, 'none', INK, 1.5)

    def on(self, r, a):
        """The place of outline r in the direction a (in degrees)."""
        x, y = curve(r, 360)[round(a) % 360]
        return self.at(x, y)


def tag(s, x, y, words, size=16):
    w = 12 + 8.6 * len(words)
    s.rect(x - w / 2, y - 16, w, 23, '#fff', r=5)
    s.text(x, y + 1, words, size=size, bold=True)


def beetle(s, x, y, k=1.0, turn=0):
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})"><circle cx="0" cy="-9" r="5" fill="{INK}"/><ellipse rx="9" ry="10" fill="#c2410c" stroke="{INK}" stroke-width="1.5"/>'
          f'<path d="M0 -10 V10" stroke="{INK}" stroke-width="1.5"/>' + ''.join(f'<circle cx="{a}" cy="{b}" r="1.8" fill="{INK}"/>' for a, b in ((-4.5, -3), (4.5, -3), (-4, 4), (4, 4))) + '</g>')


def sub(s, x, y, low):
    s.text(x, y, 'U', size=21, italic=True, at='end')
    s.text(x + 1, y + 6, low, size=14, at='start')


def first(t, num):
    s = Sheet(700, 330)
    m = Map(s, 14, 12, 21.5)
    m.base()
    m.ring(.5, '#b9cfe0', ORANGE, 3, '7 5')
    m.island()
    m.frame()
    s.text(*m.at(9.3, 6.8), t['black'], '#fff', bold=True)
    s.text(*m.at(17.9, .8), t['white'], bold=True)
    tag(s, *m.on(.5, 262), '1/2')
    x, y = m.at(13.9, 6.8)
    sub(s, x, y, '1/2')
    x, y = m.at(17.7, 6.8)
    sub(s, x, y, '1')
    for y, colour, dash, words in ((60, INK, '', t['solid']), (170, ORANGE, '7 5', t['dash'])):
        s.line(462, y, 512, y, colour, 3, dash)
        for k, w in enumerate(words):
            s.text(462, y + 26 + 20 * k, w, at='start', size=15)
    return s


def blob(cx, cy, rx, ry, wave, n=120):
    return [(cx + rx * cos(a) * (1 + wave * sin(3 * a + 1)), cy + ry * sin(a) * (1 + wave * sin(3 * a + 1))) for a in (2 * pi * k / n for k in range(n + 1))]


def step(t, num):
    s = Sheet(700, 350)
    s.rect(20, 14, 660, 292, '#efe6d6', INK, 1.5)
    whole = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in blob(350, 160, 246, 122, .05))
    s.path(whole + ' Z', WET)
    v, inner, o = blob(350, 160, 160, 80, .06), blob(350, 160, 90, 44, .08), blob(350, 160, 205, 101, .055)
    s.path('M20 14 H680 V306 H20 Z M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in o) + ' Z', '#f1c9a8', opacity=.55, extra='fill-rule="evenodd"')
    s.poly(v, fill='#b9cfe0')
    s.poly(inner, fill=grey(.72))
    for pts, colour, dash in ((blob(350, 160, 246, 122, .05), INK, '7 5'), (v, ORANGE, '7 5'), (o, GREY, '3 5')):
        s.add(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{colour}" stroke-width="3" stroke-dasharray="{dash}"/>')
    s.poly(inner, stroke=INK, width=3)
    s.text(350, 167, 'F', size=22, italic=True, bold=True)
    s.text(474, 167, 'V', size=22, italic=True, bold=True)
    s.text(536, 167, 'W', size=22, italic=True, bold=True)
    s.text(640, 167, 'O', size=22, italic=True, bold=True)
    s.text(24, 334, 'O: ' + t['out'], at='start', size=15)
    s.line(500, 329, 545, 329, GREY, 3, '3 5')
    s.text(553, 334, t['rim'], at='start', size=15)
    return s


def grows(t, num):
    s = Sheet(700, 540)
    spots = {(1, 1): 262, (2, 1): 172, (2, 3): 262, (3, 1): 172, (3, 3): 12, (3, 5): 192, (3, 7): 330}
    for n in range(4):
        x0, y0 = 14 + 342 * (n % 2), 10 + 266 * (n // 2)
        m = Map(s, x0, y0, 16.5)
        m.base()
        for k in range(1, 2 ** n):
            m.ring(k / 2 ** n, stroke=ORANGE if k % 2 else INK, width=2.6 if k % 2 else 1.8, dash='6 4')
        m.island()
        m.frame()
        for k in range(1, 2 ** n, 2):
            tag(s, *m.on(k / 2 ** n, spots[n, k]), f'{k}/{2 ** n}', 14)
        s.text(x0 + 165, y0 + 250, t['rounds'][n], size=15)
    return s


def paints(t, num):
    s = Sheet(700, 540)
    for i, n in enumerate((1, 2, 3, 5)):
        x0, y0 = 14 + 342 * (i % 2), 10 + 266 * (i // 2)
        m = Map(s, x0, y0, 16.5)
        s.rect(x0, y0, W * m.u, H * m.u, PAPER)
        for k in range(2 ** n - 1, 0, -1):
            m.ring(k / 2 ** n, grey(k / 2 ** n))
        for r in (0, 1):  # the two shores
            m.ring(r, stroke=INK if r or n == 1 else GREY, width=1.6)
        m.frame()
        s.text(x0 + 165, y0 + 250, t['paints'][i], size=15)
    return s


def halves(t, num):
    s = Sheet(700, 330)
    x0, long = 100, 560

    def at(v):
        return x0 + long * float(v)
    s.line(at(LADY), 46, at(LADY), 300, ORANGE, 2.5)
    rows = [(None, None, 0, 1), *ASK[:5]]
    for i, (m, inside, lo, hi) in enumerate(rows):
        y = 62 + 46 * i
        if i:
            s.text(14, y + 5, t['round'].format(i), at='start', size=15)
        s.line(at(0), y, at(1), y, PALE, 2)
        s.line(at(lo), y, at(hi), y, BLUE, 9)
        for v in (lo, hi):
            s.line(at(v), y - 9, at(v), y + 9, INK, 2)
        s.text(at(lo) - 7, y - 11, str(lo), at='middle' if i == 0 else 'end', size=14)
        s.text(at(hi) + 7, y - 11, str(hi), at='middle' if i == 0 else 'start', size=14)
        if i:
            s.text(at(1), y - 10, f'{m}: {t["yes"] if inside else t["no"]}', at='end', size=14)
    beetle(s, at(LADY), 34, 1.3)
    s.text(at(LADY) + 22, 34, t['lady'] + ', 1/3', at='start', bold=True, size=15)
    return s


def window(t, num):
    s = Sheet(700, 330)
    s.rect(14, 12, 672, 306, WET)

    def bend(x, y):
        return x + 26 * sin(y / 62) + 9 * sin(y / 23)
    ys = [12 + 306 * k / 90 for k in range(91)]
    s.poly([(bend(510, y), y) for y in ys] + [(686, 318), (686, 12)], fill='#f3e6d2')
    lines = {'1/4': 200, '5/16': 300, '3/8': 510}
    s.poly([(bend(200, y), y) for y in ys] + [(bend(510, y), y) for y in reversed(ys)], fill='#fff')
    for name, x in lines.items():
        pts = ' '.join(f'{bend(x, y):.1f},{y:.1f}' for y in ys)
        s.add(f'<polyline points="{pts}" fill="none" stroke="{GREY if name == "5/16" else ORANGE}" stroke-width="3" stroke-dasharray="8 6"/>')
        tag(s, bend(x, 290), 290, name)
    s.ring(393, 160, 84, 84, BLUE, 3)
    beetle(s, 393, 160, 1.8, 60)
    s.text(393, 208, t['room'], bold=True, size=15)
    x, y = 90, 60
    s.text(x, y, 'U', size=20, italic=True, at='end')
    s.text(x + 1, y + 6, '1/4', size=14, at='start')
    s.text(598, 60, t['away'], size=15, at='middle')
    s.text(596, 86, 'U', size=20, italic=True, at='end')
    s.text(597, 92, '3/8', size=14, at='start')
    s.rect(14, 12, 672, 306, 'none', INK, 1.5)
    return s


def shared(t, num):
    s = Sheet(700, 330)
    m = Map(s, 14, 12, 17)
    m.base(PAPER)
    mid = (line(.5, 0) - shore(0)) / (coast(0) - shore(0))

    def lazy(r, a):
        """Three outlines that run together near the direction 0."""
        near = exp(-(((a + pi) % (2 * pi) - pi) / .32) ** 4)
        own = (line(r, a) - shore(a)) / (coast(a) - shore(a))
        return shore(a) + (coast(a) - shore(a)) * (near * mid + (1 - near) * own)
    turns = [2 * pi * k / 180 for k in range(180)]
    for r in (.75, .5, .25):
        pts = [m.at(9.6 + lazy(r, a) * cos(a), 7 + lazy(r, a) * sin(a)) for a in turns]
        s.poly(pts, fill=grey(r - .06))
        s.add('<polygon points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="none" stroke="{ORANGE}" stroke-width="2.6" stroke-dasharray="7 5"/>')
    m.island()
    m.frame()
    for r, a, name in ((.25, 285, '1/4'), (.5, 100, '1/2'), (.75, 258, '3/4')):
        d = lazy(r, a * pi / 180)
        tag(s, *m.at(9.6 + d * cos(a * pi / 180), 7 + d * sin(a * pi / 180)), name, 14)
    edge, end = lazy(.5, 0), coast(0)
    s.arrow(*m.at(9.6, 7), *m.at(9.6 + end + .8, 7), BLUE, 3)
    s.text(184, 288, t['shared'], size=15)
    x0, y0, high, u = 420, 250, 200, 25

    def ex(d):
        return x0 + u * d
    for v, name in ((0, '0'), (.25, '1/4'), (.75, '3/4'), (1, '1')):
        s.line(x0, y0 - high * v, 686, y0 - high * v, PALE, 1)
        s.text(x0 - 8, y0 - high * v + 5, name, at='end', size=14)
    s.line(x0, y0, x0, y0 - high - 8, GREY, 1.5)
    s.text(x0 + 4, y0 - high - 14, t['shade'], at='start', size=15)
    s.curve([(ex(0), y0), (ex(shore(0)), y0), (ex(edge), y0 - .25 * high)], BLUE, 3.5)
    s.curve([(ex(edge), y0 - .75 * high), (ex(end), y0 - high), (ex(end + .8), y0 - high)], BLUE, 3.5)
    s.line(ex(edge), y0 - .25 * high, ex(edge), y0 - .75 * high, ORANGE, 2.5, '3 5')
    s.text(ex(edge) + 10, y0 - .45 * high, t['leap'], at='start', bold=True, size=15)
    s.text(552, 288, t['along'], size=15)
    return s


def street(t, num):
    s = Sheet(700, 270)
    xs = (170, 350, 530)
    s.rect(60, 16, 580, 226, 'none', BLUE, 3, r=60)
    for a, b, colour, y, h in ((96, 440, ORANGE, 42, 164), (260, 604, '#4d7c5a', 52, 164)):
        s.add(f'<rect x="{a}" y="{y}" width="{b - a}" height="{h}" rx="56" fill="none" stroke="{colour}" stroke-width="3" stroke-dasharray="9 6"/>')
    s.ring(350, 134, 62, 62, INK, 3, '9 6')
    for x, name in zip(xs, t['houses'], strict=True):
        s.poly([(x - 24, 128), (x, 104), (x + 24, 128)], fill='#b45309', stroke=INK, width=2)
        s.rect(x - 19, 128, 38, 30, '#f5f0e6', INK, 2)
        s.rect(x - 5, 140, 10, 18, INK)
        s.text(x, 178, name, bold=True, size=16)
    assert len([p for p in OPEN if p]) == 4
    s.text(640, 262, t['everyone'], at='end', size=15)
    return s


def road(t, num):
    s = Sheet(700, 208)
    s.road(t['road_'])
    return s


def draw(lang, t, num):
    for n, picture in enumerate((first, step, grows, paints, halves, window, shared, street, road), 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
