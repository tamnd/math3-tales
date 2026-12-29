"""The seven pictures of A1 4.7, drawn from the numbers in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BOTH, FIRST, GOT, GROUPS, SECOND, SPOT, ask

TEXT = {
    'en': dict(
        cakes=['with fractions', 'with whole numbers'], half='½ + ½ = 1', none='? + ? = 1', on='on', off='off', press='press', leave='leave', sums='and the sum',
        lines='the three lines through 0', even='even word', odd='odd word', smudge='one smudge', place='place', got='received', group='group', answer=['odd', 'even'], here='1 + 4 = 5', check='for checking',
        comes='comes along', stays='stays behind', bring=['linear combination', 'span', 'subspace', 'C(A) and N(A)', 'direct sum'], leave_list=['length', 'angle', 'between', 'halves', 'infinitely many vectors'],
        road=[('Field', 'the four operations'), ('Two numbers', '1 + 1 = 0'), ('n switches', '2ⁿ vectors'),
              ('Even words', 'notice an error'), ('Three groups', 'find the place'), ('The border', 'no length, no angle')],
        titles=['Two children with a cake cut into halves, and two children with a whole cake that only one has', 'Three boxes with four switches each: the third is the sum of the first two',
                'Four points at the corners of a square and three lines through zero', 'A cube whose corners are the words of three digits, with the four even words in blue',
                'Seven digits, and three rows that show which of them each group looks at', 'Two lists with a border between them', 'Six steps from the field to the border']),
    'vi': dict(
        cakes=['có phân số', 'chỉ có số nguyên'], half='½ + ½ = 1', none='? + ? = 1', on='bật', off='tắt', press='bấm', leave='để yên', sums='và tổng',
        lines='ba đường thẳng qua 0', even='từ chẵn', odd='từ lẻ', smudge='một vết nhòe', place='chỗ', got='nhận được', group='nhóm', answer=['lẻ', 'chẵn'], here='1 + 4 = 5', check='để kiểm tra',
        comes='đi theo được', stays='phải ở lại', bring=['tổ hợp tuyến tính', 'không gian sinh', 'không gian con', 'C(A) và N(A)', 'tổng trực tiếp'], leave_list=['độ dài', 'góc', 'ở giữa', 'một nửa', 'vô số vector'],
        road=[('Trường', 'cộng trừ nhân chia'), ('Hai con số', '1 + 1 = 0'), ('n công tắc', '2ⁿ vector'),
              ('Từ chẵn', 'nhận ra có lỗi'), ('Ba nhóm', 'tìm ra chỗ sai'), ('Biên giới', 'không độ dài, góc')],
        titles=['Hai đứa trẻ với cái bánh cắt đôi, và hai đứa trẻ với cái bánh nguyên mà chỉ một đứa có', 'Ba chiếc hộp, mỗi hộp bốn công tắc: hộp thứ ba là tổng của hai hộp đầu',
                'Bốn điểm ở góc hình vuông và ba đường thẳng qua điểm không', 'Khối lập phương có các đỉnh là những từ ba chữ số, bốn từ chẵn màu xanh',
                'Bảy chữ số, và ba hàng cho biết mỗi nhóm xem những chữ số nào', 'Hai danh sách với đường biên giới ở giữa', 'Sáu bước từ trường số đến biên giới']),
}


def piece(s, x, y, whole):
    s.add(f'<ellipse cx="{x}" cy="{y + 14}" rx="46" ry="17" fill="#fff" stroke="{GREY}"/>')
    if whole:
        s.path(f'M{x - 34} {y - 20}v26a34 12 0 0 0 68 0v-26a34 12 0 0 1 -68 0z', '#d9a066', INK, 1.5)
        s.add(f'<ellipse cx="{x}" cy="{y - 20}" rx="34" ry="12" fill="#f7e3e0" stroke="{INK}" stroke-width="1.5"/>')
    else:
        s.path(f'M{x - 34} {y - 14}v24a34 12 0 0 0 68 0v-24z', '#d9a066', INK, 1.5)
        s.path(f'M{x - 34} {y - 14}a34 12 0 0 0 68 0z', '#f7e3e0', INK, 1.5)


def cake(t, num):
    s = Sheet(700, 290)
    for k in range(2):
        x = 175 + 350 * k
        s.text(x, 28, t['cakes'][k], bold=True)
        s.add(kit.person('oliver', x - 116, 214, 1.05, 1))
        s.add(kit.person('alice', x + 116, 214, 1.05, -1))
        for side in (-1, 1):
            if k and side == 1:
                s.add(f'<ellipse cx="{x + 48}" cy="180" rx="38" ry="14" fill="#fff" stroke="{GREY}"/>')
            else:
                piece(s, x + 48 * side, 166, k)
        s.text(x, 268, t[('half', 'none')[k]], size=19, bold=True)
    s.line(350, 20, 350, 270, PALE, 2)
    return s


def boxes(t, num):
    s = Sheet(700, 230)
    for k, v in enumerate((FIRST, SECOND, BOTH)):
        x = 14 + 242 * k
        s.rect(x, 50, 190, 118, '#d9d3c4', INK, 2, 8)
        for j, d in enumerate(v):
            left = x + 11 + 43 * j
            s.rect(left, 66, 38, 58, '#fff', INK, 1.5, 5)
            s.rect(left + 6, 72 if d else 96, 26, 22, ORANGE if d else GREY, r=3)
            s.text(left + 19, 154, num(d), bold=True, size=20)
        if k < 2:
            s.text(x + 216, 118, '+='[k], size=30, bold=True)
    s.text(109, 32, f"1 = {t['on']}, 0 = {t['off']}", size=15)
    s.text(351, 32, f"1 = {t['press']}, 0 = {t['leave']}", size=15)
    s.text(593, 32, t['sums'], size=15)
    s.line(14 + 484 + 11 + 86, 196, 14 + 484 + 11 + 124, 196, INK, 2)
    s.text(14 + 484 + 11 + 105, 218, '1 + 1 = 0', bold=True, size=16)
    return s


def four_points(t, num):
    s, u = Sheet(700, 310), 170
    x0, y0 = 120, 244
    sep = '; ' if num(.5) == '0,5' else ', '
    ends = (((1, 0), BLUE), ((0, 1), ORANGE), ((1, 1), '#4d8c57'))
    for (x, y), colour in ends:
        s.line(x0, y0, x0 + u * x, y0 - u * y, colour, 3, '2 7')
    for x, y, dx, dy in ((0, 0, -16, 26), (1, 0, 20, 26), (0, 1, -20, -16), (1, 1, 20, -16)):
        s.dot(x0 + u * x, y0 - u * y, INK, 9)
        s.text(x0 + u * x + dx, y0 - u * y + dy, f'({x}{sep}{y})', bold=True)
    s.text(400, 86, t['lines'], at='start', bold=True)
    for k, ((x, y), colour) in enumerate(ends):
        line = 124 + 38 * k
        s.line(410, line - 5, 456, line - 5, colour, 3, '2 7')
        s.dot(410, line - 5, INK, 7)
        s.dot(456, line - 5, INK, 7)
        s.text(478, line, f'(0{sep}0), ({x}{sep}{y})' if sep == ', ' else f'(0; 0) và ({x}; {y})', at='start')
    return s


def cube(t, num):
    s, u = Sheet(700, 340), 170

    def at(w):
        return 90 + u * w[0] + 74 * w[1], 280 - u * w[2] - 60 * w[1]

    words = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
    for w in words:
        for j in range(3):
            if not w[j]:
                s.line(*at(w), *at(tuple(1 if i == j else d for i, d in enumerate(w))), GREY, 2)
    s.arrow(at((1, 1, 0))[0], at((1, 1, 0))[1] - 26, at((1, 1, 1))[0], at((1, 1, 1))[1] + 26, ORANGE, 4, head=14)
    for w in words:
        x, y = at(w)
        s.rect(x - 28, y - 17, 56, 34, '#cfe0f3' if sum(w) % 2 == 0 else '#ffffff', BLUE if sum(w) % 2 == 0 else GREY, 2, 6)
        s.text(x, y + 6, ''.join(map(str, w)), bold=True, size=18)
    s.rect(440, 110, 30, 20, '#cfe0f3', BLUE, 2, 4)
    s.text(484, 126, t['even'], at='start')
    s.rect(440, 150, 30, 20, '#ffffff', GREY, 2, 4)
    s.text(484, 166, t['odd'], at='start')
    s.arrow(438, 200, 472, 200, ORANGE, 4, head=12)
    s.text(484, 206, t['smudge'], at='start')
    return s


def seven(t, num):
    s = Sheet(700, 330)
    left, step = 170, 58
    s.rect(left + step * (SPOT - 1) - 3, 12, step - 2, 284, ORANGE, r=6, opacity=.13)
    s.text(150, 38, t['place'], at='end')
    s.text(150, 84, t['got'], at='end', bold=True)
    for p, d in enumerate(GOT, 1):
        x = left + step * (p - 1)
        s.text(x + 25, 38, num(p), size=16)
        s.cell(x, 56, 50, 42, num(d), ORANGE if p == SPOT else SAND, .6 if p == SPOT else 1, bold=True)
        if p in (1, 2, 4):
            s.dot(x + 25, 112, INK, 4)
    s.dot(left + step * 7 + 14, 73, INK, 4)
    s.text(left + step * 7 + 24, 78, t['check'], at='start', size=14)
    for k, (group, answer) in enumerate(zip(GROUPS, ask(GOT), strict=True)):
        y = 130 + 54 * k
        s.text(150, y + 27, f"{t['group']} {group[0]}", at='end')
        for p in range(1, 8):
            x = left + step * (p - 1)
            if p in group:
                s.cell(x, y, 50, 42, num(GOT[p - 1]), BLUE, .22, bold=True)
            else:
                s.rect(x, y, 50, 42, stroke=PALE, r=4)
        s.text(left + step * 7 + 10, y + 27, f"{t['answer'][1 - answer]}: {answer}", at='start', bold=bool(answer))
    s.text(left + step * 4 + 25, 318, t['here'], bold=True, size=18)
    return s


def border(t, num):
    s = Sheet(700, 290)
    for k, (head, items) in enumerate(((t['comes'], t['bring']), (t['stays'], t['leave_list']))):
        x = 30 + 350 * k
        s.rect(x, 14, 290, 258, BLUE if k == 0 else '#e6e2d8', r=10, opacity=.12 if k == 0 else 1)
        s.text(x + 145, 44, head, bold=True, size=18)
        for i, words in enumerate(items):
            y = 84 + 40 * i
            if k == 0:
                s.path(f'M{x + 26} {y - 6}l7 7l13 -15', stroke=BLUE, width=3.5)
            else:
                s.line(x + 28, y - 12, x + 42, y + 2, ORANGE, 3.5)
                s.line(x + 42, y - 12, x + 28, y + 2, ORANGE, 3.5)
            s.text(x + 60, y, words, at='start')
    for y in range(18, 270, 36):
        s.rect(346, y, 8, 20, INK if y % 72 == 18 else '#d9534f', r=1)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = [cake, boxes, four_points, cube, seven, border, road]
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
