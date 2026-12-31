"""The pictures of D1 6.3, drawn from the paths with stones of any length and the quotients of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import SHARES, S, boards, children

LONG, FILL = '#a9c6e4', [SAND, '#a9c6e4', '#b9d3a8', '#e6c3d9']
TEXT = {
    'en': dict(
        parent='parent', new='a new stone of 1 metre', longer='the last stone 1 metre longer', unit='metres', one='metre', paths='paths', yesterday='the day before', today='today',
        zero='0 at two places', touch='0 only at 2', quarter='one quarter', mark='mark', joints='paths with a joint', of='2 of 4', stones='stones',
        road=[('All paths at once', 'how many stones?'), ('Two children', 'the rule'), ('Two keys, one lock', 'only the root 2'),
              ('Divide by 2ⁿ', 'one quarter each time'), ('The second row', 'n times the power'), ('Count again', '2816 stones')],
        titles=['A path of three metres, 1 and 2, and its two children 1, 2, 1 and 1, 3',
                'The paths of one, two and three metres with lines from each parent to its two children',
                'Two curves: x squared minus x minus 2 crosses the axis at minus 1 and 2, x squared minus 4x plus 4 touches it at 2',
                'A stair of the quotients one half, three quarters, 1, five quarters, three halves, seven quarters',
                'The four paths of three metres with the two metre marks inside. At each mark two of the four have a joint',
                'Six steps: all paths, two children, two keys, division by the power of 2, the second row, a second count']),
    'vi': dict(
        parent='mẹ', new='thêm viên mới dài 1 mét', longer='viên cuối dài thêm 1 mét', unit='mét', one='mét', paths='lối', yesterday='hôm trước', today='hôm nay',
        zero='bằng 0 ở hai chỗ', touch='chỉ bằng 0 ở số 2', quarter='một phần tư', mark='vạch', joints='số lối có mạch', of='2 trong 4', stones='viên',
        road=[('Mọi lối cùng lúc', 'hết bao nhiêu viên?'), ('Mỗi mẹ hai con', 'ra quy tắc'), ('Hai chìa như một', 'chỉ có nghiệm 2'),
              ('Chia cho 2ⁿ', 'mỗi lần một phần tư'), ('Dãy thứ hai', 'n nhân với lũy thừa'), ('Đếm lại', '2816 viên')],
        titles=['Một lối dài ba mét gồm viên 1 và viên 2, cùng hai con là 1, 2, 1 và 1, 3',
                'Các lối dài một, hai và ba mét, có nét nối mỗi mẹ với hai con',
                'Hai đường cong: x bình trừ x trừ 2 cắt trục ở âm 1 và 2, x bình trừ 4x cộng 4 chạm trục ở 2',
                'Cầu thang của các thương một phần hai, ba phần tư, 1, năm phần tư, ba phần hai, bảy phần tư',
                'Bốn lối dài ba mét với hai vạch chia mét ở giữa. Tại mỗi vạch có hai trong bốn lối có mạch',
                'Sáu chặng: mọi lối, mẹ và con, hai chìa khóa, chia cho lũy thừa của 2, dãy thứ hai, đếm lại']),
}


def path(s, x, y, stones, k, h, strong=False):
    """A path with its gate. With `strong` the last stone has a heavy frame."""
    s.line(x - 7, y - 4, x - 7, y + h + 4, INK, 4)
    for i, length in enumerate(stones):
        last = strong and i == len(stones) - 1
        s.rect(x, y, length * k - 2, h, FILL[length - 1], ORANGE if last else INK, 3 if last else 1.4, r=4)
        x += length * k


def family(t, num):
    s, k, mother = Sheet(700, 200), 50, (1, 2)
    path(s, 60, 88, mother, k, 32)
    s.text(60 + 1.5 * k, 150, t['parent'])
    for child, y, word in zip(children(mother), (36, 132), (t['new'], t['longer']), strict=True):
        s.arrow(224, 104, 304, y + 16, GREY)
        path(s, 330, y, child, k, 32, strong=True)
        s.text(330 + 2 * k, y + 54, word, size=15)
    return s


def tree(t, num):
    s, k = Sheet(700, 268), 40
    places, x = {}, (50, 230, 460)
    for n in range(1, 4):
        group = [()] if n == 0 else ([(1,)] if n == 1 else [c for p in places[n - 1] for c in children(p)])
        gap = 208 / len(group)
        places[n] = {p: 40 + gap * (i + .5) for i, p in enumerate(group)}
        s.text(x[n - 1] + n * k / 2, 24, f"{n} {t['one'] if n == 1 else t['unit']}", bold=True, size=15)
    for n in (1, 2):
        for p, y in places[n].items():
            for c in children(p):
                s.line(x[n - 1] + n * k + 6, y, x[n] - 16, places[n + 1][c], GREY, 2)
    for n in range(1, 4):
        assert sorted(places[n]) == sorted(boards(n))
        for p, y in places[n].items():
            path(s, x[n - 1], y - 14, p, k, 28)
    return s


def touching(t, num):
    s = Sheet(700, 290)
    for left, f, roots, name, word, head in ((40, lambda v: v * v - v - 2, (-1, 2), 'x² − x − 2', t['zero'], t['yesterday']),
                                             (390, lambda v: v * v - 4 * v + 4, (2,), 'x² − 4x + 4', t['touch'], t['today'])):
        def at(v, w, left=left):
            return left + 74 + v * 46, 176 - w * 22

        s.line(left, at(0, 0)[1], left + 270, at(0, 0)[1], INK, 2)
        low, high = (-1.6, 3.35) if len(roots) == 2 else (-.35, 4.1)
        points = [at(low + i * (high - low) / 60, f(low + i * (high - low) / 60)) for i in range(61)]
        s.curve([p for p in points if p[1] > 44], BLUE, 3)
        for r in roots:
            s.dot(*at(r, 0), ORANGE, 7)
            s.text(at(r, 0)[0] - (14 if r < 0 else 0), at(0, 0)[1] + 28, num(r), size=17, bold=True)
        s.text(left + 135, 24, f'{head}: {name}', bold=True)
        s.text(left + 135, 272, word)
    return s


def stair(t, num):
    s, k, floor, w = Sheet(700, 270), 104, 224, 86
    s.line(40, floor, 660, floor, INK, 2)
    for n in range(1, 7):
        x, h = 60 + (n - 1) * 98, float(SHARES[n]) * k
        for q in range(n + 1):
            s.rect(x, floor - (q + 1) * k / 4, w, k / 4, LONG if q < n else '#f7d9bf', INK if q < n else ORANGE, 1.2 if q < n else 2.5)
        s.text(x + w / 2, floor - h - 10, f'{S[n]}/{2**n}', size=17, bold=True)
        s.text(x + w / 2, floor + 24, f"{n} {t['one'] if n == 1 else t['unit']}", size=15)
    s.rect(50, 20, 30, 18, '#f7d9bf', ORANGE, 2.5)
    s.text(90, 35, t['quarter'], at='start')
    return s


def joints(t, num):
    s, k, x = Sheet(700, 270), 96, 200
    group = sorted(boards(3), key=lambda p: (-len(p), p))
    for m in (1, 2):
        s.line(x + m * k - 1, 36, x + m * k - 1, 206, GREY, 2, '6 5')
        s.text(x + m * k, 26, f"{t['mark']} {m}", size=15)
        with_joint = [p for p in group if m in (p[0], sum(p[:2])) and m < 3]
        assert len(with_joint) == 2
        s.text(x + m * k, 236, t['of'], bold=True)
    s.text(x - 20, 236, t['joints'] + ':', at='end')
    for i, p in enumerate(group):
        y = 48 + i * 40
        path(s, x, y, p, k, 28)
        s.text(x + 3 * k + 22, y + 20, f"{len(p)} {t['stones']}" if len(p) > 1 or t['stones'] == 'viên' else '1 stone', at='start', size=15)
        for m in {p[0], sum(p[:2])} - {3}:
            s.dot(x + m * k - 1, y + 14, ORANGE, 7)
    return s


def the_road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, picture in enumerate((family, tree, touching, stair, joints, the_road)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
