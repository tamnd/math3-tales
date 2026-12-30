"""The eight pictures of T1 4.4: the cave, the star, the product of arrows, the signed walks, the table of pairs, the shift, nine marks, the road."""

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import arrow, sign

HE = ('bernard', dict(coat='#5d7a3a'))
ROCK, DARK = '#cdc6b8', '#4a4640'
SUMS5 = ['#f3e3a9', '#cfe0f2', '#f6d3b0', '#d5e2c4', '#e3d3ea']
TEXT = {
    'en': dict(
        walk='one after another', start='start = end', five='5 marks', seven='7 marks', sq='square', non='no square, reversed',
        place='place of a + b', fst='a', snd='b', before='each sings its own part', after='each sings the part of its double', g='g', mg='-g',
        three='1, 4, 7', others='2, 5, 8', zero='sum 0',
        road=[('Five arrows', 'evenly spaced: silence'), ('Signs', 'orange is reversed'), ('The chord', 'length: root of p'),
              ('Sixteen pairs', 'sorted by a + b'), ('Another part', 'the chord stays or flips'), ('Nine marks', 'the chord is nothing')],
        titles=['A cave with five niches in the back wall, numbered 0 to 4. Below each niche a small round shows an arrow, rotated by a fifth of a round each time. Pirrakarr stands in the middle and sings. Alice, Oliver and the professor listen',
                'On the left five arrows of equal length from one point, on the right the same arrows put one after another as a pentagon',
                'Two rounds. On the left the arrows 1 and 2 give the arrow 3. On the right the arrows 3 and 4 give the arrow 2',
                'On the left four arrows lead 2.236 to the right. On the right six arrows lead 2.646 straight up',
                'A square table with the rows and columns 1 to 4. Each cell has a plus or a minus sign and one of five colours',
                'Two walks of four arrows. The first ends at the right of its start, the second at the left, equally far away',
                'A round with nine marks. The arrows 1, 4 and 7 form a triangle that closes, and the reversed arrows 2, 5 and 8 form another one',
                'Six steps: five arrows, signs, the chord, sixteen pairs, another part, nine marks']),
    'vi': dict(
        walk='nối tiếp nhau', start='đầu = cuối', five='5 vạch', seven='7 vạch', sq='số chính phương trên mặt ấy', non='số khác, bị đảo ngược',
        place='vị trí của a + b', fst='a', snd='b', before='mỗi hốc hát bè của mình', after='mỗi hốc hát bè của số gấp đôi', g='g', mg='-g',
        three='1, 4, 7', others='2, 5, 8', zero='tổng bằng 0',
        road=[('Năm mũi tên', 'cách đều: im lặng'), ('Các dấu', 'màu cam bị đảo ngược'), ('Hợp âm', 'dài bằng căn của p'),
              ('Mười sáu cặp', 'xếp theo a + b'), ('Đổi bè', 'giữ nguyên hay đổi ngược'), ('Chín vạch', 'hợp âm bằng không')],
        titles=['Hang đá có năm hốc ở vách trong, đánh số từ 0 đến 4. Dưới mỗi hốc là một vòng tròn nhỏ có mũi tên, mỗi lần xoay thêm một phần năm vòng. Ông Pirrakarr đứng giữa và hát. Alice, Oliver và giáo sư đứng nghe',
                'Bên trái là năm mũi tên dài bằng nhau từ một điểm, bên phải là năm mũi tên ấy nối tiếp nhau thành ngũ giác',
                'Hai vòng tròn. Bên trái, mũi tên 1 và 2 cho mũi tên 3. Bên phải, mũi tên 3 và 4 cho mũi tên 2',
                'Bên trái, bốn mũi tên đưa sang phải 2,236. Bên phải, sáu mũi tên đưa thẳng lên 2,646',
                'Bảng vuông có hàng và cột từ 1 đến 4. Mỗi ô có dấu cộng hoặc trừ và một trong năm màu',
                'Hai đường đi gồm bốn mũi tên. Đường thứ nhất kết thúc ở bên phải điểm đầu, đường thứ hai kết thúc ở bên trái, cách một đoạn bằng nhau',
                'Vòng tròn chín vạch. Các mũi tên 1, 4 và 7 làm thành một tam giác khép kín, các mũi tên bị đảo ngược 2, 5 và 8 làm thành một tam giác khác',
                'Sáu bước: năm mũi tên, các dấu, hợp âm, mười sáu cặp, đổi bè, chín vạch']),
}


def walk(s, x, y, u, parts, width=3, head=10, names=True, side=1):
    """Arrows one after another. parts: (name, arrow, colour). Gives the end."""
    z = 0
    for name, w, colour in parts:
        a, z = z, z + w
        s.arrow(x + u * a.real, y - u * a.imag, x + u * z.real, y - u * z.imag, colour, width, head=head)
        if names:
            m, n = (a + z) / 2, w * 1j * 15 * side / u
            s.text(x + u * m.real + n.real * u, y - u * m.imag - n.imag * u + 5, name, colour, size=15, bold=True)
    return x + u * z.real, y - u * z.imag


