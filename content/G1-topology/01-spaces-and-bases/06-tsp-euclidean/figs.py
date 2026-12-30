"""The six pictures of G1 1.6, drawn from the rulers in sums.py."""
from kit import cat, person
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import FAR, LAST, ROPE, SEAT, SPOT, crow

GREEN, WOOD = '#398d76', '#8a5a2b'
TEXT = {
    'en': dict(
        peg='peg', string='string {}', left='left over: {}', edge='the circle does not belong to the lawn',
        ab='1 hour', ac='10 hours to each halt, only direct trains', reach='2 hours round A', one='1 hour round B', more='1/2, 1/3, 1/4 of an hour and so on',
        names=['crow, r', 'taxi, r', 'crane, r'], ways=['crow: 5', 'taxi: 4 + 3 = 7', 'crane: 4, both ways at once'], twice='taxi, 2r',
        things=['office', 'station', 'moon'], ruler="Oliver's ruler", here='here', small='string {}: as with the crow',
        town='finitely many houses', single='no lawn holds a second house', two='two points at distance d', share='no walk stays on both',
        road=[('Open ball', 'the string is never tight'), ('Room left', 'r minus d'), ('Triangle', 'no detour is shorter'),
              ('Three rulers', 'one list'), ('Odd rulers', '0 or 1, and at most 30'), ('No ruler', 'towns that are new')],
        titles=['A large dashed disc round a peg with the string 5. The cat sits at distance 3. A small dashed disc with the string 2 round the cat lies in the large one',
                'Three stations A, B and C. A dashed frame holds A and B, another one holds B and C. Between B and C there are more halts, nearer and nearer to B. A long arc from A to C is the direct train',
                'Left: the straight way, the way along the streets and the way of the crane to the point (3, 4). Right: a square on its tip in a disc in a square with level sides in a larger square on its tip',
                'Oliver in the middle of a meadow with two small dashed discs. Lines go to an office, a station and the moon, and each is marked 30',
                'Left: four houses, each in a dashed disc that holds no other house. Right: two points with two dashed discs that share nothing',
                'Six steps: open ball, room left, triangle, three rulers, odd rulers, no ruler']),
    'vi': dict(
        peg='cọc', string='dây dài {}', left='còn lại: {}', edge='đường tròn không thuộc bãi cỏ',
        ab='1 giờ', ac='đến ga xép nào cũng 10 giờ, chỉ có tàu thẳng', reach='2 giờ quanh A', one='1 giờ quanh B', more='1/2, 1/3, 1/4 giờ, cứ thế',
        names=['con quạ, r', 'taxi, r', 'cần cẩu, r'], ways=['con quạ: 5', 'taxi: 4 + 3 = 7', 'cần cẩu: 4, ngang dọc cùng lúc'], twice='taxi, 2r',
        things=['phòng tiếp nhận', 'nhà ga', 'mặt trăng'], ruler='thước của Oliver', here='ở đây', small='dây dài {}: giống con quạ',
        town='hữu hạn ngôi nhà', single='không bãi nào chứa nhà thứ hai', two='hai điểm cách nhau d', share='không chuyến đi nào ở mãi trong cả hai',
        road=[('Hình cầu mở', 'dây không bao giờ căng'), ('Khoảng còn lại', 'r trừ d'), ('Tam giác', 'vòng không ngắn hơn'),
              ('Ba chiếc thước', 'một danh sách'), ('Thước kỳ quặc', '0 hay 1, và không quá 30'), ('Không có thước', 'những thị trấn mới')],
        titles=['Một hình tròn lớn nét đứt quanh cọc với dây dài 5. Con mèo ngồi cách cọc 3. Một hình tròn nhỏ nét đứt với dây dài 2 quanh con mèo nằm trong hình lớn',
                'Ba ga A, B và C. Một khung nét đứt chứa A và B, một khung khác chứa B và C. Giữa B và C có thêm các ga xép, càng lúc càng gần B. Cung dài từ A đến C là chuyến tàu thẳng',
                'Bên trái: đường bay thẳng, đường theo phố và đường của cần cẩu đến điểm (3, 4). Bên phải: hình vuông đứng trên đỉnh nằm trong hình tròn, nằm trong hình vuông cạnh ngang, nằm trong hình vuông lớn đứng trên đỉnh',
                'Oliver đứng giữa bãi cỏ với hai hình tròn nhỏ nét đứt. Các đường kẻ dẫn đến phòng tiếp nhận, nhà ga và mặt trăng, đường nào cũng ghi số 30',
                'Bên trái: bốn ngôi nhà, mỗi nhà trong một hình tròn nét đứt không có nhà nào khác. Bên phải: hai điểm với hai hình tròn nét đứt không có gì chung',
                'Sáu bước: hình cầu mở, khoảng còn lại, tam giác, ba chiếc thước, thước kỳ quặc, không có thước']),
}


