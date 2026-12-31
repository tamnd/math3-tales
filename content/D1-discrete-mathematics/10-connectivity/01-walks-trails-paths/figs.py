"""The seven pictures of D1 10.1. The strips and the maps are drawn from the lists in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ALICE, BRIDGES, FIRST, ISLANDS, LOOP1, OFF, OLIVER, OLIVER1, STRIP

VI = dict(Boat='Thuyền', Net='Lưới', Fish='Cá', Salt='Muối', Bell='Chuông', Shell='Ốc', Kite='Diều', Moss='Rêu', Goat='Dê', Mill='Cối', Lamp='Đèn')
TEXT = {
    'en': dict(name={x: x for x in ISLANDS}, seam='the seam', cut='cut', off='falls to the floor', alice='Alice', oliver='Oliver', first='first cut', second='second cut',
               words=['walk', 'trail', 'path', 'cycle'], way='the way home: 7', piece='there and back: 2', ring='a cycle: 3',
               road=[('The strip', 'a walk, 14 bridges'), ('Two equal names', 'cut between them'), ('Glue', 'each step is old'), ('No name twice', 'a path is left'), ('On the floor', 'closed pieces'), ('An odd round', 'hides an odd cycle')],
               titles=['A cat beside a strip of fifteen names: Boat, Net, Fish, Bell, Shell, Bell, Kite, Fish, Salt, Fish, Kite, Moss, Goat, Mill, Lamp',
                       'The strip with the part between the first and the last Fish cut out, and below it the glued strip with eight names',
                       "Alice's strip with eight names, and Oliver's strip after his first cut and after his second cut with nine names",
                       "The map of eleven islands and thirteen bridges. Alice's way is thick, and the bridge from Moss to Lamp is dashed",
                       'Four small maps with a walk, a trail, a path and a cycle', 'The way home with seven bridges, a triangle Fish, Bell, Kite, and two pieces there and back',
                       'Six steps from the strip to the path and to the pieces on the floor']),
    'vi': dict(name=VI, seam='mối dán', cut='cắt', off='rơi xuống sàn', alice='Alice', oliver='Oliver', first='lần cắt 1', second='lần cắt 2',
               words=['đường đi bất kỳ', 'không lặp cạnh', 'đường đi đơn', 'chu trình'], way='lối về nhà: 7', piece='sang rồi về: 2', ring='chu trình: 3',
               road=[('Dải giấy', 'đi qua 14 cây cầu'), ('Hai tên giống nhau', 'cắt bỏ phần giữa'), ('Dán lại', 'bước nào cũng cũ'), ('Hết tên lặp lại', 'còn đường đi đơn'), ('Trên sàn', 'các mẩu khép kín'), ('Vòng có độ dài lẻ', 'chứa chu trình lẻ')],
               titles=['Con mèo ngồi cạnh dải giấy có mười lăm cái tên: Thuyền, Lưới, Cá, Chuông, Ốc, Chuông, Diều, Cá, Muối, Cá, Diều, Rêu, Dê, Cối, Đèn',
                       'Dải giấy bị cắt đoạn giữa chữ Cá đầu và chữ Cá cuối, bên dưới là dải đã dán còn tám tên',
                       'Dải của Alice có tám tên, dải của Oliver sau lần cắt thứ nhất và sau lần cắt thứ hai còn chín tên',
                       'Bản đồ mười một đảo và mười ba cây cầu. Lối của Alice vẽ đậm, cây cầu từ Rêu sang Đèn vẽ nét đứt',
                       'Bốn bản đồ nhỏ: đường đi bất kỳ, đường đi không lặp cạnh, đường đi đơn và chu trình', 'Lối về nhà qua bảy cây cầu, tam giác Cá, Chuông, Diều, và hai mẩu sang rồi về',
                       'Sáu bước từ dải giấy đến đường đi đơn và các mẩu trên sàn']),
}
PLACE = dict(Boat=(50, 150), Net=(160, 70), Salt=(160, 230), Fish=(265, 150), Bell=(365, 75), Shell=(485, 45), Kite=(385, 225), Moss=(495, 165), Goat=(585, 90), Mill=(648, 170), Lamp=(585, 250))
PLAIN = '#b9b2a2'


def strip(s, t, names, x, y, w=62, h=34, gone=(), hot=()):
    """One name after the other on a strip of paper. gone: the places that are cut out."""
    for i, n in enumerate(names):
        s.rect(x + i * w, y, w, h, PALE if i in gone else SAND, GREY, 1.2)
        s.text(x + (i + .5) * w, y + h / 2 + 5, t['name'][n], GREY if i in gone else INK, size=14, bold=i in hot)


def island(s, t, n, x, y, hot=False):
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="36" ry="17" fill="{SAND}" stroke="{ORANGE if hot else INK}" stroke-width="{2.5 if hot else 1.5}"/>')
    s.text(x, y + 5, t['name'][n], size=14)


def bend(a, b, k):
    """A curve from a to b that leaves the straight line by k."""
    (x1, y1), (x2, y2) = a, b
    mx, my, dx, dy = (x1 + x2) / 2, (y1 + y2) / 2, x2 - x1, y2 - y1
    d = (dx * dx + dy * dy) ** .5
    return (mx - dy / d * 2 * k, my + dx / d * 2 * k), (mx - dy / d * k, my + dx / d * k)


def draw(lang, t, num):
    # 1 the strip and the cat
    s = Sheet(700, 190)
    s.add(kit.cat(60, 150, 1.5))
    strip(s, t, STRIP[:8], 130, 34, 68, 40, hot=(2, 7))
    strip(s, t, STRIP[8:], 130, 114, 68, 40, hot=(1,))
    s.path('M674 54 C 696 54 696 94 660 94 L 150 94 C 118 94 108 134 124 134', stroke=GREY, width=1.5)
    s.arrow(118, 134, 128, 134, GREY, 1.5, head=8)
    s.save('01', lang, t['titles'][0])

    # 2 the cut
    s, w = Sheet(700, 300), 45.5
    small = {n: t['name'][n] for n in t['name']}
    for i, n in enumerate(STRIP):
        gone = 2 < i <= 9
        y = 56 + (46 if gone else 0)
        s.rect(9 + i * w, y, w, 32, PALE if gone else SAND, GREY, 1.2)
        s.add(f'<text x="{9 + (i + .5) * w:.1f}" y="{y + 21}" fill="{GREY if gone else INK}" text-anchor="middle" font-size="{14 if len(small[n]) < 6 else 12.5}"{" font-weight=\'bold\'" if n == "Fish" else ""}>{small[n]}</text>')
    for i in (3, 10):
        s.line(9 + i * w, 36, 9 + i * w, 98, ORANGE, 2.5, '5 4')
        s.text(9 + i * w, 28, t['cut'], size=15)
    s.text(9 + 6.5 * w, 162, t['off'], INK, size=15)
    s.arrow(350, 176, 350, 210, INK, 2)
    strip(s, t, ALICE, 78, 220, 68, 38, hot=(2,))
    s.line(78 + 3 * 68, 212, 78 + 3 * 68, 266, ORANGE, 2.5)
    s.text(78 + 3 * 68, 286, t['seam'], size=15)
    s.save('02', lang, t['titles'][1])

    # 3 two orders
    s = Sheet(700, 270)
    s.text(12, 26, t['alice'], at='start', bold=True)
    strip(s, t, ALICE, 78, 38, 62, 34)
    s.text(12, 112, t['oliver'], at='start', bold=True)
    s.text(12, 136, t['first'], at='start', size=14)
    s.text(12, 212, t['second'], at='start', size=14)
    strip(s, t, OLIVER1, 12, 144, 61.4, 34, gone=(4, 5), hot=(3, 5))
    strip(s, t, OLIVER, 12, 220, 62, 34)
    s.save('03', lang, t['titles'][2])

    # 4 the map
    s = Sheet(700, 290)
    way = {frozenset(p) for p in zip(ALICE, ALICE[1:], strict=False)}
    for a, b in BRIDGES:
        e = frozenset((a, b))
        s.line(*PLACE[a], *PLACE[b], BLUE if e in way else (ORANGE if e == {'Moss', 'Lamp'} else PLAIN), 6 if e in way else 3.5, '8 6' if e == {'Moss', 'Lamp'} else '')
    for n in ISLANDS:
        island(s, t, n, *PLACE[n])
    s.save('04', lang, t['titles'][3])

    # 5 the four words, on the left part of the map
    part = ['Boat', 'Net', 'Fish', 'Salt', 'Bell', 'Kite']
    walks = [['Net', 'Fish', 'Salt', 'Fish'], ['Boat', 'Net', 'Fish', 'Bell', 'Kite', 'Fish', 'Salt'], ['Boat', 'Net', 'Fish', 'Bell'], ['Fish', 'Bell', 'Kite', 'Fish']]
    s = Sheet(700, 480)
    for k, w in enumerate(walks):
        ox, oy = 8 + 350 * (k % 2), 30 + 238 * (k // 2)
        at = {n: (ox + 40 + (PLACE[n][0] - 50) * .74, oy + 18 + (PLACE[n][1] - 40) * .86) for n in part}
        s.text(ox + 165, oy - 6, t['words'][k], bold=True)
        used = [frozenset(p) for p in zip(w, w[1:], strict=False)]
        for a, b in BRIDGES:
            if a in at and b in at:
                s.line(*at[a], *at[b], BLUE if frozenset((a, b)) in used else PLAIN, 5 if frozenset((a, b)) in used else 2.5)
        for i, (a, b) in enumerate(zip(w, w[1:], strict=False)):
            (x1, y1), (x2, y2) = at[a], at[b]
            twice = used.count(used[i]) == 2
            r = .36 if twice else .5
            x, y = x1 + (x2 - x1) * r, y1 + (y2 - y1) * r
            s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="#fff" stroke="{BLUE}" stroke-width="1.5"/>')
            s.text(x, y + 5, i + 1, size=14, bold=True)
        for n in part:
            island(s, t, n, *(round(v, 1) for v in at[n]), hot=n == w[0])
    s.save('05', lang, t['titles'][4])

    # 6 the pieces
    s = Sheet(700, 250)
    for i in range(len(ALICE) - 1):
        s.line(46 + 87 * i, 60, 46 + 87 * (i + 1), 60, BLUE, 6)
    for i, n in enumerate(ALICE):
        island(s, t, n, 46 + 87 * i, 60)
    s.text(350, 28, t['way'], bold=True)
    tri = [(275, 200), (350, 122), (425, 200)]
    for i in range(3):
        s.line(*tri[i], *tri[(i + 1) % 3], ORANGE, 5)
    for n, p in zip(('Fish', 'Bell', 'Kite'), tri, strict=False):
        island(s, t, n, *p)
    s.text(350, 240, t['ring'], bold=True)
    for x, a, b in ((52, 'Bell', 'Shell'), (528, 'Fish', 'Salt')):
        for k in (-14, 14):
            c, _ = bend((x, 170), (x + 120, 170), k)
            s.path(f'M{x} 170 Q{c[0]:.1f} {c[1]:.1f} {x + 120} 170', stroke=GREY, width=4)
        island(s, t, a, x, 170)
        island(s, t, b, x + 120, 170)
        s.text(x + 60, 240, t['piece'], bold=True)
    s.save('06', lang, t['titles'][5])

    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('07', lang, t['titles'][6])


assert OFF[:6] == FIRST and len(LOOP1) == 5
both(draw, TEXT)
