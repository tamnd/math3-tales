"""The six pictures of D1 12.4: the hall at midnight, the chain, the lanterns, the search that fails and two plans on one sheet."""
from kit import cat
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import EVENING, FITS, NIGHT, WAY

TEXT = {
    'en': dict(
        names=dict(eldest='eldest aunt', second='second aunt', youngest='youngest aunt', trombone='trombonist', watch='watchmaker', miller='miller', harp='harpist'),
        bed='bed', free='free', before='before midnight', after='after midnight', round='round', three='three beds', four='four guests',
        old='the old plan', new='the new plan', guest='a guest', a_bed='a bed', kinds=['a ring', 'a chain, equal numbers', 'a chain, one new line more'],
        road=[('A late guest', 'the free bed does not suit'), ('A chain', 'both ends are free'), ('Lanterns', 'each bed only once'),
              ('The harp', 'a failure with a reason'), ('Two plans', 'rings and chains'), ('Berge', 'no chain, nothing better')],
        titles=['Six guests on the left and six beds on the right. Five thick lines show who lies where. The miller has no bed, and bed 6 is free',
                'A chain through four guests and four beds, drawn twice. First three lines are thick, then the other four',
                'From the miller arrows lead to beds 1 and 2, from there to bed 3, to bed 4 and to the free bed 6',
                'Four guests in a frame, and all their lines end at three beds with lanterns',
                'Three pieces made of two kinds of lines: a ring, a chain with equal numbers, and a chain with one new line more',
                'Six steps: a late guest, a chain, lanterns, the harp, two plans, Berge']),
    'vi': dict(
        names=dict(eldest='bà cô cả', second='bà cô hai', youngest='bà cô út', trombone='chú thổi kèn', watch='thợ đồng hồ', miller='chủ cối xay', harp='nghệ sĩ đàn hạc'),
        bed='giường', free='trống', before='trước nửa đêm', after='sau nửa đêm', round='vòng', three='ba cái giường', four='bốn người khách',
        old='cách cũ', new='cách mới', guest='một người khách', a_bed='một cái giường', kinds=['một vòng', 'chuỗi, hai số bằng nhau', 'chuỗi, đường mới nhiều hơn một'],
        road=[('Khách đến muộn', 'giường trống không hợp'), ('Một chuỗi', 'hai đầu đều trống'), ('Đèn lồng', 'mỗi giường một lần'),
              ('Cây đàn hạc', 'hỏng mà có lý do'), ('Hai cách chồng nhau', 'vòng và chuỗi'), ('Berge', 'hết chuỗi là tốt nhất')],
        titles=['Sáu người khách bên trái, sáu cái giường bên phải. Năm nét đậm cho biết ai nằm đâu. Ông chủ cối xay chưa có giường, giường 6 trống',
                'Chuỗi đi qua bốn người khách và bốn cái giường, vẽ hai lần. Lần đầu ba nét đậm, lần sau là bốn nét kia',
                'Từ ông chủ cối xay mũi tên dẫn tới giường 1 và 2, rồi tới giường 3, giường 4 và giường 6 còn trống',
                'Bốn người khách trong một khung, mọi đường của họ đều dẫn tới ba cái giường có đèn lồng',
                'Ba mảnh gồm hai loại đường: một vòng, một chuỗi hai số bằng nhau, một chuỗi có đường mới nhiều hơn một',
                'Sáu bước: khách đến muộn, một chuỗi, đèn lồng, cây đàn hạc, hai cách chồng nhau, Berge']),
}
THIN = '#a9a9a9'


def guest(s, x, y, fill=BLUE):
    s.add(f'<circle cx="{x}" cy="{y}" r="9" fill="{fill or "#fff"}" stroke="{fill or INK}" stroke-width="2"/>')


def bed(s, x, y, fill=BLUE):
    s.rect(x - 13, y - 8, 26, 16, fill or '#fff', fill or INK, 2, r=3)


def lantern(s, x, y):
    s.add(f'<circle cx="{x}" cy="{y}" r="17" fill="{ORANGE}" opacity=".18"/>')
    s.rect(x - 6, y - 7, 12, 15, ORANGE, INK, 1.4, r=3)
    s.path(f'M{x - 5} {y - 7}C{x - 5} {y - 14} {x + 5} {y - 14} {x + 5} {y - 7}', stroke=INK, width=1.4)


def hall(t, num):
    s, y = Sheet(700, 340), [34 + 54 * i for i in range(6)]
    for i, g in enumerate(FITS):
        for b in FITS[g]:
            on = EVENING.get(g) == b
            s.line(270, y[i], 460, y[b - 1], BLUE if on else THIN, 6 if on else 1.8)
    for i, g in enumerate(FITS):
        guest(s, 270, y[i], BLUE if g in EVENING else None)
        s.text(248, y[i] + 6, t['names'][g], at='end', bold=g not in EVENING)
        bed(s, 460, y[i], BLUE if i < 5 else None)
        s.text(486, y[i] + 6, f'{t["bed"]} {i + 1}' + (f' ({t["free"]})' if i == 5 else ''), at='start', bold=i == 5)
    s.add(cat(664, 326, .9, look=-1))
    return s


