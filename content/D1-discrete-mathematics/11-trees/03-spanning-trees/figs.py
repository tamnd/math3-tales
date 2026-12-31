"""The eight pictures of D1 11.3, drawn from the eleven bridges and the choices in sums.py."""
from sheet import GREY, INK, ORANGE, SAND, Sheet, both
from sums import ACROSS, BRIDGES, DEEP, DROPPED, ISLES, NET, RINGS, SMALL, TEN, WIDE, is_net, part

GOLD, DARK, WOOD = '#f6c945', '#c4c8ce', '#cfc4ae'
AT = dict(A=(60, 50), B=(230, 40), C=(420, 40), D=(90, 190), E=(270, 180), F=(410, 170), G=(580, 110))
TEXT = {
    'en': dict(
        cables='{} cables', wide='all neighbours first', deep='as far as possible first', bridge='bridge', cable='cable', new='new cable', lost='lost', ring='ring',
        road=[('Spanning tree', 'a net inside the net'), ('Open the rings', 'take one cable from each'), ('Let it grow', 'only to dark islands'), ('It exists', 'if all hangs together'),
              ('Exchange', 'one more, one less'), ('Count', 'choices minus rings')],
        titles=['A map of seven islands A to G and eleven bridges',
                'Six cables under the bridges AB, BE, CE, CF, DE and EF. G is dark, and C, E, F are a ring',
                'Six small maps with 11, 10, 9, 8, 7 and 6 cables. The next cable to go is orange',
                'Two spanning trees that start at F, with the order of the cables',
                'The net without the cable BE: A and B are dark. The bridges AD, BC, BD and BE lead across',
                'The net with the new cable AD. The ring A, B, E, D is orange',
                'Ten small maps of four islands with three cables each. Two of them are a ring of three',
                'Six steps: spanning tree, open the rings, let it grow, it exists, exchange, count']),
    'vi': dict(
        cables='{} sợi cáp', wide='hết láng giềng rồi mới đi xa', deep='đi xa hết mức', bridge='cầu', cable='cáp', new='sợi mới', lost='đã mất', ring='vòng',
        road=[('Cây khung', 'lưới trong lưới'), ('Mở các vòng', 'mỗi vòng gỡ một sợi'), ('Để lưới lớn dần', 'chỉ sang đảo tối'), ('Khi nào có', 'khi đồ thị liên thông'),
              ('Đổi cạnh', 'thêm một, bớt một'), ('Đếm', 'số cách chọn trừ số vòng')],
        titles=['Bản đồ bảy đảo từ A đến G và mười một chiếc cầu',
                'Sáu sợi cáp dưới các cầu AB, BE, CE, CF, DE và EF. G tối, và C, E, F là một vòng',
                'Sáu bản đồ nhỏ với 11, 10, 9, 8, 7 và 6 sợi cáp. Sợi sắp gỡ có màu cam',
                'Hai cây khung xuất phát từ F, có ghi thứ tự các sợi cáp',
                'Tấm lưới thiếu sợi BE: A và B tối. Các cầu AD, BC, BD và BE bắc sang bên kia',
                'Tấm lưới có thêm sợi AD. Vòng A, B, E, D màu cam',
                'Mười bản đồ nhỏ của bốn đảo, mỗi bản ba sợi cáp. Hai bản là vòng ba đảo',
                'Sáu bước: cây khung, mở các vòng, để lưới lớn dần, khi nào có, đổi cạnh, đếm']),
}


def isle(s, x, y, word='', fill=GOLD, r=16):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')
    if word:
        s.text(x, y + 5.5, word, bold=True)


