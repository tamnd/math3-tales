"""The eight pictures of A1 9.2, drawn from the poll and from the ranks in sums.py."""
from math import hypot

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ALPHA, COUSINS, FOUR, SISTERS, VOTES, matrix, percent, rank

TEXT = {
    'en': dict(
        who=['Astronomer', 'Baker', 'Captain', 'Doctor'], sisters=['Fay', 'May'], from_='from', to='to', sum='sum 1', half='a half', all='all',
        faults=['A person who names nobody', 'A closed group', 'A cycle'], stop='the walk stops', caught='in, but not out', turn='to and fro for ever', city='the city',
        no='without black marbles', yes='with three black marbles of twenty', share='share of the visits, per cent',
        memory='What is left of the start, per cent (at most)', rounds='rounds', votes='votes', weight='weight, per cent', cousin='each cousin', number='number of votes',
        weak='α = 0.5: the start is soon forgotten', mid='α = 0.85', slow='α = 0.99: the start stays for a long time',
        road=[('Votes', 'who names whom'), ('Matrix M', 'columns add to 1'), ('The jump', 'three black marbles'),
              ('One steady state', 'no zero is left in G'), ('Power method', 'round after round'), ('The list', 'recommended, not good')],
        titles=['Four people. The Astronomer names the Baker and the Doctor, the Baker names the Doctor, the Doctor names the Captain, the Captain names the Astronomer',
                'The same four people with the weights 2, 1, 2 and 2, and on each arrow the part that goes along it',
                'The matrix M with four columns. The column of the Astronomer has a half for the Baker and a half for the Doctor',
                'Three small maps: a walk that ends at a person with no arrow, a group with a way in and no way out, two people who send a visitor to and fro',
                'Bars for six people, without and with black marbles. Without them only Fay and May have a share, 50 each',
                'Three falling curves: 0.5 to the power of the rounds falls fastest, 0.99 slowest',
                'Bars for votes and for weight. The Baker has 13 votes and is last of the four in weight. The Doctor is first with 26 per cent',
                'Six steps: votes, matrix, jump, one steady state, power method, list']),
    'vi': dict(
        who=['Nhà thiên văn', 'Thợ bánh', 'Thuyền trưởng', 'Bác sĩ'], sisters=['Fay', 'May'], from_='từ', to='đến', sum='tổng 1', half='một nửa', all='tất cả',
        faults=['Người không giới thiệu ai', 'Nhóm khép kín', 'Vòng lặp'], stop='cuộc đi tắc lại', caught='có vào mà không có ra', turn='qua lại mãi mãi', city='thành phố',
        no='không có bi đen', yes='có ba viên bi đen trong hai mươi viên', share='tỉ lệ số lần ghé, phần trăm',
        memory='Ảnh hưởng còn lại của điểm xuất phát, phần trăm (nhiều nhất)', rounds='số lượt', votes='số phiếu', weight='trọng lượng, phần trăm',
        cousin='mỗi người anh em họ', number='số phiếu',
        weak='α = 0,5: mau quên điểm xuất phát', mid='α = 0,85', slow='α = 0,99: nhớ điểm xuất phát rất lâu',
        road=[('Lá phiếu', 'ai giới thiệu ai'), ('Ma trận M', 'mỗi cột có tổng 1'), ('Bước nhảy', 'ba viên bi đen'),
              ('Một trạng thái dừng', 'G không còn số 0'), ('Nhân nhiều lượt', 'phương pháp lũy thừa'), ('Bảng xếp hạng', 'chưa chắc ai giỏi')],
        titles=['Bốn người. Nhà thiên văn giới thiệu thợ bánh và bác sĩ, thợ bánh giới thiệu bác sĩ, bác sĩ giới thiệu thuyền trưởng, thuyền trưởng giới thiệu nhà thiên văn',
                'Vẫn bốn người ấy với trọng lượng 2, 1, 2 và 2, trên mỗi mũi tên có phần đi theo mũi tên ấy',
                'Ma trận M có bốn cột. Cột của nhà thiên văn có một nửa cho thợ bánh và một nửa cho bác sĩ',
                'Ba bản đồ nhỏ: cuộc đi dừng ở người không có mũi tên ra, nhóm có đường vào mà không có đường ra, hai người đẩy khách qua lại',
                'Các thanh cho sáu người, khi không có và khi có bi đen. Không có bi đen thì chỉ cô Fay và cô May có phần, mỗi người 50',
                'Ba đường đi xuống: lũy thừa của 0,5 giảm nhanh nhất, của 0,99 chậm nhất',
                'Các thanh cho số phiếu và trọng lượng. Thợ bánh có 13 phiếu mà trọng lượng đứng cuối trong bốn người. Bác sĩ đứng đầu với 26 phần trăm',
                'Sáu bước: lá phiếu, ma trận, bước nhảy, một trạng thái dừng, phương pháp lũy thừa, bảng xếp hạng']),
}
AT = [(184, 84), (530, 84), (184, 300), (530, 300)]  # Astronomer, Baker, Captain, Doctor
R = 42


