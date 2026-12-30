"""The eight pictures of G1 9.2: a voice and three keys, the rules, patches, a halving, three doors, a lamp that walks, and fog."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import KEYS, PLACE, halving

WOOD = '#c9a57a'
KEEPER = ('edmund', dict(coat='#3f6b4f', hair='#4a3a2a'))
TEXT = {
    'en': dict(
        yes='yes', no='no', door='door', ask=['Do you live here?', 'Is it the bed?', 'Where are you?'], silent='(nothing)', keys='three keys',
        rule=['Rule 1', 'Rule 2', 'Rule 3'], what=['one of the two is yes', 'both yes: then both at once', 'yes: then also the wider one'],
        whole='with both ends: no patch, no place', cut='without its ends', voice='the voice: always further left', nobody='nobody is outside all three',
        left='what is left', q='question', place='the mark ⅖',
        want=['0.35 to 0.45', 'the chair', 'a patch'], district='the whole district', any='anything',
        lampat='the lamp', dark='dark?', all='all dark?', later='yes, later on',
        clear='two patches', fog='the whole room', rooms=['A Hausdorff room', 'The foggy room'], one='one limit', two='both chairs are limits',
        road=[('A voice', 'yes or no to everything'), ('One door', 'the answers close in'), ('House book', 'a place in each line'),
              ('Three keys', 'yes, yes, yes: a yes'), ('Compact', 'each voice has a limit'), ('Fog', 'somebody has to choose')],
        titles=['A speaking tube in a wall, Alice, and a keeper with three keys on his belt. The tube says yes to one question and no to another',
                'Three rules as sets: a set and its rest, two sets with their common part, a small set in a larger one',
                'Above, a string with both ends under three patches, each with a no. Below, a string without ends and four marks that go left',
                'The string from 0 to 1 and five rows below it. The coloured part is halved in each row and shrinks to two fifths',
                'Seven doors. Doors 1, 3 and 7 have a coloured part and a yes, and three arrows go to one yes for the district',
                'Six rows of lamps. In row k only the lamp at door k burns. Below, yes for each door, and no for all doors',
                'Two rooms with two armchairs. In the first each chair has a patch with a dashed edge. In the second one patch fills the room',
                'Six steps of the proof, from the voice to the choice in the fog']),
    'vi': dict(
        yes='có', no='không', door='cửa', ask=['Có sống ở đây không?', 'Có ở trên giường không?', 'Thế thì ở đâu?'], silent='(im lặng)', keys='ba chiếc chìa',
        rule=['Luật 1', 'Luật 2', 'Luật 3'], what=['một trong hai bên là có', 'cùng có: phần chung có', 'có: phần rộng hơn cũng có'],
        whole='đủ hai đầu: không mảnh nào nhận, không ở đâu cả', cut='mất hai đầu', voice='giọng nói: luôn xa hơn về bên trái', nobody='không ai ở ngoài cả ba mảnh',
        left='phần còn lại', q='câu', place='vạch ⅖',
        want=['0,35 đến 0,45', 'cái ghế', 'một mảnh'], district='cả khu', any='tùy ý',
        lampat='ngọn đèn', dark='tắt?', all='tắt hết?', later='có, về sau',
        clear='hai mảnh', fog='cả căn phòng', rooms=['Phòng Hausdorff', 'Phòng sương mù'], one='một giới hạn', two='ghế nào cũng là giới hạn',
        road=[('Giọng nói', 'câu nào cũng có hoặc không'), ('Một cánh cửa', 'câu trả lời dồn về một chỗ'), ('Sổ nhà', 'mỗi dòng ghi một chỗ'),
              ('Ba chiếc chìa', 'ba lần có thành một lần'), ('Compact', 'giọng nói nào cũng dồn về'), ('Sương mù', 'phải có người chọn')],
        titles=['Một ống nói trên tường, Alice, và người giữ khóa đeo ba chiếc chìa ở thắt lưng. Ống nói đáp có cho một câu và không cho một câu khác',
                'Ba điều luật vẽ bằng tập hợp: một tập và phần còn lại, hai tập và phần chung, một tập nhỏ trong một tập lớn',
                'Trên: sợi dây đủ hai đầu nằm dưới ba mảnh, mảnh nào cũng ghi không. Dưới: sợi dây mất hai đầu và bốn vạch lùi dần về bên trái',
                'Sợi dây từ 0 đến 1 và năm hàng bên dưới. Phần tô màu bị cắt đôi ở mỗi hàng và co dần về hai phần năm',
                'Bảy cánh cửa. Cửa 1, 3 và 7 có một phần tô màu và một chữ có, ba mũi tên đi đến một chữ có cho cả khu',
                'Sáu hàng đèn. Ở hàng k chỉ có đèn ở cửa k sáng. Bên dưới: cửa nào cũng có, còn tất cả thì không',
                'Hai căn phòng, mỗi phòng hai ghế bành. Ở phòng đầu mỗi ghế có một mảnh viền nét đứt. Ở phòng sau một mảnh lấp cả phòng',
                'Sáu bước của chứng minh, từ giọng nói đến việc chọn trong sương mù']),
}


def key(s, x, y, size=1.0, c='#b8862b'):
    s.ring(x, y, 8 * size, colour=c, width=3.5 * size, dash='')
    s.path(f'M{x} {y + 8 * size}v{26 * size}m0 {-3 * size}h{9 * size}m{-9 * size} {-9 * size}h{7 * size}', stroke=c, width=3.5 * size)


def bubble(s, x, y, w, words, bold=False, colour=INK):
    s.rect(x, y, w, 34, '#fff', colour, 2, r=14)
    s.text(x + w / 2, y + 23, words, size=16, bold=bold)


def scene(t):
    s = Sheet(700, 300)
    s.line(10, 280, 690, 280, INK, 2)
    s.rect(566, 24, 120, 256, SAND)
    s.path('M640 280V120q0 -34 -34 -34h-14', stroke='#b8862b', width=12)
    s.path('M592 66l-34 -12v64l34 -12z', '#d9a93f', '#8a6420', 2)
    for i, words in enumerate(t['ask']):
        y = 30 + 48 * i
        bubble(s, 192, y, 208, words)
        s.arrow(406, y + 17, 446, y + 17, GREY, 2)
        s.text(498, y + 23, (t['yes'], t['no'], t['silent'])[i], size=18 if i < 2 else 15, bold=i < 2)
    s.add(kit.person('alice', 420, 280, 1, 1, 20), kit.person(KEEPER, 96, 280, 1.15, 1))
    s.path('M100 176C70 190 70 226 84 240M112 180C136 200 128 226 112 238', stroke='#b89a6a', width=5)
    s.line(79, 234, 114, 234, INK, 5)
    s.ring(124, 236, 9, colour='#8a6420', width=3, dash='')
    for turn in (28, 0, -28):
        s.add(f'<g transform="rotate({turn} 124 236)">')
        key(s, 124, 252, .8)
        s.add('</g>')
    s.line(146, 252, 170, 240, GREY, 1.5)
    s.text(174, 240, t['keys'], at='start', size=15)
    return s


def rules(t):
    s = Sheet(700, 246)
    for i in range(3):
        x = 14 + i * 232
        s.rect(x, 42, 208, 140, '#fff', INK, 2, r=10)
        s.text(x + 104, 28, t['rule'][i], bold=True)
        s.text(x + 104, 210, t['what'][i], size=15)
        if i == 0:
            s.path(f'M{x + 2} 44H{x + 84}Q{x + 120} 112 {x + 76} 180H{x + 2}z', ORANGE, ORANGE, 2, .3)
            s.text(x + 48, 118, t['yes'], bold=True)
            s.text(x + 154, 118, t['no'], bold=True)
        elif i == 1:
            s.add(f'<ellipse cx="{x + 78}" cy="112" rx="58" ry="44" fill="{BLUE}" fill-opacity=".16" stroke="{BLUE}" stroke-width="2"/>',
                  f'<ellipse cx="{x + 130}" cy="112" rx="58" ry="44" fill="{BLUE}" fill-opacity=".16" stroke="{BLUE}" stroke-width="2"/>')
            s.path(f'M{x + 104} 73A58 44 0 0 1 {x + 104} 151A58 44 0 0 1 {x + 104} 73z', ORANGE, ORANGE, 2, .4)
            for dx in (46, 104, 162):
                s.text(x + dx, 118, t['yes'], bold=dx == 104)
        else:
            s.ring(x + 104, 112, 88, 58, BLUE, 2, '')
            s.add(f'<ellipse cx="{x + 74}" cy="112" rx="42" ry="32" fill="{ORANGE}" fill-opacity=".35" stroke="{ORANGE}" stroke-width="2"/>')
            s.text(x + 74, 118, t['yes'], bold=True)
            s.text(x + 152, 118, t['yes'], bold=True)
    return s


def patches(t):
    s, x0, w = Sheet(700, 300), 60, 580
    s.text(x0, 28, t['nobody'], at='start', bold=True)
    s.line(x0, 90, x0 + w, 90, INK, 4)
    for a, b, dy in ((-.03, .42, 0), (.34, .75, 8), (.66, 1.03, 0)):
        s.path(f'M{x0 + w * a:.0f} {60 - dy}H{x0 + w * b:.0f}V{120 + dy}H{x0 + w * a:.0f}z', BLUE, BLUE, 2, .14, 'stroke-dasharray="6 5"')
        s.text(x0 + w * (a + b) / 2, 82, t['no'], bold=True)
    for v in (0, 1):
        s.dot(x0 + w * v, 90, INK, 7)
        s.text(x0 + w * v, 152, v, size=16)
    s.text(x0, 200, t['voice'], at='start', bold=True)
    y = 242
    s.line(x0 + 8, y, x0 + w - 8, y, INK, 4)
    for v in (0, 1):
        s.ring(x0 + w * v, y, 7, colour=INK, width=2.5, dash='')
        s.text(x0 + w * v, y + 32, v, size=16)
    for v, words in ((1 / 2, '½'), (1 / 4, '¼'), (1 / 8, '⅛'), (1 / 16, '')):
        s.line(x0 + w * v, y - 11, x0 + w * v, y + 11, BLUE, 3)
        s.text(x0 + w * v, y + 32, words, size=17)
    for a, b in ((.48, .27), (.23, .14)):
        s.arrow(x0 + w * a, y - 18, x0 + w * b, y - 18, ORANGE, 2.5)
    return s


def halves(t):
    s, x0, w = Sheet(700, 318), 96, 500
    at = lambda v: x0 + w * float(v)
    s.line(at(0), 58, at(1), 58, INK, 4)
    s.dot(at(0), 58, INK, 6)
    s.dot(at(1), 58, INK, 6)
    s.text(at(0), 40, 0)
    s.text(at(1), 40, 1)
    s.text(at(PLACE), 30, t['place'], bold=True)
    s.line(at(PLACE), 40, at(PLACE), 300, ORANGE, 2, '2 6')
    left, right = (0, 1)
    for i, (_, yes, (a, b)) in enumerate(halving(PLACE, 5)):
        y = 96 + 44 * i
        s.rect(at(left), y - 13, w * float(right - left), 26, '#fff', GREY, 1.5)
        s.rect(at(a), y - 13, w * float(b - a), 26, ORANGE, ORANGE, 1.5, opacity=.35)
        s.text(x0 - 22, y + 6, i + 1, at='end', bold=True)
        s.text(at(1) + 28, y + 6, t['yes'] if yes else t['no'], at='start', bold=True)
        left, right = a, b
    s.dot(at(PLACE), 58, ORANGE, 8)
    return s


def keys(t):
    s, w, h = Sheet(700, 356), 82, 120
    for i in range(7):
        x = 12 + i * 92
        m = x + w / 2
        s.rect(x, 20, w, h, '#fffdf8', WOOD, 5, r=4)
        s.text(m, 166, f"{t['door']} {i + 1}", size=15)
        if i + 1 in KEYS:
            k = KEYS.index(i + 1)
            if k == 0:
                s.line(m, 34, m, 126, INK, 3)
                top, low = 126 - 92 * .45, 126 - 92 * .35
                s.path(f'M{m - 14} {top:.1f}h28v{low - top:.1f}h-28z', ORANGE, ORANGE, 2, .4, 'stroke-dasharray="5 4"')
            elif k == 1:
                s.path(f'M{m - 30} 42h60v76h-60z', ORANGE, ORANGE, 2, .3, 'stroke-dasharray="6 5"')
                s.path(f'M{m - 12} 56V104M{m - 12} 80H{m + 14}V104', stroke=INK, width=4)
            else:
                s.path(f'M{m - 34} 82C{m - 38} 36 {m + 26} 28 {m + 34} 70C{m + 40} 116 {m - 18} 134 {m - 34} 82z', ORANGE, ORANGE, 2, .35, 'stroke-dasharray="6 5"')
                s.dot(m, 80, INK, 4)
            s.text(m, 188, t['want'][k], size=14)
            key(s, m - 20, 206, .95)
            s.text(m + 10, 230, t['yes'], at='start', size=18, bold=True)
            s.arrow(m, 252, 330 + 30 * (k - 1), 300, ORANGE, 2.5)
        else:
            s.rect(x + 3, 23, w - 6, h - 6, BLUE, opacity=.16)
            s.text(m, 86, t['any'], size=14)
    for k in range(3):
        s.dot(664 + 12 * k, 80, INK, 3.5)
    s.rect(210, 304, 240, 40, ORANGE, ORANGE, 2, r=12, opacity=.2)
    s.text(330, 330, f"{t['district']}: {t['yes']}", size=17, bold=True)
    return s


def lamp(s, x, y, on):
    s.dot(x, y, '#f2b632' if on else '#d9d9d9', 11)
    s.ring(x, y, 11, colour=INK if on else GREY, width=1.5, dash='')
    if on:
        for dx, dy in ((-17, -10), (0, -20), (17, -10)):
            s.line(x + dx * .95, y + dy * .95, x + dx * 1.3, y + dy * 1.3, '#d9930d', 2.5)


def walk(t):
    s, x0 = Sheet(700, 376), 130
    for j in range(8):
        s.text(x0 + 52 * j, 28, j + 1, size=15, bold=True)
    s.text(x0 - 34, 28, t['door'], at='end', size=15)
    for i in range(6):
        for j in range(8):
            lamp(s, x0 + 52 * j, 66 + 40 * i, i == j)
    s.arrow(x0 - 60, 60, x0 - 60, 276, GREY, 2)
    for k in range(3):
        s.dot(x0 + 420 + 12 * k, 166, INK, 3)
        s.dot(x0 + 182, 288 + 8 * k, INK, 2.5)
    s.text(x0 - 34, 336, t['dark'], at='end', size=15)
    for j in range(8):
        s.text(x0 + 52 * j, 336, t['yes'], size=16, bold=True)
    s.rect(x0 + 456, 294, 106, 66, ORANGE, ORANGE, 2, r=10, opacity=.18)
    s.text(x0 + 509, 320, t['all'], size=15)
    s.text(x0 + 509, 346, t['no'], size=18, bold=True)
    return s


def armchair(s, x, y):
    s.path(f'M{x - 24} {y}v-30q0 -8 8 -8t8 8v8h16v-8q0 -8 8 -8t8 8v30z', '#a8703a', INK, 2)
    s.path(f'M{x - 14} {y - 34}v-22q0 -8 8 -8h12q8 0 8 8v22', '#a8703a', INK, 2)


def fog(t):
    s = Sheet(700, 290)
    for i, x in enumerate((20, 370)):
        s.rect(x, 44, 310, 180, '#fffdf8', WOOD, 5, r=4)
        s.text(x + 155, 28, t['rooms'][i], bold=True)
        if i:
            s.path(f'M{x + 8} 52h294v164h-294z', BLUE, BLUE, 2, .22, 'stroke-dasharray="6 5"')
        for dx in (85, 225):
            if not i:
                s.path(f'M{x + dx - 56} 70h112v112h-112z', BLUE, BLUE, 2, .16, 'stroke-dasharray="6 5"')
            armchair(s, x + dx, 160)
        if i:
            for k, y in enumerate((96, 126, 156)):
                s.path(f'M{x + 20 + 10 * k} {y}q18 -12 36 0t36 0t36 0t36 0t36 0t36 0t36 0', stroke='#ffffff', width=9)
        s.text(x + 155, 207, t['fog'] if i else t['clear'], size=15)
        s.text(x + 155, 258, t['two'] if i else t['one'], bold=True)
    return s


def draw(lang, t, num):
    road = Sheet(700, 214)
    road.road(t['road'], w=204)
    for i, s in enumerate([scene(t), rules(t), patches(t), halves(t), keys(t), walk(t), fog(t), road], 1):
        s.save(f'{i:02}', lang, t['titles'][i - 1])


both(draw, TEXT)
