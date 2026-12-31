"""The seven pictures of P1 8.3: the folded note, two distributions, the trees made level, two notes, three gates, the pears, and the road."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import ALL, SHARE, SOILS, G, level

GREEN, BARK = '#5b8a3c', '#7a4a2b'
GROUND = {'sand': '#ecd9a0', 'clay': '#d9a587', 'loam': '#b79b7c'}
WEAVER = ('clara', dict(coat='#8a5a3c', hair='#c9c4b8'))
TEXT = {
    'en': dict(soil=dict(sand='sand', clay='clay', loam='loam'), note='for Alice', inside='What can be inside:', chance='chance {}', y='baskets of the tree', g='best guess after the note', mean='mean 4',
               before='as the trees gave them', after='made level inside each soil', total='80 baskets, mean 4', nothing='no note', rough='"sand or not"', fine='the soil', other='not sand',
               shed='shed', hotel='hotel', pond='duck pond', beans='bean field', minutes='{} min', back='and back to the shed', third='1/3', left='left row', right='right row', pears='baskets of pears', card='card: {}',
               road=[('A note, unread', 'three lines on a card'), ('The card is random', '2, 5 or 7'), ('Its mean', 'the old mean, 4'), ('Two notes', 'first rough, then fine'), ('What is known', 'may stand outside'), ('The next step', 'an equation in the fog')],
               titles=['The weaver holds a folded note for Alice. It can hold one of three words: sand with the chance one half, clay and loam with one quarter each',
                       'Two rows of bars. The baskets of a tree spread from 1 to 9. The best guess after the note is 2, 5 or 7. Both balance at 4',
                       'Twenty bars for the trees, above with their own heights, below made level at 2, 5 and 7 inside each soil. Both times there are 80 baskets',
                       'The best guess goes from 4 to 2 or 6 after a rough note, and from 6 to 5 or 7 after the fine note',
                       'A shed with three gates. One path goes to the hotel in 2 minutes, one round the duck pond and back in 3, one round the bean field and back in 5',
                       'Two rows of pear trees. On the left each tree has 3 baskets, on the right a tree has 0 or 6. The card says 3 for both',
                       'The road of the tale in six steps, from an unread note to an equation in the fog']),
    'vi': dict(soil=dict(sand='đất cát', clay='đất sét', loam='đất thịt'), note='gửi Alice', inside='Bên trong có thể là:', chance='xác suất {}', y='số giỏ của cây', g='phỏng đoán tốt nhất sau khi đọc', mean='trung bình 4',
               before='mỗi cây giữ số giỏ của mình', after='san bằng trong từng loại đất', total='80 giỏ, trung bình 4', nothing='chưa có giấy', rough='"cát hay không"', fine='loại đất', other='không phải cát',
               shed='nhà kho', hotel='khách sạn', pond='ao vịt', beans='ruộng đậu', minutes='{} phút', back='rồi lại về nhà kho', third='1/3', left='dãy trái', right='dãy phải', pears='số giỏ lê', card='thẻ ghi: {}',
               road=[('Mảnh giấy chưa mở', 'tấm thẻ có ba dòng'), ('Tấm thẻ may rủi', '2, 5 hay 7'), ('Trung bình của thẻ', 'lại là số 4 cũ'), ('Hai mảnh giấy', 'ghi sơ rồi ghi rõ'), ('Điều đã biết', 'được đứng ra ngoài'), ('Tính theo bước đầu', 'phương trình trong sương')],
               titles=['Bà đan giỏ cầm mảnh giấy gấp gửi cho Alice. Bên trong là một trong ba loại đất: đất cát với xác suất một phần hai, đất sét và đất thịt mỗi loại một phần tư',
                       'Hai dãy cột. Số giỏ của một cây trải từ 1 đến 9. Phỏng đoán tốt nhất sau khi đọc giấy là 2, 5 hay 7. Cả hai thăng bằng ở 4',
                       'Hai mươi cột cho hai mươi cây, ở trên mỗi cột một độ cao, ở dưới san bằng thành 2, 5 và 7 trong từng loại đất. Cả hai lần đều có 80 giỏ',
                       'Phỏng đoán tốt nhất đi từ 4 đến 2 hay 6 sau mảnh giấy ghi sơ, rồi từ 6 đến 5 hay 7 sau mảnh giấy ghi rõ',
                       'Nhà kho có ba cổng. Một lối đến khách sạn trong 2 phút, một lối vòng ao vịt rồi quay về trong 3 phút, một lối vòng ruộng đậu rồi quay về trong 5 phút',
                       'Hai dãy cây lê. Bên trái cây nào cũng 3 giỏ, bên phải mỗi cây 0 hay 6 giỏ. Tấm thẻ ghi 3 cho cả hai dãy',
                       'Sáu bước của câu chuyện, từ mảnh giấy chưa mở đến phương trình trong sương']),
}


def note(t, num):
    s = Sheet(700, 270)
    s.add(kit.person(WEAVER, 110, 250, 1.15, 1, 12), kit.cat(226, 212, .62))
    s.rect(196, 212, 64, 40, '#d9b98a', INK, 1.4)
    s.line(196, 232, 260, 232, INK, 1.2)
    s.poly([(168, 116), (268, 104), (274, 160), (174, 172)], '#fffdf5', INK, 1.6)
    s.line(171, 144, 271, 132, GREY, 1.2)
    s.text(222, 131, t['note'], size=15)
    s.line(30, 252, 290, 252, GREY, 1.4)
    s.text(360, 44, t['inside'], at='start', bold=True)
    for k, soil in enumerate(SOILS):
        y = 66 + 62 * k
        s.arrow(290, 138, 352, y + 24, GREY, 1.8, head=8)
        s.rect(362, y, 150, 46, GROUND[soil], INK, 1.3, r=6)
        s.text(437, y + 29, t['soil'][soil], bold=True)
        s.text(530, y + 29, t['chance'].format(SHARE[soil]), at='start')
    return s


def spread(t, num):
    s = Sheet(700, 380)
    x0, u = 60, 60
    for y0, words, colour, chances in ((160, t['y'], ORANGE, {v: ALL.count(v) / 20 for v in range(1, 10)}), (330, t['g'], BLUE, {float(G[k]): float(SHARE[k]) for k in SOILS})):
        s.line(x0, y0, x0 + 9.6 * u, y0, INK, 2)
        s.text(690, 34 if y0 < 200 else 220, words, colour, at='end', bold=True)
        for v in range(1, 10):
            s.text(x0 + v * u, y0 + 20, v, size=15)
        for v, p in chances.items():
            if p:
                s.rect(x0 + v * u - 17, y0 - p * 240, 34, p * 240, colour, INK, 1.2, opacity=.75)
                s.text(x0 + v * u, y0 - p * 240 - 6, num(p).rstrip('0'), size=14)
        s.poly([(x0 + 4 * u, y0 + 25), (x0 + 4 * u - 10, y0 + 40), (x0 + 4 * u + 10, y0 + 40)], INK)
        s.text(x0 + 4 * u + 18, y0 + 41, t['mean'], at='start', size=15, bold=True)
    return s


def levelled(t, num):
    s = Sheet(700, 350)
    for y0, words, hs in ((150, t['before'], ALL), (314, t['after'], level())):
        s.text(16, y0 - 116, words, at='start', bold=True)
        s.text(684, y0 - 116, t['total'], at='end', size=15)
        x = 22
        for i, h in enumerate(hs):
            soil = SOILS[0 if i < 10 else 1 if i < 15 else 2]
            x += 18 if i in (10, 15) else 0
            s.rect(x + 31 * i, y0 - 10.5 * float(h), 25, 10.5 * float(h), GROUND[soil], INK, 1.2)
            s.text(x + 31 * i + 12.5, y0 + 17, num(float(h)), size=14)
        s.line(16, y0, 684, y0, INK, 1.8)
    return s


def notes(t, num):
    s = Sheet(700, 300)
    for x, words in ((90, t['nothing']), (340, t['rough']), (600, t['fine'])):
        s.text(x, 30, words, bold=True)
    at = {'a': (90, 160, 4), 's': (340, 90, 2), 'r': (340, 220, 6), 'S': (600, 90, 2), 'C': (600, 180, 5), 'L': (600, 260, 7)}
    for a, b, p in (('a', 's', '1/2'), ('a', 'r', '1/2'), ('s', 'S', '1'), ('r', 'C', '1/2'), ('r', 'L', '1/2')):
        (x1, y1, _), (x2, y2, _) = at[a], at[b]
        s.arrow(x1 + 30, y1, x2 - 32, y2, GREY, 2, head=9)
        s.text((x1 + x2) / 2, (y1 + y2) / 2 - 9, p, size=15)
    for key, (x, y, v) in at.items():
        s.dot(x, y, BLUE if key != 'a' else ORANGE, 24)
        s.text(x, y + 8, v, '#fff', size=22, bold=True)
    s.text(340, 132, t['soil']['sand'], size=15)
    s.text(340, 262, t['other'], size=15)
    for key, soil in (('S', 'sand'), ('C', 'clay'), ('L', 'loam')):
        s.text(632, at[key][1] + 5, t['soil'][soil], at='start', size=15)
    return s


def gates(t, num):
    s = Sheet(700, 350)
    s.rect(0, 0, 700, 350, '#eef0f1')
    s.rect(300, 142, 96, 74, '#c9a87c', INK, 1.8)
    s.poly([(290, 142), (406, 142), (348, 100)], '#9b5a3c', INK, 1.8)
    s.text(348, 186, t['shed'], bold=True)
    s.path('M396 180C450 180 490 180 556 180', stroke=BLUE, width=3.5)
    s.arrow(540, 180, 572, 180, BLUE, 3.5)
    s.rect(578, 130, 100, 92, '#fff', INK, 1.6)
    s.poly([(570, 130), (686, 130), (628, 96)], '#b34a3a', INK, 1.6)
    s.text(628, 182, t['hotel'], size=15, bold=True)
    s.text(486, 168, t['minutes'].format(2), BLUE, bold=True)
    s.path('M312 98C300 20 120 10 100 74C88 120 200 160 286 160', stroke=ORANGE, width=3, extra='stroke-dasharray="9 6"')
    s.arrow(270, 158, 298, 161, ORANGE, 3)
    s.add(f'<ellipse cx="190" cy="90" rx="52" ry="24" fill="#9cc3d8" stroke="{INK}"/>')
    s.text(190, 95, t['pond'], size=14)
    s.text(398, 44, t['minutes'].format(3), ORANGE, bold=True, at='start')
    s.line(388, 44, 306, 60, ORANGE, 1.2)
    s.path('M330 218C320 330 120 346 92 276C80 226 200 200 286 200', stroke=ORANGE, width=3, extra='stroke-dasharray="9 6"')
    s.arrow(270, 201, 298, 200, ORANGE, 3)
    for k in range(3):
        s.line(130, 252 + 14 * k, 250, 252 + 14 * k, GREEN, 5, '3 9')
    s.text(190, 240, t['beans'], size=14)
    s.text(398, 298, t['minutes'].format(5), ORANGE, bold=True, at='start')
    s.line(388, 294, 316, 272, ORANGE, 1.2)
    s.text(398, 318, t['back'], size=14, at='start')
    s.text(398, 64, t['back'], size=14, at='start')
    for x, y in ((420, 180), (312, 84), (330, 236)):
        s.rect(x - 19, y - 14, 38, 28, '#fffdf5', BARK, 3, r=3)
        s.text(x, y + 5, t['third'], size=15, bold=True)
    s.add(kit.person('oliver', 396, 276, .5))
    return s


def pears(t, num):
    s = Sheet(700, 270)
    for x0, words, ns in ((20, t['left'], (3, 3, 3, 3)), (370, t['right'], (0, 6, 6, 0))):
        s.rect(x0, 44, 310, 130, PALE, r=8)
        s.text(x0 + 155, 30, words, bold=True)
        for i, n in enumerate(ns):
            x = x0 + 44 + 74 * i
            s.rect(x - 3, 130, 6, 30, BARK)
            s.path(f'M{x} 66c10 0 9 16 15 28c8 18 0 40 -15 40s-23 -22 -15 -40c6 -12 5 -28 15 -28z', fill='#8aa83c', stroke=INK, width=1.3)
            s.text(x, 118, n, '#fff', size=19, bold=True)
        s.rect(x0 + 85, 196, 140, 44, '#fffdf5', BLUE, 2, r=6)
        s.text(x0 + 155, 224, t['card'].format(3), BLUE, bold=True)
    s.text(350, 224, t['pears'], size=14)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((note, spread, levelled, notes, gates, pears, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