def icon(s, k, x, y):
    """A telescope, a loaf, a boat or a bag, about 48 wide, with its middle at (x, y)."""
    if k == 0:
        s.add(f'<g transform="rotate(-28 {x} {y - 4})">')
        s.rect(x - 24, y - 9, 22, 11, '#8d5a43', INK, 1.5)
        s.rect(x - 2, y - 11, 24, 15, '#c9b48f', INK, 1.5)
        s.add('</g>')
        for d in (-13, 0, 13):
            s.line(x, y + 2, x + d, y + 25, width=2)
    elif k == 1:
        s.path(f'M{x - 26} {y + 14}Q{x - 32} {y - 14} {x - 10} {y - 15}H{x + 10}Q{x + 32} {y - 14} {x + 26} {y + 14}z', '#d9a45b', INK, 1.5)
        for d in (-12, 0, 12):
            s.line(x + d - 4, y - 8, x + d + 4, y + 2, '#8d5a43', 2.5)
    elif k == 2:
        s.path(f'M{x - 26} {y + 6}H{x + 26}L{x + 16} {y + 22}H{x - 16}z', '#8d5a43', INK, 1.5)
        s.rect(x - 12, y - 8, 22, 14, '#fff', INK, 1.5)
        s.rect(x - 3, y - 24, 9, 16, ORANGE, INK, 1.5)
    else:
        s.path(f'M{x - 9} {y - 10}V{y - 18}H{x + 9}V{y - 10}', stroke=INK, width=3)
        s.rect(x - 24, y - 10, 48, 32, '#6b4a3a', INK, 1.5, 4)
        s.rect(x - 4, y - 5, 8, 22, '#fff')
        s.rect(x - 11, y + 2, 22, 8, '#fff')


def network(s, t, weights=None, parts=None):
    for j, out in FOUR.items():
        for i in out:
            (x1, y1), (x2, y2) = AT[j], AT[i]
            d = hypot(x2 - x1, y2 - y1)
            ux, uy = (x2 - x1) / d, (y2 - y1) / d
            a = (x1 + ux * (R + 8), y1 + uy * (R + 8))
            b = (x2 - ux * (R + 8), y2 - uy * (R + 8))
            s.arrow(*a, *b, BLUE if parts else INK, 3 if parts else 2.5, head=14)
            if parts:
                mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
                dx, dy, at = {(0, 1): (0, -12, 'middle'), (0, 3): (12, -8, 'start'), (1, 3): (14, 6, 'start'), (3, 2): (0, 26, 'middle'), (2, 0): (-14, 6, 'end')}[j, i]
                s.text(mx + dx, my + dy, parts[j], at=at, size=18, bold=True)
    for k, (x, y) in enumerate(AT):
        s.add(f'<circle cx="{x}" cy="{y}" r="{R}" fill="{SAND}" stroke="{INK}" stroke-width="2"/>')
        icon(s, k, x, y)
        left = k % 2 == 0
        s.text(x - R - 14 if left else x + R + 14, y + (0 if weights else 6), t['who'][k], at='end' if left else 'start', size=15, bold=not weights)
        if weights:
            s.text(x - R - 14 if left else x + R + 14, y + 24, weights[k], at='end' if left else 'start', size=20, bold=True)


def names(t, num):
    s = Sheet(700, 362)
    network(s, t)
    return s


def circle(t, num):
    s = Sheet(700, 362)
    network(s, t, [2, 1, 2, 2], [1, 1, 2, 2])
    return s


def table(t, num):
    s, x0, y0, w, h, m = Sheet(700, 316), 180, 78, 112, 42, matrix(FOUR)
    s.text(x0 + 2 * (w + 10), 24, t['from_'], '#555', size=15, italic=True)
    s.text(x0 - 26, y0 - 14, t['to'], '#555', at='end', size=15, italic=True)
    for k in range(4):
        x = x0 + k * (w + 10)
        s.text(x + w / 2, y0 - 14, t['who'][k], bold=True, size=14)
        s.text(x0 - 24, y0 + k * (h + 8) + 27, t['who'][k], at='end', bold=True, size=14)
        for i in range(4):
            v = m[i][k]
            s.cell(x, y0 + i * (h + 8), w, h, v, BLUE if v else SAND, .28 if v else 1)
        s.text(x + w / 2, y0 + 4 * (h + 8) + 22, t['sum'], size=14)
    high = 4 * (h + 8) - 8
    for side, turn in ((x0 - 13, 8), (x0 + 4 * (w + 10) + 3, -8)):
        s.path(f'M{side + turn} {y0 - 6}H{side}V{y0 + high + 6}H{side + turn}', stroke=INK, width=2)
    return s


