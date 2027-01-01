"""The pictures of tale 10.1: the snow xy, the boxes in it and over it, one field that is cut, the gap, the common net and the rods."""
import sys

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both

sys.path.insert(0, '..')
from snow import Map, Room
from sums import highest, lower, lowest, nets, snow, upper

TEXT = {
    'en': dict(
        east='to the east, x', north='to the north, y', map='The floor from above', lows='Boxes in the snow', highs='Boxes over the snow',
        before='before', after='after', low='lower lid', high='upper lid', strips='n = {}', gap='gap', ls='lower sum', us='upper sum',
        a='net of the milkman', b='net of Oliver', c='both together', fields='{} fields',
        road=[('Cut the floor', 'into fields'), ('Lowest, highest', 'for each field'), ('Two sums', 'L and U'), ('Finer net', 'L rises, U sinks'),
              ('Common net', 'every L is at most every U'), ('One number left', 'the integral')],
        titles=['The snow of the height xy and the map of its floor', 'Sixteen boxes inside the snow and sixteen that cover it',
                'One field before and after the cut into four', 'Lower sums and upper sums for 1, 2, 4, 8 and 16 strips',
                'Two nets and their common net', 'One measuring rod in each field', 'The road of the tale']),
    'vi': dict(
        east='về đông, x', north='về bắc, y', map='Sàn phòng nhìn từ trên', lows='Hộp nằm trong tuyết', highs='Hộp trùm lên tuyết',
        before='trước', after='sau', low='nắp dưới', high='nắp trên', strips='n = {}', gap='khe hở', ls='tổng dưới', us='tổng trên',
        a='lưới của ông bán sữa', b='lưới của Oliver', c='lưới chung', fields='{} ô',
        road=[('Chia sàn', 'thành các ô'), ('Thấp nhất, cao nhất', 'của mỗi ô'), ('Hai tổng', 'L và U'), ('Lưới mịn hơn', 'L tăng, U giảm'),
              ('Lưới chung', 'mọi L không quá mọi U'), ('Còn lại một số', 'tích phân')],
        titles=['Tuyết có chiều cao xy và bản đồ sàn phòng', 'Mười sáu hộp nằm trong tuyết và mười sáu hộp trùm lên tuyết',
                'Một ô trước và sau khi cắt làm bốn', 'Tổng dưới và tổng trên với 1, 2, 4, 8 và 16 dải',
                'Hai tấm lưới và lưới chung', 'Mỗi ô một que đo', 'Con đường của truyện']),
}


def room(t, num):
    s = Sheet(700, 360)
    r = Room(s, 30, 200, 190, 190)
    r.floor(1, 1)
    r.snow(snow, 1, 1, 24)
    r.names(1, 1, t['east'], t['north'])
    s.dot(*r(.5, .5, .25), ORANGE, 11, 'A')
    top, low = r(1, 1, 1), r(1, 1, 0)
    s.size(top[0] + 14, top[1], low[0] + 14, low[1], '1 m')
    s.text(r(0, 0)[0] + 2, r(0, 0)[1] - 10, '(0, 0)' if num(.5) == '0.5' else '(0; 0)', size=14)
    m = Map(s, 440, 310, 220)
    s.text(550, 46, t['map'], bold=True)
    m.field(0, 0, 1, 1, PALE, 1, INK)
    for c in (.1, .25, .5, .75):
        line = [(x / 100, c / (x / 100)) for x in range(round(100 * c), 101)]
        s.curve([m(*p) for p in line], BLUE, 1.8)
        at = {.1: .2, .25: .36, .5: .6, .75: .84}[c]
        p = m(at, c / at)
        s.rect(p[0] - 17, p[1] - 9, 34, 18, PALE)
        s.text(p[0], p[1] + 5, num(c), BLUE, size=14)
    s.dot(*m(.5, .5), ORANGE, 11, 'A')
    m.marks((0, .5, 1), (.5, 1), num)
    s.text(550, 352, t['east'], size=15)
    s.text(m(0, 1)[0] - 4, 80, t['north'], at='start', size=15)
    return s


def boxes(t, num):
    s = Sheet(700, 340)
    for x0, rule, colour, name in ((20, lowest, BLUE, t['lows']), (365, highest, ORANGE, t['highs'])):
        r = Room(s, x0, 205, 172, 165)
        r.floor(1, 1, 4, 4)
        r.boxes([(*q, rule(*q)) for q in nets(4)], colour=colour)
        r.names(1, 1, 'x', 'y')
        s.text(x0 + 150, 330, name, bold=True)
    return s


