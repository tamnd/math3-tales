"""The pictures of S1 3.1: six life jackets in a long row and seven people close together, then all seven on board with a jacket each, and later the other way round.

The people are data: PEOPLE has each one once, and WEARS says who has a jacket in each picture. The asserts compare them with the tale.
"""
import kit
from landing import CREAM, INK, WOOD, crate, ferry_side, waves
from sheet import Sheet, both

ORANGE, EDGE = '#ef7d2d', '#8f3f12'
PEOPLE = dict(                                                                     # from the left to the right, and how high the shoulder is
    baker=('nell', dict(h=132, coat='#8f4a63', hair='#d2a24a')),
    boy=('alice', dict(h=92, coat='#4f8f8a', hair='#8a5a2b')),
    hat=('dealer', dict(h=138, coat='#56684a', hair='#3b2f28')),
    alice=('alice', {}),
    oliver=('oliver', {}),
    aunt=('clara', dict(h=126, coat='#54608f', hair='#5b3c22')),
    uncle=('edmund', dict(h=134, coat='#7d6a52', hair='#2f2320')),
)
HEIGHT = dict(oliver=118, alice=104)
ROW, LATE = 6, 7                                                                   # the jackets in the row, and with the one under the cat
FIRST = ['alice', 'hat']                                                           # the first two with a jacket
WEARS = [name for name in PEOPLE if name != 'oliver']

assert len(PEOPLE) == LATE == 7 and ROW == 6
assert len(WEARS) == ROW                                                           # one for each, and Oliver has none
assert (ROW - len(FIRST), len(PEOPLE) - len(FIRST)) == (4, 5)                      # four jackets for five people: not enough


def jacket(x, y, k=1.0, turn=0):
    """A life jacket that lies on the boards; (x, y) is its middle. It is 46 wide and 54 high."""
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{EDGE}" stroke-width="2.4" stroke-linejoin="round"><path d="M-9 -27 Q0 -18 9 -27 L19 -24 Q15 -10 23 -4 V24 Q0 30 -23 24 V-4 Q-15 -10 -19 -24 Z" fill="{ORANGE}"/>'
            f'<path d="M0 -21 V27" fill="none"/><path d="M-22 6 H22" stroke="#fff7dc" stroke-width="6"/><path d="M-22 16 H22" stroke="{INK}" stroke-width="2.6"/><rect x="-4" y="12" width="8" height="8" fill="{CREAM}" stroke-width="1.6"/></g>')


def someone(name, x, y, k, look=1, arm=None, *, dressed=False):
    """One of them at (x, y), with or without a jacket."""
    who, other = PEOPLE[name]
    g = kit.person((who, other), x, y, k, look, arm)
    if dressed:
        top = -(other.get('h') or HEIGHT[name]) + 34
        low = top + (34 if name == 'boy' else 42)
        g += (f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{EDGE}" stroke-width="2.2" stroke-linejoin="round"><path d="M-12 {top} Q0 {top + 9} 12 {top} Q12 {top + 12} 17 {top + 16} L18 {low} H-18 L-17 {top + 16} Q-12 {top + 12} -12 {top} Z" fill="{ORANGE}"/>'
              f'<path d="M3 {top + 5} V{low}" fill="none"/><path d="M-17 {top + 23} H17" stroke="#fff7dc" stroke-width="5"/></g>')
    return g


def quay(s, edge=196):
    """A wide landing, seen a little from above: the boards, and behind them the water with the ferry that waits."""
    s.rect(0, 0, s.w, s.h, '#dff0f4')
    s.add('<circle cx="86" cy="42" r="24" fill="#fbdc86"/>')
    s.path('M0 104 Q120 62 250 92 T520 84 T700 100 V112 H0 Z', fill='#c6d9c0')
    s.rect(0, 104, s.w, edge - 104, '#9dcbd8')
    waves(s, ((40, 150), (128, 176), (330, 130), (20, 120)))
    s.add(ferry_side(560, 150, .8))
    s.rect(0, edge, s.w, s.h - edge, '#d6b384')
    s.rect(0, edge, s.w, 8, WOOD)
    for y in range(edge + 46, s.h, 44):
        s.line(0, y, s.w, y, '#b98f5e', 2)
    for i, y in enumerate(range(edge + 8, s.h, 44)):
        for x in range(90 + 110 * (i % 2), s.w, 240):
            s.line(x, y, x, min(y + 40, s.h), '#b98f5e', 2)


