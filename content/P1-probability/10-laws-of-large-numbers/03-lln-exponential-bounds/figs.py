"""The pictures of P1 10.3: the red questions, the slate, two promises, forty strips, and a count that is stopped at pleasure."""
from math import comb

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import band, helpers, patient, slate

RED = '#b3312c'

TEXT = {
    'en': dict(
        titles=['A page of the register with three questions: within one hundredth, one in twenty, and an empty gap for the number of throws',
                'Bars for the number of heads in 100 throws; the bars up to 40 and from 60 on are orange',
                'A tree of three throws: the slate shows 1, 1.5, 2.25 or 3.375, with the chances 1, 3, 3 and 1 of 8',
                'A curve that falls to its lowest point at the factor 1.5 and climbs steeply after 2',
                'Two bars: 5000 nights for the old promise and 1845 nights for the promise of Hoeffding',
                'Forty horizontal strips around the line one half; one of them does not reach the line',
                'A curve that climbs with the mornings from nearly 0 to 0.117 and crosses the line 0.05 in morning 40',
                'Boxes from the slate to the number in the gap, with the condition above the step of the product'],
        near='How near?', near2='wrong by less than 1/100', sure='How certain?', sure2='except 1 count in 20', late='How late?', late2='after so many throws:',
        heads='heads in 100 throws', chance='chance', after='after', throws=['the start', '1 throw', '2 throws', '3 throws'], h='heads: times 1.5', t='tails: as it is', factor='factor for each head', promise='promise', best='1.5',
        old='old promise', new='Hoeffding', nights='nights', share='share of heads', mornings='mornings', limit='1 in 20', once='one look after 1000 nights: 0.0067',
        road=[('Heads', 'a sum'), ('Slate', 'a product'), ('Mean', 'also a product'), ('Mean / tower', 'a promise'), ('Best factor', 'one for all coins'), ('The gap', '18,445 throws')], cond='needs independence'),
    'vi': dict(
        titles=['Một trang sổ đăng ký với ba câu hỏi: sai chưa tới một phần trăm, hai mươi đợt chỉ được trượt một, và chỗ trống cho số lần tung',
                'Các cột ứng với số lần ngửa trong 100 lần tung; những cột từ 40 trở xuống và từ 60 trở lên có màu cam',
                'Cây ba lần tung: số trên bảng là 1, 1,5, 2,25 hoặc 3,375, với xác suất 1, 3, 3 và 1 phần 8',
                'Đường cong đi xuống điểm thấp nhất ở thừa số 1,5, và sau số 2 thì leo rất dốc',
                'Hai thanh: 5000 đêm cho lời hứa cũ và 1845 đêm cho lời hứa của Hoeffding',
                'Bốn mươi dải nằm ngang quanh đường một nửa; có một dải không chạm tới đường ấy',
                'Đường cong lên dần theo các buổi sáng từ gần 0 tới 0,117 và cắt mức 0,05 ở buổi sáng thứ 40',
                'Các ô đi từ tấm bảng đến con số trong chỗ trống, điều kiện ghi phía trên bước dùng tích'],
        near='Gần chừng nào?', near2='sai chưa tới 1/100', sure='Chắc đến đâu?', sure2='20 đợt chỉ được trượt 1', late='Muộn là bao giờ?', late2='sau chừng ấy lần tung:',
        heads='số lần ngửa trong 100 lần tung', chance='xác suất', after='sau', throws=['lúc đầu', '1 lần tung', '2 lần tung', '3 lần tung'], h='ngửa: nhân với 1,5', t='sấp: để nguyên', factor='thừa số cho mỗi lần ngửa', promise='lời hứa', best='1,5',
        old='lời hứa cũ', new='Hoeffding', nights='đêm', share='tỉ lệ ngửa', mornings='số buổi sáng', limit='1 trong 20', once='nhìn một lần sau 1000 đêm: 0,0067',
        road=[('Số lần ngửa', 'một tổng'), ('Tấm bảng', 'một tích'), ('Trung bình', 'cũng là một tích'), ('Trung bình / tháp', 'một lời hứa'), ('Thừa số tốt nhất', 'chung cho mọi đồng xu'), ('Chỗ trống', '18\u202f445 lần tung')], cond='cần độc lập'),
}


