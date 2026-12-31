"""The seven pictures of D1 9.3: lines cut in the middle, odd dots, two plans, a report that fails, and largest first."""
from math import cos, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import AFTER, BEFORE, EIGHT, ISLES, LINES, NORTH, REPORTS, SEVEN, degrees, steps

TEXT = {
    'en': dict(
        halves='halves', all='5 lines, 10 halves', two='two odd dots', four='four odd dots', none='no odd dot', p7='7 islands, 14 bridges', p8='8 islands, 12 bridges',
        rep='report', here='on the map', step='step', done='finished', before='before', after='after',
        road=[('East: 17', 'odd, so there is no map'), ('South: 8', 'even, and still no map'), ('North: 0, 0', 'all lines drawn: a map')],
        titles=['The five islands with every line cut in the middle. The dots keep 2, 2, 3, 2 and 1 halves',
                'Three graphs with their degrees. The first has two odd dots, the second has four, the third has none',
                'Seven dots in a ring, each joined to the next two on both sides, and eight dots in a ring, each joined to its neighbours and to the dot opposite',
                'Four dots. The two upper ones are joined to all others. The two lower ones then have degree 2, but the report says 1',
                'Three steps: first pq, pr, ps, then qt, qr, then ts. The cards change from 3, 3, 2, 2, 2 to noughts. Then the finished map',
                'Five islands. v and x have three lines, w, z and y have two. Before: v and x are both joined to w, z and y. After: vw and xy are gone, vx and wy are new',
                'Three boxes. East: 17 is odd, no map. South: 8 is even, still no map. North: all lines drawn, a map']),
    'vi': dict(
        halves='nửa', all='5 đường, 10 nửa', two='hai chấm bậc lẻ', four='bốn chấm bậc lẻ', none='không có bậc lẻ', p7='7 đảo, 14 cầu', p8='8 đảo, 12 cầu',
        rep='báo cáo', here='trên bản đồ', step='bước', done='xong', before='trước', after='sau',
        road=[('Miền đông: 17', 'lẻ, nên không có bản đồ'), ('Miền nam: 8', 'chẵn, vẫn không có'), ('Miền bắc: 0, 0', 'vẽ hết đường: có bản đồ')],
        titles=['Năm hòn đảo với mọi đường nối bị cắt đôi ở giữa. Các chấm giữ 2, 2, 3, 2 và 1 nửa',
                'Ba đồ thị với các bậc. Đồ thị đầu có hai chấm bậc lẻ, đồ thị thứ hai có bốn, đồ thị thứ ba không có',
                'Bảy chấm xếp vòng, mỗi chấm nối với hai chấm kế ở mỗi bên, và tám chấm xếp vòng, mỗi chấm nối với hai chấm kề và chấm đối diện',
                'Bốn chấm. Hai chấm trên nối với mọi chấm khác. Khi ấy hai chấm dưới có bậc 2, mà báo cáo ghi 1',
                'Ba bước: đầu tiên pq, pr, ps, rồi qt, qr, rồi ts. Các thẻ đổi từ 3, 3, 2, 2, 2 thành toàn số 0. Cuối cùng là bản đồ đã xong',
                'Năm hòn đảo. v và x có ba đường, w, z và y có hai đường. Trước: v và x đều nối với w, z và y. Sau: bỏ vw và xy, thêm vx và wy',
                'Ba ô. Miền đông: 17 là số lẻ, không có bản đồ. Miền nam: 8 là số chẵn, vẫn không có. Miền bắc: vẽ hết đường, có bản đồ']),
}
OLD = [('M', 'U'), ('M', 'U'), ('M', 'L'), ('M', 'L'), ('M', 'G'), ('G', 'U'), ('G', 'L')]


def bent(s, p, q, bend, colour=INK, width=3):
    (a, b), (c, d) = p, q
    n = hypot(c - a, d - b)
    s.path(f'M{a:.1f} {b:.1f}Q{(a + c) / 2 + 2 * bend * (d - b) / n:.1f} {(b + d) / 2 - 2 * bend * (c - a) / n:.1f} {c:.1f} {d:.1f}', stroke=colour, width=width)


def circle(x, y, r, n):
    return [(x + r * sin(2 * pi * i / n), y - r * cos(2 * pi * i / n)) for i in range(n)]


def cut(t, num):
    s = Sheet(700, 270)
    at = {'a': (120, 45), 'b': (120, 205), 'c': (285, 125), 'd': (440, 125), 'e': (595, 125)}
    for x, y in LINES:
        (a, b), (c, d) = at[x], at[y]
        for (u, v), (p, q) in (((a, b), (c, d)), ((c, d), (a, b))):
            s.line(u, v, u + .43 * (p - u), v + .43 * (q - v), ORANGE if (u, v) == (a, b) else BLUE, 5)
        n, mx, my = hypot(c - a, d - b), (a + c) / 2, (b + d) / 2
        s.line(mx - 14 * (d - b) / n, my + 14 * (c - a) / n, mx + 14 * (d - b) / n, my - 14 * (c - a) / n, GREY, 2, '4 4')
    deg = dict(zip(ISLES, degrees(LINES, ISLES), strict=True))
    for v, (x, y) in at.items():
        s.dot(x, y, INK, 16, v)
        s.text(*((x - 28, y + 6) if v in 'ab' else (x, y + 46)), f'{deg[v]} {t["halves"]}' if v != 'e' else f'{deg[v]}', at='end' if v in 'ab' else 'middle')
    s.text(440, 235, t['all'], bold=True)
    return s