def patch(s, x, y, r, colour, opacity=.18):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{colour}" fill-opacity="{opacity}" stroke="{colour}" stroke-width="2.4" stroke-dasharray="7 5"/>')


def shape(s, pts, colour, opacity=.16):
    s.add('<polygon points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="{colour}" fill-opacity="{opacity}" stroke="{colour}" stroke-width="2.4" stroke-dasharray="7 5"/>')


def lawn(t, num):
    s, x0, y0, k = Sheet(700, 360), 240, 172, 32
    patch(s, x0, y0, ROPE * k, GREEN)
    cx = x0 + SEAT * k
    patch(s, cx, y0, (ROPE - SEAT) * k, ORANGE, .3)
    s.line(x0, y0, cx, y0, INK, 1.8)
    s.line(x0, y0 - 12, x0, y0 + 14, WOOD, 6)
    s.text(x0, y0 + 34, t['peg'], size=15)
    s.text(x0 + 17, y0 - 8, num(SEAT), bold=True)
    s.add(cat(cx - 4, y0 + 24, .5))
    a = (x0 - ROPE * k * .766, y0 - ROPE * k * .643)
    s.line(x0, y0, *a, GREEN, 2)
    s.text(x0 - 46, y0 - 84, t['string'].format(num(ROPE)), size=15, at='start', bold=True)
    s.line(cx + 38, y0 - 42, 470, 88, GREY, 1.3)
    s.text(478, 84, t['string'].format(num(ROPE - SEAT)), at='start', bold=True)
    s.text(478, 106, t['left'].format('5 − 3'), at='start', size=15)
    s.line(x0 + 122, y0 + 104, 470, 296, GREY, 1.3)
    words = t['edge'].split()
    s.text(478, 290, ' '.join(words[:4]), at='start', size=15)
    s.text(478, 310, ' '.join(words[4:]), at='start', size=15)
    return s


def trains(t, num):
    s = Sheet(700, 262)
    xs, y = dict(A=130, B=390, C=600), 160
    s.add(f'<rect x="76" y="{y - 52}" width="368" height="104" rx="30" fill="{BLUE}" fill-opacity=".12" stroke="{BLUE}" stroke-width="2.4" stroke-dasharray="7 5"/>')
    s.add(f'<rect x="346" y="{y - 38}" width="310" height="76" rx="30" fill="{ORANGE}" fill-opacity=".16" stroke="{ORANGE}" stroke-width="2.4" stroke-dasharray="7 5"/>')
    s.path(f'M 130 {y} C 180 20 550 20 600 {y}', stroke=GREY, width=2.4)
    s.line(130, y, 600, y, INK, 3)
    for name, x in xs.items():
        s.dot(x, y, INK, 17)
        s.text(x, y + 6, name, bold=True, colour='#ffffff')
    s.text(250, y - 10, t['ab'], size=15)
    for n in range(3, 11):
        s.dot(390 + 420 / n, y, '#a5560c', 6 if n < 6 else 4.5)
    s.text(640, y + 29, t['more'], size=14, at='end')
    s.text(365, 44, t['ac'], bold=True)
    s.text(90, y + 80, t['reach'], at='start', bold=True, colour=BLUE)
    s.text(650, y + 80, t['one'], at='end', bold=True, colour='#a5560c')
    return s


def three(t, num):
    s = Sheet(700, 380)
    x0, y0, k = 60, 290, 56
    for i in range(5):
        s.line(x0 + k * i, y0, x0 + k * i, y0 - 4 * k - 20, '#d9d9d9', 1.2)
        s.line(x0, y0 - k * i, x0 + 4 * k + 10, y0 - k * i, '#d9d9d9', 1.2)
    px, py = x0 + SPOT[0] * k, y0 - SPOT[1] * k
    s.line(x0, y0, x0, py, BLUE, 4)
    s.line(x0, py, px, py, BLUE, 4)
    s.line(x0, y0, x0 + 3 * k, y0 - 3 * k, GREEN, 3.4)
    s.line(px, y0 - 3 * k, px, py, GREEN, 3.4)
    s.line(x0, y0, px, py, ORANGE, 3.4)
    s.dot(x0, y0, INK, 6)
    s.dot(px, py, INK, 6)
    s.text(px + 12, py + 4, '(3, 4)', at='start', size=15)
    for i, colour in enumerate(('#a5560c', BLUE, GREEN)):
        s.text(x0, 320 + 22 * i, t['ways'][i], at='start', size=15, bold=True, colour=colour)
    assert list(FAR.values()) == [5, 7, 4]
    cx, cy, r = 520, 186, 80
    shape(s, [(cx - 2 * r, cy), (cx, cy - 2 * r), (cx + 2 * r, cy), (cx, cy + 2 * r)], BLUE, .08)
    shape(s, [(cx - r, cy - r), (cx + r, cy - r), (cx + r, cy + r), (cx - r, cy + r)], GREEN, .2)
    patch(s, cx, cy, r, ORANGE, .26)
    shape(s, [(cx - r, cy), (cx, cy - r), (cx + r, cy), (cx, cy + r)], BLUE, .26)
    s.dot(cx, cy, INK, 5)
    s.line(cx - 34, cy + 34, cx - 118, cy + 112, GREY, 1.3)
    s.text(cx - 126, cy + 128, t['names'][1], size=15, bold=True, colour=BLUE)
    s.line(cx - 58, cy - 50, cx - 122, cy - 108, GREY, 1.3)
    s.text(cx - 126, cy - 114, t['names'][0], size=15, bold=True, colour='#a5560c')
    s.line(cx + 74, cy - 72, cx + 112, cy - 108, GREY, 1.3)
    s.text(cx + 126, cy - 114, t['names'][2], size=15, bold=True, colour=GREEN)
    s.text(cx + 82, cy + 136, t['twice'], size=15, bold=True, colour=BLUE, at='start')
    return s