def cave(t, num):
    s = Sheet(700, 370)
    s.rect(0, 0, 700, 370, ROCK, 'none')
    s.path('M30 370V230C30 60 180 14 350 14S670 60 670 230V370Z', '#e9e4d8', '#8b8375', 2)
    for k in range(5):
        x, y = 122 + 114 * k, (128, 88, 74, 88, 128)[k]
        s.path(f'M{x - 30} {y + 52}V{y}A30 30 0 0 1 {x + 30} {y}V{y + 52}Z', DARK, INK, 1.5)
        s.text(x, y + 24, k, '#fff', size=20, bold=True)
        cx, cy = x, y + 84
        s.ring(cx, cy, 24, 24, GREY, 1.3, '')
        z = arrow(k, 5)
        s.arrow(cx, cy, cx + 23 * z.real, cy - 23 * z.imag, BLUE, 3, head=8)
    s.text(122 + 114 + 36, 88 + 78, 'ζ', BLUE, size=19, bold=True)
    # the bat
    s.path('M240 26C232 40 236 54 244 60C252 54 256 40 248 26Z', '#5b4a44', INK, 1)
    s.dot(244, 60, '#5b4a44', 5)
    s.rect(0, 340, 700, 30, '#dccfae', 'none')
    s.add(kit.person(HE, 350, 346, .98, 1, -20))
    for r in (16, 26, 36):
        s.path(f'M{376 + r * .7:.0f} {240 - r * .8:.0f}A{r} {r} 0 0 1 {376 + r * .7:.0f} {240 + r * .5:.0f}', 'none', GREY, 2)
    s.add(kit.person('alice', 126, 350, .88, 1))
    s.add(kit.person('oliver', 184, 350, .88, 1))
    s.add(kit.person('abel', 634, 350, .9, -1))
    s.add(kit.cat(520, 350, .8))
    return s


def star(t, num):
    s = Sheet(700, 300)
    x, y, r = 170, 146, 104
    s.ring(x, y, r, r, GREY, 1.2)
    for a in range(5):
        z = arrow(a, 5)
        s.arrow(x, y, x + r * z.real, y - r * z.imag, BLUE, 3)
        s.text(x + (r + 18) * z.real, y - (r + 18) * z.imag + 6, a, BLUE, bold=True)
    s.text(x, 288, '1 + ζ + ζ² + ζ³ + ζ⁴', size=17)
    px, py, u = 440, 232, 118
    walk(s, px, py, u, [(k, arrow(k, 5), BLUE) for k in range(5)])
    s.dot(px, py, INK, 6)
    s.text(px - 14, py + 6, t['start'], at='end', size=15)
    s.text(px + u / 2, 288, t['walk'], size=16)
    return s


def product(t, num):
    """The product of two arrows of length 1 has both rotations together."""
    s = Sheet(700, 306)
    r = 100
    for x, a, b, words in ((180, 1, 2, 'ζ · ζ² = ζ³'), (520, 3, 4, 'ζ³ · ζ⁴ = ζ⁷ = ζ²')):
        y = 142
        s.ring(x, y, r, r, GREY, 1.2)
        for k in range(5):
            z = arrow(k, 5)
            s.text(x + (r + 18) * z.real, y - (r + 18) * z.imag + 6, k, GREY if k not in (a, b, (a + b) % 5) else INK, bold=True)
        for k, c in ((a, BLUE), (b, ORANGE), ((a + b) % 5, INK)):
            z = arrow(k, 5)
            s.arrow(x, y, x + r * z.real, y - r * z.imag, c, 3)
        # the two rotations, one after another, on a slowly growing curve
        n = 24
        for start, much, c in ((0, a, BLUE), (a, b, ORANGE)):
            z = [arrow(start + much * i / n, 5) * (24 + 5 * (start + much * i / n)) for i in range(n + 1)]
            s.curve([(x + w.real, y - w.imag) for w in z[:-1]], c, 2.5)
            s.arrow(x + z[-2].real, y - z[-2].imag, x + z[-1].real, y - z[-1].imag, c, 2.5, head=8)
        s.text(x, 292, words, size=18)
    return s


def signed(p, b=1):
    return [(a, sign(a, p) * arrow(a * b, p), BLUE if sign(a, p) == 1 else ORANGE) for a in range(1, p)]


