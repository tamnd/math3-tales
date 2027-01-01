"""The pictures of D11 4.2: the ship with ten masts, Oliver's round trips, the longest way, the ring, four masts and the endless net."""
from math import cos, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import FOUR, ROPES, TRIANGLES, WAY, net, reach, ring, tree

HULL = '#efe6d2'
TEXT = {
    'en': dict(bow='bow', back='{} back', step='1 step back', steps='{} steps back', last='last mast', new='a new mast?', longer='then the way would go on',
               one='one place', third='the third rope', far='3 steps or more', four='4 masts, 3 ropes at each', round='a ring over all four', on='and so on', after=['1 step: {} masts', '2 steps: {} masts', '3 steps: {} masts'],
               road=[('A longest way', 'finitely many ways'), ('Its last mast', 'nowhere new to go'), ('Three ropes back', 'one goes 3 steps or more'), ('The ring', 'at least 4 masts')],
               titles=['A ship from above with masts A to J. Each small mast is joined to its partner, to A and to B',
                       'The same ship with three triangles: A, C, D, then E, F, B, then I, J, A',
                       'The eight masts C, D, A, E, F, B, G, H in a row. Three arcs lead from H back to G, B and A',
                       'A row of masts. From the last one a dashed rope leads to a new mast',
                       'The last mast and the masts one and two steps before it. The third rope reaches farther back',
                       'The ship with the ring A, E, F, B, G, H', 'Four masts that are all joined, and a ring over all four',
                       'A net that grows outward from one mast: 1, 3, 6 and 12 masts', 'Four boxes: a longest way, its last mast, three ropes back, the ring']),
    'vi': dict(bow='mũi tàu', back='lùi {}', step='lùi 1 bước', steps='lùi {} bước', last='cột cuối', new='cột mới?', longer='thế thì còn đi tiếp được',
               one='một chỗ', third='sợi dây thứ ba', far='từ 3 bước trở lên', four='4 cột, mỗi cột 3 sợi dây', round='một vòng qua cả bốn cột', on='cứ thế mãi', after=['1 bước: {} cột', '2 bước: {} cột', '3 bước: {} cột'],
               road=[('Lối đi dài nhất', 'chỉ có hữu hạn lối'), ('Cột cuối', 'không còn cột mới'), ('Ba sợi dây lùi', 'một sợi lùi ít nhất 3 bước'), ('Vòng khép lại', 'ít nhất 4 cột')],
               titles=['Con tàu nhìn từ trên xuống với các cột từ A đến J. Mỗi cột con nối với cột cùng đôi, với A và với B',
                       'Vẫn con tàu ấy với ba tam giác: A, C, D, rồi E, F, B, rồi I, J, A',
                       'Tám cột C, D, A, E, F, B, G, H xếp thành hàng. Ba cung dẫn từ H về G, B và A',
                       'Một hàng cột. Từ cột cuối, một sợi dây nét đứt dẫn sang một cột mới',
                       'Cột cuối và hai cột ngay trước nó. Sợi dây thứ ba lùi xa hơn',
                       'Con tàu với vòng A, E, F, B, G, H', 'Bốn cột nối với nhau từng đôi một, và một vòng qua cả bốn cột',
                       'Tấm lưới mọc ra từ một cột: 1, 3, 6 rồi 12 cột', 'Bốn chiếc hộp: lối đi dài nhất, cột cuối, ba sợi dây lùi, vòng khép lại']),
}
PLACE = {'A': (335, 62), 'B': (335, 318)} | {m: (83 + 72 * k, 190) for k, m in enumerate('CDEFGHIJ')}


def ship(s, t, strong=(), pale=False, dim=()):
    """The ship from above. strong has pairs (ropes, colour) that are drawn thick."""
    s.path('M40 190C40 60 110 22 300 22C470 22 590 90 682 190C590 290 470 358 300 358C110 358 40 320 40 190z', HULL, GREY, 1.5)
    for a, b in ROPES:
        s.line(*PLACE[a], *PLACE[b], '#c9bfa6' if pale else GREY, 1.6)
    for ropes, colour in strong:
        for a, b in ropes:
            s.line(*PLACE[a], *PLACE[b], colour, 6)
    for m, (x, y) in PLACE.items():
        s.dot(x, y, GREY if m in dim else INK, 19 if m in 'AB' else 15, m)


def closed(way):
    return [(way[i - 1], way[i]) for i in range(len(way))]


def problem(t, num):
    s = Sheet(700, 380)
    ship(s, t)
    s.text(652, 272, t['bow'], size=15)
    return s


def triangles(t, num):
    s = Sheet(700, 380)
    ship(s, t, [(closed(way), colour) for way, colour in zip(TRIANGLES, (ORANGE, BLUE, ORANGE), strict=True)], pale=True)
    return s


def row(s, xs, y, names, colours=None):
    for (x0, x1) in zip(xs, xs[1:], strict=False):
        s.line(x0, y, x1, y, BLUE, 5)
    for k, x in enumerate(xs):
        s.dot(x, y, INK, 17, names[k] if names else None)


