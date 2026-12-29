"""The six pictures of A1 6.3, drawn from the numbers of sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import LEDGER, POINTS, D, P, Q, value

BRASS = '#b58b45'
TEXT = {
    'en': dict(
        inn='before the gate', out='after the gate', line='the image: one line', hall='the hall: a whole plane', twice='twice', x='first number', y='second number',
        gone='vanishes', stays='comes out', frame='size of the far side', names=dict(flat='Flattening', scales='Scales', floor='Drawing on the floor', window='Gate at the window'),
        px='place x', py='height', free='free', before='before', after='after', last='and so on, for ever',
        inw='went in', ker='vanished', im='came out', kn='nullity', rk='rank', dim='dim V', check='count directions, not the hall', ex='for Q:',
        titles=['Four arrows before the gate at the window, and their results, which all lie on one line in a plane',
                'Three arrows of a basis before the gate Q, one of which becomes a dot and two of which become arrows of a plane',
                'Four bars that are divided into a part that vanishes and a part that comes out, each with a dashed frame',
                'The curve y = 1 − 3x + 2x² through the points (0, 1), (1, 0) and (2, 3)',
                'A row of people before and after everyone steps back by one place',
                'A balance sheet: dim V on the left, nullity and rank on the right, with 3 = 1 + 2 as example']),
    'vi': dict(
        inn='trước cổng', out='sau cổng', line='ảnh: một đường thẳng', hall='gian phòng: cả mặt phẳng', twice='hai lần', x='số thứ nhất', y='số thứ hai',
        gone='biến mất', stays='đi ra', frame='cỡ của phía bên kia', names=dict(flat='Ép bẹp', scales='Cái cân', floor='Trải bức vẽ xuống sàn', window='Cổng bên cửa sổ'),
        px='vị trí x', py='độ cao', free='trống', before='trước', after='sau', last='và cứ thế mãi',
        inw='đi vào', ker='biến mất', im='đi ra', kn='số khuyết', rk='hạng', dim='dim V', check='đếm số hướng, đừng đo gian phòng', ex='với Q:',
        titles=['Bốn mũi tên trước cổng bên cửa sổ và kết quả, tất cả cùng nằm trên một đường thẳng của mặt phẳng',
                'Ba mũi tên của một cơ sở trước cổng Q, một cái thành dấu chấm, hai cái thành mũi tên trong mặt phẳng',
                'Bốn thanh chia thành phần biến mất và phần đi ra, mỗi thanh có một khung nét đứt',
                'Đường cong y = 1 − 3x + 2x² đi qua các điểm (0, 1), (1, 0) và (2, 3)',
                'Một hàng người trước và sau khi ai cũng lùi một chỗ',
                'Một trang sổ: dim V ở bên trái, số khuyết và hạng ở bên phải, ví dụ 3 = 1 + 2']),
}


def arch(s, x, y, w=50, h=96, colour=BRASS):
    r = w / 2
    s.path(f'M{x-r} {y}V{y-h+r}A{r} {r} 0 0 1 {x+r} {y-h+r}V{y}', '#fbf3df', colour, 7)
    s.line(x, y - 4, x, y - h + 6, colour, 1.5)
    s.dot(x + 7, y - h * .42, colour, 3)


def pt(v):
    return f'({", ".join(str(x) for x in v)})'.replace('-', '−')


def window(t, num):
    s = Sheet(700, 360)
    p = s.plane(90, 270, 40, (-1, 3), (-1, 3), step=1, num=num)
    q = s.plane(430, 270, 40, (-1, 5), (-2, 8), step=2, unit_y=24, num=num)
    s.text(p(1, 0)[0], 30, t['inn'], size=16, bold=True)
    s.text(q(2, 0)[0], 30, t['out'], size=16, bold=True)
    s.line(*q(-.9, -1.8), *q(4.3, 8.6), BLUE, 8)
    arch(s, 300, 270, 56, 120)
    marks = [((1, 0), INK), ((0, 1), ORANGE), ((3, 1), GREY), ((2, 0), BRASS)]
    for v, c in reversed(marks):
        s.arrow(*p(0, 0), *p(*v), c, 3)
    for v, c in marks:
        s.dot(*q(*D(v)), INK if v == (1, 0) else c, 6)
    s.text(p(0, 1)[0] + 10, p(0, 1)[1] - 10, pt((0, 1)), ORANGE, at='start', size=14)
    s.text(p(3, 1)[0] - 10, p(3, 1)[1] - 12, pt((3, 1)), GREY, size=14)
    s.text(p(1, 0)[0] - 6, p(1, 0)[1] + 38, pt((1, 0)), INK, size=14)
    s.text(p(2, 0)[0] + 10, p(2, 0)[1] + 38, pt((2, 0)), BRASS, size=14)
    s.text(q(1, 2)[0] + 14, q(1, 2)[1] + 6, f"{pt((1, 2))}, {t['twice']}", at='start', size=14)
    s.text(q(2, 4)[0] + 14, q(2, 4)[1] + 6, pt((2, 4)), BRASS, at='start', size=14)
    s.text(q(4, 8)[0] + 14, q(4, 8)[1] + 16, pt((4, 8)), GREY, at='start', size=14)
    s.text(q(1.2, 0)[0], q(0, .7)[1], t['line'], BLUE, at='start', size=15, bold=True)
    s.text(q(2, 0)[0], 348, t['hall'], GREY, size=14)
    return s


def solid(x0, y0, u):
    """A room seen from the front: x to the lower left, y to the right, z up."""
    return lambda x, y, z: (x0 - .62 * u * x + u * y, y0 + .5 * u * x - u * z)


def basis(t, num):
    s = Sheet(700, 300)
    p = solid(180, 190, 82)
    for v, name in (((1.7, 0, 0), 'x'), ((0, 1.5, 0), 'y'), ((0, 0, 1.6), 'z')):
        s.arrow(*p(0, 0, 0), *p(*v), GREY, 1.4, head=8)
        s.text(p(*v)[0] + (-12 if name == 'x' else 12), p(*v)[1] + (8 if name == 'x' else 4), name, GREY, size=15, italic=True)
    s.text(190, 26, t['inn'], size=16, bold=True)
    s.text(570, 26, t['out'], size=16, bold=True)
    arrows = [((1, -1, 0), ORANGE), ((1, 0, 0), BLUE), ((0, 0, 1), INK)]
    for v, c in arrows:
        s.arrow(*p(0, 0, 0), *p(*v), c, 4, head=13)
    x, y = p(1, -1, 0)
    s.text(x + 4, y + 22, pt((1, -1, 0)), ORANGE, size=15, bold=True)
    x, y = p(1, 0, 0)
    s.text(x + 12, y + 14, pt((1, 0, 0)), BLUE, at='start', size=15, bold=True)
    x, y = p(0, 0, 1)
    s.text(x + 10, y + 4, pt((0, 0, 1)), INK, at='start', size=15, bold=True)
    arch(s, 380, 230, 60, 126)
    s.text(380, 258, 'Q', size=18, bold=True)
    q = s.plane(500, 230, 78, (0, 2), (0, 2), numbers=False, num=num)
    for v, c in arrows[1:]:
        s.arrow(*q(0, 0), *q(*Q(v)), c, 4, head=13)
    s.dot(*q(0, 0), ORANGE, 9)
    s.text(500, 262, f"{pt(Q((1, -1, 0)))} {t['gone']}", ORANGE, size=15, bold=True)
    s.text(q(1, 0)[0] + 8, q(1, 0)[1] - 12, pt(Q((1, 0, 0))), BLUE, size=15, bold=True)
    s.text(q(0, 1)[0] + 12, q(0, 1)[1] + 4, pt(Q((0, 0, 1))), INK, at='start', size=15, bold=True)
    return s


def bars(t, num):
    s = Sheet(700, 290)
    x0, u, y = 210, 130, 30
    for key, (went, gone, came, far) in LEDGER.items():
        s.text(x0 - 16, y + 23, t['names'][key], at='end', size=15)
        if gone:
            s.rect(x0, y, gone * u, 36, ORANGE, INK, opacity=.75)
            s.text(x0 + gone * u / 2, y + 24, str(gone), size=17, bold=True)
        s.rect(x0 + gone * u, y, came * u, 36, BLUE, INK, opacity=.25)
        s.text(x0 + (gone + came / 2) * u, y + 24, str(came), size=17, bold=True)
        a = x0 + gone * u
        s.path(f'M{a-3} {y-4}h{far*u+6}v44h{-far*u-6}z', 'none', INK, 1.8, extra='stroke-dasharray="6 5"')
        s.text(690, y + 24, f'{went} = {gone} + {came}', at='end', size=15, bold=True)
        y += 56
    s.rect(90, 262, 26, 16, ORANGE, INK, opacity=.75)
    s.text(124, 276, t['gone'], at='start', size=14)
    s.rect(250, 262, 26, 16, BLUE, INK, opacity=.25)
    s.text(284, 276, t['stays'], at='start', size=14)
    s.path('M400 262h26v16h-26z', 'none', INK, 1.8, extra='stroke-dasharray="6 5"')
    s.text(434, 276, t['frame'], at='start', size=14)
    return s


def curve(t, num):
    s = Sheet(700, 300)
    p = s.plane(220, 230, 100, (0, 3), (0, 4), unit_y=46, step=1, num=num)
    s.text(p(1.5, 0)[0], 274, t['px'], GREY, size=14)
    s.text(p(0, 4)[0] + 10, p(0, 4)[1] - 16, t['py'], GREY, at='start', size=14)
    s.curve([p(x / 40, value(P, x / 40)) for x in range(-6, 87)], BLUE, 3.5)
    for q in POINTS:
        s.dot(*p(*q), ORANGE, 7)
        s.text(p(*q)[0] + (14 if q[0] != 1 else 0), p(*q)[1] + (6 if q[0] != 1 else -16), pt(q), ORANGE, at='start' if q[0] != 1 else 'middle', size=15, bold=True)
    s.text(p(2.15, 0)[0] + 14, p(0, 1.6)[1], 'y = 1 − 3x + 2x²', BLUE, at='start', size=17, bold=True)
    return s


def queue(t, num):
    s = Sheet(700, 330)
    who = ['alice', 'oliver', 'clara', 'nell', 'sorrel', 'officer']
    for row, y in enumerate((140, 300)):
        s.text(12, y - 116, t['after' if row else 'before'], at='start', size=16, bold=True)
        s.line(10, y, 640, y, GREY, 3)
        for k in range(7):
            x = 70 + 86 * k
            s.text(x, y + 20, str(k + 1), GREY, size=14)
            if k - row < 0:
                s.rect(x - 28, y - 86, 56, 82, 'none', ORANGE, 2)
                s.text(x, y - 40, t['free'], ORANGE, size=15, bold=True)
            elif k - row < 6:
                s.add(kit.person(who[k - row], x, y - 2, .74, -1))
                if row:
                    s.arrow(x - 60, y - 108, x - 14, y - 108, INK, 1.6, head=8)
        s.dot(650, y - 30, INK, 3)
        s.dot(664, y - 30, INK, 3)
        s.dot(678, y - 30, INK, 3)
    return s


def ledger(t, num):
    s = Sheet(700, 230)
    s.rect(40, 16, 620, 150, SAND, GREY, r=6)
    s.line(350, 16, 350, 166, GREY, 2)
    s.text(195, 46, t['inw'], GREY, size=15)
    s.text(195, 92, t['dim'], size=24, bold=True)
    s.text(195, 142, t['ex'] + ' 3', size=18)
    s.text(428, 46, t['ker'], GREY, size=15)
    s.text(428, 92, t['kn'], ORANGE, size=22, bold=True)
    s.text(428, 142, '1', ORANGE, size=18)
    s.text(505, 92, '+', size=24)
    s.text(505, 142, '+', size=18)
    s.text(580, 46, t['im'], GREY, size=15)
    s.text(580, 92, t['rk'], BLUE, size=22, bold=True)
    s.text(580, 142, '2', BLUE, size=18)
    s.rect(337, 74, 26, 26, SAND)
    s.text(350, 94, '=', size=24, bold=True)
    s.rect(337, 124, 26, 26, SAND)
    s.text(350, 143, '=', size=18, bold=True)
    s.text(350, 204, t['check'], size=16, italic=True)
    return s


PICTURES = [window, basis, bars, curve, queue, ledger]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
