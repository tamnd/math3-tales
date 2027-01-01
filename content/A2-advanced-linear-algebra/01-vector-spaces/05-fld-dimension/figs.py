"""The seven pictures of A2 1.5: lamps and cords, what two sets of cords reach, the exchange, seven dots, seven cards, the road."""
from math import cos, radians, sin

from kit import cat, person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import ALICE, DOTS, OLIVER, SETTINGS, planes, pulls

LIT, DARK = '#f2b632', '#ffffff'
PLACE = {(1, 0, 0): (350, 34), (0, 1, 0): (160, 344), (0, 0, 1): (540, 344),
         (1, 1, 0): (255, 189), (1, 0, 1): (445, 189), (0, 1, 1): (350, 344), (1, 1, 1): (350, 240.7)}
TEXT = {
    'en': dict(
        cords='the cords', reached='{} of 8 settings', full='all 8 settings', old='old jars', new='new jars',
        road=[('Lamps and cords', 'two pulls are none'), ('Oliver', 'only 4 settings'), ('Alice', 'all 8, in one way'),
              ('The number', '2 · 2 · 2 = 8, so three'), ('Exchange', 'over each field'), ('Seven and seven', 'lines and planes')],
        titles=['Three lamps in a dark passage with three cords. Lamps 1 and 2 are lit. The cat hangs on the first cord, Oliver looks up with a newspaper',
                'Three cords, tied to lamps 1 and 2, 2 and 3, 1 and 3. Of the eight settings four are marked: 000, 110, 011, 101',
                'Three cords, tied to lamp 1, to lamps 1 and 2, and to all three. All eight settings are marked',
                'Four rows of three jars. In each row one more old jar a has been replaced by a new jar b',
                'A triangle with seven dots: 100, 010 and 001 at the corners, 110, 101 and 011 in the middle of the sides, 111 in the centre. Six straight strokes and a circle',
                'A row with the seven signs and their dots, from 001 to 111. Below it seven round cards with three of the signs each', 'Six steps: lamps and cords, Oliver, Alice, the number, exchange, seven and seven']),
    'vi': dict(
        cords='các dây', reached='{} trong 8 trạng thái', full='đủ 8 trạng thái', old='lọ cũ', new='lọ mới',
        road=[('Đèn và dây', 'kéo hai lần là không'), ('Oliver', 'chỉ 4 trạng thái'), ('Alice', 'đủ 8, mỗi cái một cách'),
              ('Con số', '2 · 2 · 2 = 8, vậy là ba'), ('Thế chỗ', 'trên trường nào cũng được'), ('Bảy và bảy', 'đường và mặt phẳng')],
        titles=['Ba ngọn đèn ở lối đi tối, có ba sợi dây. Đèn 1 và 2 đang sáng. Con mèo níu sợi dây thứ nhất, Oliver cầm tờ báo ngước nhìn',
                'Ba sợi dây, buộc vào đèn 1 và 2, đèn 2 và 3, đèn 1 và 3. Trong tám trạng thái có bốn trạng thái được đánh dấu: 000, 110, 011, 101',
                'Ba sợi dây, buộc vào đèn 1, vào đèn 1 và 2, và vào cả ba đèn. Cả tám trạng thái đều được đánh dấu',
                'Bốn hàng, mỗi hàng ba lọ. Mỗi hàng có thêm một lọ cũ a được thay bằng lọ mới b',
                'Tam giác có bảy chấm: 100, 010 và 001 ở các đỉnh, 110, 101 và 011 ở giữa các cạnh, 111 ở tâm. Có sáu nét thẳng và một vòng tròn',
                'Một hàng ghi bảy hình và chấm của mỗi hình, từ 001 đến 111. Bên dưới là bảy thẻ tròn, mỗi thẻ có ba trong bảy hình', 'Sáu bước: đèn và dây, Oliver, Alice, con số, thế chỗ, bảy và bảy']),
}


def lamp(s, x, y, on, r=16, label=None):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{LIT if on else DARK}" stroke="{INK}" stroke-width="1.8"/>')
    if label:
        s.text(x, y + 5.5, label, bold=True)


def passage(t, num):
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#2f3040')
    s.rect(0, 296, 700, 34, '#4a4438')
    for x in (150, 350):
        s.path(f'M{x} 60L{x - 98} 296H{x + 98}Z', fill='#fdf6de', opacity=.85)
    s.rect(30, 16, 640, 8, '#6b4a2c')
    for k, x in enumerate((150, 350, 550)):
        s.line(x, 24, x, 48, GREY, 3)
        lamp(s, x, 66, k < 2, 20, k + 1)
    for (a, b), x, y in (((150, 350), 250, 224), ((350, 550), 450, 170), ((150, 550), 610, 170)):
        s.line(a + 14, 82, x, 112, ORANGE, 2.5)
        s.line(b + (-14 if b > x else 14), 82, x, 112, ORANGE, 2.5)
        s.line(x, 112, x, y, ORANGE, 2.5)
        s.dot(x, y + 4, ORANGE, 7)
    s.add(cat(250, 300, .8, INK, 1), person('oliver', 380, 312, 1.0, -1, 60), person('alice', 520, 312, 1.0, -1))
    s.rect(394, 246, 30, 40, '#fff', INK, 1.5, 2)
    for k in range(4):
        s.line(399, 254 + 8 * k, 419, 254 + 8 * k, GREY, 1.5)
    return s


