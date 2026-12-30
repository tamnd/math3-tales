"""The seven pictures of A1 4.6, drawn from the numbers in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import CORNER, HOUSE, PICNIC, SOUND, WAYS, split

TEXT = {
    'en': dict(
        roads=['East-and-West', 'North-and-South'], village=['the village', 'of both'], picnic='picnic', sets=['union', 'sum', 'intersection'], kinds=['no subspace', 'subspace', 'subspace'],
        floor='floor: z = 0', wall='wall: y = 0', board='skirting board', ways=['first way', 'second way'], on=['from the floor', 'from the wall'], street='street (1, 0)', lean='leaning street (1, 1)',
        two='twice (1, 0)', one='once (1, 1)', speakers=['left', 'right'], parts=['what is heard', 'the same', 'opposite'],
        road=[('Union', 'a sum can be outside'), ('Sum', 'smallest with both'), ('Intersection', 'all equations at once'),
              ('Only 0 shared', 'one address'), ('Three parts', 'test against the sum'), ('Same, opposite', 'split and put together')],
        titles=['Two crossing roads and a place away from both, reached by two steps east and three north', 'A cross, a full plane and a single point',
                'A floor and a wall that meet in a line', 'Two drawings of a room with two different ways to the same point', 'A leaning grid with a path of two steps along and one step up',
                'Three pairs of bars: 5 and 1 is 3 and 3 plus 2 and minus 2', 'Six steps from the union to the splitting']),
    'vi': dict(
        roads=['Đông Tây', 'Nam Bắc'], village=['làng chung', 'của hai nước'], picnic='dã ngoại', sets=['hợp', 'tổng', 'giao'], kinds=['không phải không gian con', 'không gian con', 'không gian con'],
        floor='sàn: z = 0', wall='tường: y = 0', board='chân tường', ways=['cách thứ nhất', 'cách thứ hai'], on=['của sàn', 'của tường'], street='phố (1; 0)', lean='phố nghiêng (1; 1)',
        two='hai lần (1; 0)', one='một lần (1; 1)', speakers=['trái', 'phải'], parts=['tiếng nghe được', 'giống nhau', 'đối nhau'],
        road=[('Hợp', 'cộng thì ra ngoài'), ('Tổng', 'nhỏ nhất chứa cả hai'), ('Giao', 'mọi phương trình'),
              ('Chỉ chung vector 0', 'một địa chỉ'), ('Ba phần', 'so với tổng hai phần kia'), ('Giống và đối', 'tách rồi ghép lại')],
        titles=['Hai con đường cắt nhau và một chỗ ở ngoài cả hai, cách hai bước về phía đông và ba bước lên phía bắc', 'Một chữ thập, một mặt phẳng tô kín và một điểm',
                'Sàn và tường gặp nhau theo một đường thẳng', 'Hai hình vẽ căn phòng với hai lối đi khác nhau đến cùng một điểm', 'Tấm lưới nghiêng với lối đi hai bước ngang và một bước nghiêng',
                'Ba cặp cột: 5 và 1 bằng 3 và 3 cộng với 2 và trừ 2', 'Sáu bước từ hợp đến phép tách']),
}


def row(num, v):
    return '(' + ('; ' if num(.5) == '0,5' else ', ').join(num(x) for x in v) + ')'


def picnic(t, num):
    s, u = Sheet(700, 380), 62
    x0, y0 = 250, 296

    def at(x, y):
        return x0 + u * x, y0 - u * y

    s.rect(0, 0, 700, 380, '#e6efd9', r=0)
    s.line(*at(-4, 0), *at(7, 0), '#e8d8b0', 26)
    s.line(*at(0, -1.3), *at(0, 4.7), '#cdd9ea', 26)
    s.text(at(4.7, 0)[0], y0 + 36, t['roads'][0], bold=True)
    s.text(x0 - 24, 26, t['roads'][1], at='end', bold=True)
    s.arrow(*at(0, 0), *at(PICNIC[0], 0), ORANGE, 4.5, head=14)
    s.arrow(*at(0, 0), *at(0, PICNIC[1]), BLUE, 4.5, head=14)
    s.line(*at(PICNIC[0], 0), *at(*PICNIC), BLUE, 2, '6 5')
    s.line(*at(0, PICNIC[1]), *at(*PICNIC), ORANGE, 2, '6 5')
    s.arrow(*at(0, 0), *at(1.97, 2.955), INK, 4, head=14)
    s.dot(*at(0, 0), INK, 8)
    s.text(x0 - 24, y0 + 34, t['village'][0], at='end', size=15)
    s.text(x0 - 24, y0 + 53, t['village'][1], at='end', size=15)
    x, y = at(*PICNIC)
    for i in range(4):
        for j in range(4):
            s.rect(x + 8 + 11 * i, y - 40 + 11 * j, 11, 11, '#d9534f' if (i + j) % 2 else '#fff', r=0)
    s.rect(x + 8, y - 40, 44, 44, stroke=INK, r=0)
    s.text(x + 66, y - 20, f"{t['picnic']} {row(num, PICNIC)}", at='start', bold=True)
    s.text(at(1, 0)[0], y0 - 18, row(num, (2, 0)), size=15, bold=True)
    s.text(x0 - 18, at(0, 1.6)[1], row(num, (0, 3)), size=15, at='end', bold=True)
    return s


def three_sets(t, num):
    s = Sheet(700, 270)
    for k in range(3):
        x, y = 120 + 230 * k, 134
        s.rect(x - 90, y - 90, 180, 180, BLUE if k == 1 else '#ffffff', GREY, 1.5, 4, .28 if k == 1 else 1)
        for a, b in ((90, 0), (0, 90)):
            s.line(x - a, y - b, x + a, y + b, BLUE if k == 0 else GREY, 7 if k == 0 else 1.5, None if k == 0 else '4 4')
        if k == 2:
            s.dot(x, y, BLUE, 9)
        s.text(x, 28, t['sets'][k], bold=True)
        s.text(x, 254, t['kinds'][k], size=15)
    return s


def room(s, x0, y0, u, wide=3.0, deep=3.0, high=3.3, lean=(.4, .42)):
    """x runs along the skirting board to the right, y comes to the front, z goes up"""
    def at(x, y, z):
        return x0 + u * (x - lean[0] * y), y0 + u * (lean[1] * y - z)
    s.poly([at(0, 0, 0), at(wide, 0, 0), at(wide, deep, 0), at(0, deep, 0)], ORANGE, GREY, 1.5, opacity=.2)
    s.poly([at(0, 0, 0), at(wide, 0, 0), at(wide, 0, high), at(0, 0, high)], BLUE, GREY, 1.5, opacity=.16)
    s.line(*at(0, 0, 0), *at(wide, 0, 0), INK, 5)
    return at


def corner(t, num):
    s = Sheet(700, 330)
    at = room(s, 200, 198, 58, 6, 4, 3)
    s.text(*at(3, 0, 1.6), t['wall'], bold=True)
    s.text(*at(3, 2.4, 0), t['floor'], bold=True)
    s.text(at(3, 0, 0)[0], at(3, 0, 0)[1] - 10, t['board'], size=15)
    x, y = at(0, 0, 0)
    s.dot(x, y, INK, 6)
    s.text(x - 12, y - 4, row(num, (0, 0, 0)), at='end', size=15)
    s.arrow(*at(6.05, 0, 0), *at(6.6, 0, 0), INK, 2)
    s.text(at(6.7, 0, 0)[0], y + 5, 'x', at='start', italic=True)
    s.arrow(*at(0, 4.05, 0), *at(0, 4.6, 0), INK, 2)
    s.text(at(0, 4.6, 0)[0] - 10, at(0, 4.6, 0)[1] + 4, 'y', at='end', italic=True)
    s.arrow(*at(0, 0, 3.03), *at(0, 0, 3.3), INK, 2)
    s.text(x - 12, at(0, 0, 3.2)[1] + 4, 'z', at='end', italic=True)
    return s


def two_ways(t, num):
    s = Sheet(700, 370)
    for k, (f, w) in enumerate(WAYS):
        at = room(s, 142 + 350 * k, 212, 50, 3.6, 3, 3.3, (.78, .5))
        s.text(175 + 350 * k, 26, t['ways'][k], bold=True)
        s.arrow(*at(0, 0, 0), *at(*f), ORANGE, 5, head=15)
        s.arrow(*at(*f), *at(*HOUSE), BLUE, 5, head=15)
        s.dot(*at(*HOUSE), INK, 8)
        s.line(*at(*f), *at(1 - f[0], 2, 0), GREY, 2, '5 5')
        s.text(at(.5, 2, 0)[0], at(0, 2, 0)[1] + 19, row(num, (1, 0, 0)), size=14)
        s.text(at(*HOUSE)[0] - 14, at(*HOUSE)[1] - 6, row(num, HOUSE), at='end', bold=True, size=16)
        s.dot(*at(0, 0, 0), INK, 6)
        for i, (v, colour) in enumerate(((f, ORANGE), (w, BLUE))):
            y = 322 + 25 * i
            s.line(50 + 350 * k, y - 5, 80 + 350 * k, y - 5, colour, 6)
            s.text(90 + 350 * k, y, f"{t['on'][i]} {row(num, v)}", at='start', size=16)
    return s


def leaning(t, num):
    s, u = Sheet(700, 330), 78
    x0, y0 = 220, 236

    def at(a, b):
        return x0 + u * (a + b), y0 - u * b

    s.add('<clipPath id="c"><rect x="10" y="10" width="680" height="310"/></clipPath><g clip-path="url(#c)">')
    for k in range(-9, 10):
        s.line(*at(k, -4), *at(k, 5), '#f0c79c' if k else ORANGE, 1.5 if k else 3)
        s.line(*at(-9, k), *at(12, k), '#b5cde8' if k else BLUE, 1.5 if k else 3)
    s.add('</g>')
    b = CORNER[1]
    a = CORNER[0] - b
    s.arrow(x0, y0, *at(a, 0), BLUE, 5.5, head=16)
    s.arrow(*at(a, 0), *at(a, b), ORANGE, 5.5, head=16)
    s.dot(x0, y0, INK, 7)
    s.dot(*at(a, b), INK, 7)
    for x, y, words, where, bold in ((at(a, b)[0] + 14, at(a, b)[1] - 12, row(num, CORNER), 'start', True), (at(1, 0)[0], y0 + 26, t['two'], 'middle', False), (at(2, .5)[0] + 16, at(2, .5)[1] + 8, t['one'], 'start', False),
                                     (668, y0 + 26, t['street'], 'end', True), (at(0, 2.45)[0] - 14, at(0, 2.45)[1], t['lean'], 'end', True)):
        wide = 8.8 * len(words) + 8
        s.rect(x - 4 - {'start': 0, 'middle': wide / 2 - 4, 'end': wide - 8}[where], y - 17, wide, 23, '#ffffff', opacity=.92)
        s.text(x, y, words, at=where, size=16, bold=bold)
    return s


def speakers(t, num):
    s, u = Sheet(700, 320), 30
    same, other = split(SOUND)
    for k, v in enumerate((SOUND, same, other)):
        x, y0 = 60 + 230 * k, 206
        s.text(x + 60, 26, t['parts'][k], bold=True)
        for j in range(2):
            n = int(v[j])
            left = x + 68 * j
            s.rect(left, y0 - u * max(n, 0), 52, u * abs(n), (INK, BLUE, ORANGE)[k], r=2, opacity=.75)
            s.text(left + 26, y0 - u * n - 8 if n > 0 else y0 - u * n + 20, num(n), bold=True, size=18)
            s.text(left + 26, 306, t['speakers'][j], size=15)
        s.line(x - 14, y0, x + 134, y0, INK, 1.5)
        if k < 2:
            s.text(x + 178, 150, '=+'[k], size=32, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = [picnic, three_sets, corner, two_ways, leaning, speakers, road]
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
