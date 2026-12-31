"""The four pictures of the workshop of D1 Chapter 16. The charts come from sums.py, as they do in play.js."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import CHART, ONE, SOUP, TWO

PLACE = {'H': (60, 170), 'A': (230, 50), 'C': (245, 170), 'E': (175, 285), 'D': (410, 60), 'B': (430, 270), 'F': (620, 170)}
ISLAND = {1: (2, 0), 2: (0, 2), 3: (-2, 0), 4: (0, -2), 5: (1, 0), 6: (.5, .866), 7: (-.5, .866), 8: (-1, 0), 9: (-.5, -.866), 10: (.5, -.866), 11: (0, 0)}

TEXT = {
    'en': dict(harbour='harbour', chart='chart', below='cm',
               names=['counting', 'flags', 'the stair', 'pigeons', 'letters', 'paving', 'washing line', 'boats', 'the map', 'the tide', 'the light', 'jobs', 'paint', 'six chairs', 'the rain', 'the round'],
               titles=['The harbour H and the islands A to F with ten ways: H to A 12, H to C 2, H to E 9, A to C 6, C to E 2, A to D 5, B to C 7, B to D 3, D to F 2, B to F 8',
                       'A net of strings that hangs from the knot H, with six tight strings and five slack ones, and a scale in centimetres',
                       'Two charts with eleven islands each. The first has a way from 1 to 5, the second a way from 6 to 7', 'Sixteen numbered islands in a ring, each joined to the next one, and 16 to 1']),
    'vi': dict(harbour='cảng', chart='hải đồ', below='cm',
               names=['đếm', 'cờ hiệu', 'bậc thang', 'bồ câu', 'thư', 'lát đường', 'dây phơi', 'đi thuyền', 'bản đồ', 'nước ròng', 'ánh sáng', 'việc làm', 'thợ sơn', 'sáu chỗ', 'trời mưa', 'một vòng'],
               titles=['Cảng H và các đảo từ A đến F với mười lối: H đến A 12, H đến C 2, H đến E 9, A đến C 6, C đến E 2, A đến D 5, B đến C 7, B đến D 3, D đến F 2, B đến F 8',
                       'Tấm lưới dây treo từ nút H, sáu đoạn căng và năm đoạn chùng, kèm thước xăng-ti-mét',
                       'Hai hải đồ, mỗi tấm mười một đảo. Tấm thứ nhất có lối từ 1 đến 5, tấm thứ hai có lối từ 6 đến 7', 'Mười sáu hòn đảo đánh số thành vòng, đảo nào cũng nối với đảo kế tiếp, và 16 nối với 1']),
}


def settle(t, num):
    s = Sheet(700, 330)
    for e in CHART:
        s.line(*PLACE[e[0]], *PLACE[e[1]], GREY, 2)
    for e, w in CHART.items():
        (a, b), (c, d) = PLACE[e[0]], PLACE[e[1]]
        s.dot((a + c) / 2, (b + d) / 2, '#fff', 13)
        s.text((a + c) / 2, (b + d) / 2 + 6, w, size=17)
    for v, (x, y) in PLACE.items():
        s.dot(x, y, INK if v == 'H' else BLUE, 16, v)
    s.text(60, 214, t['harbour'], size=16)
    return s


def strings(t, num):
    s = Sheet(700, 390)
    far = {u: 2 * d for u, d, _ in SOUP['STEPS']}
    side = {'H': 340, 'B': 300, 'A': 200, 'C': 380, 'D': 520, 'E': 330, 'F': 250}
    at = {v: (side[v], 34 + 11 * d) for v, d in far.items()}
    for cm in range(0, 31, 5):
        s.line(60, 34 + 11 * cm, 74, 34 + 11 * cm, INK, 1.5)
        s.text(52, 39 + 11 * cm, f"{cm} {t['below']}" if not cm else cm, at='end', size=15)
    s.line(67, 34, 67, 364, INK, 2)
    for e, w in SOUP['WAYS'].items():
        (a, b), (c, d) = at[e[0]], at[e[1]]
        if 2 * w == abs(far[e[0]] - far[e[1]]):
            s.line(a, b, c, d, ORANGE, 5)
        else:
            bow = {'HA': (-70, 40), 'HD': (190, 60), 'AC': (0, 60), 'DE': (30, 60), 'DF': (40, 110)}[e]
            s.path(f'M{a} {b} Q{(a + c) / 2 + bow[0]} {(b + d) / 2 + bow[1]} {c} {d}', 'none', GREY, 2.5)
    for v, (x, y) in at.items():
        s.dot(x, y, INK if v == 'H' else BLUE, 14, v)
        if v == 'C':
            s.text(x + 20, y - 8, far[v], at='start', size=15, bold=True)
        elif v != 'H':
            s.text(x - 22, y + 6, far[v], at='end', size=15, bold=True)
    return s


def charts(t, num):
    s = Sheet(700, 340)
    for k, ways in enumerate((ONE, TWO)):
        x0 = 170 + 360 * k
        at = {v: (x0 + 72 * x, 185 - 68 * y) for v, (x, y) in ISLAND.items()}
        for a, b in ways:
            s.line(*at[a], *at[b], GREY, 2)
        for v, (x, y) in at.items():
            s.dot(x, y, INK if v == 1 else BLUE, 13, v)
        s.text(x0, 24, f"{t['chart']} {k + 1}", size=16, bold=True)
    s.line(350, 14, 350, 326, GREY, 1)
    return s


def ring(t, num):
    s = Sheet(700, 370)
    point = lambda k, r=1.0: (350 + 230 * r * cos((k * 22.5 - 90) * pi / 180), 186 + 134 * r * sin((k * 22.5 - 90) * pi / 180))
    s.poly([point(k) for k in range(16)], 'none', ORANGE, 5, closed=True)
    for k, name in enumerate(t['names']):
        x, y = point(k)
        s.dot(x, y, INK if not k else BLUE, 15, k + 1)
        c = cos((k * 22.5 - 90) * pi / 180)
        if abs(c) < .1:
            s.text(x, y + (-22 if y < 186 else 32), name, size=15)
        else:
            s.text(x + (22 if c > 0 else -22), y + (6 if .12 < abs(y - 186) / 134 < .9 or abs(y - 186) < 20 else -6 if y < 186 else 16), name, at='start' if c > 0 else 'end', size=15)
    return s


def draw(lang, t, num):
    for i, picture in enumerate((settle, strings, charts, ring)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
