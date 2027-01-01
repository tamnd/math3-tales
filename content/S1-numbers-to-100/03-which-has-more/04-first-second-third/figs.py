"""The pictures of S1 3.4: six boats in a line at the finish, and the ribbon for the third one.

LINE is the order of the boats in the picture from the left to the right. The flag stands at the right end, so place() counts from the right.
"""
import kit
from landing import BOATS, CREAM, DARK, GOLD, INK, MAST, WOOD, boat, foam, guest, harbour
from sheet import Sheet, both

LINE = list(BOATS)                                                                 # from the lighthouse to the oak, as in each tale
CUP, OARS = 'pink', 'purple'
HATS = dict(red='#3f78b5', blue='#f0ead8', yellow='#4a5560', white='#a8452e', purple='#5f8f5b', pink='#8a6238')
GREEN, EDGE = '#3f8f5b', '#22573a'
X, Y, K = [56 + 106 * i for i in range(6)], 344, .96


def place(name, flag=True):
    """Which boat in the line it is, counted from the flag or from the lighthouse."""
    return (LINE[::-1] if flag else LINE).index(name) + 1


assert LINE == ['red', 'blue', 'yellow', 'white', 'purple', 'pink']
assert [place(name) for name in ('pink', 'purple', 'white', 'yellow', 'red')] == [1, 2, 3, 4, 6]
assert place('yellow', flag=False) == 3 and place('white', flag=False) == 4


def ribbon(x, y, k=1.0):
    """A large green bow with two long ends; (x, y) is its knot."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{EDGE}" stroke-width="2" stroke-linejoin="round"><path d="M-3 4 Q-16 24 -12 44 L-4 36 L2 45 Q-2 22 3 4 Z M0 4 Q14 18 15 38 L22 31 L29 37 Q26 14 6 2 Z" fill="{GREEN}"/>'
            f'<path d="M0 0 Q-16 -18 -27 -10 Q-31 2 -25 11 Q-14 14 0 0 Z M0 0 Q16 -18 27 -10 Q31 2 25 11 Q14 14 0 0 Z" fill="#5fb37c"/><circle r="6" fill="{GREEN}"/></g>')


def cup(x, y, k=1.0):
    """The silver cup; (x, y) is the middle of its base."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M-14 -34 C-28 -36 -26 -14 -9 -16 M14 -34 C28 -36 26 -14 9 -16" fill="none" stroke-width="4"/>'
            '<path d="M-16 -40 H16 Q16 -14 3 -12 V-5 H11 V0 H-11 V-5 H-3 V-12 Q-16 -14 -16 -40 Z" fill="#cfd8dc"/><path d="M-9 -35 Q-9 -24 -5 -19" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/></g>')


def oars(x, y, k=1.0):
    """Two new oars that lie crosswise; (x, y) is where they cross."""
    one = '<path d="M-2.500 30 L-2.500 -12 L-7 -18 V-38 Q0 -45 7 -38 V-18 L2.500 -12 L2.500 30 Z"/>'
    return f'<g transform="translate({x} {y}) scale({k})" fill="#f0d9a8" stroke="{DARK}" stroke-width="2" stroke-linejoin="round"><g transform="rotate(-32)">{one}</g><g transform="rotate(32)">{one}</g></g>'


def flag(x, y, high=132):
    """The flag at the finish, black and white squares on a pole in the water."""
    g = f'<path d="M{x} {y + 6} V{y - high}" stroke="{DARK}" stroke-width="6" stroke-linecap="round"/><circle cx="{x}" cy="{y - high}" r="5" fill="{GOLD}" stroke="{DARK}" stroke-width="2"/>'
    for row in range(3):
        for column in range(4):
            g += f'<rect x="{x - 13 * (column + 1) - 3}" y="{y - high + 8 + 13 * row}" width="13" height="13" fill="{INK if (row + column) % 2 else "#fff"}"/>'
    return g + f'<rect x="{x - 55}" y="{y - high + 8}" width="52" height="39" fill="none" stroke="{INK}" stroke-width="2"/>'