def reach(cords):
    def picture(t, num):
        s = Sheet(700, 270)
        ways = pulls(cords)
        s.text(150, 26, t['cords'], bold=True)
        for k, c in enumerate(cords):
            y = 70 + 72 * k
            s.text(48, y + 6, ''.join(map(str, c)), size=18, bold=True)
            for j, a in enumerate(c):
                x = 116 + 62 * j
                if a:
                    s.dot(x, y, ORANGE, 23)
                lamp(s, x, y, False, 16, j + 1)
        s.line(290, 16, 290, 254, GREY, 1.2)
        s.text(496, 26, t['full'] if len(ways) == 8 else t['reached'].format(len(ways)), bold=True)
        for k, v in enumerate(SETTINGS):
            x, y = 312 + 190 * (k // 4), 46 + 54 * (k % 4)
            ok = v in ways
            s.rect(x, y, 176, 44, BLUE if ok else '#fff', None if ok else GREY, 1.2, 6, .16 if ok else 1)
            s.text(x + 34, y + 28, ''.join(map(str, v)), INK if ok else GREY, bold=ok)
            for j, a in enumerate(v):
                lamp(s, x + 82 + 34 * j, y + 22, a, 12)
        return s
    return picture


def exchange(t, num):
    s = Sheet(700, 160)
    rows = (('a₁', 'a₂', 'a₃'), ('b₁', 'a₂', 'a₃'), ('b₁', 'a₂', 'b₂'), ('b₁', 'b₃', 'b₂'))
    for i, row in enumerate(rows):
        x = 16 + 176 * i
        s.rect(x, 16, 138, 86, SAND, INK, 1.8, 8)
        for j, name in enumerate(row):
            new = name[0] == 'b'
            s.dot(x + 27 + 42 * j, 59, ORANGE if new else BLUE, 18)
            s.text(x + 27 + 42 * j, 65, name, '#fff', bold=True)
        if i:
            s.arrow(x - 34, 59, x - 6, 59, INK, 2.5)
    s.text(85, 134, t['old'], bold=True)
    s.text(613, 134, t['new'], bold=True)
    return s


def dots(t, num):
    s = Sheet(700, 384)
    a, b, c = PLACE[1, 0, 0], PLACE[0, 1, 0], PLACE[0, 0, 1]
    s.poly([a, b, c], stroke=BLUE, width=4)
    for top, foot in ((a, (0, 1, 1)), (b, (1, 0, 1)), (c, (1, 1, 0))):
        s.line(*top, *PLACE[foot], BLUE, 4)
    s.ring(350, 240.7, 105, colour=ORANGE, width=4, dash='')
    for v, (x, y) in PLACE.items():
        s.dot(x, y, ORANGE if v in OLIVER else INK, 24)
        s.text(x, y + 6, ''.join(map(str, v)), '#fff', bold=True)
    return s


def sign(s, k, x, y, r=13):
    """The sign of the dot number k."""
    ring = lambda n, turn=90, q=1.0: [(x + (r if i % 2 == 0 else r * q) * cos(radians(turn + 360 * i / n)), y - (r if i % 2 == 0 else r * q) * sin(radians(turn + 360 * i / n))) for i in range(n)]  # noqa: E731
    if k == 0:
        s.dot(x, y, LIT, r)
    elif k == 1:
        s.poly(ring(3), '#2f7d4f')
    elif k == 2:
        s.poly(ring(4, 45), BLUE)
    elif k == 3:
        s.poly(ring(10, 90, .45), ORANGE)
    elif k == 4:
        s.path(f'M{x - 4} {y - r}h8v{r - 4}h{r - 4}v8h{4 - r}v{r - 4}h-8v{4 - r}h{4 - r}v-8h{r - 4}z', '#b03a48')
    elif k == 5:
        s.ring(x, y, r - 3, colour='#7a4fa3', width=5, dash='')
    else:
        s.path(f'M{x} {y + r}C{x - 2 * r} {y - 2} {x - r} {y - 1.4 * r} {x} {y - .45 * r}C{x + r} {y - 1.4 * r} {x + 2 * r} {y - 2} {x} {y + r}Z', INK)


def cards(t, num):
    s = Sheet(700, 340)
    for k, v in enumerate(DOTS):
        sign(s, k, 32 + 97 * k, 24, 13)
        s.text(54 + 97 * k, 30, ''.join(map(str, v)), at='start', bold=True)
    for i, plane in enumerate(planes()):
        x, y = (90 + 173 * i, 126) if i < 4 else (177 + 173 * (i - 4), 264)
        s.add(f'<circle cx="{x}" cy="{y}" r="64" fill="{SAND}" stroke="{INK}" stroke-width="2"/>')
        for j, v in enumerate(plane):
            w = radians(90 + 120 * j + 25 * i)
            sign(s, DOTS.index(v), x + 34 * cos(w), y - 34 * sin(w), 15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((passage, reach(OLIVER), reach(ALICE), exchange, dots, cards, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