def odd(t, num):
    s = Sheet(700, 250)

    def show(at, lines, words):
        seen = {}
        for e in lines:
            k = ''.join(e)
            n = sum(''.join(z) == k for z in lines)
            seen[k] = seen.get(k, 0) + 1
            bent(s, at[e[0]], at[e[1]], 0 if n == 1 else 13 * (3 - 2 * seen[k]))
        for v, d in zip(at, degrees(lines, at), strict=True):
            s.dot(*at[v], ORANGE if d % 2 else BLUE, 16, d)
        s.text(sum(x for x, _ in at.values()) / len(at), 232, words, bold=True)

    show({'a': (45, 50), 'b': (45, 170), 'c': (120, 110), 'd': (180, 110), 'e': (240, 110)}, LINES, t['two'])
    show({'M': (320, 110), 'G': (440, 110), 'U': (380, 35), 'L': (380, 185)}, OLD, t['four'])
    show(dict(zip('vwxyz', circle(600, 112, 72, 5), strict=True)), ['vw', 'wx', 'xy', 'yz', 'vz'], t['none'])
    return s


def plans(t, num):
    s = Sheet(700, 290)
    for x, n, lines, words in ((185, 7, SEVEN, t['p7']), (515, 8, EIGHT, t['p8'])):
        at = circle(x, 125, 95, n)
        for a, b in lines:
            s.line(*at[a], *at[b], INK, 3)
        for p in at:
            s.dot(*p, BLUE, 11)
        s.text(x, 268, words, bold=True)
    return s


def fails(t, num):
    s = Sheet(700, 290)
    at = {'p': (260, 80), 'q': (440, 80), 'r': (260, 210), 's': (440, 210)}
    for e in ('pq', 'pr', 'ps', 'qr', 'qs'):
        s.line(*at[e[0]], *at[e[1]], INK, 3)
    for v, d, x, y, side in (('p', 3, 226, 72, 'end'), ('q', 3, 474, 72, 'start'), ('r', 1, 226, 208, 'end'), ('s', 1, 474, 208, 'start')):
        now = 3 if v in 'pq' else 2
        s.dot(*at[v], ORANGE if now != d else BLUE, 16, now)
        s.text(x, y, f'{t["rep"]}: {d}', at=side)
        s.text(x, y + 22, f'{t["here"]}: {now}', at=side, bold=True)
    assert REPORTS['south'] == [3, 3, 1, 1]
    return s


def largest(t, num):
    s = Sheet(700, 230)
    way, new = steps(REPORTS['north'])[0], [NORTH[:3], NORTH[3:5], NORTH[5:], []]
    left = dict(zip('pqrst', REPORTS['north'], strict=True))
    for k in range(4):
        x0 = 88 + 175 * k
        at = dict(zip('pqrst', circle(x0, 100, 62, 5), strict=True))
        now = sorted((v for v in left if left[v] >= 0), reverse=True)
        assert sorted((left[v] for v in now if v not in 'pqt'[:k]), reverse=True) == way[k]
        for e in sum(new[:k], []):
            s.line(*at[e[0]], *at[e[1]], GREY if k < 3 else INK, 3)
        for e in new[k]:
            s.line(*at[e[0]], *at[e[1]], ORANGE, 5)
        for v, (x, y) in at.items():
            s.dot(x, y, INK if k < 3 and v == new[k][0][0] else BLUE, 16, left[v])
        s.text(x0, 210, f'{t["step"]} {k + 1}' if k < 3 else t['done'], bold=True)
        for e in new[k]:
            for v in e:
                left[v] -= 1
    assert set(left.values()) == {0} and len(way) == 4
    return s


def swap(t, num):
    s = Sheet(700, 320)
    for x0, words, new in ((60, t['before'], False), (420, t['after'], True)):
        at = {'v': (x0 + 50, 55), 'x': (x0 + 170, 55), 'w': (x0, 165), 'y': (x0 + 220, 165), 'z': (x0 + 110, 235)}
        lines = AFTER if new else BEFORE
        for e in lines:
            s.line(*at[e[0]], *at[e[1]], ORANGE if e in ('vw', 'xy', 'vx', 'wy') else GREY, 5 if e in ('vw', 'xy', 'vx', 'wy') else 3)
        for (v, (x, y)), d in zip(at.items(), degrees(lines, at), strict=True):
            s.dot(x, y, BLUE, 17, v)
            s.text(*{'v': (x, y - 26), 'x': (x, y - 26), 'w': (x - 28, y + 6), 'y': (x + 28, y + 6), 'z': (x + 30, y + 6)}[v], d, bold=True)
        s.text(x0 + 110, 300, words, bold=True)
    s.arrow(330, 130, 372, 130, INK, 3)
    return s


def road(t, num):
    s = Sheet(700, 96)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((cut, odd, plans, fails, largest, swap, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
