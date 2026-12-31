"""The pictures of D1 13.8: bridges in the fog, four islands painted twice, two odd rings, the cake plate and five teams."""
from math import cos, pi, sin

import kit
from sheet import INK, ORANGE, Sheet, both
from sums import DARK, FILL, FOUR, LEFT, LETTER, chart, painter, spot, wheel

SAND, STRIP, GLASS = '#e9dfc4', '#e6c98f', '#eaf3f7'
TEXT = {
    'en': dict(
        light='lighthouse', islands='islands painted', bridges='bridges painted', six='day 6', seven='day 7', stay='the strips stay, the cups move on', day='Day', rest='rests: ', pot='teapot',
        road=[('Fog', 'one red bridge at most'), ('At least Δ', 'seven at the fish market'), ('Δ or Δ + 1', 'one bucket in doubt'), ('A colour is a day', '28 races, 4 a day'), ('Turn the plate', 'seven days'), ('Odd number', 'one team rests')],
        titles=['An island in the fog with a red, a white and a blue bridge. The postman with his bag stands on the island, the painter stands behind him, the lighthouse is only a shadow',
                'Four islands, all joined, drawn twice. On the left the islands have four colours. On the right the six bridges have three colours, two bridges each',
                'A ring of the teams 1, 2, 3 and a ring of the teams 4 to 8. The lines carry day 6 or day 7 by turns, and in each ring one line has a question mark',
                'Two plates with seven cups on the edge and a teapot in the middle. On the first day cup 1 is at the top, on the second day cup 2. The four strips lie the same way both times',
                'Five small rings with five teams. Each time another team is at the top and rests, and two strips join the others',
                'Six boxes: fog, at least delta, delta or delta plus one, a colour is a day, turn the plate, odd number']),
    'vi': dict(
        light='hải đăng', islands='sơn đảo', bridges='sơn cầu', six='ngày 6', seven='ngày 7', stay='dải giấy đứng yên, chén chuyển chỗ', day='Ngày', rest='nghỉ: ', pot='ấm trà',
        road=[('Sương mù', 'nhiều nhất một cầu đỏ'), ('Ít nhất Δ', 'bảy cây ở chợ cá'), ('Δ hoặc Δ + 1', 'một thùng chưa chắc'), ('Mỗi màu một ngày', '28 cuộc, mỗi ngày 4'), ('Xoay cái đĩa', 'bảy ngày'), ('Số đội lẻ', 'một đội nghỉ')],
        titles=['Hòn đảo trong sương mù có một cầu đỏ, một cầu trắng và một cầu xanh. Ông đưa thư đeo túi đứng trên đảo, bác thợ sơn đứng sau, hải đăng chỉ là một cái bóng',
                'Bốn đảo đôi một nối với nhau, vẽ hai lần. Bên trái các đảo có bốn màu. Bên phải sáu cây cầu có ba màu, mỗi màu hai cây',
                'Một vòng gồm các đội 1, 2, 3 và một vòng gồm các đội từ 4 đến 8. Trên các đường lần lượt ghi ngày 6 hoặc ngày 7, và mỗi vòng có một đường mang dấu hỏi',
                'Hai cái đĩa có bảy chén trên mép và ấm trà ở giữa. Ngày thứ nhất chén 1 ở trên cùng, ngày thứ hai là chén 2. Bốn dải giấy cả hai lần đều nằm như nhau',
                'Năm vòng nhỏ, mỗi vòng năm đội. Mỗi lần một đội khác ở trên cùng và được nghỉ, hai dải giấy nối các đội còn lại',
                'Sáu ô: sương mù, ít nhất đenta, đenta hoặc đenta cộng một, mỗi màu một ngày, xoay cái đĩa, số đội lẻ']),
}


def bridge(s, a, b, k, lang, width=7, where=.5):
    s.line(*a, *b, INK, width + 3.5)
    s.line(*a, *b, FILL[k], width)
    tag(s, a[0] + where * (b[0] - a[0]), a[1] + where * (b[1] - a[1]), LETTER[lang][k], FILL[k], '#fff' if k in DARK else INK)


def tag(s, x, y, words, fill='#fff', colour=INK, r=12.5):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="1.8"/>')
    s.text(x, y + 5.5, words, colour, bold=True)


def rim(x, y, r, n, first=1):
    """The places of n teams on the edge; the team first is at the top, the next one follows clockwise."""
    return {(first + i - 1) % n + 1: (x + r * sin(2 * pi * i / n), y - r * cos(2 * pi * i / n)) for i in range(n)}


def strips(s, at, pairs, width=20):
    for a, b in pairs:
        s.line(*at[a], *at[b], STRIP, width)


