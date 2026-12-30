import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both

ROPE, RED, GREEN = '#8a5a2b', '#c0392b', '#6c8a4a'
ROOT = 2 ** .5

TEXT = {
    'en': dict(
        nobody='no sock beyond 1', more='and so on', step='step back 0.3', stands='Oliver', beyond='these socks have passed him',
        sets=['3, −1, 7, 2', '1 − 1/n', '1, 2, 3 ...', 'the empty set'], ends=['sup = max = 7', 'sup = 1, no max', 'no upper bound', 'no least bound'],
        gate='the gate', reds='red: q² < 2', blues='blue: q² > 2', smaller='smaller and smaller, and still not passed',
        before='fractions only', after='all twelve rules', hole='no mark', mark='sup of the reds',
        near='from this bank', far='from the other bank', inf='inf 0', sup='sup 0',
        steps=[('The box', 'a place without a name'), ('Upper bound', 'no sock has passed it'), ('The bet', 'first the step, then the sock'),
               ('Supremum', 'the least upper bound'), ('The reds', 'no least one so far'), ('Twelfth rule', 'now there is one')],
        titles=['A washing line with socks at 0, 1/2, 2/3, 3/4 and closer and closer to 1',
                'The line near 1, with Oliver at 0.7 and the socks from 3/4 on beyond him',
                'Four sets on four lines, with a post at the upper end where there is one',
                'Red socks to the left of the gate and blue socks to the right, with arrows between the blue ones that lead to the left',
                'Two ropes, one with a hole at the gate and one with a mark there',
                'Socks at 1, 1/2, 1/3 and 1/4 seen from the two banks',
                'The steps of the tale in six boxes']),
    'vi': dict(
        nobody='không chiếc nào vượt qua 1', more='cứ thế mãi', step='lùi 0,3', stands='Oliver', beyond='những chiếc này đã vượt qua cậu',
        sets=['3; −1; 7; 2', '1 − 1/n', '1; 2; 3 ...', 'tập rỗng'], ends=['sup = max = 7', 'sup = 1, không có max', 'không có cận trên', 'không có cận bé nhất'],
        gate='cánh cổng', reds='đỏ: q² < 2', blues='xanh: q² > 2', smaller='bé dần, mà vẫn không bị vượt qua',
        before='chỉ có phân số', after='đủ mười hai quy tắc', hole='không có vạch', mark='sup của đám đỏ',
        near='từ bờ bên này', far='từ bờ bên kia', inf='inf 0', sup='sup 0',
        steps=[('Cái ô', 'một chỗ không có tên'), ('Cận trên', 'không chiếc nào vượt qua'), ('Đánh cuộc', 'lùi trước, tất sau'),
               ('Cận trên đúng', 'cận trên bé nhất'), ('Đám tất đỏ', 'chưa có cận bé nhất'), ('Quy tắc 12', 'bây giờ thì có')],
        titles=['Dây phơi có tất ở 0, 1/2, 2/3, 3/4 và càng lúc càng gần 1',
                'Đoạn dây gần số 1, Oliver đứng ở 0,7 và các chiếc tất từ 3/4 trở đi ở xa hơn cậu',
                'Bốn tập hợp trên bốn đường thẳng, có cột mốc ở đầu trên nếu có cận trên đúng',
                'Tất đỏ ở bên trái cổng, tất xanh ở bên phải, các mũi tên giữa những chiếc xanh chỉ về bên trái',
                'Hai sợi dây, một sợi có cái lỗ ở cổng, một sợi có vạch ở đó',
                'Tất ở 1, 1/2, 1/3 và 1/4 nhìn từ hai bờ sông',
                'Sáu ô ghi lại các bước của câu chuyện']),
}


