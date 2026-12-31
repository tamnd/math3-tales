"""The seven pictures of N2 1.1, drawn from the numbers in sums.py."""
import math

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BRIDGE, HUT, MESSAGE, MONDAY, PINE, QUARRY, SHED, STOVE, TUESDAY, WELL, add, on_the_way, snow, walk

TEXT = {
    'en': dict(
        stove='stove', well='well', bridge='bridge', hut='hut (soup)', shed='hay shed', hut2='hut', east='east', north='north', up='up',
        winter='winter: the stove is (0, 0)', summer='summer: the well is (0, 0)', cold='winter', warm='summer', walk='walk', space='In space', flat='The flat map',
        pine='pine', quarry='quarry', wayup='1 up', both_orders='first one, then the other', stretch='stretched', total='together',
        monday='Monday', tuesday='Tuesday', change='Change', mule='mule', step='one square east', hands=['+1', '+3'], depth=['snow', 'in hands'],
        road=[('A list of numbers', '(3, 1)'), ('From the origin', 'it is a place'), ('From anywhere', 'it is a walk'),
              ('There minus here', 'walk between two places'), ('Add and stretch', 'number by number'), ('n numbers', 'no picture, same sums')],
        titles=['A map with a stove, a well, a bridge, a hut and a hay shed. Three equal arrows, each three east and one north, start at the stove, the well and the bridge',
                'The same map with two pairs of axes. One pair goes through the stove, the other through the well',
                'A box in space with an arrow from the pine to the quarry, and beside it the flat map with the same arrow and the heights 2 and 3',
                'On the left two arrows in both orders make a parallelogram. On the right the arrow (3, 1), twice as long, half as long, and reversed',
                'Bars for the sacks of four mules on Monday and on Tuesday, and the change: plus 1, minus 2, 0, plus 2',
                'Contour lines of the snow depth xy for 2, 4, 6 and 9, with the same step east at two places',
                'Six boxes: a list of numbers, a place, a walk, there minus here, add and stretch, n numbers']),
    'vi': dict(
        stove='lò sưởi', well='giếng', bridge='cầu', hut='nhà gỗ (có súp)', shed='kho cỏ', hut2='nhà gỗ', east='đông', north='bắc', up='lên cao',
        winter='mùa đông: lò sưởi là (0; 0)', summer='mùa hè: giếng là (0; 0)', cold='mùa đông', warm='mùa hè', walk='bước đi', space='Trong không gian',
        flat='Bản đồ phẳng', pine='cây thông', quarry='mỏ đá', wayup='lên 1', both_orders='đi chuyến này rồi chuyến kia', stretch='kéo giãn', total='gộp lại',
        monday='Thứ Hai', tuesday='Thứ Ba', change='Thay đổi', mule='con la', step='một ô về phía đông', hands=['+1', '+3'], depth=['tuyết', '(gang tay)'],
        road=[('Một bộ số', '(3; 1)'), ('Kể từ gốc', 'là một địa điểm'), ('Kể từ nơi tùy ý', 'là một chuyến đi'),
              ('Đó trừ đây', 'chuyến đi giữa hai nơi'), ('Cộng và kéo giãn', 'làm với từng số'), ('n con số', 'hết hình, vẫn tính được')],
        titles=['Bản đồ có lò sưởi, giếng, cầu, nhà gỗ và kho cỏ. Ba mũi tên bằng nhau, mũi nào cũng ba ô đông một ô bắc, xuất phát từ lò sưởi, giếng và cầu',
                'Vẫn bản đồ ấy với hai cặp trục. Một cặp đi qua lò sưởi, cặp kia đi qua giếng',
                'Một chiếc hộp trong không gian với mũi tên từ cây thông đến mỏ đá, bên cạnh là bản đồ phẳng với cùng mũi tên và các độ cao 2, 3',
                'Bên trái, hai mũi tên theo hai thứ tự tạo thành hình bình hành. Bên phải, mũi tên (3; 1) dài gấp đôi, còn một nửa, và quay ngược',
                'Các cột cho số bao trên lưng bốn con la hôm thứ Hai và thứ Ba, và phần thay đổi: cộng 1, trừ 2, 0, cộng 2',
                'Các đường mức của độ sâu tuyết xy ứng với 2, 4, 6 và 9, cùng một bước sang đông ở hai chỗ',
                'Sáu ô: bộ số, địa điểm, chuyến đi, đó trừ đây, cộng và kéo giãn, n con số']),
}


