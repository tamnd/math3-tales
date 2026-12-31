"""The six pictures of D1 15.6, drawn from the numbers of sums.py."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import shared, success

TEXT = {
    'en': dict(guest=['guest 1', 'guest 2', 'guest 3'], free=['7 of 7 days free', '6 of 7', '5 of 7'], days=['Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa', 'Su'],
               guests='guests', chance='chance', pair='some two share a day', mayor='guests divided by 365', one='1 guest: 22 lines', all='all pairs: 253 lines',
               last='4 or more', clouds='mackerel cards in ten packets', open='number of the packet', must='chance that it must be opened',
               road=[('Free days', 'count without a meeting'), ('253 pairs', 'and not 23 guests'), ('Which question?', 'any day, or a chosen one'),
                     ('Ten packets', 'the binomial distribution'), ('One in ten', 'ten packets on average'), ('A full set', 'the last gap is the slowest')],
               titles=['Three rows of seven days; the days taken by earlier guests are grey, so 7, 6 and 5 are free', 'A rising curve through 0.507 at 23 guests, and far below it the line guests divided by 365',
                       'Two circles of 23 points: one point joined to 22 others, and all 253 lines', 'Bars 0.349, 0.387, 0.194, 0.057, 0.013 for 0, 1, 2, 3 and 4 or more mackerel cards',
                       'Bars 1, 0.9, 0.81 and so on for packets 1 to 30', 'Six boxes with arrows: free days, 253 pairs, which question, ten packets, one in ten, a full set']),
    'vi': dict(guest=['khách 1', 'khách 2', 'khách 3'], free=['trống 7 trên 7 ngày', '6 trên 7', '5 trên 7'], days=['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN'],
               guests='số khách', chance='xác suất', pair='có hai người trùng ngày', mayor='số khách chia cho 365', one='1 khách: 22 đoạn', all='mọi cặp: 253 đoạn',
               last='4 trở lên', clouds='số thẻ vảy cá trong mười gói', open='số thứ tự của gói', must='xác suất phải mở gói ấy',
               road=[('Ngày trống', 'đếm khi không trùng'), ('253 cặp', 'chứ không phải 23 người'), ('Câu hỏi nào?', 'ngày bất kỳ hay chọn trước'),
                     ('Mười gói trà', 'phân bố nhị thức'), ('Một phần mười', 'trung bình mười gói'), ('Trọn bộ', 'ô cuối cùng lâu nhất')],
               titles=['Ba hàng bảy ngày; những ngày khách trước đã lấy có màu xám, nên còn trống 7, 6 và 5', 'Đường cong đi lên qua 0,507 ở 23 khách, và ở thấp hơn nhiều là đường số khách chia cho 365',
                       'Hai vòng tròn 23 điểm: một điểm nối với 22 điểm kia, và cả 253 đoạn nối', 'Các cột 0,349, 0,387, 0,194, 0,057, 0,013 cho 0, 1, 2, 3 và từ 4 thẻ vảy cá trở lên',
                       'Các cột 1; 0,9; 0,81 và tiếp tục cho gói 1 đến 30', 'Sáu ô nối bằng mũi tên: ngày trống, 253 cặp, câu hỏi nào, mười gói trà, một phần mười, trọn bộ']),
}


def free(t, num):
    s = Sheet(700, 260)
    taken, own = [], [2, 5, 0]
    for r in range(3):
        y = 24 + r * 74
        s.text(20, y + 32, t['guest'][r], at='start', bold=True)
        for d in range(7):
            x = 110 + d * 58
            full = d in taken
            s.rect(x, y, 50, 50, GREY if full else SAND, INK, 1.2, r=5, opacity=.55 if full else 1)
            if d == own[r]:
                s.rect(x, y, 50, 50, BLUE, INK, 1.8, r=5, opacity=.45)
            s.text(x + 25, y + 31, t['days'][d], bold=d == own[r])
        s.text(526, y + 32, t['free'][r], at='start')
        taken.append(own[r])
    return s


def curve(t, num):
    s = Sheet(700, 350)
    X, Y = (lambda n: 70 + 9.8 * n), (lambda p: 280 - 240 * p)
    s.line(70, Y(0), 670, Y(0), INK, 1.5)
    s.line(70, Y(0), 70, 30, INK, 1.5)
    for n in range(0, 61, 10):
        s.line(X(n), 280, X(n), 285, INK, 1.2)
        s.text(X(n), 303, num(n), size=15)
    for p in (0, .5, 1):
        s.line(65, Y(p), 70, Y(p), INK, 1.2)
        s.text(60, Y(p) + 5, num(p, 1) if p == .5 else num(int(p)), at='end', size=15)
    s.line(70, Y(.5), 660, Y(.5), GREY, 1, dash='5 5')
    s.curve([(X(n), Y(float(shared(n)))) for n in range(1, 61)], BLUE, 3)
    s.line(X(0), Y(0), X(60), Y(60 / 365), ORANGE, 3)
    s.dot(X(23), Y(float(shared(23))), INK, 6)
    s.text(X(23) - 12, Y(.507) - 14, '23: ' + num(float(shared(23)), 3), at='end', bold=True)
    s.dot(X(23), Y(23 / 365), INK, 6)
    s.text(X(23) + 2, Y(23 / 365) - 16, '23: ' + num(23 / 365, 3), bold=True)
    s.text(X(40), Y(.72), t['pair'], at='start')
    s.text(X(41), Y(.2), t['mayor'], at='start')
    s.text(370, 334, t['guests'], size=15)
    s.text(20, 20, t['chance'], at='start', size=15)
    return s


def pairs(t, num):
    s = Sheet(700, 340)
    for cx, some, name in ((180, True, t['one']), (520, False, t['all'])):
        P = [(cx + 128 * sin(2 * pi * i / 23), 150 - 128 * cos(2 * pi * i / 23)) for i in range(23)]
        count = 0
        for i in range(23):
            for j in range(i):
                if not some or j == 0:
                    s.line(*P[i], *P[j], BLUE, 1.6 if some else .7)
                    count += 1
        assert count == (22 if some else 253)
        for k, p in enumerate(P):
            s.dot(*p, ORANGE if some and k == 0 else INK, 7 if some and k == 0 else 5)
        s.text(cx, 322, name, bold=True)
    return s


def ten(t, num):
    s = Sheet(700, 310)
    base = 240
    for k in range(5):
        p = float(success(k)) if k < 4 else float(sum(success(i) for i in range(4, 11)))
        x = 100 + k * 115
        s.rect(x, base - p * 480, 74, max(p * 480, 1.5), BLUE, None, opacity=.45, r=2)
        s.text(x + 37, base - p * 480 - 9, num(p, 3), size=15)
        s.text(x + 37, base + 24, num(k) if k < 4 else t['last'], bold=True)
    s.line(70, base, 660, base, INK, 1.5)
    s.text(420, base + 54, t['clouds'], size=15)
    s.text(70, 26, t['chance'], at='start', size=15)
    x = 100 + 152
    s.poly([(x, base + 34), (x - 13, base + 54), (x + 13, base + 54)], ORANGE, INK, 1.5, .5)
    return s


def wait(t, num):
    s = Sheet(700, 310)
    base = 240
    for k in range(30):
        h = .9 ** k * 190
        s.rect(50 + k * 20, base - h, 17, h, ORANGE if k == 13 else BLUE, None, opacity=.6 if k == 13 else .45)
    for k, w in ((0, '1'), (13, num(.9 ** 13, 3))):
        s.text(50 + k * 20 + 9, base - .9 ** k * 190 - 9, w, size=15, bold=True)
    s.line(40, base, 670, base, INK, 1.5)
    for k in (1, 5, 10, 14, 20, 30):
        s.text(50 + (k - 1) * 20 + 9, base + 22, num(k), size=15)
    s.text(350, base + 54, t['open'], size=15)
    s.text(90, 40, t['must'], at='start', size=15)
    s.text(660, 90, '1 + ' + ' + '.join([num(.9, 1), num(.81, 2), num(.729, 3)]) + ' + ... = 10', at='end', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 218)
    s.road(t['road'], w=204)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((free, curve, pairs, ten, wait, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
