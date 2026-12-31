"""The pictures of D1 13.7: the sixth bucket, the island in the pocket, the two swaps and a map with six countries."""
import kit
from sheet import INK, ORANGE, Sheet, both
from sums import AFTER, FENCED, FILL, LONG, OUT, PAINT, POCKET, SHORT, TEN, WHEEL, back, bucket, chart, painter, spot

GRASS, INSIDE = '#dcebd0', '#fdf0dc'
TEXT = {
    'en': dict(
        violet='violet', half='half price', pocket='in the pocket', empty='the pocket is empty', panels=['K is back, five wait', 'four are back', 'A comes last'], north='north', before='before', after='after',
        road=[('One of them', 'has five bridges at most'), ('Into the pocket', 'and out again'), ('Six are enough', 'five can be blocked'), ('Swap a chain', 'red and blue'), ('Or it is a fence', 'then white and yellow'), ('Five are enough', 'for each map')],
        titles=['A shed without a door and in it a shelf with five buckets, red, white, blue, yellow and pink. The painter stands beside it, in front of him the woman from the paint shop with a violet bucket. Alice and Oliver sit nearby with the cat',
                'Three pictures of a ring of five islands with K in the middle. First only K is painted red. Then E, F and G are back. Then all are back, and A is yellow',
                'Ten islands. N in the middle has a question mark, around it A red, C white, E blue, F yellow and G pink. North of them K blue, L red, M yellow and S white',
                'The same map twice. On the left the chain A, K, L is thick, with red, blue, red. On the right it is blue, red, blue, and N is red',
                'The same map twice with a new bridge from L to E. The ring A, K, L, E, N is thick, and inside it are C, M and S. On the right white and yellow are swapped there, and N is white',
                'Six countries with one dot each and thick lines across the common borders, in a grey sea. The colours are red, white, blue and yellow',
                'Six boxes: one island with at most five bridges, into the pocket, six are enough, swap a chain, or it is a fence, five are enough']),
    'vi': dict(
        violet='tím', half='nửa giá', pocket='trong túi', empty='túi rỗng', panels=['K đã ra, năm đảo còn đợi', 'bốn đảo đã trở lại', 'A trở lại sau cùng'], north='bắc', before='trước', after='sau',
        road=[('Có một đảo', 'nhiều nhất năm cầu'), ('Bỏ vào túi', 'rồi lấy trở ra'), ('Sáu thùng là đủ', 'chỉ bị chặn năm thùng'), ('Đổi màu một chuỗi', 'đỏ và xanh'), ('Hoặc là hàng rào', 'thì đổi trắng và vàng'), ('Năm thùng là đủ', 'cho mọi bản đồ')],
        titles=['Nhà kho không cửa, bên trong là kệ có năm thùng sơn, đỏ, trắng, xanh, vàng, hồng. Bác thợ sơn đứng cạnh, trước mặt bác là cô bán hàng với thùng sơn tím. Alice và Oliver ở gần đó cùng con mèo',
                'Ba hình của vòng năm đảo có K ở giữa. Ở hình đầu chỉ có K màu đỏ. Rồi E, F và G trở lại. Rồi tất cả đều trở lại, A màu vàng',
                'Mười đảo. N ở giữa có dấu hỏi, quanh nó là A đỏ, C trắng, E xanh, F vàng, G hồng. Phía bắc là K xanh, L đỏ, M vàng, S trắng',
                'Cùng một bản đồ vẽ hai lần. Bên trái chuỗi A, K, L tô đậm, màu đỏ, xanh, đỏ. Bên phải thành xanh, đỏ, xanh, và N màu đỏ',
                'Cùng một bản đồ vẽ hai lần, có thêm cây cầu từ L sang E. Vòng A, K, L, E, N tô đậm, bên trong là C, M và S. Bên phải trắng và vàng ở đó đã đổi chỗ, N màu trắng',
                'Sáu nước, mỗi nước một chấm, và những đường đậm đi qua biên giới chung, chung quanh là biển xám. Các màu là đỏ, trắng, xanh và vàng',
                'Sáu ô: một đảo có nhiều nhất năm cầu, bỏ vào túi, sáu thùng là đủ, đổi màu một chuỗi, hoặc là hàng rào, năm thùng là đủ']),
}
SIDE = dict(A=(-28, 6), C=(24, -4), E=(28, 6), F=(26, 16), G=(-26, 16), K=(-13, 33), L=(13, 33), M=(24, 16), S=(22, 18), N=(0, 41))


def placed(x, y, sx, sy):
    return {d: (x + sx * a, y + sy * b) for d, (a, b) in TEN.items()}


def ten(s, lang, at, lines, paint, thick=()):
    chart(s, at, lines, lang)
    for a, b in thick:
        s.line(*at[a], *at[b], ORANGE, 6)
    chart(s, at, [], lang, paint, 15, {'N': '?'})
    for d, (x, y) in at.items():
        s.text(x + SIDE[d][0], y + SIDE[d][1], d, bold=True, size=15)


