"""The pictures of S1 6.4: seven dancers, three with hats and four without, and the three rings of rope with the whole and its two parts.

The seven dancers are data and stay the same in all pictures. A picture only says where each one is: in the dance or at the soup.
"""
import kit
from landing import CREAM, DARK, INK, WOOD, guest, meadow, whole_and_parts
from sheet import Sheet, both

# name: (coat, hair, hat)
DANCERS = {
    'a': ('#3f78b5', '#2f2320', True), 'b': ('#b5506a', '#c9742e', False), 'c': ('#6f7f3a', '#8a5a2b', False), 'd': ('#8161ab', '#4a3326', True),
    'e': ('#2f7f7a', '#2b2622', False), 'f': ('#c98f4e', '#4a3326', True), 'g': ('#7a5a3a', '#d9b25a', False),
}
HATS, BARE = [n for n, d in DANCERS.items() if d[2]], [n for n, d in DANCERS.items() if not d[2]]
assert (len(HATS), len(BARE), len(DANCERS)) == (3, 4, 7)
TALL = 122

TEXT = {
    'en': dict(wait='Seven dancers stand in a row on the grass, some with yellow hats, and Farlo stands beside them', first='The dancers with hats dance on the left, and the dancers without hats come in on the right',
               second='The dancers without hats dance on the left, and the dancers with hats come in on the right', soup1='The dancers with hats stand at the soup pot, and the dancers without hats dance',
               soup2='The dancers without hats stand at the soup pot, and the dancers with hats dance', rings='Three rings of rope: the number 7 in the upper one, the dancers with hats and the dancers without hats in the two lower ones',
               cat='Euclid the cat sits in a yellow hat on the grass, and a dancer without a hat sits beside him with a bowl', cups='Cups on a table, some with a spoon in them and some without'),
    'vi': dict(wait='Bảy bạn nhảy đứng thành hàng trên cỏ, có bạn đội mũ vàng, chú Farlo đứng bên cạnh', first='Các bạn đội mũ nhảy ở bên trái, các bạn đầu trần vào sau ở bên phải',
               second='Các bạn đầu trần nhảy ở bên trái, các bạn đội mũ vào sau ở bên phải', soup1='Các bạn đội mũ đứng bên nồi canh, các bạn đầu trần đang nhảy',
               soup2='Các bạn đầu trần đứng bên nồi canh, các bạn đội mũ đang nhảy', rings='Ba vòng dây thừng: vòng trên có số 7, hai vòng dưới là các bạn đội mũ và các bạn đầu trần',
               cat='Mèo Euclid ngồi trong chiếc mũ vàng trên cỏ, một bạn đầu trần ngồi bên cạnh, tay bưng bát canh', cups='Những chiếc cốc trên bàn, chiếc có thìa, chiếc không'),
}


def hat(x=0, y=0, k=1.0, turn=0):
    """A straw hat with a red band. (x, y) is the middle of the head below it, 15.5 in radius."""
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})"><path d="M-15 -7 V-20 Q-14 -34 1 -34 Q15 -33 15 -20 V-7 Z" fill="#edc03e" stroke="{INK}" stroke-width="1.8"/><path d="M-14 -12 H15" stroke="#cf4a3c" stroke-width="6"/>'
            f'<path d="M-29 -5 Q0 -14 29 -5 Q0 4 -29 -5 Z" fill="#edc03e" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/></g>')


def dancer(name, x, y, k=.86, look=1, arm=None, lean=0, hatted=None):
    coat, hair, has = DANCERS[name]
    body = kit.person(('clara', dict(h=TALL, coat=coat, hair=hair)), 0, 0, 1, 1, arm)
    return f'<g transform="translate({x} {y}) rotate({lean}) scale({k * look} {k})">{body}{hat(0, 17 - TALL) if (has if hatted is None else hatted) else ""}</g>'


