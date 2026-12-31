"""The six pictures of D1 11.6, drawn from the nets and the telegrams in sums.py."""
from math import cos, pi, sin

from sheet import INK, ORANGE, SAND, Sheet, both
from sums import BAKER, FORMS, FOUR, MANY, NET, ROW, STAR, degree, net_of, pair, read, write

GOLD, DIM = '#f6c945', '#c4c8ce'
AT = dict(zip(range(1, 8), [(60, 50), (230, 40), (420, 40), (90, 190), (270, 180), (410, 170), (580, 110)], strict=True))
TEXT = {
    'en': dict(
        nets='{} nets', star='star', row='row',
        road=[('Nets with numbers', 'sixteen on four islands'), ('Telegram', 'the smallest leaf goes'), ('Read back', 'missing numbers are leaves'), ('Every list', 'gives one net'),
              ('Count', 'telegrams, not nets'), ('Forms', 'are something else')],
        titles=['The sixteen nets on the islands 1 to 4. In four of them one island is joined to all others',
                'Six small maps of the net 12, 25, 45, 56, 36, 67. In each step the smallest leaf goes, and the telegram grows: 2 5 6 5 6',
                'Six small drawings with seven islands round a circle. The cables 24, 34, 15, 14, 47, 67 come one after the other',
                'Left the star with 5 in the middle, right the row 1 to 7',
                'The six forms of nets on six islands with the numbers 360, 360, 360, 120, 90 and 6',
                'Six steps: nets with numbers, telegram, read back, every list, count, forms']),
    'vi': dict(
        nets='{} tấm lưới', star='hình sao', row='hình dãy',
        road=[('Lưới có đánh số', 'mười sáu trên bốn đảo'), ('Bức điện', 'gỡ lá nhỏ nhất'), ('Đọc ngược lại', 'số vắng mặt là lá'), ('Dãy nào cũng được', 'cho ra một tấm lưới'),
              ('Đếm', 'bức điện thay cho lưới'), ('Dạng', 'là chuyện khác')],
        titles=['Mười sáu tấm lưới trên các đảo từ 1 đến 4. Trong bốn tấm, có một đảo nối với mọi đảo khác',
                'Sáu bản đồ nhỏ của tấm lưới 12, 25, 45, 56, 36, 67. Mỗi bước gỡ lá nhỏ nhất, và bức điện dài thêm: 2 5 6 5 6',
                'Sáu hình nhỏ có bảy đảo xếp quanh một đường tròn. Các sợi cáp 24, 34, 15, 14, 47, 67 lần lượt được mắc',
                'Bên trái là hình sao có 5 ở giữa, bên phải là dãy từ 1 đến 7',
                'Sáu dạng của các tấm lưới trên sáu đảo, với các số 360, 360, 360, 120, 90 và 6',
                'Sáu bước: lưới có đánh số, bức điện, đọc ngược lại, dãy nào cũng được, đếm, dạng']),
}


def isle(s, x, y, word='', fill=GOLD, r=16):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')
    if word:
        s.text(x, y + 5.5, word, bold=True)


def draw_net(s, p, net, r=12, hot=(), white=(), gone=()):
    for c in net:
        s.line(*p[c[0]], *p[c[1]], ORANGE if c in hot else INK, 5 if c in hot else 2.5)
    for v in p:
        if v in gone:
            isle(s, *p[v], fill=DIM, r=4)
        else:
            isle(s, *p[v], v, '#fff' if v in white else GOLD, r)


def ring(x, y, r, n=7):
    """n islands round a circle, 1 on top, then clockwise."""
    return {v: (x + r * sin(2 * pi * (v - 1) / n), y - r * cos(2 * pi * (v - 1) / n)) for v in range(1, n + 1)}


def sixteen(t, num):
    s = Sheet(700, 416)
    stars = [n for n in FOUR if max(degree(n).values()) == 3]
    rows = [n for n in FOUR if n not in stars]
    s.text(60, 62, t['star'], bold=True)
    s.text(60, 200, t['row'], bold=True)
    for i, net in enumerate(stars + rows):
        x, y = 128 + 144 * (i % 4), 8 + 102 * (i // 4)
        s.rect(x, y, 136, 94, SAND, r=9)
        draw_net(s, {1: (x + 32, y + 22), 2: (x + 104, y + 22), 3: (x + 104, y + 72), 4: (x + 32, y + 72)}, net, 11)
    return s


def boxes(i):
    return 8 + 232 * (i % 3), 8 + 212 * (i // 3)


def writing(t, num):
    s = Sheet(700, 436)
    steps, left, word, gone = write(NET), [pair(*c) for c in NET], '', []
    for i in range(6):
        x, y = boxes(i)
        s.rect(x, y, 220, 202, SAND, r=9)
        p = {v: (x + 6 + .325 * a, y + 8 + .325 * 2.1 * b) for v, (a, b) in AT.items()}
        if i < 5:
            _, leaf, near = steps[i]
            cable, word = pair(leaf, near), f'{word} {near}'
            draw_net(s, p, left, hot=[cable], white=[leaf], gone=gone)
            left.remove(cable)
            gone.append(leaf)
        else:
            draw_net(s, p, left, gone=gone)
        s.text(x + 110, y + 189, word.strip(), size=18, bold=True)
    return s


def reading(t, num):
    s = Sheet(700, 436)
    have, struck = [], []
    for i, (rest, missing, cable) in enumerate(read(BAKER)):
        x, y = boxes(i)
        s.rect(x, y, 220, 202, SAND, r=9)
        have.append(cable)
        draw_net(s, ring(x + 110, y + 88, 66), have, hot=[cable], white=struck)
        s.text(x + 110, y + 189, f'{cable[0]} - {cable[1]}' if not rest else f'{missing[0]} - {rest[0]}', size=18, bold=True)
        struck.append(missing[0])
    return s


def odd(t, num):
    s = Sheet(700, 230)
    around = ring(150, 98, 74, 6)
    p = {5: (150, 98)} | dict(zip((1, 2, 3, 4, 6, 7), around.values(), strict=True))
    draw_net(s, p, net_of(STAR), 15)
    draw_net(s, {v: (330 + 57 * (v - 1), 98 + 22 * (-1)**v) for v in range(1, 8)}, net_of(ROW), 15)
    s.text(150, 216, ' '.join(map(str, STAR)), size=18, bold=True)
    s.text(501, 216, ' '.join(map(str, ROW)), size=18, bold=True)
    return s


def forms(t, num):
    s = Sheet(700, 290)
    places = {
        'row': [(20 + 36 * i, 50) for i in range(6)],
        'near': [(30, 72), (70, 50), (110, 72), (150, 50), (190, 72), (70, 14)],
        'middle': [(30, 72), (70, 50), (110, 72), (150, 50), (190, 72), (110, 22)],
        'cross': [(35, 50), (85, 50), (135, 50), (185, 50), (85, 12), (85, 88)],
        'double': [(45, 20), (85, 50), (135, 50), (175, 20), (45, 80), (175, 80)],
        'star': [(110, 50), *ring(110, 50, 38, 5).values()],
    }
    for i, (name, net) in enumerate(FORMS.items()):
        x, y = 8 + 232 * (i % 3), 8 + 140 * (i // 3)
        s.rect(x, y, 220, 132, SAND, r=9)
        p = [(x + a, y + 4 + b) for a, b in places[name]]
        for a, b in net:
            s.line(*p[a - 1], *p[b - 1], INK, 2.5)
        for d in p:
            isle(s, *d, r=8)
        s.text(x + 110, y + 122, t['nets'].format(MANY[name]), bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip([sixteen, writing, reading, odd, forms, road], t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