def draw(lang, t, num):
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#e8f1f7')
    s.rect(0, 278, 700, 52, GRASS)
    s.poly([(20, 90), (175, 26), (330, 90)], '#8a5a3c', INK, 2)
    s.rect(34, 90, 282, 192, '#b98a55', INK, 2)
    s.rect(56, 108, 238, 174, '#5f4a38', INK, 2)
    s.rect(56, 206, 238, 10, '#d6ac74', INK, 1.5)
    for i in range(5):
        bucket(s, 82 + 46 * i, 206, i + 1, lang, 1.0)
    s.rect(44, 282, 262, 14, '#c9b28a', INK, 1.5)
    s.add(painter(356, 304, 1.05, 1, 10), kit.person(('nell', dict(coat='#8a4a5f', hair='#3a2b26')), 500, 306, 1.06, -1, 20))
    s.path('M412 262C412 226 456 226 456 262', stroke='#8a8a8a', width=2)
    s.poly([(412, 262), (456, 262), (451, 304), (417, 304)], '#7d58a8', INK, 2)
    s.add(f'<ellipse cx="434" cy="262" rx="22" ry="5.5" fill="#d7d3cc" stroke="{INK}" stroke-width="2"/>')
    s.text(434, 290, t['violet'], '#fff', bold=True, size=14)
    s.rect(404, 176, 74, 26, '#fffdf4', INK, 1.4, r=4)
    s.text(441, 194, t['half'], size=14)
    s.add(kit.person('oliver', 580, 308, 1.0, -1, -30), kit.person('alice', 628, 310, 1.0, -1, 20), kit.cat(668, 312, .7, look=-1))
    s.save('01', lang, t['titles'][0])

    s = Sheet(700, 286)
    order = OUT[::-1]
    for i, n in enumerate((1, 4, 6)):
        x0, y0 = 118 + 232 * i, 122
        at = dict(A=(x0, y0 - 88), C=(x0 + 84, y0 - 27), E=(x0 + 52, y0 + 72), F=(x0 - 52, y0 + 72), G=(x0 - 84, y0 - 27), K=(x0, y0))
        here = order[:n]
        chart(s, at, [p for p in WHEEL if set(p) <= set(here)], lang)
        for d, (x, y) in at.items():
            if d in here:
                spot(s, x, y, back[d], lang, 16)
                dx, dy = dict(A=(-26, 4), C=(0, 34), E=(28, 8), F=(-28, 8), G=(0, 34), K=(27, 9))[d]
                s.text(x + dx, y + dy, d, bold=True, size=15)
            else:
                s.ring(x, y, 16, 16, '#9a9a9a', 1.8, '5 4')
        s.text(x0, 236, t['panels'][i], bold=True, size=15)
        s.text(x0, 262, f"{t['pocket']}: {', '.join(sorted(order[n:]))}" if order[n:] else t['empty'], size=15)
    s.save('02', lang, t['titles'][1])

    s = Sheet(700, 370)
    at = placed(350, 250, 1.7, 1.12)
    ten(s, lang, at, SHORT + POCKET, PAINT)
    s.ring(*at['N'], 23, 23, ORANGE, 3)
    s.arrow(650, 70, 650, 32, INK, 2.5)
    s.text(650, 92, t['north'], size=15)
    s.save('03', lang, t['titles'][2])

    for name, lines, after, thick in (('04', SHORT, AFTER, [('A', 'K'), ('K', 'L')]),
                                      ('05', LONG, FENCED, [('A', 'K'), ('K', 'L'), ('L', 'E'), ('E', 'N'), ('A', 'N')])):
        s = Sheet(700, 370)
        for x, paint, words in ((177, PAINT, t['before']), (523, after, t['after'])):
            at = placed(x, 242, .98, 1.08)
            if name == '05':
                s.poly([at[d] for d in 'AKLEN'], INSIDE)
            ten(s, lang, at, lines + POCKET, paint, thick)
            s.text(x, 356, words, bold=True)
        s.line(350, 16, 350, 340, '#b5b5b5', 2, '6 6')
        s.save(name, lang, t['titles'][3 if name == '04' else 4])

    s = Sheet(700, 330)
    s.rect(10, 10, 680, 310, '#e3e6e4', r=8)
    for x, y in ((40, 40), (140, 26), (470, 24), (650, 40), (34, 170), (30, 270), (660, 180), (640, 270), (210, 309), (460, 311)):
        s.path(f'M{x - 14} {y}Q{x - 7} {y - 8} {x} {y}Q{x + 7} {y + 8} {x + 14} {y}', stroke='#9aa5a5', width=1.6)
    P = dict(a=(90, 50), b=(340, 36), c=(610, 54), d=(626, 126), e=(596, 214), f=(570, 296), g=(330, 304), h=(104, 290), i=(70, 214), j=(66, 124),
             k=(350, 122), m=(236, 116), n=(228, 208), p=(456, 124), q=(470, 216))
    lands = [('ab kmj', 2, (210, 80)), ('bcdpk', 3, (482, 82)), ('jmni', 4, (148, 166)), ('mkpqn', 1, (350, 168)), ('pdeq', 2, (538, 168)), ('inqefgh', 3, (334, 262))]
    for corners, k, _ in lands:
        s.poly([P[c] for c in corners.replace(' ', '')], '#fff')
        s.poly([P[c] for c in corners.replace(' ', '')], FILL[k], '#8d8d8d', 1.6, .5)
    borders = [(0, 1, 'bk'), (0, 2, 'jm'), (0, 3, 'mk'), (1, 3, 'kp'), (1, 4, 'pd'), (2, 3, 'mn'), (3, 4, 'pq'), (2, 5, 'in'), (3, 5, 'nq'), (4, 5, 'qe')]
    for a, b, (u, v) in borders:
        (x, y), (x2, y2) = lands[a][2], lands[b][2]
        mx, my = ((P[u][i] + P[v][i]) / 2 for i in (0, 1))
        s.path(f'M{x} {y}L{mx} {my}L{x2} {y2}', stroke=INK, width=4.5, extra='stroke-linejoin="round"')
    for _, k, (x, y) in lands:
        spot(s, x, y, k, lang, 16)
    s.save('06', lang, t['titles'][5])

    s = Sheet(700, 215)
    s.road(t['road'])
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