def draw(lang, t, num):
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#cfd6da')
    s.poly([(590, 60), (622, 60), (632, 200), (580, 200)], '#b9c1c6')
    s.rect(586, 40, 40, 22, '#aeb7bd')
    s.text(606, 226, t['light'], '#5d666c', size=15)
    s.add('<ellipse cx="350" cy="280" rx="190" ry="44" fill="#c9bd97"/>')
    tags = []
    for (x, y), (u, v), k in (((478, 262), (690, 246), 1), ((228, 262), (10, 236), 2), ((348, 246), (352, 70), 3)):
        bridge(s, (x, y), (u, v), k, lang, 20, .4)
        tags.append((x + .4 * (u - x), y + .4 * (v - y), LETTER[lang][k], FILL[k], '#fff' if k in DARK else INK))
    for x, y, rx, ry, o in ((70, 120, 170, 60, .55), (330, 70, 200, 50, .6), (610, 150, 190, 60, .5), (60, 270, 120, 40, .5), (650, 290, 130, 36, .45)):
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#eef1f2" opacity="{o}"/>')
    for one in tags:
        tag(s, *one)
    s.add(kit.person(('bernard', dict(coat='#3d5d8f', hair='#8d8a86', legs='#2e3a50')), 430, 292, 1.05, 1, 6))
    s.path('M410 158Q431 138 452 158L468 162H410Z', '#2e4470', INK, 1.5)
    s.rect(394, 218, 34, 30, '#8a5a3c', INK, 1.8, r=4)
    s.path('M394 230L411 240L428 230', stroke=INK, width=1.6)
    s.add(painter(262, 296, 1.05, 1, -20), kit.cat(500, 312, .8, look=-1))
    s.save('01', lang, t['titles'][0])

    s = Sheet(700, 300)
    for x, words in ((175, t['islands']), (525, t['bridges'])):
        at = dict(a=(x, 34), b=(x - 124, 236), c=(x + 124, 236), d=(x, 168))
        if x == 175:
            chart(s, at, list(FOUR), lang, dict(a=1, b=2, c=3, d=4), 19)
        else:
            for (a, b), k in FOUR.items():
                bridge(s, at[a], at[b], k, lang)
            for d in at.values():
                spot(s, *d, 0, lang, 16)
        s.text(x, 286, words, bold=True)
    s.line(350, 20, 350, 280, '#b5b5b5', 2, '6 6')
    s.save('02', lang, t['titles'][1])

    s = Sheet(700, 290)
    at = rim(170, 158, 116, 3) | {k + 3: p for k, p in rim(500, 146, 116, 5).items()}
    marks = [6, 7, '?', 6, 7, 6, 7, '?']
    for (a, b), m in zip(LEFT, marks, strict=True):
        (x, y), (u, v) = at[a], at[b]
        s.line(x, y, u, v, {6: '#2a6fbb', 7: '#7a5a34', '?': ORANGE}[m], 5, {6: '', 7: '12 5', '?': '3 7'}[m])
        mx, my = (x + u) / 2, (y + v) / 2
        if m == '?':
            tag(s, mx, my, m, '#fff', ORANGE, 15)
        else:
            s.rect(mx - 30, my - 13, 60, 26, '#fff', INK, 1.8, r=6)
            s.text(mx, my + 5, t['six' if m == 6 else 'seven'], bold=True, size=15)
    for d, (x, y) in at.items():
        tag(s, x, y, str(d), SAND, INK, 18)
    s.save('03', lang, t['titles'][2])

    s = Sheet(700, 394)
    for x, day in ((176, 1), (524, 2)):
        y = 172
        s.add(f'<circle cx="{x}" cy="{y}" r="150" fill="{GLASS}" stroke="{INK}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="141" fill="none" stroke="#9db6c2" stroke-width="1.5"/>')
        at = rim(x, y, 116, 7, day) | {8: (x, y)}
        strips(s, at, wheel(8)[day - 1])
        for d in range(1, 8):
            tag(s, *at[d], str(d), '#fff', INK, 19)
        s.path(f'M{x + 22} {y - 4}L{x + 42} {y - 16}L{x + 38} {y + 2}L{x + 22} {y + 10}Z', '#cf8f6a', INK, 1.6)
        s.path(f'M{x - 22} {y - 10}C{x - 46} {y - 12} {x - 42} {y + 16} {x - 20} {y + 12}', stroke=INK, width=4)
        tag(s, x, y, '8', '#e3a883', INK, 25)
        s.text(x, 356, f"{t['day']} {day}", bold=True, size=18)
    s.text(350, 384, t['stay'], size=16)
    path = [(176 + 160 * sin(a * pi / 180), 172 - 160 * cos(a * pi / 180)) for a in range(64, 23, -2)]
    s.poly(path, 'none', ORANGE, 3.5, closed=False)
    s.arrow(*path[-6], *path[-1], ORANGE, 3.5, head=14)
    s.save('04', lang, t['titles'][3])

    s = Sheet(700, 210)
    for i in range(5):
        x = 72 + 139 * i
        at = rim(x, 82, 46, 5, i + 1)
        strips(s, at, wheel(6)[i][1:], 14)
        for d, p in at.items():
            tag(s, *p, str(d), '#fff' if d != i + 1 else '#cfd6da', INK, 13.5)
        s.text(x, 160, f"{t['day']} {i + 1}", bold=True)
        s.text(x, 184, f"{t['rest']}{i + 1}", size=15)
    s.save('05', lang, t['titles'][4])

    s = Sheet(700, 215)
    s.road(t['road'])
    s.save('06', lang, t['titles'][5])


both(draw, TEXT)