def one(t, num):
    s = Sheet(700, 415)
    half = [[(0, 0, 1, 1)], [(a / 2, b / 2, a / 2 + .5, b / 2 + .5) for a in (0, 1) for b in (0, 1)]]

    def real(q):  # the field from 1/2 to 3/4 is drawn with the side 1
        return tuple(.5 + v / 4 for v in q)
    for i, (rule, colour, name) in enumerate(((lowest, BLUE, t['low']), (highest, ORANGE, t['high']))):
        for j, cells in enumerate(half):
            r = Room(s, 150 + 290 * j, 140 + 205 * i, 110, 140)
            r.boxes([(*q, rule(*real(q))) for q in cells], colour=colour)
            for q in cells:
                z = rule(*real(q))
                p = r((q[0] + q[2]) / 2, (q[1] + q[3]) / 2, z)
                s.text(p[0], p[1] + 6, f'{64 * z:.0f}', size=17, bold=True)
        s.text(66, 125 + 205 * i, name, colour, bold=True)
    s.text(247, 24, t['before'], bold=True)
    s.text(537, 24, t['after'], bold=True)
    s.arrow(372, 120, 420, 120, GREY)
    s.arrow(372, 325, 420, 325, GREY)
    return s


def bracket(t, num):
    s = Sheet(700, 340)
    x0, w = 90, 560

    def at(v): return x0 + w * float(v)
    for i, n in enumerate((1, 2, 4, 8, 16)):
        y, a, b = 50 + 46 * i, lower(n), upper(n)
        s.rect(at(0), y, w, 26, PALE)
        s.rect(at(0), y, at(a) - at(0), 26, BLUE, opacity=.75)
        s.rect(at(b), y, at(1) - at(b), 26, ORANGE, opacity=.75)
        s.text(x0 - 14, y + 19, t['strips'].format(n), at='end', size=15)
    s.line(at(.25), 38, at(.25), 284, INK, 2.5)
    s.text(at(.25), 30, num(.25), bold=True)
    s.line(at(0), 284, at(1), 284, INK, 1.5)
    for v in (0, .25, .5, .75, 1):
        s.line(at(v), 284, at(v), 291, INK, 1.5)
        s.text(at(v), 308, num(v), size=14)
    s.text(at(.0), 332, t['ls'], BLUE, at='start', bold=True)
    s.text(at(1), 332, t['us'], ORANGE, at='end', bold=True)
    return s


def common(t, num):
    s = Sheet(700, 270)
    for i, (ns, name, count) in enumerate((((4,), t['a'], 16), ((3,), t['b'], 9), ((4, 3), t['c'], 36))):
        m = Map(s, 30 + 230 * i, 215, 180)
        m.field(0, 0, 1, 1, PALE, 1, INK)
        for n in ns:
            m.net(1, 1, n, n, {4: BLUE, 3: ORANGE}[n], {4: 2, 3: 3.5}[n])
        m.field(0, 0, 1, 1, 'none', 1, INK, 2)
        s.text(120 + 230 * i, 24, name, bold=True)
        s.text(120 + 230 * i, 244, t['fields'].format(count), size=15)
    return s


def rods(t, num):
    s = Sheet(700, 350)
    r = Room(s, 30, 200, 185, 185)
    r.floor(1, 1)
    r.snow(snow, 1, 1, 24)
    middles = [((a + c) / 2, (b + d) / 2) for a, b, c, d in nets(4)]
    for x, y in sorted(middles, key=lambda p: p[0] - p[1]):
        low, high = r(x, y, snow(x, y)), r(x, y, float(snow(x, y)) + .2)
        s.line(*low, *high, ORANGE, 2.5)
        s.dot(*low, INK, 2.5)
    r.names(1, 1, t['east'], t['north'])
    m = Map(s, 440, 300, 220)
    s.text(550, 40, t['map'], bold=True)
    m.field(0, 0, 1, 1, PALE, 1, INK)
    m.net(1, 1, 4, 4)
    for x, y in middles:
        s.text(m(x, y)[0], m(x, y)[1] + 6, str(round(64 * snow(x, y))), ORANGE, bold=True)
    m.marks((0, .5, 1), (.5, 1), num)
    s.text(550, 342, t['east'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((room, boxes, one, bracket, common, rods, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
