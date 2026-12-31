"""The seven pictures of P1 4.3, drawn from the hundred lamps and the watches in sums.py."""
from fractions import Fraction as F

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import MEAN, clock

WOOD, DARK, GLOW = '#d9b382', '#8a5a2b', '#f0c94f'
LAMPS = [0.] * 20 + [(k + .5) / 5 for k in range(50)] + [10.] * 30      # one time for each lamp, sorted
TEXT = {
    'en': dict(
        hours='hours of light', lamps='lamps', kinds=['20 do not light', '50 go out in between', '30 burn to the end'],
        dark='20', full='30', board='50, spread evenly', hour='hours',
        seen=['full hours', 'half hours'], mean='mean of all the lamps: {}',
        watch='watch {}', gives='{}', burn='burns 1.7 hours', shows='shows {}',
        kindsw=['halves', 'thirds'], no='number of the watch', limit='5.5',
        above='hours above or below five', books=['book of gains', 'book of losses'], five='five hours', avg=['mean 2.125', 'mean 1.625'],
        road=[('Both kinds', 'hooks and a board'), ('A watch', 'round down'), ('A finite table', 'a mean as in 4.1'),
              ('Shorter jumps', 'and a later last mark'), ('The means climb', 'the mean is their limit'), ('Two books', 'subtract if both are finite')],
        titles=['A hundred lines sorted by length: twenty of length zero, fifty that grow evenly, thirty of length ten',
                'A brass rod with a weight at 0, a weight at 10 and a flat board between them',
                'Fifteen lamps twice, with their times cut back to full hours and to half hours',
                'Four rulers for one lamp of 1.7 hours. They show 1, 1.5, 1.625 and 1.6875',
                'Two rows of points that climb to the line at 5.5, one for halves and one for thirds',
                'The hundred lamps measured from five hours: gains above the line, losses below it',
                'Six steps from a number of both kinds to two books']),
    'vi': dict(
        hours='số giờ sáng', lamps='đèn', kinds=['20 đèn không cháy', '50 đèn tắt giữa chừng', '30 đèn cháy đến cùng'],
        dark='20', full='30', board='50, trải đều', hour='giờ',
        seen=['giờ tròn', 'nửa giờ'], mean='trung bình mọi đèn: {}',
        watch='đồng hồ {}', gives='{}', burn='đèn cháy 1,7 giờ', shows='ghi {}',
        kindsw=['chia đôi', 'chia ba'], no='số thứ tự của đồng hồ', limit='5,5',
        above='số giờ hơn hoặc kém năm giờ', books=['sổ lãi', 'sổ lỗ'], five='năm giờ', avg=['trung bình 2,125', 'trung bình 1,625'],
        road=[('Cả hai loại', 'móc và ván'), ('Chiếc đồng hồ', 'làm tròn xuống'), ('Bảng hữu hạn', 'trung bình truyện 4.1'),
              ('Nhảy ngắn dần', 'vạch cuối xa dần'), ('Các số ấy leo dần', 'giới hạn là trung bình'), ('Hai cuốn sổ', 'cùng hữu hạn mới trừ')],
        titles=['Một trăm vạch xếp theo độ dài: hai mươi vạch dài 0, năm mươi vạch dài dần, ba mươi vạch dài 10',
                'Thanh đồng có một quả cân ở 0, một quả ở 10 và tấm ván phẳng ở giữa',
                'Mười lăm chiếc đèn vẽ hai lần, thời gian bị cắt về giờ tròn và về nửa giờ',
                'Bốn cái thước cho một chiếc đèn cháy 1,7 giờ. Chúng ghi 1; 1,5; 1,625 và 1,6875',
                'Hai dãy điểm leo tới đường 5,5, một dãy chia đôi, một dãy chia ba',
                'Một trăm đèn đo từ mốc năm giờ: lãi ở trên, lỗ ở dưới',
                'Sáu bước, từ con số thuộc cả hai loại đến hai cuốn sổ']),
}

