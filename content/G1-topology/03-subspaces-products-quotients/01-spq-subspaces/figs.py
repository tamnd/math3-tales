"""The seven pictures of G1 3.1: a map and a pair of scissors, a hamlet, a string, the stamps, beads, and a ring."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import FENCE, HAMLET, ring

GRASS, WOOD = '#dfe9d3', '#a9793f'
TEXT = {
    'en': dict(
        country='the country X', garden='the garden A', u='U', left='U ∩ A', out='this edge is not in the set', into='this edge is in the set',
        fence='fence', none='no house', line='on the number line', string='on the string', gone='not blue', end='the string stops', half='½', minus='−½',
        open='OPEN', closed='NOT OPEN', new='OPEN IN', old='the old stamps', now='the new stamp', name='the string [0, 1]', bead='bead', alone='alone', crowd='always a crowd',
        cuts='the string [0, 1)', brass='the ring', q='¼', far='0.95', near='neighbours', road=[
            ('Cut', 'keep U ∩ A'), ('Open in what?', 'name the world'), ('Open piece', 'the lists agree'),
            ('Beads', 'alone or in a crowd'), ('Embedding', 'a true copy'), ('Next', 'two worlds, one cloth')],
        titles=['A map with a garden and a blue neighbourhood, and the garden after the cut with the blue corner that is left',
                'Four houses with their six open sets, and what is left of them inside a fence round houses 2, 3 and 4',
                'The blue part from 0 to one half on the number line and on a string that starts at 0',
                'Two round old stamps with the words OPEN and NOT OPEN, and a long new stamp with the words OPEN IN and an empty line',
                'A string with a separate bead at 2, and beads at 1, 1/2, 1/3 and so on with one bead at 0',
                'A string without its last point, and the same string round a ring, where its end comes close to its start',
                'Six steps: cut, open in what, open piece, beads, embedding, and the question of the next tale']),
    'vi': dict(
        country='cả nước X', garden='khu vườn A', u='U', left='U ∩ A', out='mép này không thuộc về tập', into='mép này thuộc về tập',
        fence='hàng rào', none='không nhà nào', line='trên trục số', string='trên sợi dây', gone='không xanh', end='hết dây', half='½', minus='−½',
        open='MỞ', closed='KHÔNG MỞ', new='MỞ TRONG', old='hai con dấu cũ', now='con dấu mới', name='sợi dây [0; 1]', bead='hạt cườm', alone='ở riêng', crowd='lúc nào cũng có đám đông',
        cuts='sợi dây [0; 1)', brass='chiếc vòng', q='¼', far='0,95', near='hàng xóm', road=[
            ('Cắt', 'giữ lại U ∩ A'), ('Mở trong gì?', 'gọi tên thế giới'), ('Mảnh mở', 'hai danh sách trùng nhau'),
            ('Hạt cườm', 'ở riêng hay giữa đám đông'), ('Phép nhúng', 'bản sao đúng'), ('Tiếp theo', 'hai thế giới, một tấm vải')],
        titles=['Tấm bản đồ có khu vườn và một vùng màu xanh, bên cạnh là khu vườn sau khi cắt với góc xanh còn lại',
                'Bốn ngôi nhà với sáu tập mở, và phần còn lại của các tập ấy trong hàng rào quanh nhà 2, 3 và 4',
                'Phần màu xanh từ 0 đến một phần hai trên trục số và trên sợi dây bắt đầu ở 0',
                'Hai con dấu cũ có chữ MỞ và KHÔNG MỞ, và con dấu mới dài hơn có chữ MỞ TRONG cùng một chỗ trống',
                'Sợi dây với một hạt cườm riêng ở 2, và các hạt ở 1, 1/2, 1/3, cứ thế tiếp tục, với một hạt ở 0',
                'Sợi dây mất điểm cuối, và sợi dây ấy đặt quanh chiếc vòng, nơi điểm cuối đến sát điểm đầu',
                'Sáu bước: cắt, mở trong gì, mảnh mở, hạt cườm, phép nhúng, và câu hỏi của truyện sau']),
}


def smooth(points):
    """A closed smooth line through the points."""
    n, d = len(points), ''
    for i in range(n):
        a, b, c, e = (points[(i + k) % n] for k in (-1, 0, 1, 2))
        if not d:
            d = f'M{b[0]:.1f} {b[1]:.1f}'
        d += f'C{b[0]+(c[0]-a[0])/6:.1f} {b[1]+(c[1]-a[1])/6:.1f} {c[0]-(e[0]-b[0])/6:.1f} {c[1]-(e[1]-b[1])/6:.1f} {c[0]:.1f} {c[1]:.1f}'
    return d + 'z'


def house(s, x, y, k=1.0, colour=SAND, label=None):
    s.rect(x - 13 * k, y - 14 * k, 26 * k, 20 * k, colour, INK, 1.3)
    s.poly([(x - 17 * k, y - 14 * k), (x, y - 29 * k), (x + 17 * k, y - 14 * k)], WOOD, INK, 1.3)
    if label:
        s.text(x, y + 2 * k, label, size=int(13 * k) if k > 1.1 else 14, bold=True)


GARDEN = [(88, 112), (232, 98), (250, 206), (180, 238), (84, 214)]
BLOB = [(196, 82), (268, 58), (342, 92), (336, 164), (262, 176), (204, 146)]


def garden(s, dx, clip):
    at = [(x + dx, y) for x, y in GARDEN]
    s.poly(at, GRASS)
    for x, y in ((112, 190), (128, 200), (144, 194), (116, 150), (160, 212)):
        s.dot(x + dx, y, '#b9cf9f', 7)
    d = smooth([(x + dx, y) for x, y in BLOB])
    points = ' '.join(f'{x},{y}' for x, y in at)
    s.add(f'<clipPath id="{clip}"><polygon points="{points}"/></clipPath><clipPath id="{clip}b"><path d="{d}"/></clipPath>')
    return at, d, points


def draw(lang, t, num):
    # 1 the map, the scissors, the garden
    s = Sheet(700, 330)
    s.rect(24, 34, 344, 232, '#fbf8f0', GREY, 1.5)
    for a in ((24, 74, 368, 50), (24, 262, 368, 232), (276, 34, 292, 266), (52, 34, 58, 266)):
        s.line(*a, PALE, 9)
    at, d, points = garden(s, 0, 'g1')
    s.path(d, BLUE, BLUE, 2.2, .22, 'stroke-dasharray="7 5"')
    s.poly(at, stroke=INK, width=2.4)
    for x, y in ((314, 100), (316, 148), (250, 88)):
        house(s, x, y, .8)
    for x, y in ((330, 212), (40, 110), (38, 180), (112, 80)):
        house(s, x, y, .8)
    s.text(158, 178, t['garden'], bold=True)
    s.text(268, 146, t['u'], bold=True)
    s.text(196, 26, t['country'], bold=True)
    s.arrow(384, 170, 434, 170, INK, 2.5)
    at, d, points = garden(s, 376, 'g2')
    s.path(d, BLUE, opacity=.3, extra='clip-path="url(#g2)"')
    s.path(d, stroke=BLUE, width=2.6, extra='stroke-dasharray="7 5" clip-path="url(#g2)"')
    s.poly(at, stroke=INK, width=2.4)
    s.add(f'<g clip-path="url(#g2b)"><polygon points="{points}" fill="none" stroke="{BLUE}" stroke-width="5"/></g>')
    s.text(376 + 158, 178, t['garden'], bold=True)
    s.arrow(652, 72, 610, 118, INK, 1.5, head=8)
    s.text(652, 62, t['left'], bold=True)
    s.line(48, 306, 92, 306, BLUE, 2.6, '7 5')
    s.text(102, 311, t['out'], at='start', size=15)
    s.line(388, 306, 432, 306, BLUE, 5)
    s.text(442, 311, t['into'], at='start', size=15)
    s.save('01', lang, t['titles'][0])

    # 2 the hamlet, six open sets and what is left
    s = Sheet(700, 326)
    where = {1: (26, 42), 2: (26, 92), 3: (76, 42), 4: (76, 92)}

    def rings(x0, y0, members, inside):
        for n, (x, y) in where.items():
            if inside and n not in FENCE:
                continue
            on = n in members
            s.rect(x0 + x - 18, y0 + y - 18, 36, 34, BLUE if on else '#fff', BLUE if on else GREY, 1.5, 6, .28 if on else 1)
            s.text(x0 + x, y0 + y + 4, n, bold=on)
        if inside:
            s.poly([(x0 + x, y0 + y) for x, y in ((51, 16), (101, 16), (101, 117), (1, 117), (1, 67), (51, 67))], stroke=WOOD, width=3)

    for k, u in enumerate(HAMLET):
        x0 = 13 + k * 115
        s.rect(x0 - 6, 14, 113, 118, '#f6f1e4', None, 0, 8)
        rings(x0, 6, u, False)
        s.arrow(x0 + 51, 140, x0 + 51, 168, INK, 2, head=9)
        rings(x0, 164, u & FENCE, True)
        left = ', '.join(map(str, sorted(u & FENCE))) or t['none']
        s.text(x0 + 51, 310, left, bold=True, size=15 if lang == 'en' else 14)
    s.save('02', lang, t['titles'][1])

    # 3 the same set on the line and on the string
    s = Sheet(700, 262)

    def at(x):
        return 250 + 260 * x
    s.text(24, 26, t['line'], at='start', bold=True)
    s.arrow(40, 96, 672, 96, GREY, 2)
    s.line(at(0), 96, at(.5), 96, BLUE, 7)
    s.text(24, 166, t['string'], at='start', bold=True)
    s.line(at(0), 216, at(1), 216, GREY, 4)
    s.line(at(0), 216, at(.5), 216, BLUE, 7)
    for y in (96, 216):
        s.dot(at(0), y, BLUE, 8)
        s.add(f'<circle cx="{at(.5)}" cy="{y}" r="7" fill="#fff" stroke="{BLUE}" stroke-width="3"/>')
        s.text(at(0), y + 32, '0')
        s.text(at(.5), y + 32, t['half'])
        s.text(at(1), y + 32, '1')
    s.dot(at(1), 216, GREY, 7)
    s.line(at(1), 90, at(1), 102, GREY, 2)
    s.line(at(-.5), 90, at(-.5), 102, GREY, 2)
    s.text(at(-.5), 128, t['minus'])
    s.path(f'M{at(-.5)} 78V66H{at(0)-14}V78', stroke=ORANGE, width=2)
    s.text(at(-.27), 58, t['gone'], size=15)
    s.text(at(0) - 22, 221, t['end'], at='end', size=15)
    # the ant
    for y in (80, 200):
        for dx in (-7, 0, 7):
            s.add(f'<ellipse cx="{at(0)+dx}" cy="{y}" rx="4.6" ry="3.8" fill="{INK}"/>')
            s.line(at(0) + dx, y + 2, at(0) + dx - 2, y + 8, INK, 1.2)
        s.line(at(0) + 10, y - 3, at(0) + 15, y - 9, INK, 1.2)
    s.save('03', lang, t['titles'][2])

    # 4 the stamps
    s = Sheet(700, 236)
    for x, words, colour, turn in ((94, t['open'], '#3f7a4d', -8), (262, t['closed'], '#a33c3c', 6)):
        s.add(f'<g transform="rotate({turn} {x} 110)">')
        s.ring(x, 110, 70, 52, colour, 4, '')
        s.ring(x, 110, 62, 44, colour, 1.5, '')
        s.text(x, 116, words, size=19, bold=True)
        s.add('</g>')
    s.text(178, 206, t['old'], bold=True)
    s.add('<g transform="rotate(-2 524 110)">')
    s.rect(370, 66, 306, 88, 'none', BLUE, 4, 40)
    s.rect(378, 74, 290, 72, 'none', BLUE, 1.5, 33)
    s.text(400, 117, t['new'], at='start', size=19, bold=True)
    s.line(516, 119, 644, 119, INK, 1.6, '2 4')
    s.add('</g>')
    s.text(524, 206, t['now'], bold=True)
    s.save('04', lang, t['titles'][3])

    # 5 a bead alone, and a crowd of beads
    s = Sheet(700, 316)

    def at5(x):
        return 90 + 230 * x
    s.line(at5(0), 80, at5(1), 80, INK, 4)
    for x in (0, 1):
        s.dot(at5(x), 80, INK, 6)
        s.text(at5(x), 112, x)
    s.text(at5(.5), 60, t['name'])
    s.rect(at5(1.5), 62, at5(2.5) - at5(1.5) - 24, 36, BLUE, None, opacity=.2)
    s.path(f'M{at5(1.5)} 62H{at5(2.5)-24}V98H{at5(1.5)}z', stroke=BLUE, width=2, extra='stroke-dasharray="7 5"')
    s.dot(at5(2), 80, ORANGE, 8)
    s.text(at5(2), 122, '2')
    s.text(at5(2), 48, t['alone'], bold=True)

    def at6(x):
        return 90 + 520 * x
    s.path(f'M{at6(0)-46} 206H{at6(0)+92}V246H{at6(0)-46}z', BLUE, BLUE, 2, .2, 'stroke-dasharray="7 5"')
    s.dot(at6(0), 226, INK, 8)
    s.rect(at6(1 / 3) - 32, 206, 64, 40, BLUE, None, opacity=.2)
    s.path(f'M{at6(1/3)-32} 206h64v40h-64z', stroke=BLUE, width=2, extra='stroke-dasharray="7 5"')
    for n in range(1, 61):
        s.dot(at6(1 / n), 226, ORANGE, max(.7, min(7, .36 * 520 / (n * n + n))))
    for x, words in ((0, '0'), (1 / 3, '⅓'), (.5, '½'), (1, '1'), (.25, '¼')):
        s.text(at6(x), 274, words)
    s.text(at6(1 / 3), 192, t['alone'], bold=True)
    s.text(at6(0) - 46, 300, t['crowd'], at='start', bold=True)
    s.save('05', lang, t['titles'][4])

    # 6 the string and the ring
    s = Sheet(700, 292)
    x0, x1, cx, cy, r = 40, 310, 500, 148, 96
    s.text((x0 + x1) / 2, 60, t['cuts'], bold=True)
    s.line(x0, 150, x1, 150, INK, 4)
    s.line(x0, 150, x0 + (x1 - x0) * .25, 150, BLUE, 8)
    s.dot(x0, 150, BLUE, 8)
    s.add(f'<circle cx="{x0+(x1-x0)*.25}" cy="150" r="7" fill="#fff" stroke="{BLUE}" stroke-width="3"/><circle cx="{x1}" cy="150" r="7" fill="#fff" stroke="{INK}" stroke-width="2.5"/>')
    s.text(x0, 184, '0')
    s.text(x0 + (x1 - x0) * .25, 184, t['q'])
    s.text(x1, 184, '1')
    s.dot(x0 + (x1 - x0) * .95, 150, ORANGE, 6)
    s.text(x0 + (x1 - x0) * .95, 132, t['far'])
    s.arrow(342, 150, 392, 150, INK, 2.5)
    s.text(cx, 26, t['brass'], bold=True)
    s.ring(cx, cy, r, colour=INK, width=4, dash='')
    points = [(cx + r * ring(k / 200)[0], cy - r * ring(k / 200)[1]) for k in range(51)]
    s.curve(points, BLUE, 8)
    s.add(f'<circle cx="{points[-1][0]:.1f}" cy="{points[-1][1]:.1f}" r="7" fill="#fff" stroke="{BLUE}" stroke-width="3"/>')
    s.text(cx, cy - r + 32, t['q'])
    s.path(smooth([(cx + r + 62 * cos(a * pi / 4), cy + 8 + 60 * sin(a * pi / 4)) for a in range(8)]), ORANGE, ORANGE, 2, .13, 'stroke-dasharray="7 5"')
    s.dot(cx + r, cy, BLUE, 8)
    x, y = ring(.95)
    s.dot(cx + r * x, cy - r * y, ORANGE, 6)
    s.text(cx + r + 14, cy + 5, '0', at='start')
    s.text(cx + r + 8, cy + 38, t['far'], at='start')
    s.text(cx + r + 10, cy + 92, t['near'], size=15)
    s.save('06', lang, t['titles'][5])

    s = Sheet(700, 220)
    s.road(t['road'])
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