TEXT = {
    'en': dict(row='People stand close together on the landing, and in front of them life jackets lie in a long row with much room between them', some='Alice and the man with the hat wear a life jacket, and the other jackets still lie on the boards',
               none='No jacket lies on the boards any more, and the people stand there in orange jackets, but Oliver is in his striped shirt', cat='Euclid sleeps on something orange with two holes for the arms',
               board='Seven people stand on the ferry in a row, and each one wears an orange life jacket',
               hat='Euclid sleeps rolled up in a tall black hat that stands upside down, and his tail hangs over the brim',
               after='The jackets lie close together, and the people stand far apart along the whole landing', table='Cups stand close together on a table, and spoons lie in a long row'),
    'vi': dict(row='Mọi người đứng sát nhau trên bến, trước mặt là những chiếc áo phao xếp thành hàng dài, cái nọ cách cái kia một quãng xa', some='Alice và chú đội mũ đã mặc áo phao, những chiếc áo khác còn nằm trên sàn gỗ',
               none='Trên sàn hết áo phao, mọi người mặc áo màu cam, còn Oliver vẫn mặc áo kẻ sọc', cat='Euclid ngủ trên một thứ màu cam có hai lỗ xỏ tay',
               board='Bảy người đứng thành hàng trên đò, ai cũng mặc áo phao màu cam',
               hat='Euclid cuộn tròn ngủ trong chiếc mũ cao màu đen đặt ngửa, cái đuôi thò ra ngoài vành mũ',
               after='Áo phao nằm sát nhau, còn mọi người đứng rải rác khắp bến', table='Mấy chiếc cốc đứng sát nhau trên bàn, mấy chiếc thìa nằm thành hàng dài'),
}


def draw(lang, t, num):
    names = list(PEOPLE)

    # 1: the long row and the close group
    s = Sheet(700, 400)
    quay(s)
    for i, name in enumerate(names):
        s.add(someone(name, 196 + 51 * i, 286, .98, 1 if i % 3 != 2 else -1))
    for i in range(ROW):
        s.add(jacket(58 + 117 * i, 352, .98))
    s.save('01', lang, t['row'])

    # 2: two have a jacket
    s = Sheet(700, 400)
    quay(s)
    for i, name in enumerate(names):
        s.add(someone(name, 196 + 51 * i, 286, .98, 1 if i % 3 != 2 else -1, dressed=name in FIRST))
    for i in range(len(FIRST), ROW):
        s.add(jacket(58 + 117 * i, 352, .98))
    s.save('02', lang, t['some'])

    # 3: one has none
    s = Sheet(700, 360)
    quay(s, 176)
    for i, name in enumerate(names):
        s.add(someone(name, 62 + 96 * i, 322, 1.24, 1 if i < 4 else -1, -40 if i % 2 else None, dressed=name in WEARS))
    s.save('03', lang, t['none'])

    # 4: under the cat
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#e9dcc0')
    s.rect(0, 112, 700, 248, '#d6b384')
    for y in (112, 170, 232, 300):
        s.line(0, y, 700, y, '#b98f5e', 2.5)
    for x in (60, 560):
        s.add(crate(x - 20, 160, 2.1), crate(x - 8, 160 - 96, 1.5))
    s.add(jacket(340, 222, 4.1, 90))
    s.add(sleeping_cat(330, 256, 1.75))
    s.save('04', lang, t['cat'])

    # 5: on board, one jacket for each
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#dff0f4')
    s.add('<circle cx="86" cy="42" r="24" fill="#fbdc86"/>')
    s.path('M0 124 Q120 82 250 112 T520 104 T700 120 V132 H0 Z', fill='#c6d9c0')
    s.rect(0, 124, 700, 236, '#9dcbd8')
    waves(s, ((20, 160), (330, 150), (640, 170), (20, 338), (300, 346), (560, 340)))
    dressed = [*WEARS, 'oliver']
    assert len(dressed) == LATE and set(dressed) == set(PEOPLE)                    # seven people and seven jackets
    s.path('M52 224 H648 L640 280 H60 Z', fill='#8a6238')
    for i, name in enumerate(names):
        s.add(someone(name, 92 + 86 * i, 290, 1.24, 1 if i < 4 else -1, None if i % 3 else 40, dressed=True))
    s.path('M30 262 H670 L640 332 H64 Z', fill=WOOD, stroke='#8a6238', width=3)
    s.path('M36 278 H664 M44 300 H655', stroke='#8a6238', width=2, opacity=0)
    s.path('M20 334 q25 -9 50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0', stroke='#fff', width=4, opacity=0, extra='stroke-linecap="round"')
    s.save('05', lang, t['board'])

    # 6: after the race
    s = Sheet(700, 400)
    quay(s)
    for i, name in enumerate(reversed(names)):
        s.add(someone(name, 42 + 102 * i, 286, .98, -1 if i < 3 else 1, 50 if i in (0, 3, 6) else None))
    for i in range(LATE):
        s.add(jacket(185 + 54 * i, 352, .98))
    s.save('06', lang, t['after'])

    # 7: another bed
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#e9dcc0')
    s.rect(0, 150, 700, 150, '#d6b384')
    for y in (150, 196, 250):
        s.line(0, y, 700, y, '#b98f5e', 2.5)
    s.add(hat_bed(350, 272))
    s.save('07', lang, t['hat'])

    # 8: now you
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#fbf3e2')
    s.add('<ellipse cx="350" cy="180" rx="340" ry="138" fill="#dcb98a"/><ellipse cx="350" cy="172" rx="340" ry="138" fill="#ecd2a8"/>')
    cups, spoons = 5, 4
    assert cups == spoons + 1                                                      # the long row of spoons is one too few
    for i, c in enumerate(('#3f78b5', '#cf4a3c', '#edc03e', '#5f8f5b', '#8161ab')[:cups]):
        s.add(f'<g transform="translate({210 + 70 * i} 120)" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"><path d="M23 -12 C42 -15 41 15 19 11" fill="none" stroke-width="5.5"/><path d="M-24 -24 L-19 24 Q0 30 19 24 L24 -24 Z" fill="{c}"/><ellipse cy="-24" rx="24" ry="7" fill="{CREAM}"/></g>')
    for i in range(spoons):
        s.add(f'<g transform="translate({124 + 146 * i} 224)" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"><path d="M-6 0 L58 0" stroke-width="10"/><path d="M-6 0 L58 0" stroke="#c98f4e" stroke-width="6"/><ellipse cx="-24" rx="22" ry="13" fill="#c98f4e"/></g>')
    s.save('08', lang, t['table'])


