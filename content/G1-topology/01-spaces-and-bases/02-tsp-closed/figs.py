"""The six pictures of G1 1.2, drawn from the towns and the fourteen sheets in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import FIRST, LANE, OTHERS, closure

ROOF, WALL, GREEN = '#b5523b', '#fbf3e4', '#398d76'
TEXT = {
    'en': dict(
        sets=['closed', 'open', 'neither'], inside='in the set', outside='not in the set', room='room of a person outside', hit='its room meets the set', free='free of the set',
        smallest='dashed: the smallest district of each house', hears='disturbed', quiet='quiet',
        rows=['the set M', 'closure', 'interior', 'boundary'], heads=['the set M', 'the others'], close='CLOSE', swap='SWAP', back='CLOSE gives sheet 4 again',
        frac='fractions only, or the other numbers only', full='all numbers',
        road=[('The others', 'closed: they are open'), ('Yes and yes', 'a gate with an AND'), ('Noise', 'no quiet district'),
              ('Closure', 'the smallest closed set'), ('Four rules', 'for noise'), ('Two stamps', 'at most 14 sheets')],
        titles=['Three pieces of the road from 0 to 1, with both ends, without ends, and with the left end only. A person at 1.01 has room outside the first piece. Each room of 1 meets the third piece',
                'Houses A, B, C and D with dashed districts AB, B, BC and D. A trumpet is in B. A, B and C are disturbed, D is quiet',
                'Four number lines: the set from 0 to 1 without 1 and with the point 2, its closure, its interior and its boundary 0, 1, 2',
                'Fourteen number lines in two columns of seven, all different',
                'Two rows of seven numbered sheets with arrows CLOSE and SWAP in turn. From sheet 7 an arrow goes back to sheet 4',
                'Six steps: the others, yes and yes, noise, closure, four rules, two stamps']),
    'vi': dict(
        sets=['đóng', 'mở', 'không mở, không đóng'], inside='thuộc tập', outside='không thuộc tập', room='khoảng quanh một người ở ngoài', hit='khoảng này gặp tập', free='không gặp tập',
        smallest='nét đứt: khu phố nhỏ nhất của mỗi nhà', hears='bị ồn', quiet='yên tĩnh',
        rows=['tập M', 'bao đóng', 'phần trong', 'biên'], heads=['tập M', 'phần còn lại'], close='ĐÓNG', swap='ĐỔI', back='ấn dấu ĐÓNG thì lại được tờ 4',
        frac='chỉ có phân số, hoặc chỉ có các số còn lại', full='mọi số',
        road=[('Phần còn lại', 'phần ấy mở thì tập đóng'), ('Vừa mở vừa đóng', 'tấm biển có chữ VÀ'), ('Tiếng ồn', 'không có khu yên tĩnh'),
              ('Bao đóng', 'tập đóng nhỏ nhất'), ('Bốn quy tắc', 'của tiếng ồn'), ('Hai con dấu', 'nhiều nhất 14 tờ')],
        titles=['Ba đoạn từ 0 đến 1 trên con đường: kể cả hai đầu, bỏ cả hai đầu, chỉ giữ đầu bên trái. Người ở 1,01 có khoảng nằm ngoài đoạn thứ nhất. Khoảng nào quanh số 1 cũng gặp đoạn thứ ba',
                'Các nhà A, B, C, D với các khu phố nét đứt AB, B, BC và D. Kèn ở nhà B. A, B và C bị ồn, D yên tĩnh',
                'Bốn trục số: tập từ 0 đến 1 bỏ số 1 và thêm điểm 2, bao đóng, phần trong, và biên gồm 0, 1, 2',
                'Mười bốn trục số xếp thành hai cột, mỗi cột bảy hàng, không hàng nào giống hàng nào',
                'Hai dãy bảy tờ giấy đánh số, giữa chúng là các mũi tên ĐÓNG và ĐỔI xen kẽ. Từ tờ 7 có mũi tên trở về tờ 4',
                'Sáu bước: phần còn lại, vừa mở vừa đóng, tiếng ồn, bao đóng, bốn quy tắc, hai con dấu']),
}


def zone(s, x, y, w, h, colour, opacity=.12, r=22, width=2.2, dash='8 6'):
    """A district: a dashed edge, because it is open."""
    s.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{colour}" fill-opacity="{opacity}" stroke="{colour}" '
          f'stroke-width="{width}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')


def house(s, x, y, name, k=1.0, colour=ROOF):
    """(x, y) is the middle of the floor."""
    s.rect(x - 16 * k, y - 26 * k, 32 * k, 26 * k, WALL, INK, 1.5)
    s.poly([(x - 21 * k, y - 25 * k), (x, y - 43 * k), (x + 21 * k, y - 25 * k)], colour, INK, 1.5)
    s.text(x, y - 7 * k, name, bold=True, size=max(14, round(16 * k)))


def end(s, x, y, full, colour=BLUE, r=6.5):
    s.add(f'<circle cx="{x:.1f}" cy="{y}" r="{r}" fill="{colour if full else "#fff"}" stroke="{colour}" stroke-width="2.3"/>')


def key(s, y, t):
    end(s, 34, y, True)
    s.text(48, y + 5, t['inside'], size=15, at='start')
    end(s, 190, y, False)
    s.text(204, y + 5, t['outside'], size=15, at='start')


def three(t, num):
    s, x = Sheet(700, 330), (lambda v: 46 + 300 * v)
    for i, (a, b) in enumerate(((1, 1), (0, 0), (1, 0))):
        y = 60 + 84 * i
        s.line(24, y, 460, y, GREY, 1.5)
        s.line(x(0), y, x(1), y, BLUE, 6)
        end(s, x(0), y, a)
        end(s, x(1), y, b)
        s.text(x(0), y + 28, '0')
        s.text(x(1), y + 28, '1')
        s.text(484, y + 6, t['sets'][i], bold=True, at='start')
    # the person outside the first set stands near 1; the room is drawn ten times larger than it is
    s.dot(x(1.1), 60, ORANGE, 6)
    s.line(x(1.05), 46, x(1.2), 46, ORANGE, 4)
    s.text(x(1.1), 34, num(1.01), size=15)
    s.text(x(1.2), 37, t['free'], size=14, at='start')
    s.line(x(.86), 214, x(1.14), 214, ORANGE, 4)
    s.text(x(1.08), 204, t['hit'], size=14, at='start')
    s.line(24, 312 - 14, 60, 312 - 14, ORANGE, 4)
    s.text(70, 303, t['room'], size=15, at='start')
    end(s, 370, 298, True)
    s.text(384, 303, t['inside'], size=15, at='start')
    end(s, 520, 298, False)
    s.text(534, 303, t['outside'], size=15, at='start')
    return s


def lane(t, num):
    s = Sheet(700, 306)
    where = dict(A=110, B=270, C=430, D=600)
    loud = closure(*LANE, frozenset('B'))
    zone(s, 58, 60, 270, 124, BLUE)
    zone(s, 212, 74, 270, 124, GREEN)
    zone(s, 230, 90, 80, 76, ORANGE, .2)
    zone(s, 550, 74, 100, 110, GREY, .1)
    for n, x in where.items():
        house(s, x, 156, n, 1.2)
        s.text(x, 226, t['hears'] if n in loud else t['quiet'], size=15, bold=n not in loud)
    x = where['B']
    s.line(x + 6, 48, x + 26, 40, '#b98a1c', 4)
    s.poly([(x + 23, 41), (x + 37, 27), (x + 41, 41)], '#e3c982', '#b98a1c', 1.5)
    s.line(x + 6, 48, x + 2, 104, '#b98a1c', 1.4)
    for r in (16, 26, 36):
        s.arc(x + 34, 36, r, -20, 50, ORANGE, 1.8)
    s.text(84, 88, 'AB', size=15)
    s.text(456, 100, 'BC', size=15)
    s.text(600, 66, 'D', size=15)
    s.text(204, 48, 'B', size=15)
    s.line(210, 52, 238, 96, GREY, 1.2)
    s.line(24, 270, 64, 270, INK, 2.2, '8 6')
    s.text(74, 275, t['smallest'], at='start', size=15)
    return s


def parts(t, num):
    s, x = Sheet(700, 300), (lambda v: 200 + 200 * v)
    rows = [(True, 1, 0, 1), (True, 1, 1, 1), (True, 0, 0, None), (False, 1, 1, 1)]          # the piece, then the points 0, 1 and 2
    for i, (piece, *points) in enumerate(rows):
        y, colour = 40 + 58 * i, ORANGE if i == 3 else BLUE
        s.text(24, y + 6, t['rows'][i], at='start', bold=True)
        s.line(150, y, 670, y, GREY, 1.5)
        if piece:
            s.line(x(0), y, x(1), y, colour, 6)
        for v, full in enumerate(points):
            if full is not None:
                end(s, x(v), y, full, colour)
    for v in range(3):
        s.text(x(v), 246, num(v))
    key(s, 280, t)
    return s


SPOT = {'left': (-.35, 0), '0': 0, '01': (0, 1), '1': 1, '12': (1, 2), '2': 2, '23': (2, 3), '3': 3, '34': (3, 4), '4': 4, '5': 5, 'right': (5, 5.35)}


def sheets(t, num):
    s = Sheet(700, 452)
    for side, chain in enumerate((FIRST, OTHERS)):
        x0 = 58 + 346 * side
        x = lambda v, x0=x0: x0 + 14 + 50 * v
        s.text(x(2.5), 26, t['heads'][side], bold=True)
        for i, m in enumerate(chain):
            y = 62 + 46 * i
            s.text(x0 - 26, y + 6, str(i + 1), bold=True)
            if i:
                s.text(x0 - 26, y - 19, t['swap'] if i % 2 == 0 else t['close'], size=11, colour=GREEN if i % 2 == 0 else BLUE)
            s.line(x(-.35), y, x(5.35), y, PALE, 1.5)
            for p, v in SPOT.items():
                if isinstance(v, tuple) and p in m:
                    s.line(x(v[0]), y, x(v[1]), y, BLUE, 5)
            both_kinds = {'Q', 'R'} <= m
            if both_kinds:
                s.line(x(4), y, x(5), y, BLUE, 5)
            elif m & {'Q', 'R'}:
                s.line(x(4), y, x(5), y, '#9dbfe3', 5, '1 7')
            for v in range(6):
                near = any(p in m for p, w in SPOT.items() if isinstance(w, tuple) and v in w) or (v in (4, 5) and m & {'Q', 'R'})
                if str(v) in m or near:
                    end(s, x(v), y, str(v) in m, BLUE, 5)
        for v in range(6):
            s.text(x(v), 374, num(v), size=14)
    end(s, 34, 404, True)
    s.text(48, 409, t['inside'], size=15, at='start')
    end(s, 190, 404, False)
    s.text(204, 409, t['outside'], size=15, at='start')
    s.line(376, 404, 416, 404, BLUE, 5)
    s.text(426, 409, t['full'], size=15, at='start')
    s.line(26, 434, 66, 434, '#9dbfe3', 5, '1 7')
    s.text(78, 439, t['frac'], size=15, at='start')
    return s


def stamps(t, num):
    s = Sheet(700, 330)
    for side in range(2):
        y = 74 + 160 * side
        s.text(24, y - 46, t['heads'][side], at='start', bold=True)
        for i in range(7):
            x = 20 + 102 * i
            s.rect(x, y - 24, 46, 48, '#f5f1e8', INK, 1.5, r=5)
            s.text(x + 23, y + 7, str(i + 1), bold=True, size=18)
            if i < 6:
                s.arrow(x + 49, y, x + 99, y, BLUE if i % 2 == 0 else GREEN, 2.5, head=9)
                s.text(x + 74, y - 12, t['close'] if i % 2 == 0 else t['swap'], size=14)
        a, b = 20 + 102 * 6 + 23, 20 + 102 * 3 + 23
        s.path(f'M{a} {y + 27}V{y + 52}H{b}V{y + 40}', stroke=ORANGE, width=2.5)
        s.arrow(b, y + 44, b, y + 27, ORANGE, 2.5, head=10)
        s.text((a + b) / 2, y + 72, t['back'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 220)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((three, lane, parts, sheets, stamps, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
