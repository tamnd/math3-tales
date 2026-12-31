"""The seven pictures of P1 6.1, drawn from the kettle and the list in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ABEL, ALICE, LIST, OLIVER

COPPER, BUTTER, HONEY, WALL = '#c08a57', '#f2d98a', '#e3b04b', '#eef2ea'
TEXT = {
    'en': dict(
        sign=['ANY TIME BETWEEN', 'EIGHT AND NINE'], names=['Oliver', 'Alice', 'Professor Abel'], clock=['8:00', '8:10', '8:20', '8:30', '8:40', '8:50', '9:00'],
        balance='the mean of the list: 8:30', each='each weight is one evening',
        big='the copper kettle', small='the small kettle', thick=['thickness 1', 'thickness 4'], area=['1 × 1 = 1', '0.25 × 4 = 1'], hours='hours', quarter='a quarter: 15 minutes',
        has='chance that it has sung', ramp='1/4 at a quarter past eight',
        rows=['at eight: 600 evenings', 'at half past eight: 306 are left'], ten='103 in the next ten minutes', gone='it has sung already',
        side='side', unit='cm', quartercake='a quarter of the largest area',
        road=[('The bet', 'equal length, equal chance'), ('The mean', 'the middle, not a favourite'), ('The butter', 'height times length is 1'),
              ('The wet guest', 'the rest is uniform again'), ('Stretch and move', 'one U for every slice'), ('Two limits', 'squares, and no end')],
        titles=['A kettle on a stove under a painted sign. Below it three lines from eight to nine. Oliver has one piece in the middle, Alice one near the start, the professor five short pieces',
                'Six hundred small weights lie on a rod from eight to nine. A wedge holds the rod in the middle',
                'A long flat rectangle for one hour with the thickness 1, and a narrow one, a quarter as long and four times as high',
                'A straight line that rises from 0 at eight to 1 at nine. At 8:15 it is at one quarter',
                'Two rows of thin strokes over the hour. In the upper row all evenings, in the lower row only those after half past eight. The next ten minutes are coloured',
                'Ten square cakes with sides from 1 to 10 centimetres. The first five have at most a quarter of the area of the largest',
                'Six steps: bet, mean, butter, wet guest, stretch and move, two limits']),
    'vi': dict(
        sign=['LÚC NÀO CŨNG ĐƯỢC,', 'TỪ TÁM ĐẾN CHÍN'], names=['Oliver', 'Alice', 'Giáo sư Abel'], clock=['8:00', '8:10', '8:20', '8:30', '8:40', '8:50', '9:00'],
        balance='trung bình của sổ: 8:30', each='mỗi quả cân là một buổi tối',
        big='chiếc ấm đồng', small='chiếc ấm con', thick=['độ dày 1', 'độ dày 4'], area=['1 × 1 = 1', '0,25 × 4 = 1'], hours='giờ', quarter='một phần tư: 15 phút',
        has='xác suất ấm đã reo', ramp='1/4 lúc 8 giờ 15',
        rows=['lúc tám giờ: 600 buổi tối', 'lúc tám rưỡi: còn lại 306 buổi'], ten='103 buổi trong mười phút tới', gone='ấm đã reo rồi',
        side='cạnh', unit='cm', quartercake='một phần tư diện tích lớn nhất',
        road=[('Cuộc cá', 'cùng độ dài, cùng xác suất'), ('Trung bình', 'ở giữa, không hay gặp hơn'), ('Lớp bơ', 'cao nhân dài bằng 1'),
              ('Vị khách ướt', 'phần còn lại vẫn đều'), ('Kéo giãn, dời chỗ', 'một số U cho mọi lát bánh'), ('Hai chỗ phải dừng', 'bình phương, trục vô tận')],
        titles=['Ấm nước trên bếp, dưới dòng chữ viết trên tường. Phía dưới là ba vạch từ tám đến chín giờ. Oliver có một đoạn ở giữa, Alice một đoạn gần đầu, giáo sư năm mẩu ngắn',
                'Sáu trăm quả cân nhỏ nằm trên một thanh gỗ từ tám đến chín giờ. Một cái nêm đỡ thanh ở giữa',
                'Một hình chữ nhật dài và thấp cho một giờ, dày 1, và một hình hẹp, ngắn bằng một phần tư mà cao gấp bốn',
                'Một đường thẳng đi từ 0 lúc tám giờ lên 1 lúc chín giờ. Lúc 8 giờ 15 nó ở mức một phần tư',
                'Hai hàng vạch mảnh trải trên một giờ. Hàng trên là mọi buổi tối, hàng dưới chỉ còn những buổi sau tám rưỡi. Mười phút tiếp theo được tô màu',
                'Mười chiếc bánh vuông có cạnh từ 1 đến 10 xentimét. Năm chiếc đầu không quá một phần tư diện tích chiếc to nhất',
                'Sáu bước: cuộc cá, trung bình, lớp bơ, vị khách ướt, kéo giãn và dời chỗ, hai chỗ phải dừng']),
}


def kettle(s, x, y, k=1.0, fill=COPPER):
    """A kettle whose bottom has its middle at (x, y)."""
    s.add(f'<g transform="translate({x} {y}) scale({k})"><path d="M-34 0C-46 -14 -38 -46 0 -46C38 -46 46 -14 34 0Z" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
          f'<path d="M36 -14L62 -42L54 -48L28 -30Z" fill="{fill}" stroke="{INK}" stroke-width="2"/><path d="M-24 -42C-20 -78 20 -78 24 -42" fill="none" stroke="{INK}" stroke-width="5"/>'
          f'<circle cx="0" cy="-50" r="5" fill="{INK}"/></g>')


def hour(s, t, x0, y, u, labels=True, down=24, skip=()):
    """The line of the hour. It returns the place of a minute."""
    s.line(x0, y, x0 + 60 * u, y, GREY, 2)
    for k in range(7):
        s.line(x0 + 10 * k * u, y - 5, x0 + 10 * k * u, y + 5, GREY, 1.5)
        if labels and k not in skip:
            s.text(x0 + 10 * k * u, y + down, t['clock'][k], size=14)
    return lambda m: x0 + m * u


def bets(t, num):
    s = Sheet(700, 372)
    s.rect(0, 0, 700, 176, WALL)
    s.rect(0, 160, 700, 16, SAND)
    s.rect(60, 110, 150, 52, '#5b5f66', INK, 2, 4)
    for x in (92, 118, 144, 170):
        s.poly([(x, 154), (x + 14, 154), (x + 7, 132)], ORANGE)
    kettle(s, 134, 110)
    s.rect(280, 34, 290, 74, '#fff', INK, 2, 6)
    for k, words in enumerate(t['sign']):
        s.text(425, 65 + 28 * k, words, size=19, bold=True)
    s.add(kit.person('oliver', 622, 160, .82, -1), kit.person('alice', 668, 160, .82, -1))
    colours = (BLUE, ORANGE, '#398d76')
    for k, pieces in enumerate((OLIVER, ALICE, ABEL)):
        y = 216 + 46 * k
        m = hour(s, t, 160, y, 8.4, k == 2, 36)
        s.text(24, y + 5, t['names'][k], at='start', size=15, bold=True)
        for a, b in pieces:
            s.rect(m(a), y - 14, (b - a) * 8.4, 28, colours[k], INK, 1, 3, .85)
    return s


def rod(t, num):
    s = Sheet(700, 250)
    u, y = 10.4, 158
    m = hour(s, t, 38, y + 6, u, skip=(3,))
    s.rect(38, y - 2, 60 * u, 9, COPPER, INK, 1.2, 2)
    bins = [0] * 60
    for v in LIST:
        k = int(v)
        s.rect(m(k) + 1.2, y - 6 - 6.4 * bins[k], u - 2.4, 4.8, BLUE, r=1)
        bins[k] += 1
    s.poly([(m(30), y + 8), (m(30) - 15, y + 34), (m(30) + 15, y + 34)], '#fff', INK, 2)
    s.text(m(30), y + 56, t['balance'], bold=True)
    s.text(38, 26, t['each'], at='start', size=15)
    return s


def butter(t, num):
    s, y = Sheet(700, 300), 230
    s.rect(40, y, 400, 22, '#d9b382', INK, 1.5, 4)
    s.rect(40, y - 26, 400, 26, BUTTER, INK, 1.5)
    s.rect(40, y - 26, 100, 26, ORANGE, INK, 1.5, opacity=.55)
    s.text(40, y - 40, t['quarter'], at='start', size=15)
    s.text(290, y - 9, t['thick'][0], size=15)
    s.text(240, 30, t['big'], bold=True)
    s.text(240, 54, t['area'][0], size=15)
    s.rect(530, y, 100, 22, '#d9b382', INK, 1.5, 4)
    s.rect(530, y - 104, 100, 104, BUTTER, INK, 1.5)
    s.size(646, y - 104, 646, y, num(4), 8)
    s.text(580, 30, t['small'], bold=True)
    s.text(580, 54, t['area'][1], size=15)
    s.text(580, 116, t['thick'][1], size=15)
    s.text(40, y + 44, num(0), size=14)
    s.text(440, y + 44, num(1), size=14)
    s.text(240, y + 44, t['hours'], size=14)
    s.text(530, y + 44, num(0), size=14)
    s.text(580, y + 44, t['hours'], size=14)
    s.text(630, y + 44, num(.25), size=14)
    return s


def ramp(t, num):
    s = Sheet(700, 270)
    x0, y0, u, h = 120, 220, 8.4, 160
    for v in (.25, .5, .75, 1):
        s.line(x0, y0 - v * h, x0 + 60 * u, y0 - v * h, PALE, 1.5)
        s.text(x0 - 12, y0 - v * h + 5, num(v), at='end', size=14)
    s.text(x0 - 12, y0 + 5, num(0), at='end', size=14)
    m = hour(s, t, x0, y0, u)
    s.line(x0, y0, x0, y0 - h - 12, GREY, 1.5)
    s.line(m(15), y0, m(15), y0 - h / 4, ORANGE, 2, '5 5')
    s.line(x0, y0 - h / 4, m(15), y0 - h / 4, ORANGE, 2, '5 5')
    s.line(x0, y0, m(60), y0 - h, BLUE, 3.5)
    s.dot(m(15), y0 - h / 4, ORANGE)
    s.text(m(15) + 22, y0 - h / 4 + 26, t['ramp'], at='start', size=15)
    s.text(x0 - 4, 30, t['has'], at='start', size=15, bold=True)
    return s


def wet(t, num):
    s, u = Sheet(700, 290), 10
    for row, y in enumerate((100, 220)):
        m = hour(s, t, 50, y, u, True)
        s.text(50, y - 60, t['rows'][row], at='start', bold=True)
        if row:
            s.rect(m(0), y - 46, 30 * u, 46, PALE, r=3, opacity=.7)
            s.text(m(15), y - 17, t['gone'], GREY, size=15)
            s.rect(m(30), y - 46, 10 * u, 46, ORANGE, r=3, opacity=.18)
        for v in LIST:
            if row == 0 or v >= 30:
                s.line(m(v), y - 8, m(v), y - 38, ORANGE if row and v < 40 else BLUE, 1)
    s.text(350, 274, t['ten'], size=15)
    s.line(400, 258, 400, 226, ORANGE, 1.5)
    return s


def cakes(t, num):
    s, x, y = Sheet(700, 230), 22, 172
    for a in range(1, 11):
        w = 10.4 * a
        s.rect(x, y - w, w, w, HONEY if a <= 5 else '#f3dfb0', INK, 1.5, 2)
        s.text(x + w / 2, y + 22, a, size=15, bold=True)
        if a == 10:
            s.line(x, y - w / 2, x + w, y - w / 2, INK, 1.2, '4 4')
            s.line(x + w / 2, y, x + w / 2, y - w, INK, 1.2, '4 4')
        x += w + 8.6
    s.text(22, y + 46, f"{t['side']}, {t['unit']}", at='start', size=15)
    s.rect(22, 24, 24, 18, HONEY, INK, 1.2, 2)
    s.text(56, 39, '≤ 25 cm²: ' + t['quartercake'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'], w=210)
    return s


def draw(lang, t, num):
    for n, (make, title) in enumerate(zip((bets, rod, butter, ramp, wet, cakes, road), t['titles'], strict=True), 1):
        make(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
