"""The seven pictures of D1 1.1: lamps with tickets, planks and posts, drawn from the numbers of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import ALICE, FIRST, HOOKS, LAMPS, LAST, OLIVER, STEP, swaps

LIGHT, WOOD = '#f3c64b', '#8a6a48'
TEXT = {
    'en': dict(
        empty='no lamp', lamps='lamps', numbers='numbers', twice='two tickets', under='5 is missing', left='Oliver: "eight"', right='Professor Abel: "eight"',
        alice='Alice', oliver='Oliver', swap=['1 and 3 change places', '2 and 3 change places', '3 and 4 change places'], old='plank', new='new number', take='take away 14',
        white='white planks', gap='gap', post='no gap', short='9 metres: 3 gaps, 4 posts', long='30 metres: 10 gaps, 11 posts',
        road=[('Pairs', 'no numbers needed'), ('Tickets 1 to n', 'pairs with numbers'), ('Swap tickets', 'one number for a set'),
              ('Planks a to b', 'b − a + 1'), ('Gaps and posts', 'one post is left')],
        titles=['Eight hooks in a row. Seven of them have a lamp and the last one is empty',
                'Seven lamps, and under each one a ticket with a number from 1 to 7. The eighth hook is empty',
                'Two rows of seven lamps. In the first row one lamp has the tickets 1 and 8. In the second row the numbers go from 4 to 6',
                'Four rows of four tickets. In each step two tickets change places, and at the end the order is 1, 2, 3, 4',
                'Planks with the numbers 15, 16, 17 and so on to 40, and below them the numbers 1, 2, 3 and so on to 26',
                'Two railings. An arrow goes from each gap to the post on its left, and the last post has no arrow',
                'Five steps: pairs, tickets, swaps, planks, gaps and posts']),
    'vi': dict(
        empty='không có đèn', lamps='đèn', numbers='số', twice='hai thẻ', under='thiếu thẻ 5', left='Oliver: "tám"', right='Giáo sư Abel: "tám"',
        alice='Alice', oliver='Oliver', swap=['1 và 3 đổi chỗ', '2 và 3 đổi chỗ', '3 và 4 đổi chỗ'], old='tấm ván', new='số mới', take='trừ đi 14',
        white='ván trắng', gap='khoảng', post='không có khoảng', short='9 mét: 3 khoảng, 4 cọc', long='30 mét: 10 khoảng, 11 cọc',
        road=[('Ghép đôi', 'chưa cần đến số'), ('Thẻ từ 1 đến n', 'ghép với các số'), ('Đổi chỗ thẻ', 'mỗi tập hợp một số'),
              ('Ván a đến ván b', 'b − a + 1'), ('Khoảng và cọc', 'thừa một cây cọc')],
        titles=['Tám cái móc thành một dãy. Bảy móc có đèn, móc cuối trống',
                'Bảy ngọn đèn, dưới mỗi ngọn là một thẻ mang số từ 1 đến 7. Móc thứ tám trống',
                'Hai dãy bảy ngọn đèn. Ở dãy đầu, một ngọn mang cả thẻ 1 và thẻ 8. Ở dãy sau, số đi từ 4 sang 6',
                'Bốn dãy, mỗi dãy bốn thẻ. Mỗi bước có hai thẻ đổi chỗ, cuối cùng thứ tự là 1, 2, 3, 4',
                'Những tấm ván mang số 15, 16, 17 cho đến 40, bên dưới là các số 1, 2, 3 cho đến 26',
                'Hai hàng lan can. Từ mỗi khoảng có mũi tên sang cây cọc bên trái, cây cọc cuối không có mũi tên',
                'Năm bước: ghép đôi, thẻ số, đổi chỗ thẻ, tấm ván, khoảng và cọc']),
}


def lamp(s, x, y, k=1.0):
    """A lamp whose ring is at (x, y)."""
    s.arc(x, y + 9 * k, 9 * k, 0, 180, INK, 2)
    s.rect(x - 12 * k, y + 9 * k, 24 * k, 7 * k, INK, r=2)
    s.rect(x - 10 * k, y + 16 * k, 20 * k, 26 * k, LIGHT, INK, 1.8, r=3)
    s.path(f'M{x} {y+37*k}c{-6*k} {-5*k} {-3*k} {-9*k} 0 {-15*k}c{3*k} {6*k} {6*k} {10*k} 0 {15*k}z', '#fff', ORANGE, 1.5)
    s.rect(x - 13 * k, y + 42 * k, 26 * k, 6 * k, INK, r=2)


def hook(s, x, y, colour=INK):
    s.path(f'M{x} {y-16}V{y+2}a7 7 0 0 0 7 -6', stroke=colour, width=3)


def ticket(s, x, y, words, colour=BLUE, w=30):
    s.rect(x - w / 2, y, w, 26, colour, r=4, opacity=.16)
    s.rect(x - w / 2, y, w, 26, stroke=colour, r=4)
    s.text(x, y + 19, words, bold=True)


def wall(t, tickets):
    s = Sheet(700, 190 if tickets else 170)
    s.rect(30, 22, 640, 14, WOOD, r=3)
    for i in range(HOOKS):
        x = 82 + i * (640 - 104) / (HOOKS - 1)
        hook(s, x, 52)
        if i < LAMPS:
            lamp(s, x, 48, 1.15)
            if tickets:
                s.line(x, 104, x, 126, GREY, 1.5)
                ticket(s, x, 126, str(i + 1))
        else:
            s.ring(x, 84, 30, 36, ORANGE, 2)
            s.text(x, 142, t['empty'], bold=True)
    return s


def wrong(t):
    s = Sheet(700, 330)
    for row, (title, numbers) in enumerate(((t['left'], [[1, 8], [2], [3], [4], [5], [6], [7]]), (t['right'], [[1], [2], [3], [4], [6], [7], [8]]))):
        y = 34 + row * 160
        s.text(30, y - 8, title, at='start', bold=True)
        for i, tickets in enumerate(numbers):
            x = 80 + i * 90
            lamp(s, x, y, .95)
            bad = len(tickets) == 2 or (row and i == 4)
            for j, n in enumerate(tickets):
                ticket(s, x + (j - (len(tickets) - 1) / 2) * 35, y + 60, str(n), ORANGE if bad else BLUE)
        if row:
            x = 80 + 3.5 * 90
            s.arrow(x, y + 112, x, y + 86, ORANGE, 2)
            s.text(x, y + 128, t['under'], bold=True)
        else:
            s.text(80, y + 106, t['twice'], bold=True)
    return s


def changes(t):
    steps = swaps(OLIVER, ALICE)
    s = Sheet(700, 370)
    s.text(150, 30, t['alice'], at='end', bold=True)
    for i, n in enumerate(ALICE):
        lamp(s, 210 + i * 80, 14, .9)
        ticket(s, 210 + i * 80, 66, str(n), GREY)
    for k, row in enumerate(steps):
        y = 128 + k * 62
        if k == 0:
            s.text(150, y + 19, t['oliver'], at='end', bold=True)
        moved = [i for i, n in enumerate(row) if k + 1 < len(steps) and steps[k + 1][i] != n]
        for i, n in enumerate(row):
            ticket(s, 210 + i * 80, y, str(n), ORANGE if i in moved else BLUE)
        if moved:
            a, b = (210 + i * 80 for i in moved)
            s.line(a, y + 28, b, y + 60, ORANGE, 1.8)
            s.line(b, y + 28, a, y + 60, ORANGE, 1.8)
            s.text(490, y + 50, t['swap'][k], at='start', size=15)
    return s


def planks(t):
    s = Sheet(700, 210)
    shown = [FIRST, FIRST + 1, FIRST + 2, FIRST + 3, None, LAST - 2, LAST - 1, LAST]
    s.text(118, 66, t['old'], at='end', bold=True)
    s.text(118, 168, t['new'], at='end', bold=True)
    for i, n in enumerate(shown):
        x = 140 + i * 68
        if n is None:
            for y in (62, 162):
                for d in (0, 12, 24):
                    s.dot(x + 18 + d, y, GREY, 3)
            continue
        s.rect(x, 20, 58, 84, '#fff' if n % 5 == 0 else '#d9b98c', WOOD, 2, r=3)
        s.text(x + 29, 68, str(n), bold=True, size=18)
        s.arrow(x + 29, 108, x + 29, 142, GREY, 2)
        ticket(s, x + 29, 148, str(n - FIRST + 1), w=42)
    s.text(140 + 4 * 68 + 30, 131, '− 14', bold=True)
    return s


def railing(t):
    s = Sheet(700, 270)
    for y, gaps, wide, words in ((80, 3, 330, t['short']), (210, 10, 640, t['long'])):
        s.text(30, y - 54, words, at='start', bold=True)
        w = wide / gaps
        s.line(30, y - 26, 30 + wide, y - 26, WOOD, 5)
        for i in range(gaps + 1):
            x = 30 + i * w
            last = i == gaps
            s.line(x, y - 34, x, y + 22, ORANGE if last else BLUE, 7)
            if not last:
                s.text(x + w / 2, y + 40, str(i + 1), size=15)
                s.arrow(x + w / 2, y + 2, x + 8, y + 2, BLUE, 2)
        if gaps == 3:
            s.text(30 + wide + 14, y + 8, t['post'], at='start', size=15, bold=True)
            s.text(30 + wide + 14, y - 16, f'{gaps} · {STEP} = 9 m', at='start', size=15)
    return s


def draw(lang, t, num):
    pictures = [wall(t, False), wall(t, True), wrong(t), changes(t), planks(t), railing(t)]
    road = Sheet(700, 220)
    road.road(t['road'])
    for i, s in enumerate([*pictures, road]):
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