def sailor(x, y, hat):
    return (f'<g transform="translate({x} {y})" stroke="{INK}" stroke-width="1.5"><circle r="9" fill="{kit.SKIN}"/><path d="M-12 -3 Q0 -7 12 -3 Q0 -1 -12 -3 Z M-8 -4 Q-7 -14 0 -14 Q7 -14 8 -4 Z" fill="{hat}"/><path d="M1 1 h.1 M5 1 h.1" stroke-width="2.6" stroke-linecap="round"/></g>')


def boats(s, ribbons=(), prizes=False):
    """The line of the six boats with the flag beside the first one."""
    s.add(flag(676, Y))
    for x, name in zip(X, LINE, strict=True):
        s.add(sailor(x - 31 * K, Y - 15 * K, HATS[name]), boat(name, x, Y, 0, K), foam(x, Y, 46))
        if name in ribbons:
            s.add(ribbon(x, Y - MAST * K - 2, .94))
    if prizes:
        s.add(cup(X[LINE.index(CUP)] + 20, Y - 2, .98), oars(X[LINE.index(OARS)] + 18, Y - 26, .9))


TEXT = {
    'en': dict(line='Six boats lie one behind the other, red, blue, yellow, white, purple and pink, and beside the pink one stands a flag. Carla and the children are on the landing', three='A green ribbon hangs on the mast of the pink boat, of the purple boat and of the white boat',
               yellow='Only one ribbon is left, and it hangs on the mast of the yellow boat. Oliver stands above the red boat, far away from the flag', carla='Carla stands near the flag. The silver cup is in the pink boat and the oars are in the purple boat. The ribbon still hangs on the yellow one',
               white='Cup in the pink boat, oars in the purple boat, and the ribbon on the white boat', door='Four toys stand in a line at a door: nearest to the door a ball, then a car, then a bear, and last a tower of blocks'),
    'vi': dict(line='Sáu chiếc thuyền đỏ, xanh, vàng, trắng, tím, hồng đậu nối nhau, cạnh chiếc màu hồng có lá cờ. Bác Carla và hai bạn nhỏ đứng trên bến', three='Trên cột buồm thuyền hồng, thuyền tím và thuyền trắng đều có dải ruy băng xanh',
               yellow='Chỉ còn một dải ruy băng, buộc trên cột buồm thuyền vàng. Oliver đứng phía trên thuyền đỏ, cách xa lá cờ', carla='Bác Carla đứng gần lá cờ. Chiếc cúp bạc ở trong thuyền hồng, đôi mái chèo ở trong thuyền tím. Dải ruy băng vẫn ở trên thuyền vàng',
               white='Cúp ở thuyền hồng, mái chèo ở thuyền tím, ruy băng ở thuyền trắng', door='Bốn món đồ chơi xếp hàng trước cửa: gần cửa nhất là quả bóng, rồi đến ô tô, rồi đến gấu, cuối cùng là tháp xếp hình'),
}


