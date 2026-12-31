"""The seven pictures of D1 10.1. The strips and the maps are drawn from the lists in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ALICE, BRIDGES, FIRST, ISLANDS, LOOP1, OFF, OLIVER, OLIVER1, STRIP

VI = dict(Boat='Thuyền', Net='Lưới', Fish='Cá', Salt='Muối', Bell='Chuông', Shell='Ốc', Kite='Diều', Moss='Rêu', Goat='Dê', Mill='Cối', Lamp='Đèn')
TEXT = {
    'en': dict(name={x: x for x in ISLANDS}, seam='the seam', cut='cut', off='falls to the floor', first="Oliver's first cut: from Kite to Kite", second='his second cut: from Bell to Bell', last='what is left: 8 bridges', other="Alice's strip: 7 bridges",
               words=['walk', 'trail', 'path', 'cycle'], way='the way home: 7', piece='there and back: 2', ring='a cycle: 3',
               road=[('The strip', '15 names, 14 bridges'), ('Two equal names', 'drop what lies between'), ('Glue', 'no new step appears'), ('No name twice', 'a path, 7 or 8 bridges'), ('On the floor', 'closed walks: 3, 2 and 2'), ('An odd closed walk', 'hides an odd cycle')],
               titles=['A cat beside a strip of fifteen names: Boat, Net, Fish, Bell, Shell, Bell, Kite, Fish, Salt, Fish, Kite, Moss, Goat, Mill, Lamp',
                       'The strip with the part between the first and the last Fish cut out, and below it the glued strip with eight names',
                       "The strip of fifteen names with Oliver's first cut from Kite to Kite, the strip of eleven names with his second cut from Bell to Bell, his last strip with nine names, and Alice's strip with eight",
                       "The map of eleven islands and thirteen bridges. Alice's way is thick, and the bridge from Moss to Lamp is dashed",
                       'Four small maps with a walk, a trail, a path and a cycle', 'The way home with seven bridges, a triangle Fish, Bell, Kite, and two pieces there and back',
                       'Six steps from the strip to the path and to the pieces on the floor']),
    'vi': dict(name=VI, seam='mối dán', cut='cắt', off='rơi xuống sàn', first='Oliver cắt lần thứ nhất: từ Diều đến Diều', second='lần thứ hai: từ Chuông đến Chuông', last='còn lại: 8 cây cầu', other='dải của Alice: 7 cây cầu',
               words=['đường đi bất kỳ', 'đường đi không lặp cạnh', 'đường đi đơn', 'chu trình'], way='lối về nhà: 7', piece='sang rồi về: 2', ring='chu trình: 3',
               road=[('Dải giấy', '15 cái tên, 14 cây cầu'), ('Hai tên giống nhau', 'cắt bỏ phần giữa'), ('Dán lại', 'không có bước nào mới'), ('Hết tên lặp lại', 'đường đi đơn: 7 hoặc 8'), ('Trên sàn', 'mẩu khép kín: 3, 2 và 2'), ('Đường khép kín lẻ', 'chứa chu trình lẻ')],
               titles=['Con mèo ngồi cạnh dải giấy có mười lăm cái tên: Thuyền, Lưới, Cá, Chuông, Ốc, Chuông, Diều, Cá, Muối, Cá, Diều, Rêu, Dê, Cối, Đèn',
                       'Dải giấy bị cắt đoạn giữa chữ Cá đầu và chữ Cá cuối, bên dưới là dải đã dán còn tám tên',
                       'Dải mười lăm tên với lần cắt thứ nhất của Oliver từ Diều đến Diều, dải mười một tên với lần cắt thứ hai từ Chuông đến Chuông, dải cuối cùng còn chín tên, và dải của Alice có tám tên',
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


def fitted(s, t, names, y, h=32, gone=(), hot=(), drop=0):
    """A strip whose boxes fit the names. It returns the left edge of each box, and the right end."""
    wide = [7.7 * len(t['name'][n]) for n in names]
    pad = (684 - sum(7.7 * len(t['name'][n]) for n in STRIP)) / len(STRIP)
    edge = [8.0]
    for i, n in enumerate(names):
        w, top = wide[i] + pad, y + (drop if i in gone else 0)
        s.rect(round(edge[-1], 1), top, round(w, 1), h, PALE if i in gone else SAND, GREY, 1.2)
        s.text(round(edge[-1] + w / 2, 1), top + h / 2 + 5, t['name'][n], GREY if i in gone else INK, size=14, bold=i in hot)
        edge.append(round(edge[-1] + w, 1))
    return edge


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
    s = Sheet(700, 292)
    edge = fitted(s, t, STRIP, 48, gone=range(3, 10), hot=(2, 9), drop=46)
    for i in (3, 10):
        s.line(edge[i], 34, edge[i], 90, ORANGE, 2.5, '5 4')
        s.text(edge[i], 26, t['cut'], size=15)
    s.text((edge[3] + edge[10]) / 2, 152, t['off'], INK, size=15)
    s.arrow(350, 166, 350, 200, INK, 2)
    strip(s, t, ALICE, 78, 212, 68, 38, hot=(2,))
    s.line(78 + 3 * 68, 204, 78 + 3 * 68, 258, ORANGE, 2.5)
    s.text(78 + 3 * 68, 278, t['seam'], size=15)
    s.save('02', lang, t['titles'][1])

    # 3 two orders
    s = Sheet(700, 344)
    for y, names, gone, key in ((38, STRIP, range(7, 11), 'first'), (126, OLIVER1, (4, 5), 'second'), (214, OLIVER, (), 'last'), (296, ALICE, (), 'other')):
        s.text(10, y - 12, t[key], at='start', size=15, bold=True)
        edge = fitted(s, t, names, y, gone=gone)
        for i in ([gone[0], gone[-1] + 1] if gone else []):
            s.line(edge[i], y - 7, edge[i], y + 39, ORANGE, 3)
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
