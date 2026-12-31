"""The pictures of A2 7.1, drawn from the numbers of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import RIGHT, SPREAD, SWAP, TURN, times, use

BRASS = '#b58b45'
TEXT = {
    'en': dict(
        slip=['what', 'times what', 'by when'], soon='soon', store='order slip', copies='three copies, no beat', beats='two copies after a beat', sum='together',
        first='first slip', second='second slip', one='one slip with the product', start='start', both='both roads',
        arrow='the arrow', half='after two beats', nought='together: (0, 0)',
        names=['stand still', 'one beat', 'two beats', 'three beats'], back='each beat: one place on', short=['x¹⁰ + 3x', 'is the same order as', '−1 + 3x'], why='x² does what −1 does',
        turn='quarter turn', spread='dial 1 times 2, dial 2 times 3', order='(3 + 2x) · (1, 1)',
        beat='beat', swap='swap', old='old dials', new='swapped dials',
        road=[('Slip', 'x is one beat'), ('Rules', 'product, sum, one'), ('Module', 'recipes multiply'), ('Empty parcel', 'x² + 1 gives 0'), ('Which machine?', 'rooms are submodules'), ('Swapped dials', 'similar plates')],
        titles=['An order slip with the lines (1, 0), 3 + 2x and soon, and beside it three arrows to the right and two arrows upwards that lead to (3, 2)',
                'Two roads from (1, 0) to (0, 2): over (1, 1) with two slips, or straight with the slip 1 + 2x + x²',
                'The arrow (3, 2) and its half turn (−3, −2) lie opposite each other and cancel',
                'Four places on a ring, 1, x, −1 and −x, and the long slip x¹⁰ + 3x that becomes −1 + 3x',
                'The slip 3 + 2x for the arrow (1, 1) gives (1, 5) on the quarter turn and (7, 9) on the other machine',
                'A square of arrows: (3, 2) goes to (−2, 3) by a beat, and both are swapped to (2, 3) and (3, −2)',
                'The steps of the tale: slip, rules, module, empty parcel, which machine, swapped dials']),
    'vi': dict(
        slip=['cái gì', 'nhân với mấy', 'bao giờ lấy'], soon='càng sớm càng tốt', store='phiếu đặt hàng', copies='ba bản, không nhịp nào', beats='hai bản sau một nhịp', sum='cộng lại',
        first='phiếu thứ nhất', second='phiếu thứ hai', one='một phiếu ghi tích', start='bắt đầu', both='hai đường',
        arrow='mũi tên', half='sau hai nhịp', nought='cộng lại: (0, 0)',
        names=['đứng yên', 'một nhịp', 'hai nhịp', 'ba nhịp'], back='mỗi nhịp đi thêm một chỗ', short=['x¹⁰ + 3x', 'cũng là đơn hàng', '−1 + 3x'], why='x² làm việc của −1',
        turn='xoay một phần tư vòng', spread='mặt số 1 nhân 2, mặt số 2 nhân 3', order='(3 + 2x) · (1, 1)',
        beat='một nhịp', swap='đổi chỗ', old='mặt số cũ', new='mặt số đã đổi',
        road=[('Tờ phiếu', 'x là một nhịp'), ('Quy tắc', 'tích, tổng, số 1'), ('Môđun', 'nhân với công thức'), ('Gói hàng rỗng', 'x² + 1 cho vector 0'), ('Trên máy nào?', 'căn phòng: môđun con'), ('Lắp nhầm mặt số', 'biển đồng dạng')],
        titles=['Tờ phiếu ghi (1, 0), 3 + 2x và càng sớm càng tốt, bên cạnh là ba mũi tên sang phải và hai mũi tên lên trên dẫn tới (3, 2)',
                'Hai đường từ (1, 0) tới (0, 2): qua (1, 1) với hai phiếu, hoặc đi thẳng với phiếu 1 + 2x + x²',
                'Mũi tên (3, 2) và mũi tên sau nửa vòng (−3, −2) nằm ngược chiều, cộng lại là hết',
                'Bốn chỗ trên một vòng tròn, 1, x, −1 và −x, cùng phiếu dài x¹⁰ + 3x rút lại thành −1 + 3x',
                'Phiếu 3 + 2x cho mũi tên (1, 1): máy xoay giao (1, 5), máy kia giao (7, 9)',
                'Bốn mũi tên trên một hình vuông: một nhịp đưa (3, 2) tới (−2, 3), đổi chỗ thì thành (2, 3) và (3, −2)',
                'Các bước của truyện: tờ phiếu, quy tắc, môđun, gói hàng rỗng, trên máy nào, lắp nhầm mặt số']),
}


def pt(v):
    return f'({", ".join(str(x) for x in v)})'.replace('-', '−')


def slip(t, num):
    s = Sheet(700, 320)
    s.rect(20, 40, 236, 240, '#fbf3df', INK, r=6)
    s.text(138, 72, t['store'], size=17, bold=True)
    for k, words in enumerate(('(1, 0)', '3 + 2x', t['soon'])):
        s.text(36, 106 + 60 * k, t['slip'][k], GREY, at='start', size=14)
        s.text(138, 128 + 60 * k, words, size=18, bold=k < 2)
        s.line(36, 138 + 60 * k, 240, 138 + 60 * k, GREY, 1)
    p = s.plane(340, 262, 82, (0, 4), (0, 2), num=num)
    for k in range(3):
        s.arrow(*p(k, 0), *p(k + 1, 0), BLUE, 5, head=14)
    for k in range(2):
        s.arrow(*p(3, k), *p(3, k + 1), ORANGE, 5, head=14)
    s.arrow(*p(0, 0), *p(3, 2), INK, 3, dash='8 6', head=14)
    s.text(p(1.5, 0)[0], 304, t['copies'], BLUE, size=15, bold=True)
    s.text(p(2.55, 2)[0], p(0, 2)[1] - 50, t['beats'], ORANGE, size=15, bold=True)
    s.text(p(3, 2)[0] + 12, p(3, 2)[1] + 2, '(3, 2)', at='start', size=17, bold=True)
    s.text(p(1.2, 1.2)[0], p(1.2, 1.2)[1], t['sum'], size=15)
    return s


def roads(t, num):
    s = Sheet(700, 300)
    p = s.plane(350, 246, 84, (-3, 3), (0, 2), num=num, numbers=False)
    for k in range(-3, 4):
        s.text(p(k, 0)[0], 268, num(k), GREY, size=14)
    s.arrow(*p(0, 0), *p(1, 0), INK, 4.5, head=14)
    s.arrow(*p(0, 0), *p(1, 1), BLUE, 4.5, head=14)
    s.arrow(*p(0, 0), *p(0, 2), ORANGE, 4.5, head=14)
    s.arrow(p(1, 0)[0] + 10, p(1, 0)[1] - 6, p(1, 1)[0] + 10, p(1, 1)[1] + 10, BLUE, 2, dash='6 5')
    s.arrow(p(1, 1)[0], p(1, 1)[1] - 12, p(0, 2)[0] + 14, p(0, 2)[1] + 2, BLUE, 2, dash='6 5')
    s.path(f'M{p(1, 0)[0] - 20} 240C120 200 180 90 {p(0, 2)[0] - 20} {p(0, 2)[1]}', stroke=ORANGE, width=2, extra='stroke-dasharray="6 5"')
    s.poly([(p(0, 2)[0] - 8, p(0, 2)[1]), (p(0, 2)[0] - 22, p(0, 2)[1] - 6), (p(0, 2)[0] - 22, p(0, 2)[1] + 6)], fill=ORANGE)
    s.text(p(1, 0)[0] + 20, p(0, .5)[1] + 5, f"{t['first']}: 1 + x", BLUE, at='start', size=15, bold=True)
    s.text(p(1, 1.55)[0] - 24, p(0, 1.6)[1], f"{t['second']}: 1 + x", BLUE, at='start', size=15, bold=True)
    s.text(108, 110, t['one'], ORANGE, size=15, bold=True)
    s.text(108, 132, '1 + 2x + x²', ORANGE, size=16, bold=True)
    s.text(p(1, 0)[0] + 28, p(0, 0)[1] - 8, '(1, 0)', at='start', size=16, bold=True)
    s.text(p(1, 1)[0] + 20, p(1, 1)[1] + 5, '(1, 1)', at='start', size=16, bold=True)
    s.text(p(0, 2)[0] + 14, p(0, 2)[1] - 10, '(0, 2)', at='start', size=16, bold=True)
    return s


def parcel(t, num):
    s = Sheet(700, 330)
    p = s.plane(350, 166, 58, (-4, 4), (-2, 2), num=num)
    s.arrow(*p(0, 0), *p(3, 2), BLUE, 5, head=14)
    s.arrow(*p(0, 0), *p(-3, -2), ORANGE, 5, head=14)
    s.arc(*p(0, 0), 44, 34, 212, GREY, 2)
    s.dot(*p(0, 0), INK, 6)
    s.text(p(3, 2)[0] + 12, p(3, 2)[1] + 4, f"(3, 2), {t['arrow']}", BLUE, at='start', size=16, bold=True)
    s.text(p(-3, -2)[0] - 12, p(-3, -2)[1] + 4, pt((-3, -2)), ORANGE, at='end', size=16, bold=True)
    s.text(p(-3, -2)[0] - 12, p(-3, -2)[1] - 18, t['half'], ORANGE, at='end', size=16, bold=True)
    s.text(p(2.6, -1.4)[0], p(0, -1.4)[1], t['nought'], size=16, bold=True)
    return s


def ring(t, num):
    s = Sheet(700, 300)
    cx, cy, r = 210, 152, 92
    s.ring(cx, cy, r, colour=GREY, width=2, dash='')
    for (x, y), word, name, (dx, dy, at) in zip(((r, 0), (0, -r), (-r, 0), (0, r)), ('1', 'x', '−1', '−x'), t['names'], ((34, 5, 'start'), (34, -8, 'start'), (-34, 5, 'end'), (34, 18, 'start')), strict=True):
        s.dot(cx + x, cy + y, BLUE if word in ('1', '−1') else ORANGE, 24)
        s.text(cx + x, cy + y + 6, word, '#fff', size=18, bold=True)
        s.text(cx + x + dx, cy + y + dy, name, at=at, size=15)
    s.text(cx, cy - 4, 'x⁴ = 1', size=17, bold=True)
    s.rect(440, 48, 236, 204, SAND, INK, r=9)
    s.text(558, 92, t['short'][0], size=21, bold=True)
    s.text(558, 128, t['short'][1], GREY, size=15)
    s.text(558, 166, t['short'][2], BLUE, size=21, bold=True)
    s.line(462, 188, 654, 188, GREY, 1)
    s.text(558, 222, t['why'], size=16)
    return s


def machines(t, num):
    s = Sheet(700, 350)
    s.text(350, 24, t['order'], size=19, bold=True)
    for x0, m, name, xs in ((90, TURN, t['turn'], (0, 4)), (370, SPREAD, t['spread'], (0, 8))):
        p = s.plane(x0, 306, 25, xs, (0, 9), num=num)
        v, w = (1, 1), use(m, (1, 1))
        a = b = (0, 0)
        for _k in range(3):
            b = (a[0] + v[0], a[1] + v[1])
            s.arrow(*p(*a), *p(*b), BLUE, 3.5, head=9)
            a = b
        for _k in range(2):
            b = (a[0] + w[0], a[1] + w[1])
            s.arrow(*p(*a), *p(*b), ORANGE, 3.5, head=9)
            a = b
        assert a == times((3, 2), (1, 1), m)
        s.dot(*p(*a), INK, 5)
        s.text(p(*a)[0] + 12, p(*a)[1] + 5, pt(a), at='start', size=17, bold=True)
        s.text(x0 + 12 * xs[1] + 4, 344, name, size=15, bold=True)
    s.text(232, 190, '3 · (1, 1)', BLUE, at='start', size=15, bold=True)
    s.text(232, 214, f'2 · {pt(use(TURN, (1, 1)))}', ORANGE, at='start', size=15, bold=True)
    s.text(610, 190, '3 · (1, 1)', BLUE, at='start', size=15, bold=True)
    s.text(610, 214, f'2 · {pt(use(SPREAD, (1, 1)))}', ORANGE, at='start', size=15, bold=True)
    return s


def square(t, num):
    s = Sheet(700, 300)
    v = (3, 2)
    spots = [(190, 80, v), (510, 80, use(TURN, v)), (190, 230, use(SWAP, v)), (510, 230, use(SWAP, use(TURN, v)))]
    assert spots[3][2] == use(RIGHT, use(SWAP, v))
    for x, y, w in spots:
        s.rect(x - 58, y - 24, 116, 48, BRASS, INK, r=8, opacity=.25)
        s.text(x, y + 7, pt(w), size=19, bold=True)
    for y in (80, 230):
        s.arrow(256, y, 444, y, BLUE, 3)
        s.text(350, y - 12, t['beat'], BLUE, size=16, bold=True)
    for x in (190, 510):
        s.arrow(x, 110, x, 200, ORANGE, 3)
        s.text(x + 12, 160, t['swap'], ORANGE, at='start', size=16, bold=True)
    s.text(120, 86, t['old'], at='end', size=15)
    s.text(120, 236, t['new'], at='end', size=15)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


PICTURES = [slip, roads, parcel, ring, machines, square, road]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