def chain(t, num):
    s, x = Sheet(700, 370), [62 + 82 * i for i in range(8)]
    for top, plan, word in ((66, EVENING, 'before'), (244, NIGHT, 'after')):
        s.text(20, top - 40, t[word], at='start', size=15, bold=True)
        y = [top if i % 2 == 0 else top + 58 for i in range(8)]
        for i in range(7):
            g, b = (WAY[i], WAY[i + 1]) if i % 2 == 0 else (WAY[i + 1], WAY[i])
            on = plan.get(g) == b
            s.line(x[i], y[i], x[i + 1], y[i + 1], BLUE if on else THIN, 6 if on else 1.8, dash=None if on else '6 5')
        for i, w in enumerate(WAY):
            if i % 2 == 0:
                guest(s, x[i], y[i], BLUE if w in plan else None)
                s.text(x[i], y[i] - 18, t['names'][w], size=14)
            else:
                bed(s, x[i], y[i], BLUE if w in plan.values() else None)
                s.text(x[i], y[i] + 28, f'{t["bed"]} {w}', size=14)
    return s


def rounds(t, num):
    s = Sheet(700, 250)
    at = {1: (222, 106), 2: (222, 182), 3: (366, 106), 4: (490, 106), 6: (614, 106)}
    s.line(222, 182, 366, 106, THIN, 1.8)
    for a, b in (((84, 144), at[1]), ((84, 144), at[2]), (at[1], at[3]), (at[3], at[4]), (at[4], at[6])):
        dx, dy = b[0] - a[0], b[1] - a[1]
        k = (dx * dx + dy * dy) ** .5
        s.arrow(a[0] + 20 * dx / k, a[1] + 20 * dy / k, b[0] - 24 * dx / k, b[1] - 24 * dy / k, INK, 2.2)
    guest(s, 84, 144, None)
    s.text(84, 174, t['names']['miller'], size=15, bold=True)
    owner = {b: g for g, b in EVENING.items()}
    for b, (x, y) in at.items():
        lantern(s, x, y)
        s.text(x, y - 44 if b != 2 else y + 34, f'{t["bed"]} {b}', size=15, bold=True)
        s.text(x, y - 25 if b != 2 else y + 53, t['names'][owner[b]] if b in owner else t['free'], size=14)
    for i, x in enumerate((222, 366, 490, 614)):
        s.text(x, 24, f'{t["round"]} {i + 1}', GREY, size=14)
    return s


def fails(t, num):
    s, who = Sheet(700, 270), ['harp', 'miller', 'second', 'eldest']
    fits, y, yb = FITS | {'harp': [1, 2]}, [66 + 54 * i for i in range(4)], {1: 84, 2: 146, 3: 208}
    s.rect(112, 40, 192, 214, SAND, INK, 1.5, r=10)
    s.text(208, 26, t['four'], bold=True)
    s.text(490, 26, t['three'], bold=True)
    for i, g in enumerate(who):
        for b in fits[g]:
            on = NIGHT.get(g) == b
            s.line(280, y[i], 460, yb[b], BLUE if on else THIN, 6 if on else 1.8)
        guest(s, 280, y[i], BLUE if g in NIGHT else None)
        s.text(260, y[i] + 6, t['names'][g], at='end', size=16, bold=g == 'harp')
    for b, h in yb.items():
        lantern(s, 460, h)
        s.text(486, h + 6, f'{t["bed"]} {b}', at='start')
    return s


def pieces(t, num):
    s = Sheet(700, 330)
    ring = [(70, 50), (170, 50), (170, 130), (70, 130)]
    even = [(290 + 82 * i, 60 if i % 2 == 0 else 122) for i in range(5)]
    more = [(150 + 100 * i, 200 if i % 2 == 0 else 256) for i in range(6)]
    for i in range(4):
        s.line(*ring[i], *ring[(i + 1) % 4], BLUE if i % 2 == 0 else ORANGE, 5)
        s.line(*even[i], *even[i + 1], BLUE if i % 2 == 0 else ORANGE, 5)
    for i in range(5):
        s.line(*more[i], *more[i + 1], ORANGE if i % 2 == 0 else BLUE, 5)
    for piece in (ring, even, more):
        for i, (x, y) in enumerate(piece):
            (guest if i % 2 == 0 else bed)(s, x, y, INK)
    s.text(120, 164, t['kinds'][0], size=15)
    s.text(454, 164, t['kinds'][1], size=15)
    s.text(400, 292, t['kinds'][2], size=15, bold=True)
    s.line(30, 317, 62, 317, BLUE, 5)
    s.text(70, 322, t['old'], at='start', size=14)
    s.line(190, 317, 222, 317, ORANGE, 5)
    s.text(230, 322, t['new'], at='start', size=14)
    guest(s, 366, 317, INK)
    s.text(384, 322, t['guest'], at='start', size=14)
    bed(s, 536, 317, INK)
    s.text(558, 322, t['a_bed'], at='start', size=14)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((hall, chain, rounds, fails, pieces, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
