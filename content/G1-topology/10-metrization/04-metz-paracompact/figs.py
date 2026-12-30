"""The seven pictures of G1 10.4, drawn from the districts, the shares and Rudin's rounds in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import block, rounds, share, shrinking, wide

GREEN = '#2f7d6b'
RED = '#c0392b'
TEXT = {
    'en': dict(
        brigade='brigade', house='house', street='Long Street', fire='fire at 0', whole='head brigade: the whole street', zoom='any room around 0', many='infinitely many districts enter here',
        room='room around 2.3', around='around', at='at 2.3', shares='share', total='together 1',
        round='round', step='step', order=['brigade 1', 'brigade 2', 'brigade 3'],
        three='at least 3 steps', one='1 step', gap='gap: at least 1 step', old=('old district of', 'the first brigade'), c='c: first brigade', d='c′: brigade behind it',
        road=[('Open cover', 'each house is served'), ('Locally finite', 'no crowd near a house'), ('Refinement', 'new ones inside old ones'),
              ('Shares', '0.7 and 0.3'), ('Queue and rounds', 'three steps, one step'), ('Theorem of Stone', 'a ruler gives this order')],
        titles=['A street from -5 to 5 with four pieces around 0, one above the other, and four people with helmets at the fire',
                'The street from 0 to 1 with pieces that get shorter and shorter towards 0, a long piece that is the whole street, and a small room around 0',
                'Overlapping pieces from n-1 to n+1 around 0, 1, 2, 3 and 4. The room from 1.8 to 2.8 is entered by those around 1, 2 and 3',
                'Four triangles with the height 1 over 1, 2, 3 and 4. A line at 2.3 meets two of them at 0.7 and 0.3',
                'Three rows for the rounds 2, 3 and 4 above the street from 0 to 3. In each row the pieces of brigades 1, 2 and 3 have gaps between them',
                'Two small balls with the centres c and c prime. The dotted large ball of three steps around c does not contain c prime',
                'Six steps: open cover, locally finite, refinement, shares, queue and rounds, theorem of Stone']),
    'vi': dict(
        brigade='đội', house='nhà', street='Phố Dài', fire='cháy ở 0', whole='đội trưởng: cả con phố', zoom='quanh 0, khoảng nào cũng thế', many='vô hạn vùng lấn vào đây',
        room='khoảng quanh 2,3', around='quanh', at='ở 2,3', shares='phần việc', total='cộng lại bằng 1',
        round='vòng', step='bước', order=['đội 1', 'đội 2', 'đội 3'],
        three='ít nhất 3 bước', one='1 bước', gap='quãng cách: ít nhất 1 bước', old=('vùng cũ của', 'đội đứng trước'), c='c: đội đứng trước', d='c′: đội đứng sau',
        road=[('Phủ mở', 'nhà nào cũng có người lo'), ('Hữu hạn địa phương', 'gần nhà không có đám đông'), ('Phủ mịn hơn', 'vùng mới trong vùng cũ'),
              ('Chia phần việc', '0,7 và 0,3'), ('Xếp hàng, đi vòng', 'ba bước, một bước'), ('Định lý Stone', 'có thước thì có nền nếp')],
        titles=['Con phố từ -5 đến 5 với bốn đoạn quanh số 0 xếp chồng lên nhau, và bốn người đội mũ đứng bên đám cháy',
                'Con phố từ 0 đến 1 với các đoạn ngắn dần về phía 0, một vùng dài là cả con phố, và một khoảng nhỏ quanh số 0',
                'Các đoạn gối lên nhau từ n-1 đến n+1 quanh 0, 1, 2, 3 và 4. Các đoạn quanh 1, 2 và 3 lấn vào khoảng từ 1,8 đến 2,8',
                'Bốn hình tam giác cao 1 trên các số 1, 2, 3 và 4. Đường dọc tại 2,3 cắt hai hình ở 0,7 và 0,3',
                'Ba hàng cho vòng 2, 3 và 4 phía trên con phố từ 0 đến 3. Trong mỗi hàng, đoạn của các đội 1, 2 và 3 cách nhau một quãng',
                'Hai quả cầu nhỏ có tâm c và c phẩy. Quả cầu lớn ba bước quanh c không chứa c phẩy',
                'Sáu bước: phủ mở, hữu hạn địa phương, phủ mịn hơn, chia phần việc, xếp hàng đi vòng, định lý Stone']),
}


def flame(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0C-16 -4 -14 -20 -6 -28C-5 -20 0 -20 1 -38C14 -26 18 -6 0 0Z" fill="{ORANGE}"/>'
            '<path d="M0 -1C-7 -4 -6 -12 -1 -17C2 -12 8 -8 0 -1Z" fill="#f2b632"/></g>')


def piece(s, a, b, y, colour, width=7):
    """A piece of the street without its two ends."""
    s.line(a + 8, y, b - 8, y, colour, width)
    for x in (a, b):
        s.add(f'<circle cx="{x:.1f}" cy="{y}" r="7" fill="#fff" stroke="{colour}" stroke-width="2.5" stroke-dasharray="4 3"/>')


def axis(s, x, y, numbers, num):
    s.line(x(numbers[0]) - 20, y, x(numbers[-1]) + 20, y, INK, 2)
    for v in numbers:
        s.line(x(v), y - 5, x(v), y + 5, INK, 1.5)
        s.text(x(v), y + 24, num(v), size=15)


def crowd(t, num):
    s = Sheet(700, 370)

    def x(v):
        return 350 + 62 * v
    for k, (px, look) in enumerate(((190, 1), (262, 1), (438, -1), (510, -1))):
        s.add(kit.person(('officer', dict(coat=(BLUE, GREEN, '#6b5b8c', '#8a5a2b')[k])), px, 150, .8, look, 10))
        s.add(f'<path d="M{px - 17} 55C{px - 15} 32 {px + 15} 32 {px + 17} 55Z" fill="{RED}"/><rect x="{px - 21}" y="53" width="42" height="5" rx="2" fill="{RED}"/>')
        s.text(px, 175, f'{t["brigade"]} {k + 1}', size=15)
    s.add(f'<path d="M330 118L370 118L364 150L336 150Z" fill="{SAND}" stroke="{INK}" stroke-width="2"/>', flame(350, 120))
    s.text(350, 175, t['fire'], size=15, bold=True)
    for n in range(1, 5):
        a, b = wide(n)
        piece(s, x(a), x(b), 196 + 28 * n, (BLUE, GREEN, '#6b5b8c', '#8a5a2b')[n - 1])
        s.text(x(b) + 16, 201 + 28 * n, n, at='start', size=15, bold=True)
    s.line(350, 186, 350, 326, ORANGE, 2, '3 5')
    axis(s, x, 336, range(-5, 6), num)
    return s


def tight(t, num):
    s = Sheet(700, 266)

    def x(v):
        return 90 + 560 * float(v)
    s.rect(x(0) - 34, 66, 68, 130, ORANGE, opacity=.2)
    for n in range(1, 13):
        a, b = shrinking(n)
        y = 100 if n % 2 else 126
        if n < 6:
            piece(s, x(a), x(b), y, BLUE if n % 2 else GREEN)
            if n < 4:
                s.text((x(a) + x(b)) / 2, y - 14 if n % 2 else y + 26, f'{t["brigade"]} {n}', size=15)
        else:
            s.add(f'<rect x="{x(a):.1f}" y="{y - 4}" width="{x(b) - x(a):.1f}" height="8" fill="{BLUE if n % 2 else GREEN}"/>')
    for k in range(3):
        s.dot(x(0) + 10 + 8 * k, 113, INK, 1.8)
    s.line(x(0) - 60, 166, x(1) + 34, 166, GREY, 7)
    s.text((x(.5) + x(1)) / 2, 190, t['whole'], size=15)
    s.line(x(0) - 60, 216, x(1) + 34, 216, INK, 2)
    for v, words in ((0, '0'), (1 / 4, '1/4'), (1 / 3, '1/3'), (1 / 2, '1/2'), (1, '1')):
        s.line(x(v), 211, x(v), 221, INK, 1.5)
        s.text(x(v), 242, words, size=15)
    s.text(24, 28, t['zoom'], at='start', size=16, bold=True)
    s.text(24, 50, t['many'], at='start', size=15)
    return s


def new(t, num):
    s = Sheet(700, 270)

    def x(v):
        return 122 + 91 * float(v)
    s.rect(x(1.8), 46, x(2.8) - x(1.8), 172, ORANGE, opacity=.2)
    s.text(x(2.3), 34, t['room'], bold=True)
    for n in range(5):
        a, b = block(n)
        y = (92, 142, 192, 92, 142)[n]
        piece(s, x(a), x(b), y, BLUE if n in (1, 2, 3) else GREY)
        s.text(x(n), y - 14, f'{t["around"]} {n}', size=15, bold=n in (1, 2, 3))
    axis(s, x, 222, range(-1, 6), num)
    s.dot(x(2.3), 222, ORANGE, 6)
    return s


def duty(t, num):
    s = Sheet(700, 310)
    p = s.plane(60, 250, 112, (0, 5), (0, 1), grid=False, unit_y=170, names=(t['house'], t['shares']), num=num)
    for n, colour in ((1, GREY), (2, BLUE), (3, GREEN), (4, GREY)):
        q = [p(v / 10, float(share(n, v / 10))) for v in range(10 * n - 10, 10 * n + 11)]
        s.poly(q, colour, opacity=.13)
        s.curve(q, colour, 3)
        s.text(p(n, 1)[0], p(n, 1)[1] - 12, f'{t["brigade"]} {n}', size=16, bold=n in (2, 3))
    s.line(*p(2.3, 0), *p(2.3, .7), ORANGE, 2.5)
    for v in (.7, .3):
        s.dot(*p(2.3, v), ORANGE, 6.5)
        s.text(p(2.3, v)[0] + (10 if v == .7 else -10), p(2.3, v)[1] + (-8 if v == .7 else 2), num(v), at='start' if v == .7 else 'end', size=16, bold=True)
    s.text(p(2.3, 0)[0], 288, f'{t["at"]}: {num(.7)} + {num(.3)} = 1', size=16, bold=True)
    return s


def turns(t, num):
    s = Sheet(700, 290)
    table, _ = rounds(4, 4)
    colours = {1: BLUE, 2: ORANGE, 3: GREEN}

    def x(v):
        return 170 + 168 * float(v)
    for i, n in enumerate((2, 3, 4)):
        y = 70 + 58 * i
        s.text(16, y - 2, f'{t["round"]} {n}', at='start', bold=True)
        s.text(16, y + 18, f'{t["step"]} 1/{2 ** n}', at='start', size=15)
        s.line(x(0), y + 26, x(3), y + 26, PALE, 1.5)
        for k in (1, 2, 3):
            for a, b in table[n, k][1]:
                a = max(a, 0)
                s.rect(x(a), y - 13, x(b) - x(a), 26, colours[k], opacity=.3)
                for end in (a, b):
                    if end:
                        s.line(x(end), y - 13, x(end), y + 13, colours[k], 2.5, '4 4')
                if n == 2:
                    s.text((x(a) + x(b)) / 2, y + 6, k, size=16, bold=True)
                else:
                    s.text((x(a) + x(b)) / 2, y - 18, k, size=14, bold=True)
    for k in (1, 2, 3):
        s.rect(190 + 150 * (k - 1), 18, 20, 16, colours[k], colours[k], 2, 3, .3)
        s.text(218 + 150 * (k - 1), 32, t['order'][k - 1], at='start', size=15)
    axis(s, x, 238, (0, .5, 1, 1.5, 2, 2.5, 3), num)
    s.text(16, 243, t['street'], at='start', size=15)
    return s


def gap(t, num):
    s = Sheet(700, 370)
    u, y, x = 48, 166, 250
    x2 = x + 3.4 * u
    s.add(f'<path d="M30 176C20 60 130 8 260 10C360 12 402 90 402 166C402 262 350 324 250 324C120 324 38 290 30 176Z" fill="{BLUE}" fill-opacity=".09" stroke="{BLUE}" stroke-width="2.5" stroke-dasharray="6 5"/>')
    s.ring(x, y, 3 * u, 3 * u, GREY, 1.5, '3 5')
    for q, colour in ((x, BLUE), (x2, ORANGE)):
        s.add(f'<circle cx="{q}" cy="{y}" r="{u}" fill="{colour}" fill-opacity=".28" stroke="{colour}" stroke-width="2.5" stroke-dasharray="6 5"/>')
    s.line(x, y, x2, y, INK, 1.5)
    s.dot(x, y, INK, 5)
    s.dot(x2, y, INK, 5)
    s.text(x, y - 12, 'c', size=17, bold=True)
    s.text(x2 + 14, y - 10, 'c′', size=17, bold=True)
    s.text(x, y + 22, t['one'], size=14)
    s.line(332, y, 332, 250, ORANGE, 1.5)
    s.line(332, 250, 486, 250, ORANGE, 1.5)
    s.text(494, 255, t['gap'], at='start', size=15)
    s.line(386, 90, 486, 60, BLUE, 1.5)
    s.text(494, 58, t['old'][0], at='start', size=15)
    s.text(494, 78, t['old'][1], at='start', size=15)
    s.text(494, 160, t['c'], at='start', size=15)
    s.text(494, 182, t['d'], at='start', size=15)
    s.line(x, y + u, x, 338, GREY, 1, '3 5')
    s.line(x2, y + u, x2, 338, GREY, 1, '3 5')
    s.size(x, 338, x2, 338, t['three'], gap=6)
    return s


def road(t, num):
    s = Sheet(700, 220)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for k, picture in enumerate((crowd, tight, new, duty, turns, gap, road)):
        picture(t, num).save(f'0{k + 1}', lang, t['titles'][k])


both(draw, TEXT)
