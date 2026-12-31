"""The seven pictures of N1 14.7, drawn from the threads and weights in sums.py."""
import runpy
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import curve, handles, through, valley, weights, zigzag

yard = runpy.run_path(str(Path(__file__).parent.parent / 'yard.py'))
frame, fork, key = yard['frame'], yard['fork'], yard['key']

TEXT = {
    'en': dict(
        place='place x (m)', height='height (m)', valley='the valley', wire='the wire', through='through all', hill='the hill', count='{} handles', total='far ones: {}', weight='weight',
        titles=['A valley with a sharp bottom and five handles on it. The wire is a round bowl that touches only the outer two handles and stays above the bottom',
                'The valley with eleven handles. The curve through all of them swings up and down near the two ends. The wire is a calm bowl above the valley',
                'Five handles joined by threads, with four beads in the middle of the threads, then three, two and one bead. The last bead lies on the wire',
                'Three bar charts of weights at the place 0.3. With more handles the weights crowd around 0.3',
                'The hill with bumps on bumps and two smooth curves that follow it. The curve with 257 handles is nearer than the one with 17',
                'An arch drawn with four handles, two at its feet and two above. Threads and beads lead to one point of the arch',
                'A map: the average divides into near handles and far handles, and both parts lead to one number n for all places'],
        road=[('An average', 'of all the handles'), ('Near handles', 'one width d for the board'), ('Far handles', 'little weight if n is large'), ('One n for all places', 'a polynomial close by')]),
    'vi': dict(
        place='vị trí x (m)', height='độ cao (m)', valley='thung lũng', wire='sợi dây', through='qua mọi tay cầm', hill='ngọn đồi', count='{} tay cầm', total='nhóm xa: {}', weight='trọng số',
        titles=['Thung lũng đáy nhọn với năm tay cầm. Sợi dây là một lòng chảo tròn, chỉ chạm hai tay cầm ngoài cùng và nằm cao hơn đáy',
                'Thung lũng với mười một tay cầm. Đường đi qua tất cả văng lên văng xuống ở gần hai mép. Sợi dây là một lòng chảo êm phía trên thung lũng',
                'Năm tay cầm nối nhau bằng chỉ, bốn hạt cườm ở giữa các sợi chỉ, rồi ba, hai và một hạt. Hạt cuối nằm trên sợi dây',
                'Ba biểu đồ cột về trọng số tại chỗ 0,3. Càng nhiều tay cầm, trọng số càng dồn về quanh 0,3',
                'Ngọn đồi có ụ mọc trên ụ và hai đường cong trơn chạy theo. Đường với 257 tay cầm gần hơn đường với 17',
                'Một vòm cong vẽ bằng bốn tay cầm, hai ở chân và hai ở trên. Chỉ và hạt cườm dẫn tới một điểm của vòm',
                'Sơ đồ: phép lấy trung bình chia thành nhóm gần và nhóm xa, cả hai cùng dẫn tới một số n cho mọi chỗ'],
        road=[('Lấy trung bình', 'của mọi tay cầm'), ('Nhóm gần', 'chung một độ rộng d'), ('Nhóm xa', 'n lớn thì trọng số nhỏ'), ('Một n cho mọi chỗ', 'có đa thức sát ngọn đồi')]),
}
XS = [i / 200 for i in range(201)]


def wire(f, n, x):
    return sum(w * h for w, h in zip(weights(n, x), handles(f, n), strict=True))


def pegs(s, at, n, r=6):
    for k in range(n + 1):
        s.dot(*at(k / n, valley(k / n)), ORANGE, r)


def first(t, num):
    s = Sheet(700, 370)
    at = frame(s, (70, 50, 460, 250), (0, .25, .5, .75, 1), (0, .25, .5), t['place'], t['height'], num)
    s.curve([at(0, .5), at(.5, 0), at(1, .5)], GREY, 2.4)
    s.curve([at(x, wire(valley, 4, x)) for x in XS], BLUE, 3)
    pegs(s, at, 4)
    key(s, 560, 110, [(t['valley'], GREY), (t['wire'], BLUE), (t['count'].format(5), ORANGE)])
    return s


