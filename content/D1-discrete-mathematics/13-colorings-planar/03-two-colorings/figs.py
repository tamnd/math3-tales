"""The pictures of D1 13.3: nine islands with two paints, and the odd ring that a new bridge closes."""
from math import cos, pi, sin

import kit
from sheet import INK, ORANGE, Sheet, both
from sums import BRIDGES, FAR, ISLANDS, NEW, ODD, PAINT, bucket, chart, painter, ring, spot

TEXT = {
    'en': dict(
        cafe='café', six='6 islands: it closes', five='5 islands: it does not', meet='the ways meet', new='new bridge', yes='all bridges in order', no='one bad bridge',
        paint='a two-colouring', odd='an odd ring', start='Paint by the distance', check='Look at each bridge',
        road=[('Two buckets', 'each step is forced'), ('Even or odd', 'the distance decides'), ('Rings', 'even good, odd bad'), ('A bad bridge', 'two equal ways back'), ('2k + 1', 'always an odd ring'), ('Two answers', 'both can be checked')],
        titles=['A map of nine islands with ten bridges, marked by letters. Island A has a café. The painter stands beside it with a red and a white bucket',
                'The nine islands with the numbers of bridges from A. A, F, G, N and M are red. C, E, K and L are white',
                'A ring of six islands, red and white in turn. A ring of five, whose last island has a question mark between a white and a red one',
                'The map with a new bridge from K to L. The shortest ways from K and from L to E and the new bridge are thick and form a ring of five islands',
                'Two results. On the left a map with red and white dots, where each bridge is in order. On the right a line with two white ends that closes a ring with two equal ways to one dot',
                'Six boxes: two buckets, even or odd distance, rings, a bad bridge, the number 2k plus 1, two answers']),
    'vi': dict(
        cafe='quán cà phê', six='6 đảo: khép được', five='5 đảo: không khép được', meet='hai đường gặp nhau', new='cầu mới', yes='mọi cây cầu đều ổn', no='có một cây cầu phạm quy tắc',
        paint='tô được bằng hai màu', odd='có vòng lẻ', start='Sơn theo khoảng cách', check='Xem từng cây cầu',
        road=[('Hai thùng sơn', 'bước nào cũng bắt buộc'), ('Chẵn hay lẻ', 'do khoảng cách'), ('Các vòng', 'chẵn thì được, lẻ thì không'), ('Cầu phạm quy tắc', 'hai đường về bằng nhau'), ('2k + 1', 'luôn là vòng lẻ'), ('Hai câu trả lời', 'đều kiểm tra được')],
        titles=['Bản đồ chín hòn đảo có mười cây cầu, mỗi đảo một chữ cái. Đảo A có quán cà phê. Bác thợ sơn đứng cạnh với một thùng đỏ và một thùng trắng',
                'Chín hòn đảo có ghi số cây cầu tính từ A. A, F, G, N và M màu đỏ. C, E, K và L màu trắng',
                'Một vòng sáu đảo, đỏ trắng xen nhau. Một vòng năm đảo, đảo cuối có dấu hỏi, đứng giữa một đảo trắng và một đảo đỏ',
                'Bản đồ có thêm cầu mới từ K sang L. Đường ngắn nhất từ K và từ L đến E cùng cây cầu mới được kẻ đậm, làm thành một vòng năm đảo',
                'Hai kết quả. Bên trái là bản đồ đỏ trắng, cây cầu nào cũng ổn. Bên phải là một cạnh có hai đầu cùng trắng, khép thành vòng với hai đường bằng nhau về một chấm',
                'Sáu ô: hai thùng sơn, khoảng cách chẵn hay lẻ, các vòng, cây cầu phạm quy tắc, số 2k cộng 1, hai câu trả lời']),
}

PLACES = dict(A=(60, 150), C=(170, 60), E=(170, 240), F=(270, 150), N=(490, 48), G=(400, 250), K=(390, 150), L=(530, 150), M=(322, 202))



def island(x, dx, dy=0):
    return {d: (dx + x * a, dy + x * b) for d, (a, b) in PLACES.items()}


def wheel(x, y, r, n):
    return {i: (x + r * sin(2 * pi * i / n), y - r * cos(2 * pi * i / n)) for i in range(n)}


def beside(s, at, words, dx=0, dy=-25, size=15, **more):
    for d, (x, y) in at.items():
        s.text(x + dx, y + dy, words[d], size=size, **more)


