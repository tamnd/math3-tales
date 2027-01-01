"""The pictures of S1 2.4: seven passengers on a ferry with ten seats, first anywhere and then front bench first.

Seats 1 to 5 are the front bench from the left, nearer to the reader. Seats 6 to 10 are the bench behind. Carla has no seat.
"""
import kit
from landing import DARK, INK, WOOD, cloud, ferry, head, oak, seat, waves
from sheet import Sheet, both

ANYWHERE = {1: 'red', 3: 'blue', 4: 'yellow', 6: 'purple', 7: 'green', 9: 'dark', 10: 'pink'}     # seat: hat
MOVES = {9: 2, 10: 5}                                                                          # two passengers go to the front bench
TIDY = {MOVES.get(n, n): hat for n, hat in ANYWHERE.items()}
COLOUR = dict(red='#cf4a3c', blue='#3f78b5', yellow='#edc03e', purple='#8161ab', green='#4f9a5b', dark='#4a5560', pink='#ee9dba')
FREE = '#a97f4c'                                                                                # an empty seat is bare wood, for Carla's cap is white
FIRST_CALL, SECOND_CALL = 8, 6                                                                  # what Carla calls before she finds a better way
POTATOES = 7

assert len(ANYWHERE) == len(TIDY) == POTATOES == 7 and sorted(TIDY) == [1, 2, 3, 4, 5, 6, 7]
assert [k for k, hat in ANYWHERE.items() if hat == 'green'] == [k for k, hat in TIDY.items() if hat == 'green'] == [7]     # the lady never gets up
assert 7 not in (FIRST_CALL, SECOND_CALL) and 10 - len(TIDY) == 3 and len([n for n in TIDY if n <= 5]) == 5


def water(s):
    s.rect(0, 0, s.w, s.h, '#9dcbd8')
    waves(s, [(x, y) for x, y in ((40, 40), (210, 28), (430, 36), (620, 60), (20, 200), (655, 210), (70, 350), (280, 372), (500, 366), (630, 340)) if y < s.h - 8])


def landing(s, y=404):
    """The boards at the lower edge. Who stands here is next to the front bench."""
    s.rect(0, y, s.w, s.h - y, WOOD)
    s.line(0, y, s.w, y, DARK, 2.5)
    for x in range(20, s.w, 60):
        s.line(x, y, x - 8, s.h, DARK, 1.2)