def seated(name, x, y, k):
    """A dancer without a hat sits on the grass at (x, y), looks at us and holds a bowl."""
    coat, hair, _ = DANCERS[name]
    arms = ''.join(f'<path d="M{side * 13} -50 L{side * 23} -28 L{side * 11} -23" fill="none" stroke="{colour}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>' for side in (-1, 1) for colour, w in (('#fff', 10), (coat, 7.4)))
    return (f'<g transform="translate({x} {y}) scale({k})"><ellipse cy="3" rx="46" ry="6" fill="#7f9d63"/><path d="M-12 2 h-10 M12 2 h10" stroke="#3b3a36" stroke-width="8" stroke-linecap="round"/><path d="M-12 -24 Q-44 -10 -38 0 Q0 9 38 0 Q44 -10 12 -24 Z" fill="{coat}"/>'
            f'<path d="M-11 -56 H11 L16 -12 H-16 Z" fill="{coat}" stroke="{coat}" stroke-width="6" stroke-linejoin="round"/>{arms}<path d="M-13 -31 H13 Q11 -17 0 -17 Q-11 -17 -13 -31 Z" fill="#fff" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/><circle cx="-12" cy="-23" r="4.4" fill="{kit.SKIN}"/><circle cx="12" cy="-23" r="4.4" fill="{kit.SKIN}"/>'
            f'<circle cy="-77" r="17" fill="{hair}"/><path d="M-17 -77 Q-20 -60 -15 -56 M17 -77 Q20 -60 15 -56" stroke="{hair}" stroke-width="6" stroke-linecap="round"/><circle cy="-74" r="14.5" fill="{kit.SKIN}"/><path d="M-14 -78 Q0 -92 14 -78 Q4 -84 0 -84 Q-6 -84 -14 -78 Z" fill="{hair}"/><circle cx="-5" cy="-75" r="1.8" fill="{INK}"/><circle cx="5" cy="-75" r="1.8" fill="{INK}"/><path d="M-4 -68 q4 3.5 8 0" fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round"/></g>')


def dance(s, names, x, step, y, k=.86):
    """The names turn and hop: every second one looks the other way and is a little higher."""
    for i, n in enumerate(names):
        up = i % 2
        s.add(f'<ellipse cx="{x + step * i}" cy="{y + 3}" rx="{20 - 5 * up}" ry="4" fill="#7f9d63"/>')
        s.add(dancer(n, x + step * i, y - 12 * up, k, -1 if up else 1, (84, 62)[up], (6, -6)[up]))


def pot(s, x, y):
    """The soup on its stand."""
    s.add(f'<g transform="translate({x} {y})" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"><path d="M-44 0 L-30 -34 M44 0 L30 -34" stroke="{DARK}" stroke-width="7" stroke-linecap="round"/><path d="M-52 -84 Q-56 -26 -26 -22 H26 Q56 -26 52 -84 Z" fill="#4a5560"/><ellipse cy="-84" rx="52" ry="14" fill="#d9883a"/>'
          '<path d="M-20 -86 h1 M8 -81 h1 M24 -88 h1 M-4 -91 h1" stroke="#5f8f5b" stroke-width="7" stroke-linecap="round"/><path d="M-56 -66 q-12 2 -8 14 M56 -66 q12 2 8 14" fill="none" stroke-width="5"/></g>')
    for dx in (-22, 2, 26):
        s.path(f'M{x + dx} {y - 104} q-9 -12 0 -22 q9 -10 0 -22', stroke='#fff', width=4, opacity=0, extra='stroke-linecap="round" stroke-opacity=".9"')


def soup(s, names, x, step, y, look=1, k=.86):
    """The names stand at the pot with a bowl in their hand."""
    for i, n in enumerate(names):
        px = x + step * i
        s.add(dancer(n, px, y, k, look, -8), f'<path d="M{px + look * 32} {y - 74} h22 q-2 14 -11 14 q-9 0 -11 -14 Z" fill="#fff" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>' if look > 0 else
              f'<path d="M{px - 54} {y - 74} h22 q-2 14 -11 14 q-9 0 -11 -14 Z" fill="#fff" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>')