def scene(lang, t):
    s = Sheet(700, 310)
    s.rect(0, 0, 700, 310, '#e8f1f8')
    at = island(.88, 128, 14)
    for x, y in at.values():
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="36" ry="25" fill="#e9dfc4" stroke="#b9a77c" stroke-width="1.5"/>')
    chart(s, at, BRIDGES, lang, None, 16, {d: d for d in ISLANDS}, 4, '#8a6a42')
    x, y = at['A']
    s.text(x + 20, y - 32, t['cafe'], at='end', bold=True)
    s.rect(6, 172, 122, 132, '#e9dfc4', '#b9a77c', 1.5, r=30)
    s.add(painter(64, 296, .92, 1, 60))
    bucket(s, 26, 296, 1, lang, .8)
    bucket(s, 104, 296, 2, lang, .8)
    s.add(kit.person('alice', 634, 298, .9, -1, 14), kit.person('oliver', 678, 298, .9, -1, -50))
    s.save('01', lang, t['titles'][0])


def draw(lang, t, num):
    scene(lang, t)

    s = Sheet(700, 310)
    at = island(1.05, 40, -4)
    chart(s, at, BRIDGES, lang, PAINT, 19)
    for d, (x, y) in at.items():
        low = d in 'EG'
        side = {'K': (0, -28), 'M': (44, 6), 'N': (44, 6), 'L': (44, 6)}.get(d, (0, 42 if low else -28))
        s.text(x + side[0], y + side[1], f'{d}: {FAR[d]}', bold=True)
    s.save('02', lang, t['titles'][1])

    s = Sheet(700, 290)
    for x, n, words in ((180, 6, t['six']), (520, 5, t['five'])):
        at = wheel(x, 130, 90, n)
        for a, b in ring(range(n)):
            s.line(*at[a], *at[b], INK, 2.4)
        for i in range(n):
            last = n == 5 and i == 4
            spot(s, *at[i], 0 if last else 1 + i % 2, lang, 19, '?' if last else None)
        s.text(x, 268, words, bold=True)
    s.save('03', lang, t['titles'][2])

    s = Sheet(700, 310)
    at = island(1.05, 40, -4)
    chart(s, at, BRIDGES, lang, None, 19, None, 2, '#b5b5b5')
    pairs = [(a, b) for a, b in ring(ODD) if {a, b} != set(NEW)]
    for a, b in pairs:
        s.line(*at[a], *at[b], INK, 6)
    s.line(*at['K'], *at['L'], ORANGE, 6, '12 9')
    for d, (x, y) in at.items():
        spot(s, x, y, PAINT[d], lang, 19)
        low = d in 'EG'
        side = {'K': (-6, -28), 'M': (44, 6), 'N': (44, 6), 'L': (44, 6)}.get(d, (0, 40 if low else -28))
        s.text(x + side[0], y + side[1], f'{d}: {FAR[d]}' if d in 'KLE' else d, bold=True)
    s.text((at['K'][0] + at['L'][0]) / 2 + 6, at['K'][1] - 14, t['new'], bold=True, size=15)
    s.text(at['E'][0] + 34, at['E'][1] + 40, t['meet'], at='start', size=15)
    s.save('04', lang, t['titles'][3])

    s = Sheet(700, 300)
    s.rect(210, 12, 280, 62, '#f5f1e8', INK, r=9)
    s.text(350, 38, t['start'], bold=True)
    s.text(350, 61, t['check'], size=15)
    s.arrow(250, 78, 180, 112, INK, 2)
    s.arrow(450, 78, 520, 112, INK, 2)
    s.text(170, 134, t['yes'])
    s.text(530, 134, t['no'])
    at = dict(a=(60, 206), b=(130, 168), c=(130, 244), d=(200, 206), e=(280, 206))
    chart(s, at, [('a', 'b'), ('a', 'c'), ('b', 'd'), ('c', 'd'), ('d', 'e')], lang, dict(a=1, b=2, c=2, d=1, e=2), 16)
    at = dict(r=(420, 206), p=(510, 168), q=(510, 244), u=(610, 168), v=(610, 244))
    chart(s, at, [('r', 'p'), ('r', 'q'), ('p', 'u'), ('q', 'v')], lang, None, 16)
    s.line(*at['u'], *at['v'], ORANGE, 6)
    for d, k in dict(r=1, p=2, q=2, u=1, v=1).items():
        spot(s, *at[d], k, lang, 16)
    s.text(446, 172, 'k = 2')
    s.text(446, 254, 'k = 2')
    s.text(632, 212, '1')
    s.text(170, 288, t['paint'], bold=True)
    s.text(530, 288, t['odd'] + ': k + k + 1 = 5', bold=True)
    s.save('05', lang, t['titles'][4])

    s = Sheet(700, 215)
    s.road(t['road'])
    s.save('06', lang, t['titles'][5])


both(draw, TEXT)