def swing(t, num):
    s = Sheet(700, 370)
    at = frame(s, (70, 50, 440, 250), (0, .25, .5, .75, 1), (0, .2, .4, .6), t['place'], t['height'], num)
    s.curve([at(0, .5), at(.5, 0), at(1, .5)], GREY, 2.4)
    s.curve([at(x, wire(valley, 10, x)) for x in XS], BLUE, 3)
    s.curve([at(i / 400, through(valley, 10, i / 400)) for i in range(401)], INK, 2.4)
    pegs(s, at, 10, 5)
    key(s, 530, 110, [(t['valley'], GREY), (t['wire'], BLUE), (t['through'], INK), (t['count'].format(11), ORANGE)])
    return s


def threads(s, points, share, final=7):
    """Draw the rounds of threads and beads between the points, and return the last bead."""
    colours = [GREY, BLUE, ORANGE, INK]
    row, turn = list(points), 0
    while len(row) > 1:
        s.curve(row, colours[turn], 1.8)
        for p in row if turn else []:
            s.dot(*p, colours[turn], 5)
        row = [((1 - share) * a + share * c, (1 - share) * b + share * d) for (a, b), (c, d) in zip(row, row[1:], strict=False)]
        turn += 1
    s.dot(*row[0], '#c2410c', final)
    return row[0]


def beads(t, num):
    s = Sheet(700, 370)
    at = frame(s, (70, 50, 460, 250), (0, .25, .5, .75, 1), (0, .25, .5), t['place'], t['height'], num)
    s.curve([at(x, wire(valley, 4, x)) for x in XS], BLUE, 4)
    last = threads(s, [at(k / 4, valley(k / 4)) for k in range(5)], .5)
    assert max(abs(a - b) for a, b in zip(last, at(.5, curve(handles(valley, 4), .5)), strict=True)) < 1e-9
    pegs(s, at, 4, 7)
    key(s, 560, 110, [(t['wire'], BLUE), (t['count'].format(5), ORANGE)])
    return s


def bars(t, num):
    s = Sheet(700, 280)
    for i, n in enumerate((4, 16, 64)):
        x0 = 24 + 228 * i
        s.text(x0 + 98, 26, t['count'].format(n + 1), bold=True, size=15)
        s.line(x0, 220, x0 + 196, 220, GREY, 1.4)
        ws, wide = weights(n, .3), min(18, 150 / n)
        for k, w in enumerate(ws):
            if w > .0005:
                near = abs(k / n - .3) < .1
                s.rect(x0 + 196 * k / n - wide / 2, 220 - 360 * w, wide, 360 * w, BLUE if near else ORANGE, None)
        for v in (0, .3, 1):
            s.text(x0 + 196 * v, 242, num(v), '#666', size=14)
        far = sum(w for k, w in enumerate(ws) if abs(k / n - .3) >= .1)
        s.text(x0 + 98, 266, t['total'].format(num(far, 2)), ORANGE, size=15, bold=True)
    return s


def bumps(t, num):
    s = Sheet(700, 410)
    at = frame(s, (70, 50, 460, 290), (0, .25, .5, .75, 1), (0, .2, .4, .6, .8), t['place'], t['height'], num)
    s.curve([at(i / 512, zigzag(i / 512)) for i in range(513)], INK, 1.8)
    s.curve([at(x, wire(zigzag, 16, x)) for x in XS], ORANGE, 2.8)
    s.curve([at(x, wire(zigzag, 256, x)) for x in XS], BLUE, 2.8)
    key(s, 552, 110, [(t['hill'], INK), (t['count'].format(257), BLUE), (t['count'].format(17), ORANGE)])
    return s


def arch(t, num):
    s = Sheet(700, 300)
    pegs4 = [(210, 270), (170, 40), (470, 20), (490, 270)]

    def spot(x):
        ws = weights(3, x)
        return tuple(sum(w * p[i] for w, p in zip(ws, pegs4, strict=True)) for i in (0, 1))
    s.curve([spot(x) for x in XS], BLUE, 5)
    last = threads(s, pegs4, .4)
    assert max(abs(a - b) for a, b in zip(last, spot(.4), strict=True)) < 1e-9
    for p in pegs4:
        s.dot(*p, ORANGE, 8)
    return s


def road(t, num):
    s = Sheet(700, 178)
    r = t['road']
    fork(s, [(0, .5, *r[0]), (1, 0, *r[1]), (1, 1, *r[2]), (2, .5, *r[3])], [(0, 1), (0, 2), (1, 3), (2, 3)], down=88)
    return s


PICTURES = [first, swing, beads, bars, bumps, arch, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