def sock(s, x, y, c, k=1.0, flip=1):
    """A sock that hangs from the point (x, y)."""
    s.add(f'<g transform="translate({x:.1f} {y}) scale({k * flip} {k})"><path d="M-6 3H6V26Q6 30 10 32L16 35Q20 41 13 43H0Q-6 42 -6 35Z" fill="{c}" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round"/>'
          f'<path d="M-6 9H6" stroke="#fff" stroke-width="2.5"/><rect x="-2" y="-6" width="4" height="12" fill="#d8b77a" stroke="{INK}" stroke-width=".8"/></g>')


def short_line(t, num):
    s = Sheet(700, 210)
    y = 92

    def at(v):
        return 50 + v * 470
    s.line(20, y, 680, y, ROPE, 4)
    for n in range(24, 0, -1):
        k = 1 if n < 5 else max(.25, 4 / n)
        sock(s, at(1 - 1 / n), y, RED, k)
    for v, w in ((0, '0'), (1 / 2, '1/2'), (2 / 3, '2/3'), (3 / 4, '3/4'), (4 / 5, '4/5')):
        s.text(at(v), y - (38 if v == .8 else 18), w, bold=True)
    s.line(at(1), y - 46, at(1), y + 60, BLUE, 3)
    s.text(at(1), y - 54, '1', '#1f4f7a', bold=True, size=20)
    s.text(at(.72), y + 84, t['more'], GREY, size=15)
    s.arrow(at(1) + 14, y + 40, 668, y + 40, BLUE, 2)
    s.text(668, y + 84, t['nobody'], '#1f4f7a', size=15, at='end')
    return s


def step_back(t, num):
    s = Sheet(700, 250)
    y = 130

    def at(v):
        return 60 + (v - .6) * 1400
    s.rect(at(.7), y - 60, at(1) - at(.7), 130, ORANGE, opacity=.12)
    s.line(20, y, 680, y, ROPE, 4)
    for n in range(40, 2, -1):
        k = 1 if n < 8 else max(.22, 7 / n)
        sock(s, at(1 - 1 / n), y, RED if n > 3 else '#dca7a0', k)
    for v, w in ((2 / 3, '2/3'), (3 / 4, '3/4'), (4 / 5, '4/5'), (5 / 6, '5/6')):
        s.text(at(v), y - 18, w, bold=True, size=15)
    s.add(kit.person('oliver', at(.7), y - 3, .5))
    s.line(at(1), y - 66, at(1), y + 70, BLUE, 3)
    s.text(at(1) + 18, y - 40, '1', '#1f4f7a', bold=True, size=20)
    s.line(at(.7), y, at(.7), y + 70, INK, 2)
    s.text(at(.7), y + 92, num(.7), bold=True, size=17)
    s.arrow(at(1) - 4, y - 84, at(.7) + 4, y - 84, INK, 2.5)
    s.text(at(.85), y - 94, t['step'], bold=True)
    s.text(at(.86), y + 92, t['beyond'], '#a8492e')
    return s


def four_sets(t, num):
    s = Sheet(700, 330)

    def at(v):
        return 190 + (v + 1.4) * 36
    for i in range(4):
        y = 46 + i * 78
        s.text(14, y + 6, t['sets'][i], at='start', bold=True)
        s.line(170, y, 530, y, PALE if i == 3 else GREY, 3)
        s.text(694, y + 6, t['ends'][i], '#1f4f7a' if i < 2 else '#a8492e', at='end', size=15)
    y = 46
    for v in (-1, 2, 3, 7):
        s.dot(at(v), y, RED, 6)
        s.text(at(v), y + 26, str(v).replace('-', '−'), size=15)
    s.line(at(7), y - 20, at(7), y + 12, BLUE, 3)
    y += 78

    def wide(v):
        return at(-1) + v * 288
    for n in range(1, 40):
        s.dot(wide(1 - 1 / n), y, RED, 5 if n < 9 else 3)
    for v, w in ((0, '0'), (.5, '1/2'), (2 / 3, '2/3')):
        s.text(wide(v), y + 26, w, size=15)
    s.line(wide(1), y - 20, wide(1), y + 12, BLUE, 3)
    s.text(wide(1), y + 30, '1', '#1f4f7a', bold=True)
    y += 78
    for v in range(1, 8):
        s.dot(at(v), y, RED, 6)
        s.text(at(v), y + 26, v, size=15)
    s.arrow(at(7.3), y, 536, y, RED, 3)
    return s