def faults(t, num):
    s = Sheet(700, 270)

    def person(x, y, words='', fill=SAND):
        s.add(f'<circle cx="{x}" cy="{y}" r="22" fill="{fill}" stroke="{INK}" stroke-width="2"/>')
        s.text(x, y + 5, words, size=14)

    for k in range(3):
        x0 = 8 + k * 232
        s.rect(x0, 8, 220, 254, stroke=PALE, width=2, r=10)
        s.text(x0 + 110, 36, t['faults'][k], size=15, bold=True)
        s.text(x0 + 110, 246, [t['stop'], t['caught'], t['turn']][k], size=15)
    person(50, 90)
    person(50, 180)
    person(170, 135, '?', '#f3d9c0')
    s.arrow(75, 100, 142, 124, INK, 2.5)
    s.arrow(75, 170, 142, 146, INK, 2.5)
    s.arrow(50, 115, 50, 154, INK, 2.5)
    x0 = 240
    s.ring(x0 + 56, 135, 47, 62, GREY, 2)
    s.text(x0 + 56, 140, t['city'], size=14)
    person(x0 + 178, 90, t['sisters'][0], '#f3d9c0')
    person(x0 + 178, 180, t['sisters'][1], '#f3d9c0')
    s.arrow(x0 + 108, 114, x0 + 151, 98, INK, 2.5)
    s.arrow(x0 + 170, 115, x0 + 170, 154, ORANGE, 3)
    s.arrow(x0 + 186, 155, x0 + 186, 116, ORANGE, 3)
    x0 = 472
    person(x0 + 46, 135, t['sisters'][0], '#f3d9c0')
    person(x0 + 174, 135, t['sisters'][1], '#f3d9c0')
    s.path(f'M{x0 + 60} 112Q{x0 + 110} 74 {x0 + 152} 106', stroke=ORANGE, width=3)
    s.arrow(x0 + 150, 104, x0 + 158, 111, ORANGE, 3, head=12)
    s.path(f'M{x0 + 160} 158Q{x0 + 110} 196 {x0 + 68} 164', stroke=ORANGE, width=3)
    s.arrow(x0 + 70, 166, x0 + 62, 159, ORANGE, 3, head=12)
    return s


def city(t, num):
    s, x0, base, high = Sheet(700, 320), 70, 250, 3.8
    without = [0, 0, 0, 0, 50, 50]
    with_ = percent(rank(SISTERS))
    for v in (0, 20, 40):
        s.line(x0, base - v * high, 690, base - v * high, PALE if v else GREY, 1.5)
        s.text(x0 - 10, base - v * high + 5, v, at='end', size=14)
    for k, name in enumerate(t['who'] + t['sisters']):
        x = x0 + 12 + k * 104
        for v, dx, c in ((without[k], 0, ORANGE), (with_[k], 42, BLUE)):
            if v:
                s.rect(x + dx, base - v * high, 38, v * high, c, opacity=.85)
            s.text(x + dx + 19, base - v * high - 7, num(v, 1) if v else '0', size=14)
        s.text(x + 40, base + 22, name, size=14, bold=True)
    s.text(x0 - 40, 24, t['share'], at='start', size=15)
    for x, c, words in ((70, ORANGE, t['no']), (300, BLUE, t['yes'])):
        s.rect(x, 292, 14, 14, c, opacity=.85)
        s.text(x + 22, 304, words, at='start', size=15)
    return s


def memory(t, num):
    s, x0, base, u, high = Sheet(700, 350), 70, 286, 14, 2.3
    for v in (0, 50, 100):
        s.line(x0, base - v * high, x0 + 40 * u, base - v * high, PALE if v else GREY, 1.5)
        s.text(x0 - 10, base - v * high + 5, v, at='end', size=14)
    for k in (0, 10, 20, 30, 40):
        s.text(x0 + k * u, base + 22, k, size=14)
    s.text(x0 + 20 * u, base + 48, t['rounds'], size=15)
    s.text(x0 - 40, 28, t['memory'], at='start', size=15)
    for a, c in ((.5, ORANGE), (float(ALPHA), BLUE), (.99, '#398d76')):
        s.curve([(x0 + k * u, base - 100 * a ** k * high) for k in range(41)], c, 3)
    for i, (c, words) in enumerate((('#398d76', t['slow']), (BLUE, t['mid']), (ORANGE, t['weak']))):
        y = base - 122 + i * 28
        s.line(x0 + 206, y - 5, x0 + 234, y - 5, c, 3)
        s.text(x0 + 244, y, words, at='start', size=15)
    return s


def poll(t, num):
    s, mid = Sheet(700, 290), 350
    r = percent(rank(COUSINS))
    rows = [(t['who'][k], VOTES[k], r[k]) for k in (3, 0, 2, 1)]
    rows = sorted(rows, key=lambda x: -x[2]) + [(t['cousin'], 0, r[4])]
    s.text(mid - 78, 28, t['number'], at='end', size=15, bold=True)
    s.text(mid + 78, 28, t['weight'], at='start', size=15, bold=True)
    for i, (name, votes, weight) in enumerate(rows):
        y = 48 + i * 47
        s.text(mid, y + 20, name, size=15 if votes else 14, bold=bool(votes))
        if votes:
            s.rect(mid - 72 - votes * 18, y, votes * 18, 28, ORANGE, opacity=.8)
        s.text(mid - 82 - votes * 18, y + 20, votes, at='end', size=16)
        s.rect(mid + 72, y, weight * 8.4, 28, BLUE, opacity=.8)
        s.text(mid + 82 + weight * 8.4, y + 20, num(weight, 1), at='start', size=16)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((names, circle, table, faults, city, memory, poll, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