def chords(t, num):
    s, u = Sheet(700, 360), 126
    p = signed(5)
    x, y = 34, 170
    q = walk(s, x, y, u, [p[0], p[3], p[1], p[2]])
    s.line(x, y, *q, INK, 2.5, '7 5')
    s.dot(x, y, INK, 6)
    s.dot(*q, INK, 6)
    s.text(x + 190, y - 12, num(5 ** .5, 3), size=16, bold=True)
    s.text(x + 140, 30, t['five'], size=17, bold=True)
    x, y, u = 520, 296, 84
    p = signed(7)
    q = walk(s, x, y, u, [p[k - 1] for k in (3, 1, 5, 2, 6, 4)], side=-1)
    s.line(x, y, *q, INK, 2.5, '7 5')
    s.dot(x, y, INK, 6)
    s.dot(*q, INK, 6)
    s.text(x - 14, y - 106, num(7 ** .5, 3), at='end', size=16, bold=True)
    s.text(x - 150, 30, t['seven'], size=17, bold=True)
    for yy, c, words in ((310, BLUE, t['sq']), (338, ORANGE, t['non'])):
        s.line(34, yy - 5, 66, yy - 5, c, 4)
        s.text(76, yy, words, at='start', size=15)
    return s


def pairs(t, num):
    s, u = Sheet(700, 300), 54
    x0, y0 = 120, 52
    for k in range(1, 5):
        s.text(x0 + u * (k - .5), y0 - 10, k, bold=True)
        s.text(x0 - 16, y0 + u * (k - .5) + 6, k, bold=True)
        for j in range(1, 5):
            s.rect(x0 + u * (j - 1), y0 + u * (k - 1), u, u, SUMS5[(k + j) % 5], INK, 1.2)
            s.text(x0 + u * (j - .5), y0 + u * (k - .5) + 8, '+' if sign(k, 5) * sign(j, 5) == 1 else '−', size=24, bold=True)
    s.text(x0 + 2 * u, 20, t['snd'], italic=True)
    s.text(x0 - 48, y0 + 2 * u + 6, t['fst'], italic=True)
    s.text(420, 46, t['place'], at='start', bold=True)
    for k in range(5):
        y = 62 + 40 * k
        s.rect(420, y, 34, 30, SUMS5[k], INK, 1.2)
        s.text(437, y + 21, k, bold=True)
        s.text(476, y + 21, '+ + + +   =  4' if not k else '+ − −   =  −1', at='start')
    return s


def shift(t, num):
    s, u = Sheet(700, 270), 112
    for x, b, words, name, up in ((44, 1, t['before'], t['g'], 1), (650, 2, t['after'], t['mg'], -1)):
        p = signed(5, b)
        parts = [p[0], p[3], p[1], p[2]]
        y = 122
        q = walk(s, x, y, u, parts, side=up)
        s.line(x, y, *q, INK, 2.5, '7 5')
        s.dot(x, y, INK, 7)
        s.arrow(q[0] - up * 14, y, q[0], y, INK, 2.5)
        s.text((x + q[0]) / 2 + up * 50, y - 10 if up == 1 else y + 26, name.replace('-', '−'), size=20, bold=True, italic=True)
        s.text((x + q[0]) / 2, 254, words, size=16)
    return s


def nine(t, num):
    s = Sheet(700, 290)
    x, y, r = 140, 146, 104
    s.ring(x, y, r, r, GREY, 1.2)
    for a in range(9):
        z, e = arrow(a, 9), sign(a, 9)
        if e:
            s.line(x, y, x + (r - 14) * z.real, y - (r - 14) * z.imag, BLUE if e == 1 else ORANGE, 2.5, '' if e == 1 else '6 4')
        s.dot(x + r * z.real, y - r * z.imag, BLUE if e == 1 else ORANGE if e else '#fff', 14)
        s.ring(x + r * z.real, y - r * z.imag, 14, 14, INK, 1.2, '')
        s.text(x + r * z.real, y - r * z.imag + 6, a, '#fff' if e else INK, bold=True)
    for x, u, take, words, c in ((390, 118, (1, 4, 7), t['three'], BLUE), (570, 118, (2, 5, 8), t['others'], ORANGE)):
        parts = [(a, sign(a, 9) * arrow(a, 9), c) for a in take]
        half = [sum(w for _, w, _ in parts[:k]) for k in range(3)]
        cx, cy = sum(z.real for z in half) / 3, sum(z.imag for z in half) / 3
        walk(s, x - u * cx, 130 + u * cy, u, [(a, w, c) for a, w, c in parts], names=False)
        for k, (a, w, _) in enumerate(parts):
            m = half[k] + w / 2 - complex(cx, cy)
            m *= 1 + 18 / u / abs(m)
            s.text(x + u * m.real, 130 - u * m.imag + 6, a, c, bold=True)
        s.text(x, 246, words, c, bold=True)
        s.text(x, 270, t['zero'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for k, make in enumerate((cave, star, product, chords, pairs, shift, nine, road)):
        make(t, num).save(f'{k + 1:02d}', lang, t['titles'][k])


both(draw, TEXT)
