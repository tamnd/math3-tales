"""The seven pictures of D1 11.1, drawn from the cables of the week in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import ISLES, SEVENTH, TABLE, WEEK, WRONG, lit

GOLD, DARK = '#f6c945', '#c4c8ce'
AT = dict(A=(60, 50), B=(230, 40), C=(420, 40), D=(90, 190), E=(270, 180), F=(410, 170), G=(580, 110))
TEXT = {
    'en': dict(
        days=['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'], parts='{} parts', part='1 part', seventh='seventh cable', ring='ring',
        spare='spare', gone='missing here', without='without the seventh cable', with_='with the seventh cable', torn='broken', one='one way',
        road=[('Parts', 'what hangs together'), ('A cable', 'one part less at most'), ('A spare cable', 'closes a ring'), ('Tree', 'one part, no ring'),
              ('n dots, n - 1 lines', 'as few as can be'), ('One way', 'between any two dots')],
        titles=['Six small maps of the seven islands, one for each evening. The parts fall from 6 to 1, and all islands are bright on Saturday',
                'The tree of Saturday and a seventh cable from A to D, which closes the ring A, B, E, D',
                'A forest of 20 islands and 17 cables in three parts with 9, 7 and 4 islands',
                'Seven islands and six cables: a ring on A, B, E, D, and a second part C, F, G with the light',
                'Left: two ways that part at P and meet at Q. Right: the one way A, B, E, F, G in the tree of Saturday',
                'The cable from B to E is broken. Without the cable A to D the islands A and B are dark, with it all are bright',
                'Six steps: parts, a cable, a spare cable, tree, number of lines, one way']),
    'vi': dict(
        days=['thứ Hai', 'thứ Ba', 'thứ Tư', 'thứ Năm', 'thứ Sáu', 'thứ Bảy'], parts='{} mảng', part='1 mảng', seventh='sợi cáp thứ bảy', ring='vòng',
        spare='sợi thừa', gone='thiếu ở đây', without='không có sợi thứ bảy', with_='có sợi thứ bảy', torn='đứt', one='một lối đi',
        road=[('Mảng', 'những đảo dính với nhau'), ('Một sợi cáp', 'giảm nhiều nhất một mảng'), ('Sợi thừa', 'khép một vòng'), ('Cây', 'một mảng, không vòng'),
              ('n chấm, n - 1 nét', 'ít nhất có thể'), ('Một lối đi', 'giữa hai chấm bất kỳ')],
        titles=['Sáu bản đồ nhỏ của bảy hòn đảo, mỗi tối một bản. Số mảng giảm từ 6 xuống 1, và thứ Bảy thì mọi đảo đều sáng',
                'Cái cây của tối thứ Bảy và sợi cáp thứ bảy từ A đến D, khép vòng A, B, E, D',
                'Một rừng gồm 20 đảo và 17 sợi cáp, chia thành ba mảng có 9, 7 và 4 đảo',
                'Bảy đảo và sáu sợi cáp: một vòng ở A, B, E, D, và mảng thứ hai C, F, G có điện',
                'Trái: hai lối tách nhau ở P và gặp nhau ở Q. Phải: lối đi duy nhất A, B, E, F, G trên cây của tối thứ Bảy',
                'Sợi cáp từ B đến E bị đứt. Không có sợi A đến D thì A và B tối, có sợi ấy thì mọi đảo đều sáng',
                'Sáu bước: mảng, một sợi cáp, sợi thừa, cây, số nét, một lối đi']),
}


def isle(s, x, y, word='', bright=True, r=16):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{GOLD if bright else DARK}" stroke="{INK}" stroke-width="1.5"/>')
    if word:
        s.text(x, y + 5.5, word, bold=True)


def net(s, cables, bright=ISLES, x=0, y=0, k=1.0, r=16, hot=(), hue=ORANGE, tall=1.0):
    """The islands and the cables. The cables in hot are thick."""
    p = {v: (x + k * a, y + k * tall * b) for v, (a, b) in AT.items()}
    for a, b in cables:
        s.line(*p[a], *p[b], hue if a + b in hot else INK, 6 if a + b in hot else 3)
    for v in p:
        isle(s, *p[v], v, v in bright, r)
    return p


def week(t, num):
    s = Sheet(700, 416)
    for i, (cable, parts, bright) in enumerate(TABLE):
        x, y = 8 + 232 * (i % 3), 8 + 206 * (i // 3)
        s.rect(x, y, 220, 196, SAND, r=9)
        s.text(x + 110, y + 24, t['days'][i], bold=True)
        net(s, WEEK[:i + 1], bright, x + 6, y + 30, .325, 12, [cable], tall=1.75)
        s.text(x + 110, y + 180, t['part'] if parts == 1 else t['parts'].format(parts))
    return s


def seventh(t, num):
    s = Sheet(700, 240)
    p = net(s, WEEK + [SEVENTH], x=30, hot=[SEVENTH])
    s.text(p['A'][0] + 26, 125, t['seventh'], at='start', bold=True)
    s.text(p['A'][0] + 26, 146, t['ring'] + ' A-B-E-D', at='start')
    return s


GROVE = [((50, 60), (110, 110), (60, 170), (170, 60), (180, 150), (240, 100), (235, 195), (130, 210), (290, 45)),
         ((370, 60), (420, 120), (380, 190), (480, 70), (490, 170), (440, 215), (545, 115)),
         ((620, 60), (650, 130), (600, 190), (670, 205))]
LINES = [((0, 1), (1, 2), (1, 3), (1, 4), (4, 5), (4, 6), (4, 7), (5, 8)), ((0, 1), (1, 2), (1, 3), (1, 4), (4, 5), (3, 6)), ((0, 1), (1, 2), (1, 3))]


def forest(t, num):
    s = Sheet(700, 250)
    assert sum(map(len, GROVE)) == 20 and sum(map(len, LINES)) == 17
    for dots, lines in zip(GROVE, LINES, strict=True):
        for a, b in lines:
            s.line(*dots[a], *dots[b], INK, 3)
        for x, y in dots:
            isle(s, x, y, r=10)
    return s


def wrong(t, num):
    s = Sheet(700, 240)
    p = net(s, WRONG, lit(WRONG), x=30, hot=['AD'])
    s.text(p['A'][0] + 26, 125, t['spare'], at='start', bold=True)
    e, f = p['E'], p['F']
    s.line(e[0] + 20, e[1] - 1, f[0] - 20, f[1] + 1, GREY, 2.5, '5 7')
    s.text((e[0] + f[0]) / 2, 222, t['gone'], at='middle')
    return s


def ways(t, num):
    s = Sheet(700, 270)
    s.line(20, 135, 75, 135, INK, 3)
    s.path('M75 135C110 40 220 40 255 135', stroke=ORANGE, width=6)
    s.path('M75 135C110 230 220 230 255 135', stroke=BLUE, width=6)
    s.line(255, 135, 310, 135, INK, 3)
    for x, w in ((75, 'P'), (255, 'Q')):
        isle(s, x, 135, w)
    for x, y in ((20, 135), (310, 135), (130, 74), (200, 74), (165, 206)):
        isle(s, x, y, r=9)
    s.text(165, 141, t['ring'], bold=True)
    net(s, WEEK, x=345, y=60, k=.57, r=14, hot=['AB', 'BE', 'EF', 'FG'])
    s.text(510, 235, t['one'] + ': A-B-E-F-G', bold=True)
    return s


def storm(t, num):
    s = Sheet(700, 230)
    left = [c for c in WEEK if c != 'BE']
    for x, cables, words in ((5, left, t['without']), (355, left + [SEVENTH], t['with_'])):
        p = net(s, cables, lit(cables), x=x, y=52, k=.56, r=14, hot=[SEVENTH])
        a, b = p['B'], p['E']
        s.line(a[0] + 4, a[1] + 17, a[0] + 7, a[1] + 28, GREY, 3)
        s.line(b[0] - 4, b[1] - 17, b[0] - 7, b[1] - 28, GREY, 3)
        s.text((a[0] + b[0]) / 2 + 18, (a[1] + b[1]) / 2 + 5, t['torn'], at='start', size=14)
        s.text(x + 180, 30, words, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip([week, seventh, forest, wrong, ways, storm, road], t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