def pair(v, num):
    return '(' + ('; ' if num(.5) == '0,5' else ', ').join(num(x) for x in v) + ')'


def short(a, b, start=0, end=22):
    """The segment from a to b, cut at both ends so that the head of an arrow stays outside a small picture."""
    n = math.dist(a, b)
    ux, uy = (b[0] - a[0]) / n, (b[1] - a[1]) / n
    return a[0] + ux * start, a[1] + uy * start, b[0] - ux * end, b[1] - uy * end


def house(s, x, y, colour, smoke=False):
    s.rect(x - 13, y - 12, 26, 20, SAND, INK, 1.5)
    s.poly([(x - 18, y - 11), (x, y - 27), (x + 18, y - 11)], colour, INK, 1.5)
    s.rect(x - 4, y - 3, 8, 11, INK)
    if smoke:
        s.path(f'M{x + 9} {y - 28}q6 -7 0 -13q-6 -6 1 -12', stroke=GREY, width=2.5)


def stove(s, x, y):
    s.rect(x - 11, y - 13, 22, 24, '#5d5a55', INK, 1.5, r=3)
    s.rect(x - 6, y - 4, 12, 9, ORANGE)
    s.line(x + 6, y - 14, x + 6, y - 26, INK, 4)


def well(s, x, y):
    s.ring(x, y, 13, 13, INK, 2.5, dash='')
    s.add(f'<circle cx="{x}" cy="{y}" r="7" fill="{BLUE}"/>')


def bridge(s, x, y):
    s.path(f'M{x - 18} {y + 8}q18 -24 36 0', stroke=INK, width=4)
    s.line(x - 18, y + 14, x + 18, y + 14, BLUE, 3)


def message(t, num):
    s = Sheet(700, 372)
    p = s.plane(230, 320, 78, (-2, 5), (0, 3), names=(t['east'], t['north']), num=num)
    for a in (STOVE, WELL, BRIDGE):
        s.arrow(*short(p(*a), p(*add(a, MESSAGE)), end=17 if a == BRIDGE else 26), {STOVE: ORANGE, WELL: BLUE, BRIDGE: INK}[a], 4)
    stove(s, *p(0, 0)), well(s, *p(1, 2)), bridge(s, *p(-2, 1)), house(s, *p(*HUT), ORANGE, True), house(s, *p(*SHED), '#d8c98a')
    s.text(p(0, 0)[0] - 20, p(0, 0)[1] - 6, t['stove'], at='end')
    s.text(p(1, 2)[0] - 20, p(1, 2)[1] - 12, t['well'], at='end')
    s.text(p(-2, 1)[0] + 4, p(-2, 1)[1] - 16, t['bridge'], at='middle')
    s.text(p(*HUT)[0] + 26, p(*HUT)[1] + 5, t['hut'], at='start')
    s.text(p(*SHED)[0] + 26, p(*SHED)[1] + 5, t['shed'], at='start')
    return s


def seasons(t, num):
    s = Sheet(700, 412)
    p = s.plane(190, 330, 84, (-1, 5), (0, 3), numbers=False)
    for i in range(-1, 6):
        s.line(*p(i, 0), *p(i, 3), PALE, 1)
    s.line(*p(-1.3, 0), *p(5.4, 0), GREY, 2.5, '8 6')
    s.line(*p(0, -.5), *p(0, 3.4), GREY, 2.5, '8 6')
    s.arrow(*p(-1.3, 2), *p(5.4, 2), BLUE, 2.5)
    s.arrow(*p(1, -.5), *p(1, 3.4), BLUE, 2.5)
    s.arrow(*short(p(*HUT), p(*SHED), 0, 22), ORANGE, 4)
    stove(s, *p(0, 0)), well(s, *p(1, 2)), house(s, *p(*HUT), ORANGE, False), house(s, *p(*SHED), '#d8c98a')
    s.text(p(0, 0)[0] - 18, p(0, 0)[1] - 8, t['stove'], at='end')
    s.text(p(1, 2)[0] + 20, p(1, 2)[1] - 14, t['well'], at='start')
    for place, name in ((HUT, 'hut2'), (SHED, 'shed')):
        x, y = p(*place)
        s.text(x + 26, y - 8, t[name], at='start', bold=True)
        s.text(x + 26, y + 11, f"{t['cold']} {pair(place, num)}", at='start', size=15)
        s.text(x + 26, y + 29, f"{t['warm']} {pair(walk(WELL, place), num)}", at='start', size=15)
    mx, my = p(3.5, 2)
    s.text(mx - 34, my + 26, pair(walk(HUT, SHED), num), at='end', bold=True)
    s.line(60, 398, 96, 398, GREY, 2.5, '8 6')
    s.text(104, 403, t['winter'], at='start', size=15)
    s.line(390, 398, 426, 398, BLUE, 2.5)
    s.text(434, 403, t['summer'], at='start', size=15)
    return s