def draw(lang, t, num):
    g = 326
    # 1: they wait
    s = Sheet(700, 370)
    meadow(s, 130)
    s.add(guest('farlo', 62, g, 1.1, 1, 30))
    for i, n in enumerate(DANCERS):
        s.add(dancer(n, 168 + 82 * i, g, .96, -1))
    s.save('01', lang, t['wait'])

    # 2 and 3: one part comes after the other
    for name, title, one, two in (('02', 'first', HATS, BARE), ('03', 'second', BARE, HATS)):
        assert sorted([*one, *two]) == sorted(DANCERS)
        s = Sheet(700, 370)
        meadow(s, 130)
        s.add(guest('farlo', 44, 198, .74, 1, 50))
        s.add(kit.person('oliver', 610, 192, .7, -1, 6 if name == '03' else None), kit.person('alice', 654, 192, .7, -1))
        start, step = 58, 88
        dance(s, one, start, step, g)
        dance(s, two, start + step * len(one) + 46, step, g)
        s.save(name, lang, t[title])

    # 4 and 5: one part eats, and the other part dances on
    for name, title, dancing, eating in (('04', 'soup1', BARE, HATS), ('05', 'soup2', HATS, BARE)):
        assert sorted([*dancing, *eating]) == sorted(DANCERS)
        s = Sheet(700, 400)
        meadow(s, 130)
        s.add(guest('farlo', 50, 222, .8, 1, 50))
        s.add(kit.person('oliver', 612, 206, .74, 1 if name == '05' else -1), kit.person('alice', 656, 206, .74, -1))
        dance(s, dancing, 54 if name == '04' else 70, 86, 352)
        pot(s, 632, 362)
        soup(s, eating, 560 - 72 * (len(eating) - 1) - (20 if name == '04' else 18), 72, 352)
        s.save(name, lang, t[title])

    # 6: the whole and its two parts
    s, k = Sheet(700, 440), 1.15
    s.rect(0, 0, 700, 440, CREAM)
    at = whole_and_parts(s, 350 - 350 * k, -12, k)
    x, y = at['whole']
    s.text(x, y + 34, str(len(DANCERS)), size=100, bold=True)
    for side, names, step in (('left', HATS, 56), ('right', BARE, 48)):                    # the number lies in the ring too, so a hand covers both
        x, y = at[side]
        for i, n in enumerate(names):
            s.add(dancer(n, x + step * (i - (len(names) - 1) / 2), y + 62, .62))
        s.text(x, y - 30, str(len(names)), size=52, bold=True)
    s.save('06', lang, t['rings'])

    # 7: a hat for a cat
    s = Sheet(700, 360)
    meadow(s, 120)
    s.add(seated('d', 220, 318, 2.3))
    s.add(f'<g transform="translate(466 308) scale(.78)"><ellipse cy="16" rx="150" ry="18" fill="#7f9d63"/><path d="M-140 0 Q0 -36 140 0 Q0 42 -140 0 Z" fill="#edc03e" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><ellipse cy="-8" rx="78" ry="18" fill="#a9802a" stroke="{INK}" stroke-width="2.4"/>'
          + kit.cat(0, 0, 2.3, '#26241f', -1) + f'<path d="M-78 -6 Q-74 14 0 15 Q74 14 78 -6 L76 6 Q50 24 0 25 Q-50 24 -76 6 Z" fill="#cf4a3c" stroke="{INK}" stroke-width="2"/></g>')
    s.save('07', lang, t['cat'])

    # 8: now you
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#fbf3e2')
    s.rect(0, 190, 700, 100, '#dcb98a')
    s.line(0, 190, 700, 190, WOOD, 3)
    for i, n in enumerate(DANCERS):
        x = 66 + 92 * i
        if n in HATS:
            s.add(f'<g transform="translate({x} 180) rotate(14)" stroke="{INK}" stroke-width="2"><path d="M-4 0 V-76 H4 V0 Z" fill="#c3d0d6"/><ellipse cy="-94" rx="14" ry="22" fill="#dfe7ea"/></g>')
        s.add(f'<g transform="translate({x} 200)" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"><path d="M26 -34 C50 -38 48 -4 22 -8" fill="none" stroke-width="6"/><path d="M-28 -50 L-22 20 Q0 28 22 20 L28 -50 Q0 -40 -28 -50 Z" fill="#3f78b5"/><path d="M-28 -50 Q0 -40 28 -50" fill="none"/></g>')
    s.save('08', lang, t['cups'])


both(draw, TEXT)
