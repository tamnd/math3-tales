"""The eight pictures of D1 16.2, drawn from the counts and the seconds of sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import account, machine, oliver, pairs, pilot

TEXT = {
    'en': dict(
        self='6: a boat with itself', need='15: needed', again='15: the same again', boats='boats', seconds='seconds', pilot='the pilot', machine='the machine', oliver='Oliver',
        lid='the lid 4n²', account='the steps', low='too low', fits='it fits', square='n · n', times='times n', per='steps, divided by n²', floor='floor 3', cap='lid 4',
        rounds='round', half='cheap rounds',
        road=[('All pairs', 'n(n − 1)/2'), ('A better way', 'beats a quick machine'), ('Lid', 'O: not more than'),
              ('Floor', 'Ω: not less than'), ('Lid and floor', 'Θ: the same kind'), ('Sums', 'keep the dear rounds')],
        titles=['A square of six times six boxes: six on the diagonal, fifteen above it and fifteen below it',
                'A board with twelve hooks with the numbers 3 to 14. Hook 14 has two tags',
                'Three curves of seconds against boats. The pilot meets Oliver at 161 boats, the machine meets him at 481',
                'Points for the account and a curve for the lid. The points go under the curve at 7 boats',
                'The square of n and three straight lines with the factors 10, 20 and 30. The square crosses each of them',
                'Points that fall from 15 towards 3, and two level lines at 3 and 4',
                'Ten columns with 1 to 10 boxes. In the last six there is a dark square of five times five boxes',
                'Six steps: all pairs, a better way, lid, floor, both, sums']),
    'vi': dict(
        self='6: thuyền với chính mình', need='15: cần so', again='15: máy hỏi lại', boats='số thuyền', seconds='số giây', pilot='bác hoa tiêu', machine='chiếc máy', oliver='Oliver',
        lid='nắp 4n²', account='số bước', low='nắp còn thấp', fits='đậy vừa', square='n · n', times='lần n', per='số bước chia cho n²', floor='sàn 3', cap='nắp 4',
        rounds='vòng', half='vòng ít tốn',
        road=[('Mọi cặp', 'n(n − 1)/2'), ('Cách làm tốt hơn', 'thắng máy nhanh'), ('Nắp', 'O: không quá'),
              ('Sàn', 'Ω: không dưới'), ('Nắp và sàn', 'Θ: cùng một kiểu'), ('Tổng', 'giữ vòng tốn nhiều')],
        titles=['Hình vuông sáu nhân sáu ô: sáu ô trên đường chéo, mười lăm ô phía trên và mười lăm ô phía dưới',
                'Tấm bảng có mười hai cái móc mang số từ 3 đến 14. Móc 14 có hai tấm thẻ',
                'Ba đường biểu diễn số giây theo số thuyền. Bác hoa tiêu gặp Oliver ở 161 chiếc, chiếc máy gặp cậu ở 481 chiếc',
                'Các điểm của bản kê và đường cong của cái nắp. Từ 7 chiếc thuyền, các điểm nằm dưới đường cong',
                'Bình phương của n và ba đường thẳng có hệ số 10, 20 và 30. Bình phương vượt qua cả ba',
                'Các điểm giảm từ 15 về phía 3, và hai đường nằm ngang ở 3 và 4',
                'Mười cột có từ 1 đến 10 ô. Trong sáu cột cuối có một hình vuông đậm năm nhân năm ô',
                'Sáu bước: mọi cặp, cách làm tốt hơn, nắp, sàn, cả hai, tổng']),
}


def square(t, num):
    s, names, w = Sheet(700, 310), (3, 8, 14, 21, 25, 30), 38
    for i in range(6):
        s.text(124, 68 + i * 42, names[i], size=15, bold=True)
        s.text(162 + i * 42, 30, names[i], size=15, bold=True)
        for j in range(6):
            s.rect(143 + j * 42, 43 + i * 42, w, w, ORANGE if i == j else BLUE if j > i else GREY, r=4, opacity=.85 if i == j else .55 if j > i else .25)
    for k, (word, colour, op) in enumerate(((t['self'], ORANGE, .85), (t['need'], BLUE, .55), (t['again'], GREY, .25))):
        s.rect(440, 100 + k * 48, 26, 26, colour, r=4, opacity=op)
        s.text(478, 119 + k * 48, word, at='start')
    return s


def board(t, num):
    s, tags = Sheet(700, 270), {3: 1, 8: 1, 14: 2}
    s.rect(30, 20, 640, 230, SAND, INK, r=8)
    for k in range(12):
        x, y, name = 85 + (k % 6) * 106, 62 + (k // 6) * 110, k + 3
        s.text(x, y - 12, name, size=15, bold=True)
        s.path(f'M{x} {y - 4}v12q0 8 9 8q8 0 8 -7', stroke=INK, width=2.5)
        for m in range(tags.get(name, 0)):
            a, b = x - 20 + m * 14, y + 18 + m * 26
            s.rect(a, b, 38, 30, '#fff', ORANGE if tags[name] == 2 else BLUE, 2.5, r=4)
            s.text(a + 19, b + 21, name, size=15, bold=True)
    s.add(kit.person('oliver', 372, 246, .62, arm=20))
    return s


def race(t, num):
    s = Sheet(700, 360)
    p = s.plane(90, 310, .84, (0, 600), (0, 14000), step=100, unit_y=.019, grid=False, names=(t['boats'], t['seconds']), numbers=False)
    for n in range(100, 601, 100):
        s.text(p(n, 0)[0], 330, n, GREY, size=14)
    for v in range(4000, 13000, 4000):
        s.line(*p(0, v), *p(600, v), PALE, 1)
        s.text(80, p(0, v)[1] + 5, v if v < 10000 else '12 000', GREY, at='end', size=14)
    s.curve([p(n, float(pilot(n))) for n in range(0, 337, 4)], INK, 2.5)
    s.curve([p(n, float(machine(n))) for n in range(0, 577, 4)], BLUE, 3)
    s.curve([p(0, 0), p(600, oliver(600))], ORANGE, 3)
    for n in (161, 481):
        x, y = p(n, oliver(n))
        s.line(x, y, x, 310, GREY, 1.5, '4 4')
        s.dot(x, y, INK, 5)
        s.text(x + 7, 302, n, at='start', bold=True)
    s.text(p(320, 0)[0] - 16, p(0, 13000)[1], t['pilot'], at='end', bold=True)
    s.text(p(552, 0)[0] - 10, p(0, 13000)[1], t['machine'], at='end', bold=True)
    s.text(p(600, 0)[0] + 4, p(0, 11200)[1], t['oliver'], at='start', bold=True)
    return s


def lid(t, num):
    s = Sheet(700, 360)
    p = s.plane(80, 310, 52, (0, 10), (0, 400), step=1, unit_y=.66, grid=False, names=(t['boats'], ''), numbers=False)
    for n in range(1, 11):
        s.text(p(n, 0)[0], 330, n, INK if n == 7 else GREY, size=16 if n == 7 else 14, bold=n == 7)
    for v in (100, 200, 300, 400):
        s.line(*p(0, v), *p(10, v), PALE, 1)
        s.text(70, p(0, v)[1] + 5, v, GREY, at='end', size=14)
    s.line(*p(7, 0), *p(7, 380), GREY, 1.5, '4 4')
    s.curve([p(k / 10, 4 * (k / 10)**2) for k in range(101)], BLUE, 3)
    for n in range(1, 11):
        s.dot(*p(n, account(n)), ORANGE, 6)
    s.text(p(7, 0)[0] - 12, 64, t['low'], at='end', size=15)
    s.text(p(7, 0)[0] + 12, 64, t['fits'], at='start', size=15)
    s.text(p(10, 0)[0] + 14, p(0, 400)[1] + 4, t['lid'], at='start', bold=True)
    s.text(p(10, 0)[0] + 14, p(0, 350)[1] + 2, t['account'], at='start', bold=True)
    return s


def bursts(t, num):
    s = Sheet(700, 360)
    p = s.plane(80, 310, 13, (0, 38), (0, 1200), step=10, unit_y=.22, grid=False, names=('n', ''), numbers=False)
    for v in (400, 800, 1200):
        s.line(*p(0, v), *p(38, v), PALE, 1)
        s.text(70, p(0, v)[1] + 5, v, GREY, at='end', size=14)
    for c in (10, 20, 30):
        s.line(*p(0, 0), *p(38, 38 * c), BLUE, 2.5)
        s.text(p(38, 0)[0] + 8, p(0, 38 * c)[1] + 5, f"{c} {t['times']}", at='start', bold=True)
        s.line(*p(c, c * c), *p(c, 0), GREY, 1.5, '4 4')
        s.dot(*p(c, c * c), INK, 5)
        s.text(p(c, 0)[0], 330, c, size=15)
    s.curve([p(k / 5, (k / 5)**2) for k in range(0, 174)], ORANGE, 3)
    s.text(p(33, 0)[0] - 10, p(0, 1130)[1], t['square'], at='end', bold=True)
    return s


def ratio(t, num):
    s = Sheet(700, 360)
    p = s.plane(80, 310, 26, (0, 20), (0, 15), step=1, unit_y=16.5, grid=False, names=(t['boats'], ''), numbers=False)
    for v in (5, 10, 15):
        s.line(*p(0, v), *p(20, v), PALE, 1)
        s.text(70, p(0, v)[1] + 5, v, GREY, at='end', size=14)
    for n in (1, 7, 10, 15, 20):
        s.text(p(n, 0)[0], 330, n, INK if n == 7 else GREY, size=15, bold=n == 7)
    s.rect(p(7, 4)[0], p(0, 4)[1], p(20, 0)[0] - p(7, 0)[0], 16.5, BLUE, opacity=.18)
    for v, word, dy in ((3, t['floor'], 10), (4, t['cap'], 2)):
        s.line(*p(0, v), *p(20, v), BLUE, 2.5)
        s.text(p(20, 0)[0] + 10, p(0, v)[1] + dy, word, at='start', bold=True)
    s.line(*p(7, 0), *p(7, 10), GREY, 1.5, '4 4')
    for n in range(1, 21):
        s.dot(*p(n, account(n) / n / n), ORANGE, 5.5)
    s.text(p(2, 0)[0], p(0, 14)[1], t['per'], at='start', size=15)
    return s


def upper(t, num):
    s, w = Sheet(700, 340), 26
    for n in range(1, 11):
        for k in range(n):
            dark = n >= 6 and k < 5
            s.rect(190 + (n - 1) * 31, 290 - (k + 1) * 27, w, 23, BLUE if n >= 5 else GREY, r=3, opacity=.9 if dark else .35)
        s.text(203 + (n - 1) * 31, 310, n, size=15)
    s.text(176, 310, t['rounds'], at='end', size=15)
    s.size(190, 322, 190 + 4 * 31 - 5, 322)
    s.text(176, 330, t['half'], at='end', size=15)
    s.size(520, 157, 520, 288, 5)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    assert pairs(6) == 15
    for i, picture in enumerate((square, board, race, lid, bursts, ratio, upper, road)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