def reds(t, num):
    s = Sheet(700, 250)
    y = 104

    def at(v):
        return 60 + (v - 1.32) * 3000
    s.line(20, y, 680, y, ROPE, 4)
    for v, w in ((4 / 3, '4/3'), (7 / 5, '7/5'), (1.36, None), (1.38, None), (1.409, None)):
        sock(s, at(v), y, RED, .85 if w else .3 if v > 1.4 else .5, -1)
        if w:
            s.text(at(v), y - 16, w, bold=True)
    for v, w in ((10 / 7, '10/7'), (3 / 2, '3/2'), (17 / 12, None), (1.46, None), (1.48, None)):
        sock(s, at(v), y, BLUE, .85 if w else .3 if v < 1.42 else .5)
        if w:
            s.text(at(v), y - 16, w, bold=True)
    s.line(at(ROOT), y - 44, at(ROOT), y + 80, INK, 2, '5 4')
    s.text(at(ROOT), y - 54, t['gate'], bold=True)
    s.text(at(1.355), 30, t['reds'], '#a8492e', bold=True)
    s.text(at(1.475), 30, t['blues'], '#1f4f7a', bold=True)
    for a, b in ((3 / 2, 10 / 7), (10 / 7, 17 / 12)):
        s.arrow(at(a), y + 74, at(b) + 3, y + 74, BLUE, 2.5)
    s.text(690, y + 112, t['smaller'], '#1f4f7a', at='end', size=15)
    return s


def two_ropes(t, num):
    s = Sheet(700, 270)
    x = 350
    for i in range(2):
        y = 84 + i * 124
        s.text(12, y - 44, t[('before', 'after')[i]], at='start', bold=True)
        if i:
            s.line(20, y, 680, y, ROPE, 5)
        else:
            s.line(20, y, x - 2, y, ROPE, 5)
            s.line(x + 2, y, 680, y, ROPE, 5)
            s.line(x, y - 24, x, y + 24, '#a8492e', 1.5, '4 4')
        for d in (300, 200, 130, 82, 50, 30, 18):
            k = max(.3, min(.85, d / 160))
            sock(s, x - d, y, RED, k, -1)
            sock(s, x + d, y, BLUE, k)
        if i:
            s.line(x, y - 20, x, y + 20, ORANGE, 5)
        s.text(x, y - 32, t[('hole', 'mark')[i]], '#a8492e', bold=True)
    return s


def two_banks(t, num):
    s = Sheet(700, 260)
    for i in range(2):
        y = 70 + i * 118
        turn = -1 if i else 1
        zero = 560 if i else 230

        def at(v, zero=zero, turn=turn):
            return zero + turn * v * 420
        s.text(12, y - 46, t[('near', 'far')[i]], at='start', bold=True)
        s.line(20, y, 680, y, ROPE, 4)
        for n in range(20, 0, -1):
            sock(s, at(1 / n), y, GREEN, .8 if n < 5 else max(.22, 3.6 / n), turn)
        for n in range(1, 5):
            w = '1' if n == 1 else f'1/{n}'
            s.text(at(1 / n), y - 16, ('−' if i else '') + w, bold=True, size=15)
        s.line(zero, y - 26, zero, y + 34, BLUE, 3)
        s.text(zero + (12 if i else -12), y + 30, t[('inf', 'sup')[i]], '#1f4f7a', at='start' if i else 'end', bold=True, size=17)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['steps'], w=206)
    return s


PICTURES = [short_line, step_back, four_sets, reds, two_ropes, two_banks, road]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