def moon(t, num):
    s = Sheet(700, 350)
    x0, y0 = 330, 214
    s.rect(0, 0, 700, 350, '#f4f8f3', None)
    spots = [(84, 96), (616, 128), (470, 52)]
    for x, y in spots:
        s.line(x0, y0, x, y, GREY, 1.6)
        s.rect((x0 + x) / 2 - 18, (y0 + y) / 2 - 13, 36, 24, '#ffffff', GREY, 1.2, 6)
        s.text((x0 + x) / 2, (y0 + y) / 2 + 5, num(LAST), bold=True)
    for x, y in spots[:2]:
        s.rect(x - 34, y - 26, 68, 40, '#fbf3e4', INK, 1.5)
        s.poly([(x - 42, y - 25), (x, y - 52), (x + 42, y - 25)], '#b5523b', INK, 1.5)
        s.rect(x - 7, y - 10, 14, 24, WOOD)
    s.add(f'<circle cx="{spots[2][0]}" cy="{spots[2][1]}" r="24" fill="#f3d98b" stroke="{INK}" stroke-width="1.5"/>')
    s.text(66, 132, t['things'][0], size=15)
    s.text(616, 164, t['things'][1], size=15)
    s.text(506, 58, t['things'][2], size=15, at='start')
    patch(s, x0, y0, 88, GREEN, .16)
    patch(s, x0, y0, 48, BLUE, .22)
    s.dot(x0, y0, INK, 6)
    s.add(person('oliver', x0 - 6, y0 + 40, .5, 1, 10))
    for r, y, colour in ((10, 262, BLUE), (20, 288, GREEN)):
        s.line(x0 + (36 if r == 10 else 62), y0 + (32 if r == 10 else 62), 440, y - 5, GREY, 1.3)
        s.text(446, y, t['small'].format(num(r)), at='start', size=15, bold=True, colour=colour)
    s.rect(30, 262, 210, 26, '#ead2a4', WOOD, 1.6)
    for i in range(31):
        s.line(33 + 6.8 * i, 262, 33 + 6.8 * i, 262 + (12 if i % 10 == 0 else 7 if i % 5 == 0 else 4), WOOD, 1.1)
    s.text(135, 310, t['ruler'], size=15, bold=True)
    return s


def alone(t, num):
    s = Sheet(700, 318)
    s.text(170, 30, t['town'], bold=True)
    s.text(530, 30, t['two'], bold=True)
    houses = [(104, 128), (152, 166), (238, 134), (194, 212)]
    near = min(crow(p, q) for i, p in enumerate(houses) for q in houses[:i])
    for i, (x, y) in enumerate(houses):
        patch(s, x, y, near, (BLUE, ORANGE, GREEN, '#7a4a72')[i], .12)
    for x, y in houses:
        s.rect(x - 11, y - 8, 22, 18, '#fbf3e4', INK, 1.4)
        s.poly([(x - 15, y - 7), (x, y - 20), (x + 15, y - 7)], '#b5523b', INK, 1.4)
    s.line(372, 24, 372, 306, GREY, 1.2, '3 5')
    a, b, y = 460, 604, 150
    patch(s, a, y, (b - a) / 2, BLUE)
    patch(s, b, y, (b - a) / 2, ORANGE)
    s.line(a, y, b, y, GREY, 1.6)
    s.dot(a, y, BLUE, 6)
    s.dot(b, y, ORANGE, 6)
    s.text((a + b) / 2 - 36, y - 10, 'd/2', italic=True, size=15)
    s.text((a + b) / 2 + 36, y - 10, 'd/2', italic=True, size=15)
    s.text((a + b) / 2, 302, t['share'], size=15)
    s.text(170, 302, t['single'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 220)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((lawn, trains, three, moon, alone, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