def hundred(t, num):
    s = Sheet(700, 352)
    x, y, u, d = 60, 44, 44, 2.7
    for v in range(0, 11):
        s.line(x + v * u, y - 8, x + v * u, y + 100 * d + 4, PALE, 1)
        s.text(x + v * u, y - 14, num(v), GREY, size=14)
    for k, v in enumerate(LAMPS):
        yy = y + (k + .5) * d
        s.line(x, yy, x + v * u, yy, GLOW if k % 2 else '#e3b52e', 2.2)
        s.dot(x, yy, INK if v == 0 else '#e3b52e', 1.6)
    for (a, b), words in zip(((0, 20), (20, 70), (70, 100)), t['kinds'], strict=False):
        s.line(x + 10 * u + 12, y + a * d + 3, x + 10 * u + 12, y + b * d - 3, INK, 1.5)
        s.text(x + 10 * u + 20, y + (a + b) / 2 * d + 5, words, at='start', size=15)
    s.text(x + 10 * u, y + 100 * d + 26, t['hours'], at='end', size=15)
    return s

def mixed(t, num):
    s = Sheet(700, 262)
    x, y, u = 100, 66, 50
    s.rect(x - 14, y - 5, 10 * u + 28, 8, '#c9a24a', INK, 1.2)
    for v in range(0, 11):
        s.line(x + v * u, y - 5, x + v * u, y + 3, INK, 1.5)
        s.text(x + v * u, y - 13, num(v), size=14)
    s.text(x + 10 * u + 26, y - 13, t['hour'], at='start', size=14)
    s.rect(x + 3, y + 5, 10 * u - 6, 34, WOOD, DARK, 1.5)
    for v in range(1, 10):
        s.line(x + v * u, y + 5, x + v * u, y + 39, DARK, 1, '3 4')
    s.text(x + 5.5 * u, y + 28, t['board'], size=15, bold=True)
    for v, w, r in ((0, t['dark'], 19), (10, t['full'], 24)):
        s.line(x + v * u, y + 3, x + v * u, y + 78, GREY, 1.6)
        s.path(f'M{x + v * u - r * .7} {y + 78}h{r * 1.4}l{r * .4} {2 * r}h{-2.2 * r}z', fill='#8d99a6', stroke=INK, width=1.5)
        s.text(x + v * u, y + 78 + r + 8, w, '#fff', bold=True)
    for a, b, k in ((-20, 20, 0), (12, 488, 1), (480, 520, 2)):
        s.text(x + (a + b) / 2, 246, t['kinds'][k], GREY, size=15)
    return s

def seen(t, num):
    s = Sheet(700, 330)
    some = [v for v in LAMPS if 3 < v < 6]
    for k, h in enumerate((1, .5)):
        x, y, u, d = 40 + 344 * k, 66, 96, 13
        s.text(x + 1.5 * u, 22, t['seen'][k], bold=True)
        for v in range(3, 7):
            s.text(x + (v - 3) * u, y - 10, num(v), GREY, size=14)
        for q in range(int(3 / h) + 1):
            s.line(x + q * h * u, y - 4, x + q * h * u, y + 15 * d + 4, GREY if q * h == int(q * h) else PALE, 1)
        for i, v in enumerate(some):
            cut = int(v / h + 1e-9) * h
            s.rect(x, y + i * d + 1, (cut - 3) * u, d - 2, BLUE, opacity=.4)
            s.rect(x + (cut - 3) * u, y + i * d + 1, (v - cut) * u, d - 2, ORANGE, opacity=.75)
        s.text(x + 1.5 * u, y + 15 * d + 26, t['hours'], GREY, size=14)
        s.text(x + 1.5 * u, y + 15 * d + 52, t['mean'].format(num(float(clock(F(h))), 2 if h == 1 else 3)), BLUE, bold=True)
    return s