def space(t, num):
    s = Sheet(700, 400)

    def at(x, y, z):
        return 60 + 78 * x + 42 * y, 350 - 66 * z - 26 * y
    s.text(190, 26, t['space'], bold=True)
    for v in range(4):
        s.line(*at(v, 0, 0), *at(v, 3, 0), PALE, 1.5)
        s.line(*at(0, v, 0), *at(3, v, 0), PALE, 1.5)
    s.arrow(*at(0, 0, 0), *at(3.5, 0, 0), GREY, 1.5, head=8)
    s.arrow(*at(0, 0, 0), *at(0, 3.6, 0), GREY, 1.5, head=8)
    s.arrow(*at(0, 0, 0), *at(0, 0, 4), GREY, 1.5, head=8)
    s.text(at(3.5, 0, 0)[0] - 4, at(3.5, 0, 0)[1] + 20, t['east'], size=15)
    s.text(at(0, 3.6, 0)[0] - 12, at(0, 3.6, 0)[1] - 8, t['north'], size=15)
    s.text(at(0, 0, 4)[0], at(0, 0, 4)[1] - 8, t['up'], size=15)
    for v in (1, 2, 3):
        s.text(at(v, 0, 0)[0] - 2, at(v, 0, 0)[1] + 18, num(v), GREY, size=14)
        s.text(at(0, 0, v)[0] - 10, at(0, 0, v)[1] + 5, num(v), GREY, 'end', 14)
    a, b = PINE, QUARRY
    corners = [(x, y, z) for x in (b[0], a[0]) for y in (b[1], a[1]) for z in (a[2], b[2])]
    for u in corners:
        for v in corners:
            if sum(m != n for m, n in zip(u, v, strict=True)) == 1 and u < v:
                s.line(*at(*u), *at(*v), GREY, 1.5)
    for q in (a, b):
        s.line(*at(*q), *at(q[0], q[1], 0), GREY, 1.5, '3 5')
        s.dot(*at(q[0], q[1], 0), GREY, 3.5)
    s.arrow(*short(at(*a), at(*b), 0, 14), ORANGE, 4)
    s.dot(*at(*a), BLUE, 12, 'p')
    s.dot(*at(*b), BLUE, 12, 'q')
    s.text(at(*a)[0] + 18, at(*a)[1] + 6, t['pine'], at='start')
    s.text(at(*b)[0] - 12, at(*b)[1] - 18, t['quarry'])
    s.text(550, 26, t['flat'], bold=True)
    p = s.plane(464, 330, 58, (0, 3), (0, 3), names=(t['east'], t['north']), num=num)
    s.arrow(*short(p(*a[:2]), p(*b[:2]), 0, 14), ORANGE, 4)
    for q, name, side in ((a, 'p', 1), (b, 'q', 1)):
        x, y = p(*q[:2])
        s.dot(x, y, BLUE, 12, name)
        s.rect(x + 20 * side, y - 13, 24, 24, '#fff', INK, 1.5)
        s.text(x + 32 * side, y + 5, num(q[2]), bold=True, size=15)
    return s


