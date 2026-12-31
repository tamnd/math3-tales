"""The pictures of P1 10.6: the shore, the heights that four throws can find, the curves of the coin, near and far, and a quay."""
from fractions import Fraction as F
from math import sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import SHORE, curve, quay, shore, weights

GREEN = '#4f7d5a'
WATER = '#dcebf2'

TEXT = {
    'en': dict(
        titles=['A map from 0 to 1: the shore runs straight between five posts, at the heights 0.2, 0.8, 0.3, 0.6 and 0.1',
                'The same shore with five dots of different size on the posts and a cross at one quarter, at the height 0.493, far below the cape',
                'The shore and three curves; the curve for 4 throws is flat, the one for 100 throws follows the corners closely',
                'Bars around one quarter: with 20 throws many orange bars lie far away, with 100 throws nearly none',
                'A step from 0.2 to 0.8 and three curves that all cross the wall at the height 0.5',
                'Boxes from a place to a polynomial; the condition of no jump stands beside the fourth box'],
        place='place on the map', height='height', cape='cape', sea='sea', land='land', throws='throws', shore='shore',
        share='share of heads', near='near', far='0.1 or more away', wall='quay',
        road=[('A place', 'a number x'), ('A coin', 'heads with chance x'), ('Throws', 'a share of heads'), ('Height there', 'near f(x)'), ('The mean', 'a sum of powers'), ('One curve', 'for all places')],
        c1='x from 0 to 1', c2='no jump'),
    'vi': dict(
        titles=['Bản đồ từ 0 đến 1: đường bờ chạy thẳng giữa năm cây cọc, ở các chiều cao 0,2; 0,8; 0,3; 0,6 và 0,1',
                'Cùng đường bờ ấy, năm chấm to nhỏ khác nhau ở các cọc và một dấu chéo ở một phần tư, cao 0,493, thấp hơn hẳn mũi đất',
                'Đường bờ và ba đường cong; đường với 4 lần tung khá phẳng, đường với 100 lần tung bám sát các góc',
                'Các cột quanh một phần tư: với 20 lần tung có nhiều cột cam ở xa, với 100 lần tung gần như không còn',
                'Một bậc từ 0,2 lên 0,8 và ba đường cong đều cắt bức tường ở chiều cao 0,5',
                'Các ô đi từ một vị trí đến một đa thức; điều kiện không nhảy bậc ghi cạnh ô thứ tư'],
        place='vị trí trên bản đồ', height='chiều cao', cape='mũi đất', sea='biển', land='đất liền', throws='lần tung', shore='đường bờ',
        share='tỉ lệ ngửa', near='gần', far='cách từ 0,1 trở lên', wall='bờ kè',
        road=[('Một vị trí', 'một số x'), ('Một đồng xu', 'ngửa với xác suất x'), ('Những lần tung', 'một tỉ lệ ngửa'), ('Chiều cao tại đó', 'gần f(x)'), ('Kỳ vọng', 'tổng các lũy thừa'), ('Một đường cong', 'cho mọi vị trí')],
        c1='x từ 0 đến 1', c2='không nhảy bậc'),
}

X0, W, Y0, V = 70, 600, 268, 250
NET = [k / 200 for k in range(201)]


def at(x, y):
    return X0 + W * float(x), Y0 - V * float(y)


def chart(t, num, names=True):
    s = Sheet(700, 330)
    for q in (0, .2, .4, .6, .8, 1):
        s.line(X0, at(0, q)[1], X0 + W, at(0, q)[1], INK if q == 0 else PALE, 1.4)
        s.text(X0 - 14, at(0, q)[1] + 5, num(q), at='end', size=14)
    for q in (0, .25, .5, .75, 1):
        s.line(at(q, 0)[0], Y0, at(q, 0)[0], Y0 + 6, GREY, 1.2)
        s.text(at(q, 0)[0], Y0 + 24, num(q), size=14)
    s.text(X0 + W / 2, Y0 + 50, t['place'])
    return s


def bay(t, num):
    s = chart(t, num)
    pts = [at(*p) for p in SHORE]
    s.poly([at(0, 0), *pts, at(1, 0)], fill=SAND)
    s.poly([at(0, 1), *pts, at(1, 1)], fill=WATER)
    s.curve(pts, INK, 2.6)
    s.line(*at(0, 0), *at(1, 0), INK, 1.4)
    for p in pts:
        s.dot(*p, ORANGE, 6)
    s.text(at(.25, .8)[0] + 14, at(0, .84)[1], t['cape'], at='start', bold=True)
    s.text(*at(.58, .8), t['sea'], colour=BLUE, italic=True)
    s.text(*at(.25, .25), t['land'], italic=True)
    return s