def net(s, cables, isles=ISLES, x=0, y=0, k=1.0, r=16, hot=(), tall=1.0, dark='', wood=BRIDGES, wide=9, thick=3):
    """The islands, the bridges as broad pale strips, and the cables on them. The cables in hot are orange."""
    p = {v: (x + k * a, y + k * tall * b) for v, (a, b) in AT.items() if v in isles}
    for a, b in wood:
        s.line(*p[a], *p[b], WOOD, wide)
    for a, b in cables:
        s.line(*p[a], *p[b], ORANGE if a + b in hot else INK, thick * 2 if a + b in hot else thick)
    for v in p:
        isle(s, *p[v], v, DARK if v in dark else GOLD, r)
    return p


def key(s, t, x, y):
    s.line(x, y, x + 34, y, WOOD, 9)
    s.text(x + 44, y + 5, t['bridge'], at='start', size=15)
    s.line(x, y + 24, x + 34, y + 24, WOOD, 9)
    s.line(x, y + 24, x + 34, y + 24, INK, 3)
    s.text(x + 44, y + 29, t['cable'], at='start', size=15)


def bridges(t, num):
    s = Sheet(700, 240)
    net(s, [], x=20)
    return s


def hat(t, num):
    s = Sheet(700, 240)
    left = [c for c in BRIDGES if c not in DROPPED]
    p = net(s, left, x=20, dark='G')
    s.text(p['F'][0] - 24, p['F'][1] - 48, t['ring'], bold=True)
    key(s, t, 550, 190)
    return s


def openings(t, num):
    s = Sheet(700, 424)
    now = list(BRIDGES)
    for i in range(6):
        x, y = 8 + 232 * (i % 3), 8 + 206 * (i // 3)
        s.rect(x, y, 220, 196, SAND, r=9)
        cable = RINGS[i][1] if i < 5 else ''
        net(s, now, x=x + 6, y=y + 8, k=.325, r=12, hot=[cable], tall=2.1, wood=[])
        s.text(x + 110, y + 182, t['cables'].format(len(now)))
        now = [c for c in now if c != cable]
    return s


def grown(t, num):
    s = Sheet(700, 250)
    for x, cables, words in ((2, WIDE, t['wide']), (350, DEEP, t['deep'])):
        p = net(s, cables, x=x, y=46, k=.57, r=14, tall=1.45, wide=7)
        s.text(x + 180, 28, words, bold=True)
        for i, (a, b) in enumerate(cables):
            mx, my = (p[a][0] + p[b][0]) / 2, (p[a][1] + p[b][1]) / 2
            s.add(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="10" fill="#fff" stroke="{INK}" stroke-width="1"/>')
            s.text(mx, my + 5, i + 1, size=14)
    return s


def across(t, num):
    s = Sheet(700, 240)
    p = net(s, [c for c in NET if c != 'BE'], x=20, dark='AB')
    for a, b in ACROSS:
        s.line(*p[a], *p[b], ORANGE, 5, '9 8')
    for v in ISLES:
        isle(s, *p[v], v, DARK if v in 'AB' else GOLD)
    key(s, t, 550, 190)
    return s


def swap(t, num):
    s = Sheet(700, 240)
    p = net(s, [*NET, 'AD'], x=40, hot=['AB', 'BE', 'DE', 'AD'])
    s.text(p['A'][0] - 2, 134, t['new'], at='end')
    key(s, t, 550, 190)
    return s


def ten(t, num):
    s = Sheet(700, 320)
    for i, cables in enumerate(TEN):
        x, y = 8 + 138 * (i % 5), 8 + 156 * (i // 5)
        good = is_net('ABDE', cables)
        s.rect(x, y, 130, 146, SAND if good else '#fff', None if good else GREY, 1.5, r=9)
        dark = '' if good else next(v for v in 'ABDE' if v not in ''.join(cables))
        net(s, cables, 'ABDE', x=x + 2, y=y + 2, k=.39, r=12, hot=() if good else cables, tall=1.5, dark=dark, wood=SMALL, wide=6, thick=2.5)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    assert part(NET) == ISLES
    for n, (picture, title) in enumerate(zip([bridges, hat, openings, grown, across, swap, ten, road], t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