def questions(t, num):
    s = Sheet(700, 214)
    s.rect(6, 6, 688, 202, SAND, GREY, r=8)
    for k, (q, a) in enumerate(((t['near'], t['near2']), (t['sure'], t['sure2']), (t['late'], t['late2']))):
        x = 122 + 228 * k
        s.text(x, 40, q, bold=True, size=17)
        s.text(x, 66, a, size=15)
        if k:
            s.line(x - 114, 22, x - 114, 192, GREY, 1.2)
    s.line(30, 136, 214, 136, INK, 1.5)
    s.rect(82, 122, 80, 28, ORANGE, opacity=.45)
    s.dot(122, 136, INK, 5)
    s.size(82, 172, 122, 172, '')
    s.text(102, 198, '1/100', size=14)
    for i in range(20):
        s.rect(272 + (i % 10) * 16, 110 + (i // 10) * 30, 11, 20, RED if i == 13 else BLUE, r=2)
    s.rect(500, 104, 156, 58, '#fff', RED, 2, r=4)
    s.line(518, 146, 638, 146, GREY, 1.5, '4 4')
    return s


def tails(t, num):
    s = Sheet(700, 290)
    x0, u, y0 = 60, 14.5, 232
    for k in range(30, 71):
        p = comb(100, k) / 2 ** 100
        s.rect(x0 + (k - 30) * u, y0 - p * 2350, u - 3, p * 2350, ORANGE if abs(k - 50) >= 10 else BLUE)
    s.line(x0 - 10, y0, x0 + 41 * u + 6, y0, GREY, 1.2)
    for k in range(30, 71, 5):
        s.text(x0 + (k - 30) * u + 6, y0 + 20, k, size=14)
    s.text(x0 + 20.5 * u, y0 + 46, t['heads'])
    for q in (.02, .04, .06, .08):
        s.line(x0 - 14, y0 - q * 2350, x0 - 8, y0 - q * 2350, GREY, 1.2)
        s.text(x0 - 18, y0 - q * 2350 + 5, num(q), at='end', size=14)
    s.text(8, 22, t['chance'], at='start', size=15)
    return s


def tree(t, num):
    s = Sheet(700, 330)
    xs, h, y0, u = (90, 260, 430, 600), 34, 270, 62
    for j in range(3):
        for i in range(j + 1):
            y = y0 - i * u
            s.arrow(xs[j] + 44, y, xs[j + 1] - 46, y, BLUE, 2)
            s.arrow(xs[j] + 44, y - 8, xs[j + 1] - 46, y - u + 8, ORANGE, 2)
    for j in range(4):
        for i in range(j + 1):
            y = y0 - i * u
            s.rect(xs[j] - 40, y - h / 2, 80, h, '#fff', INK, 1.5, r=4)
            s.text(xs[j], y + 6, num(1.5 ** i, 3), bold=True)
            if j == 3:
                s.text(xs[j] + 48, y + 6, f'{comb(3, i)}/8', at='start', size=15)
        s.text(xs[j], 316, t['throws'][j], size=15)
    s.line(24, 30, 58, 30, ORANGE, 3)
    s.text(66, 35, t['h'], at='start', size=15)
    s.line(24, 58, 58, 58, BLUE, 3)
    s.text(66, 63, t['t'], at='start', size=15)
    s.text(690, 50, t['chance'], at='end', size=15)
    return s


def factors(t, num):
    s = Sheet(700, 310)
    x0, w, y0, v = 80, 560, 246, 210
    def X(f):
        return x0 + (f - 1) / 1.25 * w
    for q in (0, .25, .5, .75, 1):
        s.line(x0, y0 - q * v, x0 + w, y0 - q * v, GREY if q == 0 else PALE, 1.2)
        s.text(x0 - 10, y0 - q * v + 5, num(q), at='end', size=14)
    s.curve([(X(1 + k / 200), y0 - slate(1 + k / 200) * v) for k in range(0, 237) if slate(1 + k / 200) <= 1], ORANGE, 2.6)
    s.line(X(1.5), y0 - slate(1.5) * v, X(1.5), y0, INK, 1.3, '4 4')
    for f in (1.2, 1.5, 2):
        s.dot(X(f), y0 - slate(f) * v, INK, 5)
        s.text(X(f), y0 - slate(f) * v - 14 if f != 2 else y0 - slate(f) * v + 22, num(round(slate(f), 2)), at='middle' if f != 2 else 'start', size=15, bold=True)
    for f in (1, 1.25, 1.5, 1.75, 2, 2.25):
        s.line(X(f), y0, X(f), y0 + 5, GREY, 1.2)
        s.text(X(f), y0 + 22, num(f), size=14)
    s.text(x0 + w / 2, 302, t['factor'])
    s.text(8, 18, t['promise'], at='start', size=15)
    return s


def nights(t, num):
    s = Sheet(700, 150)
    for k, (word, n, c) in enumerate(((t['old'], 5000, GREY), (t['new'], 1845, ORANGE))):
        y = 14 + 66 * k
        s.text(130, y + 28, word, at='end', bold=True)
        s.bar(144, y, n * .088, 44, c, .85)
        s.text(144 + n * .088 + 10, y + 28, f'{n} {t["nights"]}', at='start')
    return s


def strips(t, num):
    s = Sheet(700, 400)
    def X(q):
        return 350 + (q - .5) * 3000
    for q in (.42, .46, .5, .54, .58):
        s.line(X(q), 14, X(q), 346, INK if q == .5 else PALE, 1.6 if q == .5 else 1.2)
        s.text(X(q), 368, num(q), size=14)
    e = band(1000)
    for k, h in enumerate(helpers()):
        y = 22 + k * 8.2
        c = RED if abs(h - .5) > e else BLUE
        s.line(X(h - e), y, X(h + e), y, c, 3)
        s.dot(X(h), y, c, 3)
    s.text(350, 392, t['share'])
    return s


def cheat(t, num):
    s = Sheet(700, 310)
    x0, w, y0, v = 70, 590, 246, 1650
    r = patient(1000)
    for q in (0, .05, .1):
        s.line(x0, y0 - q * v, x0 + w, y0 - q * v, GREY if q == 0 else PALE, 1.2)
        s.text(x0 - 10, y0 - q * v + 5, num(q), at='end', size=14)
    s.line(x0, y0 - .05 * v, x0 + w, y0 - .05 * v, RED, 1.8, '7 5')
    s.text(x0 + w, y0 - .05 * v + 20, t['limit'], at='end', size=15)
    s.curve([(x0 + w * (i + 1) / 1000, y0 - r[i] * v) for i in (*range(0, 60), *range(60, 1000, 6), 999)], ORANGE, 2.6)
    s.text(x0 + w, y0 - r[-1] * v - 12, num(.117, 3), at='end', bold=True, size=15)
    s.dot(x0 + w, y0 - .0067 * v, BLUE, 6)
    s.text(x0 + w - 12, y0 - .0067 * v - 8, t['once'], at='end', size=15)
    for q in range(0, 1001, 200):
        s.line(x0 + w * q / 1000, y0, x0 + w * q / 1000, y0 + 5, GREY, 1.2)
        s.text(x0 + w * q / 1000, y0 + 22, q, size=14)
    s.text(8, 24, t['chance'], at='start', size=15)
    s.text(x0 + w / 2, 302, t['mornings'])
    return s


def road(t, num):
    s = Sheet(700, 246)
    s.road(t['road'], w=190, y=30)
    s.text(590, 20, t['cond'], size=14, italic=True)
    return s


def draw(lang, t, num):
    pictures = (questions, tails, tree, factors, nights, strips, cheat, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