def looked_up(t, num):
    s = chart(t, num)
    s.curve([at(*p) for p in SHORE], GREY, 2)
    s.line(*at(.25, 0), *at(.25, .8), BLUE, 1.6, '5 4')
    spots = ((16, 22, 'start'), (18, -14, 'start'), (0, 30, 'middle'), (0, -16, 'middle'), (-18, 10, 'end'))
    for (x, y), w, c, (dx, dy, side) in zip(SHORE, weights(4, F(1, 4)), (81, 108, 54, 12, 1), spots, strict=True):
        px, py = at(x, y)
        s.dot(px, py, ORANGE, max(3, 19 * sqrt(w)))
        s.text(px + dx, py + dy, f'{c} : 256', at=side, size=15)
    px, py = at(.25, curve(shore, 4, .25))
    for q in (1, -1):
        s.line(px - 9, py - 9 * q, px + 9, py + 9 * q, BLUE, 3.4)
    s.text(px + 16, py + 6, num(.493, 3), colour=BLUE, at='start', bold=True)
    return s


def closer(t, num):
    s = chart(t, num)
    s.curve([at(*p) for p in SHORE], INK, 2.4)
    for n, c in ((4, GREEN), (20, BLUE), (100, ORANGE)):
        s.curve([at(x, curve(shore, n, x)) for x in NET], c, 2.4)
    for k, (word, c) in enumerate(((t['shore'], INK), (f"4 {t['throws']}", GREEN), (f"20 {t['throws']}", BLUE), (f"100 {t['throws']}", ORANGE))):
        s.line(478, 30 + 24 * k, 508, 30 + 24 * k, c, 3)
        s.text(518, 35 + 24 * k, word, at='start', size=15)
    return s


def near_far(t, num):
    s = Sheet(700, 370)
    x0, w = 70, 600
    for y0, n, v in ((150, 20, 560), (310, 100, 1240)):
        for a in (.15, .35):
            s.line(x0 + w * a, y0 - 130, x0 + w * a, y0, GREY, 1.2, '4 4')
        s.line(x0 + w * .25, y0 - 130, x0 + w * .25, y0, INK, 1.4)
        b = max(3, w / n - 3)
        for k, p in enumerate(weights(n, F(1, 4))):
            if p > .0003:
                far = abs(F(k, n) - F(1, 4)) >= F(1, 10)
                s.rect(x0 + w * k / n - b / 2, y0 - v * float(p), b, v * float(p), ORANGE if far else BLUE)
        s.line(x0 - b / 2, y0, x0 + w, y0, GREY, 1.4)
        s.text(x0 + w, y0 - 60, f"{n} {t['throws']}", at='end', bold=True)
    for q in (0, .25, .5, .75, 1):
        s.line(x0 + w * q, 310, x0 + w * q, 316, GREY, 1.2)
        s.text(x0 + w * q, 334, num(q), size=14)
    s.text(x0 + w / 2, 360, t['share'])
    for y, c, word in ((36, BLUE, t['near']), (62, ORANGE, t['far'])):
        s.rect(410, y - 12, 14, 14, c)
        s.text(432, y, word, at='start', size=15)
    return s


def jump(t, num):
    s = chart(t, num)
    s.line(*at(0, .2), *at(.5, .2), INK, 2.6)
    s.line(*at(.5, .8), *at(1, .8), INK, 2.6)
    s.line(*at(.5, .2), *at(.5, .8), INK, 1.4, '5 4')
    for n, c in ((5, GREEN), (21, BLUE), (101, ORANGE)):
        s.curve([at(x, curve(quay, n, x)) for x in NET], c, 2.4)
    s.dot(*at(.5, .5), INK, 5)
    s.text(at(.5, 0)[0] + 16, at(0, .5)[1] + 14, num(.5), at='start', bold=True)
    for k, (word, c) in enumerate(((t['wall'], INK), (f"5 {t['throws']}", GREEN), (f"21 {t['throws']}", BLUE), (f"101 {t['throws']}", ORANGE))):
        s.line(88, 36 + 24 * k, 118, 36 + 24 * k, c, 3)
        s.text(128, 41 + 24 * k, word, at='start', size=15)
    return s


def way(t, num):
    s = Sheet(700, 270)
    s.road(t['road'], each=3, y=30)
    s.text(120, 18, t['c1'], size=15, italic=True)
    s.text(580, 252, t['c2'], size=15, italic=True)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((bay, looked_up, closer, near_far, jump, way), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


if __name__ == '__main__':
    both(draw, TEXT)