def sleeping_cat(x, y, k):
    """Euclid rolled up, with his eyes shut; (x, y) is the middle of his base."""
    c, soft = '#26241f', '#5a564a'
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-52 2 C-62 -40 -20 -54 10 -46 C40 -40 52 -10 44 2 Q0 12 -52 2 Z" fill="{c}"/><path d="M-50 -2 C-34 12 2 14 20 5" fill="none" stroke="{soft}" stroke-width="13" stroke-linecap="round"/>'
            f'<path d="M-50 -2 C-34 12 2 14 20 5" fill="none" stroke="{c}" stroke-width="10" stroke-linecap="round"/><path d="M19 -18 L17 -42 L31 -33 Z M41 -33 L54 -42 L53 -18 Z" fill="{c}" stroke="{soft}" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<ellipse cx="36" cy="-16" rx="21" ry="18" fill="{c}" stroke="{soft}" stroke-width="1.6"/><path d="M24 -17 q4 4 8 0 M40 -17 q4 4 8 0" fill="none" stroke="{CREAM}" stroke-width="2" stroke-linecap="round"/><path d="M33.500 -9 h5 l-2.5 3 Z" fill="#d98a8a"/></g>')


def hat_bed(x, y):
    """The tall hat upside down, and the cat in it; (x, y) is the middle of its base."""
    c, soft, felt = '#26241f', '#5a564a', '#57493f'
    return (f'<g transform="translate({x} {y})" stroke-linejoin="round"><ellipse cy="-150" rx="128" ry="26" fill="{felt}" stroke="{INK}" stroke-width="3"/><ellipse cy="-152" rx="86" ry="15" fill="#2c241f"/>'
            f'<path d="M-76 -152 C-70 -206 -10 -218 30 -206 C66 -196 82 -176 78 -150 Q0 -136 -76 -152 Z" fill="{c}"/>'
            f'<path d="M14 -186 L10 -226 L35 -208 Z M54 -208 L78 -226 L77 -186 Z" fill="{c}" stroke="{soft}" stroke-width="2"/><ellipse cx="44" cy="-178" rx="37" ry="32" fill="{c}" stroke="{soft}" stroke-width="2"/>'
            f'<path d="M22 -180 q7 7 14 0 M51 -180 q7 7 14 0" fill="none" stroke="{CREAM}" stroke-width="3" stroke-linecap="round"/><path d="M39.500 -166 h9 l-4.500 5 Z" fill="#d98a8a"/>'
            f'<path d="M-86 -152 Q-82 -40 -70 -6 Q0 12 70 -6 Q82 -40 86 -152 Q0 -124 -86 -152 Z" fill="{felt}" stroke="{INK}" stroke-width="3"/><path d="M-84 -120 Q0 -92 84 -120 L82 -96 Q0 -68 -82 -96 Z" fill="#b98f5e"/>'
            f'<path d="M-128 -150 Q0 -92 128 -150 Q118 -116 0 -118 Q-118 -116 -128 -150 Z" fill="{felt}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M-62 -152 C-84 -176 -118 -160 -116 -122 C-114 -96 -128 -84 -140 -92" fill="none" stroke="{soft}" stroke-width="18" stroke-linecap="round"/><path d="M-62 -152 C-84 -176 -118 -160 -116 -122 C-114 -96 -128 -84 -140 -92" fill="none" stroke="{c}" stroke-width="14" stroke-linecap="round"/></g>')


both(draw, TEXT)
