"""The six pictures of the workshop of D1 Chapter 15, drawn from the numbers of sums.py."""
from math import cos, pi, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import TOP, runs

GOLD = '#c79a2b'
ISLANDS = [(130, 190), (220, 115), (330, 170), (430, 110), (590, 150), (640, 240), (480, 230), (290, 270)]
TEXT = {
    'en': dict(hers='nine tenths', his='one tenth', book='for the keeper', post='for the mayor',
               who=['you named it', 'open, empty', 'closed'],
               ways=['First way: each lid once', 'Second way: back into the bag'],
               share='share of throws with the hollow side up', throws='number of throws', true='the true chance 0.6',
               home='harbour',
               road=[('Weights', '1000 mornings'), ('New facts', 'the needle falls'), ('Strangers', 'the sixth throw'), ('The mean', 'ten hats, one right'),
                     ('How far', 'Pell and Dray'), ('Full sets', 'one cake, ten clouds'), ('To exist', 'a mean below 1'), ('One day', 'and one tenth')],
               titles=['A medal from which a slice of one tenth is cut, and the slice beside an envelope',
                       'Three cupboards: the first is named, the second is open and empty, the third is closed',
                       'Left: four jars, each joined to one of four lids. Right: four jars and a bag, from which one lid comes three times',
                       'Three lines for the share after 1 to 400 throws. They jump at first and then come near the dashed line at 0.6',
                       'Eight boxes with arrows: weights, new facts, strangers, the mean, how far, full sets, to exist, one day',
                       'Eight islands and a harbour, joined to one round, with the sun low over the water']),
    'vi': dict(hers='chín phần mười', his='một phần mười', book='của bác giữ trạm', post='của ngài thị trưởng',
               who=['tủ bạn chỉ', 'mở, rỗng', 'còn đóng'],
               ways=['Cách thứ nhất: mỗi nắp một lần', 'Cách thứ hai: trả nắp vào túi'],
               share='tỉ lệ số lần mặt lõm ngửa lên', throws='số lần tung', true='xác suất thật 0,6',
               home='bến cảng',
               road=[('Trọng lượng', '1000 buổi sáng'), ('Tin mới', 'kim đã tụt'), ('Người dưng', 'lần tung thứ sáu'), ('Trung bình', 'mười mũ, một đúng'),
                     ('Bao xa', 'Pell và Dray'), ('Trọn bộ', 'một bánh, mười mây'), ('Tồn tại', 'trung bình dưới 1'), ('Một ngày', 'và một phần mười')],
               titles=['Tấm huy chương bị cưa mất một phần mười, miếng cưa nằm cạnh chiếc phong bì',
                       'Ba cái tủ: tủ thứ nhất được chỉ, tủ thứ hai mở và rỗng, tủ thứ ba còn đóng',
                       'Bên trái: bốn cái lọ, mỗi lọ nối với một trong bốn cái nắp. Bên phải: bốn cái lọ và cái túi, có một nắp được rút ba lần',
                       'Ba đường ghi tỉ lệ sau 1 đến 400 lần tung. Lúc đầu chúng nhảy, về sau tiến gần vạch đứt ở 0,6',
                       'Tám ô nối bằng mũi tên: trọng lượng, tin mới, người dưng, trung bình, bao xa, trọn bộ, tồn tại, một ngày',
                       'Tám hòn đảo và bến cảng nối thành một vòng, mặt trời xuống thấp trên mặt nước']),
}


def slice_path(x, y, r, start, end):
    """A slice of a disc. The angles are parts of the full turn, with the clock from the top."""
    a, b = 2 * pi * start, 2 * pi * end
    return (f'M{x:.1f} {y:.1f}L{x + r * sin(a):.1f} {y - r * cos(a):.1f}'
            f'A{r} {r} 0 {int(end - start > .5)} 1 {x + r * sin(b):.1f} {y - r * cos(b):.1f}z')


def medal(t, num):
    s = Sheet(700, 290)
    s.poly([(176, 10), (206, 10), (232, 62), (208, 74)], BLUE, INK, 1.2, .5)
    s.poly([(254, 10), (224, 10), (198, 62), (222, 74)], BLUE, INK, 1.2, .5)
    s.path(slice_path(215, 146, 82, .3, 1.2), GOLD, INK, 2, .45)
    s.text(215, 254, t['hers'], bold=True)
    s.text(215, 277, t['book'], size=15)
    s.path(slice_path(385, 170, 82, .2, .3), GOLD, INK, 2, .45)
    s.rect(500, 120, 150, 92, SAND, INK, 1.5, r=3)
    s.poly([(500, 120), (575, 172), (650, 120)], stroke=INK, width=1.5, closed=False)
    s.arrow(478, 170, 494, 170, INK, 2)
    s.text(575, 254, t['his'], bold=True)
    s.text(575, 277, t['post'], size=15)
    return s