def algebra(t, num):
    s = Sheet(700, 330)
    s.text(170, 26, t['both_orders'], bold=True)
    p = s.plane(94, 270, 58, (-1, 3), (0, 3), num=num)
    a, b = (3, 1), (-1, 2)
    s.arrow(*p(0, 0), *p(*a), ORANGE, 4)
    s.arrow(*p(*a), *p(*add(a, b)), BLUE, 4)
    s.arrow(*p(0, 0), *p(*b), BLUE, 2.5, '7 6')
    s.arrow(*p(*b), *p(*add(a, b)), ORANGE, 2.5, '7 6')
    s.arrow(*p(0, 0), *p(*add(a, b)), INK, 2.5)
    s.text(p(1.55, .5)[0] + 8, p(1.55, .5)[1] + 22, pair(a, num), at='middle')
    s.text(p(2.5, 2)[0] + 10, p(2.5, 2)[1], pair(b, num), at='start')
    s.text(p(2, 3)[0] + 10, p(2, 3)[1] - 4, pair(add(a, b), num), at='start', bold=True)
    s.text(500, 26, t['stretch'], bold=True)
    x0, y0, u = 470, 80, 27
    for k, (c, words) in enumerate(((1, '1'), (2, '2'), (.5, '½'), (-1, '−1'))):
        y = y0 + 62 * k
        s.dot(x0, y, INK, 3.5)
        s.arrow(x0, y, x0 + u * 3 * c, y - u * c, ORANGE, 4)
        s.text(x0 - 92, y + 5, words + ' ×', at='end', bold=True)
        end = (3 * c, c)
        s.text(x0 + max(u * 3 * c, 0) + 10, y - (u * c if c > 0 else 0) + 6, '(3/2' + ('; ' if num(.5) == '0,5' else ', ') + '1/2)' if c == .5 else pair(end, num), at='start', size=15)
    return s


def mules(t, num):
    s = Sheet(700, 330)
    change = walk(MONDAY, TUESDAY)
    for col, (name, load) in enumerate((('monday', MONDAY), ('tuesday', TUESDAY), ('change', change))):
        x0 = 40 + 224 * col
        s.text(x0 + 88, 26, t[name], bold=True)
        base = 226
        s.line(x0 - 4, base, x0 + 180, base, INK, 2)
        for i, v in enumerate(load):
            x = x0 + 46 * i
            for k in range(abs(v)):
                y = base - 26 * (k + 1) if v > 0 else base + 26 * k + 2
                s.rect(x + 4, y + 2, 32, 22, ORANGE if col == 2 and v > 0 else BLUE if col == 2 else '#cdb98f', INK, 1.2, r=6, opacity=.75)
            s.text(x + 20, 306, num(v, sign=col == 2), bold=True)
            if col < 2:
                s.text(x + 20, base + 20, i + 1, GREY, size=14)
        s.text(x0 + 88, base + 42, t['mule'], GREY, size=14) if col < 2 else None
    return s


def meadow(t, num):
    s = Sheet(700, 420)
    u = 72
    p = s.plane(110, 360, u, (0, 5), (0, 4), names=(t['east'], t['north']), num=num)
    for c, shade in ((2, .45), (4, .6), (6, .8), (9, 1)):
        xs = [c / 4 + (5 - c / 4) * k / 80 for k in range(81)]
        s.add(f'<g opacity="{shade}">')
        s.curve([p(x, c / x) for x in xs], BLUE, 3)
        s.add('</g>')
        s.text(p(5, 0)[0] + 12, p(0, c / 5)[1] + 5, num(c), at='start', bold=True)
    for y, words in ((1, t['hands'][0]), (3, t['hands'][1])):
        a, b = p(1, y), p(2, y)
        s.arrow(*a, *b, ORANGE, 4)
        s.dot(*a, INK, 4)
        s.text(a[0] - 8, a[1] - 8, num(snow(1, y)), at='end', size=15)
        s.text(b[0] + 8, b[1] - 8, num(snow(2, y)), at='start', size=15)
        s.text(p(1.56, 0)[0], a[1] + (22 if y == 1 else -10), words, at='middle', bold=True, size=15)
    s.text(p(5, 0)[0] + 12, p(0, 9 / 5)[1] - 48, t['depth'][0], at='start', size=15)
    s.text(p(5, 0)[0] + 12, p(0, 9 / 5)[1] - 28, t['depth'][1], at='start', size=15)
    s.arrow(540, 80, 590, 80, ORANGE, 4)
    s.text(565, 106, t['step'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    assert tuple(on_the_way(PINE, QUARRY, 1)) == QUARRY
    for i, make in enumerate((message, seasons, space, algebra, mules, meadow, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