def hop(s, x1, x2, y, height, colour=ORANGE, dash=''):
    """A rope from x1 back to x2 that is drawn as a bow above the row."""
    s.path(f'M{x1} {y}C{x1 - 8} {y - height} {x2 + 8} {y - height} {x2} {y}', stroke=colour, width=3, extra=f'stroke-dasharray="{dash}"' if dash else '')


def straight(t, num):
    s = Sheet(700, 250)
    xs, y = [56 + 84 * k for k in range(8)], 190
    back = reach(net(ROPES), WAY)
    for b in back:
        hop(s, xs[-1], xs[-1 - b], y, {1: 56, 2: 118, 5: 232}[b])
    row(s, xs, y, WAY)
    for b in back:
        s.text(xs[-1 - b], y + 42, t['back'].format(b), size=15)
    s.text(xs[-1], y + 42, t['last'], size=15)
    return s


def longer(t, num):
    s = Sheet(700, 190)
    xs, y = [60 + 90 * k for k in range(6)], 120
    row(s, xs, y, None)
    s.line(xs[-1] + 20, y - 4, 618, y - 44, ORANGE, 3.5, '9 8')
    s.add(f'<circle cx="634" cy="{y - 48}" r="17" fill="#fff" stroke="{ORANGE}" stroke-width="3"/>')
    s.text(634, y - 78, t['new'], size=15, bold=True)
    s.text(xs[-1], y + 42, t['last'], size=15)
    s.text(300, y - 62, t['longer'], size=17)
    return s


def count(t, num):
    s = Sheet(700, 270)
    y, xs = 170, [60, 150, 240, 330, 420, 510, 620]
    s.rect(352, 136, 226, 106, BLUE, r=12, opacity=.13)
    hop(s, xs[6], xs[5], y, 60)
    hop(s, xs[6], xs[4], y, 120)
    hop(s, xs[6], xs[2], y, 190, dash='9 7')
    row(s, xs, y, None)
    for k, words in ((4, t['steps'].format(2)), (5, t['step'])):
        s.text(xs[k] - 8 if k == 4 else xs[k] + 8, y + 40, words, size=14)
        s.text(xs[k] - 8 if k == 4 else xs[k] + 8, y + 60, t['one'], size=14)
    s.text(xs[6], y + 40, t['last'], size=15)
    s.text(195, y + 40, t['far'], size=15)
    s.text(250, 40, t['third'], size=16, bold=True)
    return s


def found(t, num):
    s = Sheet(700, 380)
    ship(s, t, [(closed(ring(net(ROPES), WAY)), ORANGE)], pale=True, dim='CDIJ')
    return s


def four(t, num):
    s = Sheet(700, 290)
    place = {'P': (0, -105), 'Q': (-105, 75), 'R': (105, 75), 'S': (0, 15)}
    for cx, strong, words in ((180, [], t['four']), (520, closed('PQSR'), t['round'])):
        for a, b in FOUR:
            s.line(cx + place[a][0], 125 + place[a][1], cx + place[b][0], 125 + place[b][1], GREY, 2)
        for a, b in strong:
            s.line(cx + place[a][0], 125 + place[a][1], cx + place[b][0], 125 + place[b][1], ORANGE, 6)
        for x, y in place.values():
            s.dot(cx + x, 125 + y, INK, 15)
        s.text(cx, 262, words, size=17)
    return s


def endless(t, num):
    s = Sheet(700, 440)
    cx, cy, radii = 260, 215, (0, 62, 122, 178)
    ropes = tree(3)
    at, level = {0: (90.0, 360.0)}, {0: 0}
    for a, b in ropes:
        level[b] = level[a] + 1
    for m in sorted(level):
        kids = [b for a, b in ropes if a == m]
        mid, wide = at[m]
        for k, b in enumerate(kids):
            at[b] = (mid - wide / 2 + wide * (k + .5) / len(kids), wide / len(kids))

    def where(m, more=0):
        r, a = radii[level[m]] + more, radians(at[m][0])
        return cx + r * cos(a), cy - r * sin(a)
    for a, b in ropes:
        s.line(*where(a), *where(b), BLUE, 3)
    for m in level:
        if level[m] == 3:
            for turn in (-5, 5):
                a = radians(at[m][0] + turn)
                s.line(*where(m), cx + 212 * cos(a), cy - 212 * sin(a), BLUE, 2, '4 5')
        s.dot(*where(m), ORANGE if m == 0 else INK, 10 if m == 0 else 8)
    for k, n in enumerate((4, 10, 22)):
        s.text(510, 170 + 32 * k, t['after'][k].format(n), at='start', size=17)
    s.text(510, 170 + 32 * 3, t['on'], at='start', size=17)
    return s


def road(t, num):
    s = Sheet(700, 222)
    s.road(t['road'], each=2, w=280)
    return s


def draw(lang, t, num):
    for k, make in enumerate((problem, triangles, straight, longer, count, found, four, endless, road)):
        make(t, num).save(f'{k + 1:02}', lang, t['titles'][k])


both(draw, TEXT)