def draw(lang, t, num):
    # 1: they come in
    s = Sheet(700, 400)
    harbour(s, ends=False)
    boats(s)
    s.add(guest('carla', 440, 172, .86, 1, -20), cup(488, 172, .9), kit.person('alice', 250, 172, .86, 1), kit.person('oliver', 176, 172, .86, 1, 30))
    s.save('01', lang, t['line'])

    # 2: three boats have a ribbon
    first = [name for name in LINE if place(name) <= 3]
    assert sorted(first) == ['pink', 'purple', 'white']
    s = Sheet(700, 400)
    harbour(s, ends=False)
    boats(s, first)
    s.add(guest('carla', 300, 172, .86, 1, 30), cup(342, 76, .8), kit.person('alice', 180, 172, .86, 1), kit.person('oliver', 440, 172, .86, 1, 50))
    s.save('02', lang, t['three'])

    # 3: counted from the lighthouse
    third = [name for name in LINE if place(name, flag=False) == 3]
    s = Sheet(700, 400)
    harbour(s, ends=False)
    boats(s, third)
    s.add(guest('carla', 590, 172, .86, 1, -10), cup(637, 98, .8), kit.person('alice', 440, 172, .86, 1), kit.person('oliver', 62, 172, .86, 1, -35))
    s.save('03', lang, t['yellow'])

    # 4: counted from the flag
    s = Sheet(700, 400)
    harbour(s, ends=False)
    boats(s, third, prizes=True)
    s.add(guest('carla', 470, 172, .86, -1, -42), kit.person('alice', 590, 172, .86, -1), kit.person('oliver', 250, 172, .86, 1))
    s.save('04', lang, t['carla'])

    # 5: the ribbon on the third boat
    s = Sheet(700, 400)
    harbour(s, ends=False)
    boats(s, [name for name in LINE if place(name) == 3], prizes=True)
    s.add(guest('carla', 540, 172, .86, -1), kit.person('alice', 260, 172, .86, 1), kit.person('oliver', 336, 172, .86, 1, -35))
    s.save('05', lang, t['white'])

    # 6: now you
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#f6ead0')
    s.rect(0, 262, 700, 68, '#d6b384')
    s.line(0, 262, 700, 262, DARK, 2)
    s.rect(556, 30, 120, 232, WOOD, DARK, 4)
    s.rect(574, 48, 84, 82, '#cba06b', DARK, 2)
    s.rect(574, 148, 84, 96, '#cba06b', DARK, 2)
    s.dot(569, 140, GOLD, 6)
    s.add(f'<g stroke="{INK}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"><circle cx="490" cy="246" r="40" fill="#cf4a3c"/><path d="M452 234 Q490 214 528 234 M462 274 Q490 256 518 274" fill="none" stroke="{CREAM}" stroke-width="7"/><circle cx="490" cy="246" r="40" fill="none"/>'
          f'<path d="M298 268 V242 H318 L334 216 H372 L388 242 H410 V268 Z" fill="#3f78b5"/><path d="M328 240 L340 223 H351 V240 Z M358 240 V223 H368 L378 240 Z" fill="#dff0f4"/><circle cx="326" cy="270" r="15" fill="{INK}"/><circle cx="384" cy="270" r="15" fill="{INK}"/><circle cx="326" cy="270" r="5" fill="{CREAM}"/><circle cx="384" cy="270" r="5" fill="{CREAM}"/></g>')
    c = '#b07a45'
    s.add(f'<g transform="translate(210 286)" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"><circle cx="-21" cy="-116" r="12" fill="{c}"/><circle cx="21" cy="-116" r="12" fill="{c}"/><ellipse cx="-35" cy="-56" rx="11" ry="22" fill="{c}" transform="rotate(25 -35 -56)"/><ellipse cx="35" cy="-56" rx="11" ry="22" fill="{c}" transform="rotate(-25 35 -56)"/>'
          f'<ellipse cy="-42" rx="32" ry="37" fill="{c}"/><ellipse cy="-40" rx="18" ry="22" fill="#e3bd8a" stroke="none"/><circle cy="-94" r="29" fill="{c}"/><ellipse cx="6" cy="-85" rx="13" ry="10" fill="#e3bd8a" stroke="none"/><path d="M-5 -100 h.1 M13 -100 h.1" stroke-width="6"/><path d="M4 -89 h6 l-3 4 Z" fill="{INK}"/><ellipse cx="-20" cy="-8" rx="17" ry="11" fill="{c}"/><ellipse cx="20" cy="-8" rx="17" ry="11" fill="{c}"/></g>')
    for i, colour in enumerate(('#5f8f5b', '#edc03e', '#8161ab')):
        s.rect(52 + 5 * (i % 2), 244 - 43 * i, 42, 42, colour, INK, 2.4, r=4)
    s.save('06', lang, t['door'])


both(draw, TEXT)