def boat_from_above(s, seats, x=150, y=62, k=1.5, carla=True):
    """The ferry with its passengers, and Carla behind the benches with the long oar."""
    def one(px, py, kk, number):
        g = head(px, py, kk, 0, COLOUR[seats[number]])
        if seats[number] == 'green':                                               # the lady has a flower on her hat
            g += ''.join(f'<circle cx="{px + kk * (7 + a):.1f}" cy="{py + kk * (-7 + b):.1f}" r="{3.1 * kk:.1f}" fill="#fff" stroke="{INK}" stroke-width=".8"/>' for a, b in ((0, -4), (4, -1), (2.5, 4), (-2.5, 4), (-4, -1))) + f'<circle cx="{px + 7 * kk:.1f}" cy="{py - 7 * kk:.1f}" r="{2.6 * kk:.1f}" fill="#edc03e"/>'
        return g
    if carla:
        s.add(f'<rect x="{x - 34 * k:.1f}" y="{y + 54 * k:.1f}" width="{56 * k:.1f}" height="{62 * k:.1f}" rx="{10 * k:.1f}" fill="{WOOD}" stroke="{DARK}" stroke-width="2.5"/>')
    ferry(s, x, y, k, seats, one, FREE)
    if carla:
        cx, cy = x - 12 * k, y + 85 * k
        s.line(cx + 16 * k, cy + 2 * k, cx - 48 * k, cy + 104 * k, DARK, 5 * k)
        s.add(f'<ellipse cx="{cx - 46 * k:.1f}" cy="{cy + 100 * k:.1f}" rx="{6 * k:.1f}" ry="{15 * k:.1f}" transform="rotate(32 {cx - 46 * k:.1f} {cy + 100 * k:.1f})" fill="{WOOD}" stroke="{DARK}" stroke-width="2"/>'
              f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{13 * k:.1f}" ry="{19 * k:.1f}" fill="#1f6f8f" stroke="{INK}" stroke-width="2"/><circle cx="{cx + 12 * k:.1f}" cy="{cy + 13 * k:.1f}" r="{4.5 * k:.1f}" fill="#b98058"/>'
              f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{11.5 * k:.1f}" fill="#fff" stroke="{INK}" stroke-width="2"/><path d="M{cx + 10 * k:.1f} {cy - 8 * k:.1f} Q{cx + 19 * k:.1f} {cy} {cx + 10 * k:.1f} {cy + 8 * k:.1f} Z" fill="{INK}"/>')


def bowl(x, y, k=1.0, colour='#3f78b5', steam=False):
    """A bowl of soup that stands on (x, y), 64 k wide."""
    g = f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"><path d="M-32 -28 C-30 -6 -18 0 0 0 C18 0 30 -6 32 -28 Z" fill="{colour}"/><ellipse cy="-28" rx="32" ry="9" fill="#f3cf86"/>'
    if steam:
        g += '<path d="M-8 -44 q-6 -8 0 -15 t0 -15 M9 -44 q-6 -8 0 -15 t0 -15" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round"/>'
    return g + '</g>'


def bank(s, ground):
    """The other bank, where the cook has his table."""
    s.rect(0, 0, s.w, s.h, '#dff0f4')
    s.add(cloud(330, 54), cloud(560, 92, .7))
    s.rect(0, ground - 96, s.w, 70, '#9dcbd8')
    waves(s, [(40, ground - 70), (250, ground - 60), (470, ground - 72)])
    s.path(f'M0 {ground - 30} Q{s.w * .4} {ground - 54} {s.w} {ground - 36} V{s.h} H0 Z', fill='#abc98d')


def cook(x, y, k, look, arm):
    """The cook on the other bank: a white coat and a tall white hat."""
    return kit.person(('edmund', dict(coat='#f7f3e8', hair='#5a4632', h=130)), x, y, k, look, arm) + (
        f'<g transform="translate({x} {y}) scale({k * look} {k})" fill="#fff" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"><path d="M-15 -122 L-17 -140 Q-28 -152 -14 -158 Q-8 -168 2 -162 Q14 -168 18 -156 Q28 -148 16 -139 L15 -122 Q0 -128 -15 -122 Z"/></g>')


def table(s, x, y, w, ground):
    for a in (x + 24, x + w - 36):
        s.rect(a, y, 12, ground - y, DARK)
    s.rect(x, y, w, 16, WOOD, DARK, 2, r=4)


def hand(x, y, up, k=1.0, side=1):
    """A hand with up fingers in the air. side: where the thumb is."""
    g = f'<g transform="translate({x} {y}) scale({k * side} {k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" fill="{kit.SKIN}">'
    fingers = [(-17, -40, -14), (-6, -47, -4), (6, -45, 5), (17, -36, 15)]
    if up == 5:
        g += '<path d="M16 2 Q34 -4 40 -18 Q44 -26 36 -28 Q30 -28 26 -18 L16 -12 Z"/>'
    for i, (a, top, turn) in enumerate(fingers):
        if up == 5 or i < up:
            g += f'<rect x="{a - 5.5}" y="{top}" width="11" height="{-top - 2}" rx="5.5" transform="rotate({turn} {a} -8)"/>'
    g += '<path d="M-22 -14 Q-24 16 -10 20 H10 Q24 16 22 -14 Q0 -20 -22 -14 Z"/>'
    if up != 5:
        g += ''.join(f'<path d="M{a} -16 v11" fill="none"/>' for a in (0, 11)) + '<path d="M22 -2 Q8 -8 -2 0 Q-4 8 6 8 L20 10" />'
    return g + '</g>'


TEXT = {
    'en': dict(any='A ferry from above: two benches with five seats each, and the passengers sit anywhere', cook='The cook on the other bank and his table with bowls', move='The same ferry. Two passengers on the back bench have a white ring, for they are getting up',
               tidy='The same ferry: the front bench is full, and some passengers sit behind', shut='Alice has closed her eyes and holds up one whole hand and two fingers. Oliver points and counts', soup='The cook and his table with bowls of soup in two rows',
               cups='Ten cups in two rows of five, with potatoes in some of them'),
    'vi': dict(any='Con đò nhìn từ trên xuống: hai hàng ghế, mỗi hàng năm chỗ, khách ngồi lung tung', cook='Ông đầu bếp ở bờ bên kia và cái bàn bày bát', move='Vẫn con đò ấy. Hai người khách ở hàng sau có vòng trắng, vì họ đang đứng dậy',
               tidy='Vẫn con đò ấy: hàng trước đã kín, phía sau có vài người', shut='Alice nhắm mắt, giơ cả một bàn tay và hai ngón của tay kia. Oliver đang chỉ tay đếm', soup='Ông đầu bếp bên cái bàn có hai hàng bát súp',
               cups='Mười cái cốc xếp hai hàng, mỗi hàng năm cái, vài cốc có khoai tây'),
}


def draw(lang, t, num):
    # 1: each one sits where he likes
    s = Sheet(700, 470)
    water(s)
    boat_from_above(s, ANYWHERE)
    landing(s)
    s.add(kit.person('alice', 470, 462, 1.0, 1, 20), kit.person('oliver', 560, 462, 1.0, -1, 30))
    s.save('01', lang, t['any'])

    # 2: the cook believes the second call
    s = Sheet(700, 400)
    bank(s, 380)
    table(s, 30, 270, 490, 376)
    for i in range(SECOND_CALL):
        s.add(bowl(76 + 80 * i, 270, 1.0, '#3f78b5'))
    s.add(cook(612, 380, 1.6, -1, 4))
    s.save('02', lang, t['cook'])

    # 3: front bench first
    s = Sheet(700, 470)
    water(s)
    boat_from_above(s, ANYWHERE)
    for a in MOVES:                                                                # where they go is the question, so there is no arrow
        x, y = seat(150, 62, a, 1.5)
        s.ring(x, y, 33, colour='#fff', width=6)
    landing(s)
    s.add(kit.person('alice', 470, 462, 1.0, -1, 10), kit.person('oliver', 560, 462, 1.0, -1, 0))
    s.save('03', lang, t['move'])

    # 4: look once
    s = Sheet(700, 470)
    water(s)
    boat_from_above(s, TIDY)
    landing(s)
    s.add(kit.person('alice', 470, 462, 1.0, -1, 10), kit.person('oliver', 560, 462, 1.0, -1, 40))
    s.save('04', lang, t['tidy'])

    # 5: Alice has closed her eyes
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#dff0f4')
    s.add(cloud(560, 60), cloud(90, 90, .7))
    s.rect(0, 230, 700, 100, '#9dcbd8')
    waves(s, [(30, 262), (420, 256), (640, 280), (470, 300)])
    s.rect(0, 326, 700, 104, WOOD)
    s.line(0, 326, 700, 326, DARK, 2.5)
    for x in range(-40, 760, 90):
        s.line(x + 30, 326, x, 430, DARK, 1.3)
    K, X, Y = 2.9, 260, 420
    hy = Y - (104 - 17) * K
    s.line(X - 8 * K, Y - 64 * K, X - 104, Y - 262, '#d9a41c', 24)                  # the other arm, behind her
    s.add(hand(X - 112, Y - 284, 5, 1.25, -1))
    s.add(kit.person('alice', X, Y, K, 1, 52))
    for a in (4, 11):                                                              # the closed eyes
        s.add(f'<circle cx="{X + a * K}" cy="{hy - K}" r="{2.6 * K}" fill="{kit.SKIN}"/><path d="M{X + (a - 2.4) * K} {hy - 1.4 * K} q{2.4 * K} {2.6 * K} {4.8 * K} 0" fill="none" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/>')
    ax, ay = X + (7 + 34 * .6157) * K, Y - (104 - 42 + 34 * .788) * K
    s.add(hand(ax + 8, ay - 14, 2, 1.25, 1))
    s.add(kit.person('oliver', 560, 416, 1.9, 1, 14))
    s.save('05', lang, t['shut'])

    # 6: soup for all
    s = Sheet(700, 430)
    bank(s, 400)
    s.add(oak(54, 330, 1.1))
    s.path('M70 232 H486 L540 352 H16 Z', fill=WOOD, stroke=DARK, width=2.5)
    s.rect(16, 352, 524, 14, '#9a7444', DARK, 2)
    for a in (40, 504):
        s.rect(a, 366, 13, 50, DARK)
    for i in range(2):
        s.add(bowl(122 + 84 * i, 274, .98, '#3f78b5', True))
    for i in range(5):
        s.add(bowl(88 + 96 * i, 346, 1.12, '#3f78b5', i > 1))
    s.add(cook(620, 412, 1.6, -1, -20))
    s.save('06', lang, t['soup'])

    # 7: now you
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#ecd2a8')
    for n in range(1, 11):
        row, column = divmod(n - 1, 5)
        x, y = 90 + 130 * column, 262 - 168 * row
        s.add(f'<ellipse cx="{x + 54}" cy="{y}" rx="16" ry="13" fill="none" stroke="{INK}" stroke-width="12"/><ellipse cx="{x + 54}" cy="{y}" rx="16" ry="13" fill="none" stroke="#f6f1e4" stroke-width="7"/>'
              f'<circle cx="{x}" cy="{y}" r="52" fill="#f6f1e4" stroke="{INK}" stroke-width="2.4"/><circle cx="{x}" cy="{y}" r="43" fill="#dcd3bd" stroke="{INK}" stroke-width="1.6"/>')
        if n <= POTATOES:
            s.add(f'<g transform="translate({x} {y}) rotate({(n * 47) % 90 - 40})"><path d="M-32 2 C-32 -20 -10 -25 8 -22 C28 -20 36 -6 31 9 C26 24 4 24 -12 22 C-26 20 -32 14 -32 2 Z" fill="#c99a5b" stroke="{DARK}" stroke-width="2.4"/>'
                  f'<path d="M-14 -6 h5 M6 8 h6 M12 -9 h4 M-8 11 h4" stroke="{DARK}" stroke-width="2.6" stroke-linecap="round"/></g>')
    s.save('07', lang, t['cups'])


both(draw, TEXT)