def rulers(t, num):
    s = Sheet(700, 300)
    x, u = 128, 105
    s.line(x + 1.7 * u, 26, x + 1.7 * u, 276, '#e3b52e', 3)
    s.text(x + 1.7 * u, 18, t['burn'], size=15, bold=True)
    for n in range(1, 5):
        y, step = 56 + 60 * (n - 1), 2 ** n
        s.rect(x, y, n * u, 24, '#fbf3df', INK, 1.4)
        for k in range(n * step + 1):
            s.line(x + k * u / step, y, x + k * u / step, y + (24 if k % step == 0 else 11), INK, 1)
        v = min(n, int(1.7 * step) / step)
        s.line(x, y + 24, x + v * u, y + 24, BLUE, 5)
        s.dot(x + v * u, y + 24, BLUE, 6)
        s.text(x - 14, y + 18, t['watch'].format(n), at='end', size=15)
        s.text(x + max(n, 1.72) * u + 12, y + 18, t['shows'].format(num(v, (0, 1, 3, 4)[n - 1])), BLUE, 'start', 15, True)
        for v in range(n + 1):
            s.text(x + v * u, y + 42, num(v), GREY, size=14)
    return s

def climb(t, num):
    s = Sheet(700, 292)
    x, y, w, lo, k = 90, 246, 92, 5.2, 640
    for v in (5.2, 5.3, 5.4, 5.5):
        yy = y - (v - lo) * k
        s.line(x, yy, x + 6 * w, yy, ORANGE if v == 5.5 else PALE, 2.5 if v == 5.5 else 1)
        s.text(x - 10, yy + 5, num(v), ORANGE if v == 5.5 else GREY, 'end', 15, v == 5.5)
    for j, (base, colour) in enumerate(((2, BLUE), (3, '#2e8b57'))):
        pts = [(x + (n + .5) * w, y - (float(clock(F(1, base ** n))) - lo) * k) for n in range(6)]
        s.curve(pts, colour, 1.6)
        for p in pts:
            s.dot(*p, colour, 6)
        s.dot(x + 3.1 * w + 130 * j, 196, colour, 6)
        s.text(x + 3.1 * w + 130 * j + 14, 201, t['kindsw'][j], colour, 'start', 15, True)
    for n in range(6):
        s.text(x + (n + .5) * w, y + 20, num(n + 1), GREY, size=14)
    s.text(x + 6 * w, y + 40, t['no'], at='end', size=14)
    return s

def books(t, num):
    s = Sheet(700, 316)
    x, y, w, u = 78, 158, 5, 25
    for v in range(0, 11, 5):
        s.line(x, y - (v - 5) * u, x + 100 * w, y - (v - 5) * u, PALE if v != 5 else INK, 1 if v != 5 else 2)
        s.text(x - 10, y - (v - 5) * u + 5, ('+' if v > 5 else '') + num(v - 5), GREY, 'end', 14)
    for i, v in enumerate(LAMPS):
        s.rect(x + i * w, y - max(0, v - 5) * u, w - .8, abs(v - 5) * u, '#2e8b57' if v > 5 else ORANGE, opacity=.55)
    s.text(x + 24 * w, 60, t['books'][0], '#2e8b57', bold=True)
    s.text(x + 24 * w, 84, t['avg'][0], '#2e8b57')
    s.text(x + 72 * w, 222, t['books'][1], ORANGE, bold=True)
    s.text(x + 72 * w, 246, t['avg'][1], ORANGE)
    s.text(x + 100 * w + 8, y + 5, t['five'], at='start', size=14)
    s.text(x, 20, t['above'], at='start', size=14)
    s.text(x + 100 * w, 306, '100 ' + t['lamps'], at='end', size=14)
    return s

def way(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=206)
    return s

def draw(lang, t, num):
    assert MEAN == F(11, 2) and abs(sum(LAMPS) / 100 - 5.5) < 1e-9
    for i, make in enumerate((hundred, mixed, seen, rulers, climb, books, way)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])

both(draw, TEXT)
