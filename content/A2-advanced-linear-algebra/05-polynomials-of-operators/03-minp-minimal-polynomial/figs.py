"""The six pictures of A2 5.3: two machines, a kettle and the shortest recipe."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import E2, TRACK, D, J

TEXT = {
    'en': dict(
        left='D', right='J', hummer='hummer', push='push', steps=['x − 2', 'x − 3', 'x − 2'], silent='silent', entries='one plate: nine entries', plates='ten plates', mix='one of them is a mixture of those before it',
        card='silent', short='the shortest', detour='any q', rest='remainder r', restnote='silent and shorter: so 0', beat=['push', 'after 1 beat', 'after 2 beats'],
        sum='4 · (0, 1, 0) − 4 · (1, 2, 0) + (4, 4, 0) = (0, 0, 0)', recipe='x² − 4x + 4 = (x − 2)²', depend='independent', third='a mixture of the two',
        road=[('Readings', 'press the button'), ('First mixture', 'the recipe of a push'), ('All of a basis', 'common multiple'), ('Shortest recipe', 'divides all others')],
        titles=['Two boxes on a table with the plates D and J, a hummer, Alice, and Oliver with a small bell',
                'Three pushes through the factors. In D all are silent after two factors, in J the second push needs a third factor',
                'A plate with nine entries, and ten small plates from I to J to the ninth',
                'A long card that is silent, cut into q times the shortest recipe and a remainder that must be 0',
                'Three readings of the dials: 0, 1, 0, then 1, 2, 0, then 4, 4, 0, and the mixture that gives 0',
                'Four boxes: readings, first mixture, all of a basis, shortest recipe']),
    'vi': dict(
        left='D', right='J', hummer='hộp ù', push='cú đẩy', steps=['x − 2', 'x − 3', 'x − 2'], silent='im', entries='một ma trận: chín ô', plates='mười ma trận', mix='có một ma trận là tổ hợp của những ma trận đứng trước',
        card='đã im', short='ngắn nhất', detour='q tùy ý', rest='phần dư r', restnote='im mà ngắn hơn: phải bằng 0', beat=['cú đẩy', 'sau 1 nhịp', 'sau 2 nhịp'],
        sum='4 · (0, 1, 0) − 4 · (1, 2, 0) + (4, 4, 0) = (0, 0, 0)', recipe='x² − 4x + 4 = (x − 2)²', depend='độc lập tuyến tính', third='tổ hợp của hai cột trước',
        road=[('Đọc mặt số', 'chỉ cần bấm nút'), ('Tổ hợp đầu tiên', 'công thức của một cú đẩy'), ('Đủ một cơ sở', 'bội chung nhỏ nhất'), ('Ngắn nhất', 'là ước của mọi công thức khác')],
        titles=['Hai hộp máy trên bàn mang tấm biển D và J, một hộp ù, Alice, và Oliver cầm chiếc chuông nhỏ',
                'Ba cú đẩy đi qua các nhân tử. Trong D cả ba im sau hai nhân tử, trong J cú thứ hai cần thêm nhân tử thứ ba',
                'Một ma trận chín ô, và mười ma trận nhỏ từ I đến J mũ chín',
                'Một tấm thẻ dài đã im, cắt thành q lần công thức ngắn nhất và một phần dư phải bằng 0',
                'Ba lần đọc mặt số: 0, 1, 0, rồi 1, 2, 0, rồi 4, 4, 0, và tổ hợp cho ra 0',
                'Bốn ô: đọc mặt số, tổ hợp đầu tiên, đủ một cơ sở, công thức ngắn nhất']),
}


def scene(t, num):
    s = Sheet(700, 360)
    s.rect(110, 262, 480, 14, '#b58a5a', INK, 1.5)
    for x in (130, 560):
        s.rect(x, 276, 12, 64, '#b58a5a', INK, 1.5)
    s.line(20, 340, 680, 340, GREY, 1.5)
    for x, name, m in ((130, t['left'], D), (380, t['right'], J)):
        s.rect(x, 96, 190, 166, SAND, INK, 2, 8)
        s.text(x + 95, 120, name, size=18, bold=True)
        s.matrix(x + 22, 134, m, 44, 32, fill=lambda i, j, m=m: (ORANGE, .5) if m[i][j] == 1 else ((BLUE, .3) if m[i][j] else (BLUE, .07)))
    s.rect(330, 218, 40, 44, '#8a6a48', INK, 1.5, 4)
    s.text(350, 208, t['hummer'], size=14)
    for k in range(3):
        s.line(338, 228 + 9 * k, 362, 228 + 9 * k, SAND, 2)
    s.add(kit.person('alice', 60, 340, 1.0, 1))
    s.add(kit.person('oliver', 640, 340, 1.0, -1, 50))
    s.path('M 599 232 L 623 232 L 618 210 Q 611 200 604 210 Z', '#e8c24a', INK, 1.5)
    return s


def tracks(t, num):
    s = Sheet(700, 330)
    for x, name, label in ((40, 'D', t['left']), (372, 'J', t['right'])):
        steps = 2 if name == 'D' else 3
        s.text(x + 22, 34, label, size=20, bold=True)
        for k in range(steps):
            s.text(x + 92 + 74 * k, 62, t['steps'][k], '#666', size=14)
        for i in range(3):
            y = 84 + 76 * i
            s.cell(x, y, 46, 44, f'e{"₁₂₃"[i]}', BLUE, .25, bold=True)
            alive = True
            for k in range(steps):
                if not alive:
                    break
                now = TRACK[name][i][k + 1] if k < 2 else [0, 0, 0]
                alive = any(now)
                x1 = x + 48 + 74 * k
                s.arrow(x1, y + 22, x1 + 26, y + 22, GREY, 2, head=8)
                spot = next((j for j, v in enumerate(now) if v), None)
                word = '0' if spot is None else ('−' if now[spot] < 0 else '') + f'e{"₁₂₃"[spot]}'
                s.cell(x1 + 28, y, 44, 44, word, PALE if spot is None else ORANGE, .9 if spot is None else .35, bold=True)
    s.line(352, 24, 352, 306, PALE, 2)
    return s


def count(t, num):
    s = Sheet(700, 280)
    s.matrix(60, 60, ['abc', 'def', 'ghi'], 42, 36, fill=lambda i, j: (ORANGE, .3))
    s.text(130, 34, t['entries'], size=16, bold=True)
    s.text(480, 34, t['plates'], size=16, bold=True)
    names = ['I', 'J'] + [f'J{c}' for c in '²³⁴⁵⁶⁷⁸⁹']
    for k, name in enumerate(names):
        s.rect(310 + 70 * (k % 5), 56 + 72 * (k // 5), 58, 58, BLUE, None, 1.5, 6, .2)
        s.text(339 + 70 * (k % 5), 92 + 72 * (k // 5), name, size=20, bold=True)
    s.text(350, 246, t['mix'], size=16)
    return s


def cut(t, num):
    s = Sheet(700, 270)
    s.cell(60, 50, 580, 50, 'k', GREY, .3, bold=True)
    s.text(350, 36, t['card'], size=15)
    s.cell(60, 130, 470, 50, '', BLUE, .25)
    s.text(292, 161, 'q · m', bold=True)
    s.text(314, 165, 'T', at='start', size=11, bold=True)
    s.cell(536, 130, 104, 50, 'r', ORANGE, .4, bold=True)
    s.text(295, 204, t['card'], size=15)
    s.text(588, 204, t['rest'], size=15)
    s.text(500, 240, t['restnote'], ORANGE, size=16, bold=True)
    s.text(38, 160, '=', size=20)
    return s


def reading(t, num):
    s = Sheet(700, 300)
    for k, row in enumerate(E2):
        x = 90 + 190 * k + (30 if k == 2 else 0)
        s.text(x + 45, 34, t['beat'][k], size=16)
        for i, v in enumerate(row):
            s.cell(x, 48 + 46 * i, 90, 40, v, ORANGE if k == 2 else BLUE, .35 if v else .08)
    s.text(230, 212, t['depend'], BLUE, size=15)
    s.text(545, 212, t['third'], ORANGE, size=15)
    s.text(350, 250, t['sum'], size=17)
    s.text(350, 282, t['recipe'], size=18, bold=True)
    return s


def way(t, num):
    s = Sheet(700, 250)
    s.road(t['road'], each=2, w=235)
    return s


def draw(lang, t, num):
    for i, picture in enumerate((scene, tracks, count, cut, reading, way)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


if __name__ == '__main__':
    both(draw, TEXT)
