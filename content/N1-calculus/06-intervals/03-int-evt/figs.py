"""The seven pictures of N1 6.3, drawn from the ridges and the pebbles in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import PEBBLES, crest, ridge, wall

TEXT = {
    'en': dict(
        whole='the whole ridge', last='the last metre', m='metres from the beginning', y='height (m)', gone='missing', ceil='ceiling 1,250', roof='the sunk stone', nap='the wall on the napkin',
        km='kilometres from the end', peak='peak: 1,240', noend='no value at 0', one='near 1 km', four='near 4 km', kx='place (km)', M='M = 1,300', hc='if h(c) were 4 m below M', under='below M', band='2 m up and down',
        pebbles='pebbles must lie higher than this', stretch='stretch around c', top='top', end='end', low='lowest', kbeg='kilometres from the beginning', strip='all heights', big='M', small='m',
        road=[('Lowest ceiling M', 'maybe nobody touches it'), ('Pebble n', 'less than 1/n below M'), ('They crowd', 'at one place c'),
              ('c is there', 'because both ends are'), ('No jump at c', 'so h(c) = M'), ('Still open', 'how many? where?')], comma=','),
    'vi': dict(
        whole='cả sống núi', last='mét cuối cùng', m='khoảng cách từ điểm đầu (m)', y='độ cao (m)', gone='bị mất', ceil='trần 1250', roof='hòn đá bị sụt', nap='bức tường trên khăn giấy',
        km='khoảng cách đến đầu tường (km)', peak='đỉnh: 1240', noend='tại 0 không có giá trị', one='gần kilômét 1', four='gần kilômét 4', kx='chỗ đặt (km)', M='M = 1300', hc='nếu h(c) dưới trần 4 m', under='dưới M', band='lên xuống 2 m',
        pebbles='sỏi phải nằm cao hơn mức này', stretch='quãng quanh c', top='đỉnh', end='đầu mút', low='thấp nhất', kbeg='khoảng cách từ điểm đầu (km)', strip='mọi độ cao', big='M', small='m',
        road=[('Trần thấp nhất M', 'có khi không ai chạm'), ('Viên sỏi số n', 'dưới M chưa đến 1/n'), ('Sỏi dồn đông', 'về một chỗ c'),
              ('c có thật', 'vì đường đủ hai đầu'), ('Không nhảy bậc', 'nên h(c) = M'), ('Còn để ngỏ', 'mấy chỗ? ở đâu?')], comma=''),
}
TEXT['en']['titles'] = ['Left: a ridge that rises to a missing end point at 1,250 metres. Right: its last metre with flags at 1 metre, 50 centimetres and 10 centimetres from the edge',
                        'Left: a roof whose peak point lies 10 metres deeper. Right: a curve that rises without end toward a missing point',
                        'Two enlarged pieces of the ridge. Pebbles 1, 3 and 5 come close to 1 kilometre, pebbles 2, 4 and 6 to 4 kilometres',
                        'A dashed ceiling M. Four metres below it a point c, a band around its height, and the piece of the path in the band. The pebbles must lie above the band',
                        'The ridge with a rounded top at 1 kilometre, a hollow at 3 kilometres and an end at 4 kilometres that is as high as the top',
                        'Lines go from the ridge to a vertical strip that reaches from 1,100 to 1,300',
                        'Six boxes: lowest ceiling, pebble n, they crowd, c is there, no jump, what is still open']
TEXT['vi']['titles'] = ['Bên trái: một sống núi dốc lên đến điểm cuối bị mất ở 1250 mét. Bên phải: mét cuối cùng, với ba lá cờ cách mép 1 mét, 50 xentimét và 10 xentimét',
                        'Bên trái: một mái nhà có điểm trên đỉnh nằm thấp hơn 10 mét. Bên phải: một đường cong lên cao mãi về phía một điểm bị thiếu',
                        'Hai mẩu sống núi phóng to. Các viên sỏi 1, 3, 5 đến gần kilômét 1, các viên 2, 4, 6 đến gần kilômét 4',
                        'Trần M là đường nét đứt. Thấp hơn bốn mét là điểm c, một dải quanh độ cao của c và khúc đường nằm trong dải. Sỏi phải nằm cao hơn dải',
                        'Sống núi có đỉnh tròn ở kilômét 1, chỗ trũng ở kilômét 3 và đầu mút ở kilômét 4 cao bằng đỉnh',
                        'Các đường kẻ đi từ sống núi đến một dải đứng, từ 1100 đến 1300',
                        'Sáu ô: trần thấp nhất, viên sỏi số n, sỏi dồn đông, c có thật, không nhảy bậc, điều còn để ngỏ']


def big(t, n):
    """1,249.75 in English and 1249,75 in Vietnamese."""
    words = f'{n:,}'
    return words if t['comma'] else words.replace(',', '').replace('.', ',')


def frame(s, t, box, xs, ys, xname, xnum=str, ynum=None):
    """A small graph in the box (left, top, width, height). It returns the function from values to places."""
    (x0, y0, w, h), (a, b), (c, d) = box, (xs[0], xs[-1]), (ys[0], ys[-1])

    def at(x, y):
        return x0 + float(x - a) / float(b - a) * w, y0 + h - float(y - c) / float(d - c) * h
    for v in ys:
        s.line(*at(a, v), *at(b, v), PALE, 1)
        s.text(x0 - 8, at(a, v)[1] + 5, (ynum or (lambda n: big(t, n)))(v), '#666', at='end', size=14)
    for v in xs:
        s.line(at(v, c)[0], y0 + h, at(v, c)[0], y0 + h + 5, GREY, 1.2)
        s.text(at(v, c)[0], y0 + h + 21, xnum(v), '#666', size=14)
    s.line(x0, y0 + h, x0 + w, y0 + h, GREY, 1.5)
    s.line(x0, y0 + h, x0, y0 - 8, GREY, 1.5)
    s.text(x0 + w / 2, y0 + h + 44, xname, size=15)
    return at


def flag(s, x, y):
    s.line(x, y, x, y - 44, INK, 2.5)
    s.poly([(x, y - 44), (x - 26, y - 36), (x, y - 27)], fill=ORANGE)


def missing(s, x, y):
    s.dot(x, y, '#fff', 6)
    s.ring(x, y, 6, colour=BLUE, width=2.5, dash='')


def first(t, num):
    s = Sheet(700, 330)
    s.text(195, 24, t['whole'], bold=True)
    at = frame(s, t, (70, 70, 240, 190), (0, 50, 100), (1200, 1225, 1250), t['m'])
    s.line(*at(0, 1250), *at(100, 1250), ORANGE, 2, '7 6')
    s.line(*at(0, ridge(0)), *at(100, ridge(100)), BLUE, 3.5)
    missing(s, *at(100, 1250))
    s.text(at(100, 1250)[0] - 4, at(100, 1250)[1] - 14, t['gone'], at='end', size=15)
    s.text(545, 24, t['last'], bold=True)
    at = frame(s, t, (440, 70, 230, 190), (99, 99.5, 100), (1249.5, 1249.75, 1250), t['m'], num)
    s.line(*at(99, 1250), *at(100, 1250), ORANGE, 2, '7 6')
    s.line(*at(99, ridge(99)), *at(100, 1250), BLUE, 3.5)
    for x in (99.02, 99.5, 99.9):
        flag(s, *at(x, ridge(99) + (x - 99) / 2))
    missing(s, *at(100, 1250))
    s.text(20, 48, t['y'], at='start', size=15)
    return s


def two(t, num):
    s = Sheet(700, 330)
    s.text(195, 24, t['roof'], bold=True)
    at = frame(s, t, (70, 60, 240, 200), (0, 50, 100), (1225, 1230, 1235, 1240, 1245, 1250), t['m'])
    s.curve([at(0, 1225), at(50, 1250), at(100, 1225)], BLUE, 3.5)
    missing(s, *at(50, 1250))
    s.line(at(50, 0)[0], at(0, 1250)[1] + 10, at(50, 0)[0], at(0, 1240)[1] - 8, GREY, 1.5, '4 4')
    s.dot(*at(50, 1240), BLUE, 6)
    s.text(at(50, 0)[0], at(0, 1240)[1] + 24, t['peak'], size=15)
    s.text(545, 24, t['nap'], bold=True)
    at = frame(s, t, (440, 60, 230, 200), (0, .25, .5, .75, 1), (0, 500, 1000, 1500, 2000), t['km'], num)
    s.curve([at(x / 200, wall(x / 200)) for x in range(10, 201)], BLUE, 3.5)
    s.arrow(*at(.0505, 1960), *at(.0475, 2180), BLUE, 3.5)
    s.text(at(.12, 0)[0] + 20, at(0, 1500)[1] - 8, t['noend'], at='start', size=15)
    s.text(20, 48, t['y'], at='start', size=15)
    return s


def pebbles(t, num):
    s = Sheet(700, 340)
    for box, xs, name, which, shape in (((86, 70, 250, 200), (.94, .96, .98, 1), t['one'], (0, 2, 4), 13), ((430, 70, 250, 200), (3.9985, 3.999, 3.9995, 4), t['four'], (1, 3, 5), 13)):
        s.text(box[0] + 125, 24, name, bold=True)
        at = frame(s, t, box, xs, (1299.4, 1299.6, 1299.8, 1300), t['kx'], lambda n: big(t, n), lambda n: big(t, n) if box[0] < 200 else '')
        s.line(*at(xs[0], 1300), *at(xs[-1], 1300), ORANGE, 2, '7 6')
        a, b = xs[0], xs[-1]
        curve = [(a + (b - a) * i / 60) for i in range(61)]
        s.curve([at(x, crest(x)) for x in curve if crest(x) >= 1299.4], BLUE, 3)
        for k in which:
            s.dot(*at(float(PEBBLES[k]), float(crest(PEBBLES[k]))), INK, shape, k + 1)
        s.dot(*at(b, 1300), ORANGE, 6)
    s.text(20, 48, t['y'], at='start', size=15)
    s.text(676, 54, t['M'], ORANGE, at='end', size=15, bold=True)
    return s


def bet(t, num):
    s = Sheet(700, 350)

    def at(x, h):                                                                # h is metres below or above M, x is a place on the sheet
        return x, 64 - h * 38
    s.line(*at(60, 0), *at(640, 0), ORANGE, 2.5, '8 6')
    s.text(640, 52, t['M'], ORANGE, at='end', bold=True)
    s.rect(200, at(0, -2)[1], 300, 4 * 38, BLUE, opacity=.13)
    s.line(*at(60, -1), *at(640, -1), INK, 1.5, '3 5')
    s.text(66, at(0, -1)[1] - 8, t['pebbles'], at='start', size=15)
    path = [(120 + 5 * i, -4 + 1.75 * ((120 + 5 * i - 350) / 150) + .6 * ((120 + 5 * i - 350) / 150)**2 * (1 if i > 46 else -1) * .35) for i in range(93)]
    s.curve([at(x, h) for x, h in path], INK, 3)
    s.dot(*at(350, -4), INK, 7)
    s.text(350, at(0, -4)[1] + 28, 'c', italic=True, bold=True)
    s.text(212, at(0, -2)[1] + 24, t['hc'], at='start', bold=True)
    s.text(184, at(0, -2)[1] - 14, t['under'], at='end', size=15)
    for h, words in ((-2, '2 m'), (-4, '4 m'), (-6, '6 m')):
        s.line(190, at(0, h)[1], 200, at(0, h)[1], INK, 1.5)
        s.text(184, at(0, h)[1] + 5, words, at='end', size=15)
    s.text(512, at(0, -4)[1] + 40, t['band'], at='start', size=15)
    s.size(200, 314, 500, 314, t['stretch'], gap=4)
    return s


def whole(s, t, box, colour=BLUE):
    at = frame(s, t, box, (0, 1, 2, 3, 4), (1100, 1150, 1200, 1250, 1300), t['kbeg'])
    s.curve([at(k / 40, crest(k / 40)) for k in range(161)], colour, 3.5)
    s.text(20, 26, t['y'], at='start', size=15)
    return at


def crests(t, num):
    s = Sheet(700, 340)
    at = whole(s, t, (80, 60, 560, 210))
    s.line(*at(0, 1300), *at(4, 1300), ORANGE, 2, '8 6')
    for x, name, dy, side in ((1, t['top'], -12, 'middle'), (4, t['end'], -12, 'middle')):
        s.dot(*at(x, 1300), ORANGE, 8)
        s.text(at(x, 0)[0], at(0, 1300)[1] + dy, name, at=side, bold=True)
    for x, dx, side in ((0, 16, 'start'), (3, 0, 'middle')):
        s.dot(*at(x, 1100), INK, 7)
        s.text(at(x, 0)[0] + dx, at(0, 1100)[1] - (14 if x else 10), t['low'], at=side, size=15)
    return s


def strip(t, num):
    s = Sheet(700, 340)
    at = whole(s, t, (80, 60, 430, 210))
    for k in range(0, 161, 4):
        x, y = at(k / 40, crest(k / 40))
        s.line(x, y, 566, y, ORANGE, .8)
    s.curve([at(k / 40, crest(k / 40)) for k in range(161)], BLUE, 3.5)
    a, b = at(0, 1300)[1], at(0, 1100)[1]
    s.rect(566, a, 26, b - a, ORANGE)
    s.text(604, a + 6, f"{t['big']} = {big(t, 1300)}", at='start', bold=True)
    s.text(604, b + 4, f"{t['small']} = {big(t, 1100)}", at='start', bold=True)
    s.text(604, (a + b) / 2 + 5, t['strip'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


PICTURES = [first, two, pebbles, bet, crests, strip, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    assert SAND
    both(draw, TEXT)
