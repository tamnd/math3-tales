"""The seven pictures of G1 6.3: six o'clock, the road and the canal, the nearer side, the two folds, the two foremen, the queue, and the four ways up."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import HOUSES, SMITHS, STARS, U_CUT, V_CUT, WIDTH, U, V, reserve, to_canal, to_road

TEXT = {
    'en': dict(
        night='the night: up to 6, without 6', day='the day: from 6 on', hour='o’clock', around='an open district around the day', takes='a piece of the night',
        road='the road, y = 0', canal='the canal, y = 1/x', overlap='here the strips overlap', miles='miles', near_canal='nearer to the canal: V', near_road='nearer to the road: U', border='the border',
        all_smiths='the smiths, a closed set', common='the common part', before='before the cuts', after='after the cuts', turn='turn', smiths='smiths', stars='astronomers', counter='counter',
        gate='A fence between any two closed sets: normal',
        ways=[('a ruler', 'each house joins', 'the nearer side'), ('compact, Hausdorff', 'fold twice,', 'finitely many'), ('regular, Lindelöf', 'take turns', 'with the shears'), ('well-ordered queue', 'look towards', 'the counter')],
        titles=['A time line: the night ends before 6 with a dashed edge, the day begins at 6 with a solid edge, and an open district around the day begins a little before 6',
                'The road along the bottom and the canal that comes down to it, each with a strip of the same width. The strips overlap from mile 12.5 on',
                'The road and the canal with the border half way between them. At mile 10 the house at 0.02 is on the side of the road and the house at 0.07 on the side of the canal',
                'Left: a closed set of smiths covered by three dashed districts. Right: three dashed districts around y, with their common part filled',
                'Two rows of intervals on a street: above four districts that overlap, below the four pieces that are left, with gaps between them',
                'A queue behind a counter: the numbers 1 to 7, three dots, then ω and three more. Smiths stand at 3 and ω + 2, astronomers at 5 and ω, and each has claimed a stretch that ends at him',
                'Four stairs with the names of the four sorts of towns lead to one gate with the word normal']),
    'vi': dict(
        night='đêm: đến 6 giờ, không tính 6 giờ', day='ngày: từ 6 giờ trở đi', hour='giờ', around='một khu mở chứa trọn ngày', takes='lấn sang đêm',
        road='con đường, y = 0', canal='con kênh, y = 1/x', overlap='ở đây hai dải chồng lên nhau', miles='dặm', near_canal='gần kênh hơn: V', near_road='gần đường hơn: U', border='ranh giới',
        all_smiths='các ông thợ rèn, một tập đóng', common='phần chung', before='trước khi cắt', after='sau khi cắt', turn='lượt', smiths='thợ rèn', stars='nhà thiên văn', counter='quầy',
        gate='Hàng rào giữa hai tập đóng bất kỳ: chuẩn tắc',
        ways=[('có thước đo', 'mỗi nhà về', 'phía gần hơn'), ('compact, Hausdorff', 'gập hai lượt,', 'hữu hạn khu'), ('chính quy, Lindelöf', 'thay phiên nhau', 'cầm kéo'), ('sắp thứ tự tốt', 'cùng nhìn', 'về phía quầy')],
        titles=['Trục thời gian: đêm hết trước 6 giờ với viền nét đứt, ngày bắt đầu lúc 6 giờ với viền nét liền, khu mở chứa ngày bắt đầu trước 6 giờ một chút',
                'Con đường ở dưới và con kênh hạ dần về phía đường, mỗi bên một dải cùng bề rộng. Từ dặm 12,5 hai dải chồng lên nhau',
                'Con đường, con kênh và ranh giới ở giữa. Ở dặm 10, nhà ở độ cao 0,02 thuộc phía con đường, nhà ở độ cao 0,07 thuộc phía con kênh',
                'Bên trái: tập đóng các ông thợ rèn được ba khu nét đứt phủ hết. Bên phải: ba khu nét đứt quanh y, phần chung được tô màu',
                'Hai hàng khoảng trên một con phố: ở trên bốn khu chồng lên nhau, ở dưới bốn mảnh còn lại, giữa chúng có khe hở',
                'Hàng người trước quầy: các số 1 đến 7, ba dấu chấm, rồi ω và ba người nữa. Thợ rèn ở chỗ 3 và ω + 2, nhà thiên văn ở chỗ 5 và ω, mỗi người giữ một đoạn dừng lại ở mình',
                'Bốn bậc thang mang tên bốn loại thành phố dẫn lên một chiếc cổng có chữ chuẩn tắc']),
}
OPEN = 'stroke-dasharray="7 6"'


def band(s, x1, x2, y, h, colour, opacity=.18, left='open', right='open'):
    """An interval as a band. An open end is dashed, a closed end is a thick solid line, and None is no end at all."""
    s.rect(x1, y, x2 - x1, h, colour, opacity=opacity)
    for x, end in ((x1, left), (x2, right)):
        if end:
            s.line(x, y - 3, x, y + h + 3, colour, 4 if end == 'closed' else 2.2, '' if end == 'closed' else '5 4')


def six(t, num):
    s = Sheet(700, 246)

    def at(h):
        return 350 + 95 * (h - 6)
    band(s, 30, at(6), 58, 36, BLUE, .22, None, 'open')
    band(s, at(6), 670, 112, 36, ORANGE, .28, 'closed', None)
    band(s, at(5.6), 670, 166, 24, INK, .1, 'open', None)
    s.text(178, 42, t['night'], size=15)
    s.text(530, 135, t['day'], size=15)
    s.text(496, 184, t['around'], size=14)
    s.arrow(222, 178, at(5.6) - 8, 178, INK, 1.5)
    s.text(212, 183, t['takes'], at='end', size=14)
    s.line(at(6), 52, at(6), 214, GREY, 1.2, '2 4')
    s.arrow(24, 214, 684, 214, GREY, 1.5, head=8)
    for h in (3, 4, 5, 6, 7, 8):
        s.line(at(h), 209, at(h), 219, INK, 1.5)
        s.text(at(h), 238, h, size=15, bold=h == 6)
    s.text(684, 238, t['hour'], at='end', size=14)
    kit_moon(s, 60, 76)
    s.add(f'<circle cx="640" cy="130" r="9" fill="{ORANGE}"/>')
    return s


def kit_moon(s, x, y):
    s.path(f'M{x + 5} {y - 10}a11 11 0 1 0 5 15a9 9 0 0 1 -5 -15z', BLUE)


def land(low, high, top, scale):
    """The window of the pictures of the road and the canal: x in miles to the right, heights drawn larger."""
    return (lambda x: 46 + (x - low) * 610 / (high - low)), (lambda y: top - scale * y)


def curve(s, at, up, low, high, f, colour, width, dash=''):
    s.poly([(at(low + (high - low) * k / 80), up(f(low + (high - low) * k / 80))) for k in range(81)], stroke=colour, width=width, closed=False) if not dash else \
        s.path('M' + 'L'.join(f'{at(low + (high - low) * k / 80):.1f} {up(f(low + (high - low) * k / 80)):.1f}' for k in range(81)), stroke=colour, width=width, extra=f'stroke-dasharray="{dash}"')


def strip(s, at, up, low, high, f, g, colour, opacity):
    xs = [low + (high - low) * k / 80 for k in range(81)]
    s.poly([(at(x), up(f(x))) for x in xs] + [(at(x), up(g(x))) for x in reversed(xs)], colour, opacity=opacity)


def strips(t, num):
    s = Sheet(700, 330)
    low, high, w = 5, 25, float(WIDTH)
    at, up = land(low, high, 272, 960)
    strip(s, at, up, low, high, lambda x: -w, lambda x: w, ORANGE, .3)
    strip(s, at, up, low, high, lambda x: 1 / x - w, lambda x: 1 / x + w, BLUE, .22)
    curve(s, at, up, low, high, lambda x: w, ORANGE, 1.6, '6 5')
    curve(s, at, up, low, high, lambda x: 1 / x - w, BLUE, 1.6, '6 5')
    curve(s, at, up, low, high, lambda x: 1 / x + w, BLUE, 1.6, '6 5')
    curve(s, at, up, low, high, lambda x: 0, ORANGE, 4)
    curve(s, at, up, low, high, lambda x: 1 / x, BLUE, 4)
    s.line(at(12.5), up(.105), at(12.5), up(0), INK, 1.6, '3 4')
    s.arrow(at(12.5), up(.158), at(24), up(.158), INK, 1.6)
    s.text(at(18.2), up(.166), t['overlap'], size=15)
    s.text(at(5.3), up(.012), t['road'], at='start', size=15)
    s.text(at(8.4), up(.188), t['canal'], at='start', size=15)
    for m in (5, 10, 12.5, 15, 20, 25):
        s.line(at(m), up(0) + 2, at(m), up(0) + 9, INK, 1.5)
        s.text(at(m), up(0) + 28, num(m, 1 if m == 12.5 else 0), size=15, bold=m == 12.5)
    s.text(at(22.5), up(0) + 28, t['miles'], size=14)
    return s


def nearer(t, num):
    s = Sheet(700, 340)
    low, high = 6, 20
    at, up = land(low, high, 288, 1560)

    def middle(x):
        a, b = 0., 1 / x
        for _ in range(12):
            m = (a + b) / 2
            a, b = (m, b) if to_road(x, m) < to_canal(x, m, high=60) else (a, m)
        return a
    strip(s, at, up, low, high, lambda x: -.018, middle, ORANGE, .2)
    strip(s, at, up, low, high, middle, lambda x: .178, BLUE, .16)
    curve(s, at, up, low, high, middle, INK, 1.8, '6 5')
    curve(s, at, up, low, high, lambda x: 0, ORANGE, 4)
    curve(s, at, up, low, high, lambda x: 1 / x, BLUE, 4)
    for (x, y), dx, colour in zip(HOUSES, (-14, 14), (ORANGE, BLUE), strict=True):
        px = at(x) + dx
        s.arrow(px, up(y), px, up(0) - 2, INK, 1.4, head=7)
        s.arrow(px, up(y), px, up(1 / (x + dx * 14 / 610)) + 2, INK, 1.4, head=7)
        s.rect(px - 9, up(y) - 5, 18, 14, colour)
        s.poly([(px - 13, up(y) - 4), (px, up(y) - 16), (px + 13, up(y) - 4)], INK)
        side = 'end' if dx < 0 else 'start'
        s.text(px + dx * .8, up(y / 2) + 4, num(to_road(x, y), 2), at=side, size=14)
        s.text(px + (dx * .8 if dx < 0 else 17), up((y + 1 / x) / 2) if dx < 0 else up(y) - 1, num(to_canal(x, y), 2), at=side, size=14)
    s.text(at(13.2), up(.012), t['near_road'], at='start', bold=True, size=15)
    s.text(at(10.9), up(.112), t['near_canal'], at='start', bold=True, size=15)
    s.text(at(6.2), up(.045), t['border'], at='start', size=14)
    s.text(at(6.2), up(-.0128), t['road'], at='start', size=14)
    s.text(at(7.6), up(.148), t['canal'], at='start', size=14)
    for m in (6, 8, 10, 12, 14, 16, 18, 20):
        s.text(at(m), up(-.018) + 20, m, size=15)
    s.text(at(19), up(-.018) + 20, t['miles'], size=14)
    return s


def folds(t, num):
    s = Sheet(700, 316)
    colours = (BLUE, ORANGE, INK)
    marks = ('7 6', '3 4', '12 5')
    spots = ((150, 82), (106, 170), (196, 176))
    s.add(f'<ellipse cx="152" cy="144" rx="80" ry="82" fill="{SAND}" stroke="{INK}" stroke-width="3"/>')
    for (x, y), c, m, k in zip(spots, colours, marks, (1, 2, 3), strict=True):
        s.add(f'<circle cx="{x}" cy="{y}" r="76" fill="{c}" fill-opacity=".1" stroke="{c}" stroke-width="2" stroke-dasharray="{m}"/>')
        s.dot(x, y + (4 if k > 1 else -4), c, 5)
    for x, y, k in ((150, 44, 1), (52, 190, 2), (252, 196, 3)):
        s.text(x, y, f'U{"₁₂₃"[k - 1]}', bold=True, size=18)
    s.text(152, 288, t['all_smiths'], size=15)
    rings = ((486, 118), (536, 118), (511, 160))
    s.add('<defs><clipPath id="a"><circle cx="486" cy="118" r="84"/></clipPath><clipPath id="b"><circle cx="536" cy="118" r="84"/></clipPath></defs>')
    s.add(f'<g clip-path="url(#a)"><g clip-path="url(#b)"><circle cx="511" cy="160" r="84" fill="{ORANGE}" fill-opacity=".4"/></g></g>')
    for (x, y), c, m in zip(rings, colours, marks, strict=True):
        s.add(f'<circle cx="{x}" cy="{y}" r="84" fill="none" stroke="{c}" stroke-width="2" stroke-dasharray="{m}"/>')
    s.dot(511, 132, INK, 11, 'y')
    s.text(419, 130, 'V₁', bold=True, size=18)
    s.text(603, 130, 'V₂', bold=True, size=18)
    s.text(511, 232, 'V₃', bold=True, size=18)
    s.arrow(610, 252, 540, 158, INK, 1.5)
    s.text(616, 270, t['common'], size=15)
    s.text(350, 128, 'Uₖ ∩ Vₖ = ∅', size=16, bold=True)
    s.text(350, 152, '(k = 1, 2, 3)', size=14)
    return s


def foremen(t, num):
    s = Sheet(700, 350)

    def at(v):
        return 34 + 68 * float(v)
    for y0, mine, theirs, name in ((26, U, V, 'before'), (190, U_CUT, V_CUT, 'after')):
        s.text(16, y0, t[name], at='start', bold=True)
        mark = '′' if name == 'after' else ''
        for n in (0, 1):
            band(s, at(mine[n][0]), at(mine[n][1]), y0 + 16, 30, ORANGE, .25)
            band(s, at(theirs[n][0]), at(theirs[n][1]), y0 + 58, 30, BLUE, .2)
            s.text(at(sum(mine[n]) / 2), y0 + 37, f'U{"₁₂"[n]}{mark}', bold=True, size=17)
            s.text(at(sum(theirs[n]) / 2), y0 + 79, f'V{"₁₂"[n]}{mark}', bold=True, size=17)
        s.line(20, y0 + 110, 660, y0 + 110, GREY, 1.4)
        for group, colour in ((SMITHS, ORANGE), (STARS, BLUE)):
            for a, b in group:
                s.line(at(a), y0 + 110, at(b), y0 + 110, colour, 9 if colour == ORANGE else 5)
                s.line(at(a), y0 + 102, at(a), y0 + 118, colour, 3)
                s.line(at(b), y0 + 102, at(b), y0 + 118, colour, 3)
    for group, name, colour in ((SMITHS, 'smiths', ORANGE), (STARS, 'stars', BLUE)):
        for a, b in group:
            s.text(at((a + b) / 2), 332, t[name], colour, size=14)
    return s


def queue(t, num):
    s = Sheet(700, 262)
    names = ('1', '2', '3', '4', '5', '6', '7', 'ω', 'ω + 1', 'ω + 2', 'ω + 3')
    smiths, stars = (3, 10), (5, 8)

    def at(k):
        return 104 + 46 * (k - 1) + (56 if k > 7 else 0)
    s.rect(14, 104, 44, 66, SAND, INK, 1.5)
    s.rect(8, 96, 56, 10, INK)
    s.text(36, 192, t['counter'], size=14)
    who = {k: ('boris', dict(coat='#d95f0e', hair='#4a3b30', legs='#4d5562')) for k in smiths} | {k: ('abel', dict(coat='#2166ac', hair='#8a8f98', legs='#4d5562')) for k in stars}
    for k, name in enumerate(names, 1):
        s.add(kit.person(who.get(k, ('officer', dict(coat='#cfd4da', hair='#b4bac2', legs='#b4bac2'))), at(k), 170, .62, look=-1))
        s.text(at(k), 192, name, size=14, bold=k in who)
    s.text((at(7) + at(8)) / 2, 152, '. . . . .', size=18, bold=True)
    s.text(at(11) + 26, 152, '. .', at='start', size=18, bold=True)
    for group, others, y, colour, name, below in ((smiths, stars, 212, ORANGE, 'smiths', 32), (stars, smiths, 66, BLUE, 'stars', -8)):
        for a, r in reserve(group, others).items():
            yy = y - (34 if a == 8 else 0)
            band(s, at(max(r.start, 1)) - 20, at(a) + 20, yy, 12, colour, .35, 'open', 'open')
            s.text(at(a) + 20, yy + below, t[name], colour, at='end', size=14)
    return s


def four_ways(t, num):
    s = Sheet(700, 264)
    s.rect(120, 14, 460, 46, PALE, INK, 2, r=10)
    s.text(350, 43, t['gate'], bold=True, size=17)
    for k, (name, one, two) in enumerate(t['ways']):
        x = 14 + 170 * k
        s.rect(x, 128, 162, 124, SAND, INK, 1.5, r=8)
        s.text(x + 81, 156, name, bold=True, size=15)
        s.line(x + 16, 170, x + 146, 170, GREY, 1.2)
        s.text(x + 81, 202, one, size=15)
        s.text(x + 81, 224, two, size=15)
        s.arrow(x + 81, 122, 190 + 107 * k, 66, INK, 2.2)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((six, strips, nearer, folds, foremen, queue, four_ways), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