def cupboards(t, num):
    s = Sheet(700, 290)
    for i, x in enumerate((90, 290, 490)):
        s.rect(x, 50, 120, 170, SAND, INK, 2, r=3)
        if i == 1:
            s.rect(x + 8, 58, 104, 154, '#fff', INK, 1.5)
            s.line(x + 8, 135, x + 112, 135, INK, 1.5)
            s.poly([(x + 112, 58), (x + 158, 74), (x + 158, 228), (x + 112, 212)], SAND, INK, 1.5)
        else:
            s.rect(x + 8, 58, 104, 154, SAND, INK, 1.5)
            s.dot(x + 100, 138, INK, 4)
        s.text(x + 60, 36, i + 1, bold=True, size=18)
        s.text(x + 60, 262, t['who'][i], bold=i == 0)
    s.rect(82, 42, 136, 186, 'none', ORANGE, 4, r=6)
    return s


def jar(s, x, y, w):
    s.rect(x - w / 2, y, w, 46, BLUE, INK, 1.5, r=6, opacity=.15)
    s.rect(x - w / 2 + 4, y - 7, w - 8, 7, '#fff', INK, 1.5)


def lids(t, num):
    s = Sheet(700, 300)
    sizes = (30, 42, 54, 66)
    for x0, name in ((20, t['ways'][0]), (370, t['ways'][1])):
        s.text(x0 + 155, 28, name, bold=True)
        for k, w in enumerate(sizes):
            jar(s, x0 + 40 + 78 * k, 210, w)
            s.text(x0 + 40 + 78 * k, 280, k + 1)
    spots = [60 + 78 * k for k in range(4)]
    for k, w in enumerate(sizes):
        s.rect(spots[k] - w / 2 + 2, 78, w - 4, 11, ORANGE, INK, 1.3, r=2, opacity=.5)
        s.text(spots[k], 68, k + 1)
    for jar_no, lid in enumerate((2, 1, 3, 0)):
        s.line(spots[lid], 94, spots[jar_no], 198, GREY, 2)
    x = 525
    s.path(f'M{x - 62} 80Q{x - 82} 150 {x - 40} 150H{x + 40}Q{x + 82} 150 {x + 62} 80Q{x} 62 {x - 62} 80z', SAND, INK, 1.5)
    for (dx, dy), k in zip(((-32, 88), (24, 88), (-24, 109), (12, 130)), range(4), strict=True):
        w = sizes[k]
        s.rect(x + dx - w / 2 + 2, dy, w - 4, 11, ORANGE, INK, 1.3, r=2, opacity=.5)
    for k in range(4):
        s.line(x + (k - 1.5) * 18, 154, 410 + 78 * k, 198, GREY, 2)
    for k, lid in enumerate((2, 2, 1, 2)):
        px, py = x + (k - 1.5) * 18, 154
        qx, qy = 410 + 78 * k, 198
        s.dot((px + qx) / 2, (py + qy) / 2, INK, 11, lid + 1)
    return s


def shares(t, num):
    s = Sheet(700, 330)
    x0, y0, w, h = 70, 270, 590, 220

    def at(n, v):
        return x0 + w * n / 400, y0 - h * v
    for v in (0, .2, .4, .6, .8, 1):
        s.line(x0 - 5, y0 - h * v, x0, y0 - h * v, INK, 1.2)
        s.text(x0 - 10, y0 - h * v + 5, num(v), at='end', size=15)
    for n in (100, 200, 300, 400):
        s.line(x0 + w * n / 400, y0, x0 + w * n / 400, y0 + 5, INK, 1.2)
        s.text(x0 + w * n / 400, y0 + 22, n, size=15)
    s.line(x0, y0, x0, y0 - h, INK, 1.5)
    s.line(x0, y0, x0 + w, y0, INK, 1.5)
    for series, colour in zip(runs(), (BLUE, ORANGE, GREY), strict=True):
        s.curve([at(n, v) for n, v in enumerate(series, 1)], colour, 2)
    s.line(*at(0, TOP), *at(400, TOP), INK, 1.8, dash='7 5')
    s.text(x0 + w, at(0, .82)[1], t['true'], at='end', bold=True)
    s.text(16, 26, t['share'], at='start', size=15)
    s.text(x0 + w / 2, 318, t['throws'], size=15)
    assert all(abs(series[-1] - TOP) < .1 and sqrt(TOP * (1 - TOP) / 400) < .025 for series in runs())
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'], each=4, w=150)
    return s


def islands(t, num):
    s = Sheet(700, 320)
    s.rect(0, 62, 700, 258, BLUE, opacity=.1)
    s.path('M560 62a46 46 0 0 1 92 0z', ORANGE, INK, 1.2, .5)
    s.line(0, 62, 700, 62, GREY, 1.5)
    home = (60, 280)
    ring = [home, *ISLANDS, home]
    for a, b in zip(ring, ring[1:], strict=False):
        s.line(*a, *b, INK, 2, dash='7 5')
    for x, y in ISLANDS:
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="25" ry="14" fill="{SAND}" stroke="{INK}" stroke-width="1.5"/>')
        s.line(x, y - 2, x, y - 18, INK, 2)
        s.dot(x, y - 21, GOLD, 5)
    s.dot(*home, INK, 9)
    s.text(60, 308, t['home'], bold=True)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((medal, cupboards, lids, shares, road, islands), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
